"""Checks the numbers of the paper, English and Vietnamese, against the stored results. No model, no database.

  python3 check_paper_numbers.py --print

The paper's .tex files are not in this repository, so only --print works here: it shows the rows of the result tables
and the key figures as the analyses give them. The full check, without --print, does this:

1. submit_judging/{results,added_results}.json and definition_questions.json equal a fresh computation from the results store.
2. The result tables hold exactly the rows generated here, and no others.
3. Key figures of the running text, generated here, occur in the text of both languages.
4. Every interval [a, b] in the text is one that the analyses give.
"""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "submit_judging"))

import analyse_added  # noqa: E402
import analyse_judged as judged  # noqa: E402
import definition_questions as definitions  # noqa: E402
from compare_with_last_query_grid import compare  # noqa: E402  (puts answer_scoring on the path)
from turn_table import MODELS, one_value, table  # noqa: E402

DS, QWEN = "deepseek-v4.1-flash", "qwen3.8-flash"
NAMES = {"raw": "SQL", "raw_full": "SQL+Text", "sem": "Layer", "sem_full": "Layer+Hidden", "sem_full_shown": "Layer+Shown"}
OUTCOMES = tuple(analyse_added.OUTCOMES)  # values, then answer
SUBSETS = ("join accepted", "definition applies", "no definition applies", "reference not doubted")
LANGUAGES = {"en": HERE.parent / "sections", "vi": HERE.parent / "vi/sections-vi"}


def number(x: float, sign: bool = False) -> str:
    text = f"{abs(x):.1f}"
    if text == "0.0":
        return text
    return f"$-{text}$" if x < 0 else f"$+{text}$" if sign else text


def thousands(x: float) -> str:
    return f"{x:,.0f}".replace(",", "{,}")


def bracket(r: dict, ci: str) -> str:
    return f"[{number(r[ci][0])}, {number(r[ci][1])}]"


def gap(r: dict, key: str = "points", ci: str = "ci_questions") -> str:
    return f"{number(r[key], True)} {bracket(r, ci)}"


def p_value(p: float) -> str:
    return f"{p:.3f}" if p < 0.1 else f"{p:.2f}"


def main_table(res: dict, added: dict) -> dict[str, list[str]]:
    found = {(r["a"], r["b"], r["model"], r["view"]): r for r in res["contrasts"]}
    columns = [(m, v) for m in (DS, QWEN) for v in ("machine", "both")]
    return {
        "accuracy": [" & ".join([NAMES[a], *(f"{res['accuracy'][m][a][v]:.1f} & " for m, v in columns)]) for a in judged.ARMS],
        **{block: [" & ".join([f"{NAMES[a]} $-$ {NAMES[b]}", *(f"{gap(r)} & {p_value(r[key])}" for m, v in columns
                                                             if (r := found[(a, b, m, v)]))]) for a, b in pairs]
           for block, pairs, key in (("main", judged.MAIN, "p_holm"), ("secondary", judged.SECONDARY, "p"))},
        "interactions": [" & ".join([name, *(f"{gap(r)} & " for r in rows)]) for name, rows in interactions(added)]}


def interactions(added: dict, subset: str = "all") -> list[tuple[str, list[dict]]]:
    """(row label, estimates in column order) for formulas shown and hidden."""
    found = {(r["arms"][0], r["model"], r["outcome"]): r for r in added["interactions"][subset]}
    return [(f"({short} $-$ Layer) $-$ (Text $-$ SQL)", [found[(arm, m, o)] for m in (DS, QWEN) for o in OUTCOMES])
            for arm, short in (("sem_full_shown", "Shown"), ("sem_full", "Hidden"))]


def contrast_rows(added: dict, subset: str, pairs: tuple, ci: str = "ci_questions") -> list[str]:
    found = {(r["a"], r["b"], r["model"], r["outcome"]): r for r in added["contrasts"][subset]}
    return [" & ".join([f"{NAMES[a]} $-$ {NAMES[b]}", *(gap(found[(a, b, m, o)], ci=ci) for m in (DS, QWEN) for o in OUTCOMES)])
            for a, b in pairs]


def tables(res: dict, added: dict) -> dict[str, list[str]]:
    wrong, clean = added["wrong"], added["accuracy"]["reference not doubted"]
    shown = (*judged.MAIN, ("sem_full_shown", "raw_full"))
    return {
        "tab:main": [r for block in main_table(res, added).values() for r in block],
        "tab:errors": [" & ".join([NAMES[a], *(f"{e['machine_wrong']} & {e['of_these_judged_right']}" for m in (DS, QWEN)
                                               if (e := res["scoring_error"][m][a]))]) for a in judged.ARMS],
        "tab:subsets": [r for name in SUBSETS for r in contrast_rows(added, name, shown)],
        "tab:perarm": [" & ".join([NAMES[a], *(f"{x:.1f}" for m in (DS, QWEN) for x in (
            *(wrong[m][a][o]["percent"] for o in OUTCOMES), *(clean[m][a][o] for o in OUTCOMES)))]) for a in judged.ARMS],
        "tab:databases": contrast_rows(added, "all", (*judged.MAIN, *judged.SECONDARY), "ci_databases")
                         + [" & ".join([name, *(gap(r, ci="ci_databases") for r in rows)]) for name, rows in interactions(added)],
        "tab:use": [" & ".join([NAMES[a], *(f"{thousands(u['median'])} / " + (f"{u['mean']:.1f}" if k == "steps" else thousands(u["mean"]))
                                            for m in (DS, QWEN) for k in ("steps", "prompt_tokens", "completion_tokens")
                                            if (u := added["use"][m][a][k]))]) for a in judged.ARMS]}


def earlier_corrected() -> list[tuple[float, float]]:
    """Per model of the earlier grid: estimated drop of the gap, and the gap left at most, as answer_scoring/score_judges.py prints them."""
    out = subprocess.run([sys.executable, "score_judges.py"], cwd=HERE / "answer_scoring", capture_output=True, text=True, check=True).stdout
    found = {name: (float(drop), float(left)) for name, drop, left in
             re.findall(r"^  (.+) high pooled rates: drop ([\d.]+), gap at most ([+-][\d.]+)", out, re.M)}
    return [found[name] for name in MODELS.values()]


def earlier_gap(model: str) -> float:
    """Layer minus raw by last query in the earlier grid, mean of its eight content cells."""
    raw, layer = (table(1, model, arm, "relaxed", one_value(1)).mean() for arm in ("raw", "layer"))
    return float(layer - raw)


def figures(res: dict, added: dict) -> dict[str, list[str]]:
    """Section file -> strings that must occur in it."""
    found = {(r["a"], r["b"], r["model"], r["outcome"]): r for r in added["contrasts"]["all"]}
    each = [(m, o) for m in (DS, QWEN) for o in OUTCOMES]

    def both_ways(a: str, b: str) -> list[str]:
        return [t for m, o in each for r in [found[(a, b, m, o)]] for t in (gap(r), bracket(r, "ci_databases"))]

    def subset(name: str, a: str, b: str) -> dict[tuple[str, str], dict]:
        return {(r["model"], r["outcome"]): r for r in added["contrasts"][name] if (r["a"], r["b"]) == (a, b)}

    main = [t for a, b in judged.MAIN for t in both_ways(a, b)] + both_ways("sem_full_shown", "raw_full")
    interface, written_all, built_in = ([found[(a, b, m, o)] for m, o in each] for a, b in judged.MAIN)
    reach = [number(f(r["ci_questions"][k] for r in interface)) for f, k in ((min, 0), (max, 1))]
    qwen = found[("sem_full", "raw_full", QWEN, "values")]
    # adjusted for the two models, and for all six planned tests, of which it has the smallest p
    if qwen["p"] != min(found[(a, b, m, "values")]["p"] for a, b in judged.MAIN for m in (DS, QWEN)):
        sys.exit("Qwen's loss no longer has the smallest p of the planned tests")
    planned = [p_value(qwen["p_holm"]), p_value(6 * qwen["p"])]
    crossed = [t for _, rows in interactions(added) for r in rows for t in (gap(r), bracket(r, "ci_databases"))]
    models = [gap(r) for r in added["first_minus_second_model"][:6]]
    mean = [gap(r) for r in added["mean_of_models"] if (r["a"], r["b"]) == ("raw_full", "raw")]
    moved = {(r["a"], r["b"], r["model"]): gap(r) for r in res["judged_minus_machine"]}
    applies, joins = "definition applies", "join accepted"
    written, hidden = subset(applies, "raw_full", "raw"), subset(applies, "sem_full", "raw_full")
    clean, wrong = "reference not doubted", {(r["a"], r["b"], r["model"], r["outcome"]): r for r in added["wrong_contrasts"]}
    without = [subset(n, "sem_full", "raw_full")[(QWEN, "values")] for n in ("without the wrong definitions", "judged only",
                                                                             "every turn submitted", clean)]
    refused = [subset("join refused", "sem", "raw")[k] for k in each]
    if [(r["more"], r["fewer"]) for r in refused] != [(0, 5), (0, 4), (0, 2), (0, 2)]:
        sys.exit("the counts on refused joins in the text are out of date")
    if max(abs(r["points"]) for r in res["judged_minus_machine"] if r["model"] == DS) > 0.6:
        sys.exit("DeepSeek's outcomes differ by more than the text says")
    old = compare()["models"]
    earlier = [number(old[m]["earlier, mean of eight content cells"]["gap"], True) for m in (DS, QWEN)]
    base = [gap(old[m][k], "gap") for m in (DS, QWEN) for k in ("earlier, no definitions", "now, sem - raw, last query")]
    twice = [f"{old[m]['layer turns with two or more queries'][k]:.0f}\\%" for m in (DS, QWEN) for k in ("earlier", "now")]
    corrected = earlier_corrected()
    if [round(left) for _, left in corrected[2:]] != [1, -17]:
        sys.exit("what the correction leaves for Haiku and Luna in the text is out of date")
    doubted, judges = res["reference_doubted"], res["agreement"]
    count = [thousands(res["judged_answers"]), str(res["judged_questions"])]
    use = [thousands(added["use"][m][a]["completion_tokens"]["mean"]) for m in (DS, QWEN) for a in judged.ARMS]
    accuracy = [f"{res['accuracy'][m]['raw'][v]:.1f}\\%" for m in (DS, QWEN) for v in ("machine", "both")]
    sizes = [str(added["questions"][n]) for n in (*SUBSETS, "judged only", "every turn submitted", "join refused")]
    questions = definitions.definition_questions()
    return {
        "abstract.tex": [*reach, *(number(r["points"]) for r in written_all), *map(gap, built_in), *planned,
                         *(number(old[m]["earlier, no definitions"]["gap"]) for m in (DS, QWEN)),
                         *(number(old[m]["now, sem - raw, last query"]["gap"], True) for m in (DS, QWEN))],
        "introduction.tex": [*reach, *(gap(r) for r in built_in if r is not qwen), number(-qwen["points"]), *planned,
                             number(-found[("sem_full_shown", "raw_full", QWEN, "values")]["points"])],
        "conclusion.tex": [*reach, *(gap(r) for r in built_in if r is not qwen), number(-qwen["points"]), *planned],
        "evaluation.tex": [
            *main, *both_ways("sem_full_shown", "sem_full")[::2], *both_ways("sem_full", "sem")[::2], *crossed, *models, *mean,
            *(gap(r) for r in written.values()), *(p_value(r["p_holm"]) for r in written.values()),
            planned[1], p_value(hidden[(QWEN, "values")]["p_holm"]), number(-hidden[(QWEN, "values")]["points"]), number(-hidden[(QWEN, "answer")]["points"]),
            *(gap(r) for r in subset(joins, "sem_full_shown", "raw").values()),
            *(p_value(subset(joins, "sem_full_shown", "raw")[(DS, o)]["p"]) for o in OUTCOMES),
            number(-subset(joins, "sem_full", "raw_full")[(QWEN, "values")]["points"]),
            *(gap(wrong[("sem_full_shown", b, m, o)]) for b in ("raw", "raw_full") for m, o in each),
            *(p_value(wrong[("sem_full_shown", b, DS, o)]["p"]) for b in ("raw", "raw_full") for o in OUTCOMES),
            *(f"{min(wrong[(a, b, m, o)]['p_holm'] for a, b in judged.MAIN for m in (DS, QWEN)):.2f}" for o in OUTCOMES),
            *(number(r["points"], True) for r in without), *(p_value(r["p_holm"]) for r in without),
            gap(subset(clean, "raw_full", "raw")[(DS, "values")]), *(gap(subset(clean, "sem_full_shown", "raw")[(QWEN, o)]) for o in OUTCOMES),
            *(number(subset("every turn submitted", "raw_full", "raw")[(m, "answer")]["points"], True) for m in (DS, QWEN)),
            *use, *(thousands(added["use"][m]["raw_full"]["prompt_tokens"]["mean"]) for m in (DS, QWEN)), *accuracy, *sizes,
            *(f"{f(added['accuracy'][clean][m][a]['answer'] for m in (DS, QWEN) for a in judged.ARMS):.1f}\\%" for f in (min, max)),
            str(len(questions)), *(f"{100 * q['failed'] / q['sent']:.0f}\\%" for m in (DS, QWEN) for a in ("raw", "sem")
                                   if (q := added["queries"][m][a])),
            *(str(added["queries"][m]["sem_full"]["turns_using_a_definition"]) for m in (DS, QWEN))],
        "scoring.tex": [moved[("sem_full", "raw_full", QWEN)], moved[("sem_full", "raw_full", DS)], *earlier, *base, *twice,
                        *(number(drop) for drop, _ in corrected),
                        number(earlier_gap("haiku"), True), number(-earlier_gap("luna"))],
        "design.tex": [*count, f"{judges['percent']:.1f}\\%", f"{judges['kappa']:.2f}"],
        "threats.tex": [str(doubted["both"]), str(doubted["any"])]}


def known_intervals(res: dict, added: dict) -> set[str]:
    """Every interval that the analyses give, as the paper prints it."""
    out, stack = set(), [res, added, compare()]
    while stack:
        x = stack.pop()
        if isinstance(x, dict):
            out |= {bracket(x, k) for k in ("ci_questions", "ci_databases") if k in x}
            stack += x.values()
        elif isinstance(x, list):
            stack += x
    return out


def rows_in(text: str, label: str) -> list[str]:
    """The data rows of the table with this label: those that start with an arm's name."""
    block = next(b for b in re.findall(r"\\begin\{table\*?\}.*?\\end\{table\*?\}", text, re.S) if f"\\label{{{label}}}" in b)
    rows = [re.sub(r"\s+", " ", r.split("\\midrule")[-1]).strip() for r in block.split("\\\\")]
    return [r for r in rows if re.match(r"(\(\w+ \$-\$ Layer\) .*|(SQL|Layer)(\+\w+)?( \$-\$ \S+)?) &", r)]


def main() -> None:
    res, added = judged.rounded(judged.analyse()), judged.rounded(analyse_added.analyse())
    expected, prose, intervals, wrong = tables(res, added), figures(res, added), known_intervals(res, added), []
    if "--print" in sys.argv:
        for label, rows in expected.items():
            print(label, *(r + " \\\\" for r in rows), "", sep="\n")
        for file, strings in prose.items():
            print(file, *strings, "", sep="\n  ")
        return
    if judged.json.loads((HERE / "submit_judging/results.json").read_text()) != judged.json.loads(judged.json.dumps(res)):
        wrong.append("results.json differs from a fresh computation")
    if judged.json.loads(analyse_added.TARGET.read_text()) != judged.json.loads(judged.json.dumps(added)):
        wrong.append("added_results.json differs from a fresh computation")
    if judged.json.loads(definitions.TARGET.read_text()) != {str(q): names for q, names in definitions.matches().items()}:
        wrong.append("definition_questions.json differs from a fresh computation")
    for language, folder in LANGUAGES.items():
        files = {f.name: f.read_text() for f in folder.glob("*.tex")}
        for label, rows in expected.items():
            holder = next((t for t in files.values() if f"\\label{{{label}}}" in t), None)
            if holder is None:
                wrong.append(f"{language} has no table {label}")
                continue
            squeezed = [re.sub(r"\s+", " ", r).strip() for r in rows]
            if (there := rows_in(holder, label)) != squeezed:
                wrong += [f"{language} {label}: {r}" for r in there if r not in squeezed]
                wrong += [f"{language} {label} lacks: {r}" for r in squeezed if r not in there]
        for file, strings in prose.items():
            text = re.sub(r"\s+", " ", files[file])
            wrong += [f"{language} {file} lacks: {s}" for s in strings if s not in text]
        for file, text in files.items():
            quoted = re.findall(r"\[\$?-?[\d.]+\$?, \$?-?[\d.]+\$?\]", re.sub(r"\s+", " ", text))
            wrong += [f"{language} {file}: no analysis gives {x}" for x in quoted if x not in intervals]
    if wrong:
        sys.exit("\n".join(wrong))
    print(f"ok: {sum(map(len, expected.values()))} table rows and {sum(map(len, prose.values()))} figures in {len(LANGUAGES)} languages")


if __name__ == "__main__":
    main()
