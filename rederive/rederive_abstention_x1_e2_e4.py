"""Q4 abstentions, X1 conditional rates, E2 metric effect on the 25 covered questions, E4 (Luna without the
off-topic rule) and V3/V4 log facts, all straight from the turn logs (relaxed = logged `correct`).

Writes results/rederive-261201/values-abstention-x1-e2-e4.json.
"""
import json
import re

from grid_logs import CELLS, MODELS, OUT, QIDS, RES, RUNS, load, pct, summary, truthy

# guard refusals = the compiler's fan-out and ambiguous-path join guards (missing-path variant reported apart)
GUARD = ("multiply root rows", "multiple semantic relationship paths")
MISSING_PATH = "no semantic relationship"
# off-topic = scope refusal induced by the production prompt: no query run and a "what I can help with" reply.
# shortcut: phrase regex, spot-checked by hand on every match outside superhero/card_games; an LLM judge would be firmer.
OFF_TOPIC = re.compile(r"business data|organi[sz]ation[’']s (business )?data|i can(no|[’'])?t help with"
                       r"|not something i can answer|i (can )?only (help|answer)|i[’']?m (here|set up|designed) to"
                       r"|i can help( you)? (with|answer|analy[sz]e)|outside (the |my )?(scope|data i can)"
                       r"|can[’']t weigh in|not able to help with", re.I)
# the 25 questions whose gold SQL uses an aggregate a kept metric covers (pre-#70 analysis of the same 40 metrics)
COVERED = sorted(q for q, r in json.loads((RES / "ablation-261023-deepseek/analysis/per_question.json").read_text())
                 .items() if r["coverage"] != "none")
assert len(COVERED) == 25


def codes(t, keys):
    return any(k in str(c) for c in (t.get("error_codes") or []) for k in keys)


def layer_turns(model):
    """(cell, raw turn, layer turn) for every layer turn of both runs, paired with the raw turn of its cell."""
    r1, rep = RUNS[model]
    for cell, (rj, lj) in CELLS.items():
        raw = load(r1, rj)
        for run in (r1, rep):
            lay = load(run, lj)
            for q in QIDS:
                yield cell, raw.get(q, {}), lay.get(q, {})


def q4_x1(model):
    T = list(layer_turns(model))
    n = len(T)
    ok = lambda t: truthy(t.get("correct"))  # noqa: E731
    ans = lambda t: truthy(t.get("answered"))  # noqa: E731
    un = [(r, x) for _, r, x in T if not ans(x)]
    guarded = [x for _, _, x in T if codes(x, GUARD)]
    guarded_wide = [x for _, _, x in T if codes(x, GUARD + (MISSING_PATH,))]
    raw_right = [(r, x) for _, r, x in T if ok(r)]
    raw_wrong = [(r, x) for _, r, x in T if not ok(r)]
    wrong_ans = sum(ans(x) and not ok(x) for _, x in raw_right)
    out = {"layer_turns": n,
           "unanswered_pct": pct(len(un) / n), "unanswered_turns": len(un),
           "raw_correct_on_unanswered_pct": pct(sum(ok(r) for r, _ in un) / len(un)),
           "counterfactual_pp": pct(sum(ok(r) for r, _ in un) / n),
           "acc_when_answered_pct": pct(sum(ok(x) for _, _, x in T if ans(x)) / sum(ans(x) for _, _, x in T)),
           "answered_turns": sum(ans(x) for _, _, x in T),
           "unanswered_after_guard_pct": pct(sum(codes(x, GUARD) for _, x in un) / len(un)),
           "unanswered_after_guard_or_missing_path_pct": pct(sum(codes(x, GUARD + (MISSING_PATH,)) for _, x in un)
                                                             / len(un)),
           "answered_after_guard_hit_pct": pct(sum(map(ans, guarded)) / len(guarded)), "guard_hit_turns": len(guarded),
           "answered_after_guard_or_missing_path_hit_pct": pct(sum(map(ans, guarded_wide)) / len(guarded_wide)),
           "guard_or_missing_path_hit_turns": len(guarded_wide),
           "unanswered_no_query_pct": pct(sum((x.get("n_queries") or 0) == 0 for _, x in un) / len(un)),
           "offtopic_pct_of_turns": pct(sum((x.get("n_queries") or 0) == 0 and not ans(x)
                                            and bool(OFF_TOPIC.search(x.get("answer") or "")) for _, _, x in T) / n),
           # X1: conditional on the raw turn of the same cell and question
           "x1_raw_right_layer_answers_wrong_pct": pct(wrong_ans / len(raw_right)),
           "x1_raw_right_layer_wrong_or_abstains_pct": pct(sum(not ok(x) for _, x in raw_right) / len(raw_right)),
           "x1_raw_right_layer_abstains_pct": pct(sum(not ans(x) for _, x in raw_right) / len(raw_right)),
           "x1_raw_right_turns": len(raw_right),
           "x1_rescue_pct": pct(sum(ok(x) for _, x in raw_wrong) / len(raw_wrong)), "x1_raw_wrong_turns": len(raw_wrong),
           "x1_wrong_answer_cost_pp": pct(wrong_ans / n),
           "x1_abstain_cost_pp": pct(sum(ok(r) and not ans(x) for _, r, x in T) / n),
           "x1_rescue_gain_pp": pct(sum(ok(x) for _, x in raw_wrong) / n)}
    out["x1_check_gain_pp"] = round(out["x1_rescue_gain_pp"] - out["x1_wrong_answer_cost_pp"]
                                    - out["x1_abstain_cost_pp"], 1)
    return out


def e2(model):
    """Metrics main effect per arm on the covered questions (raw: run 1, layer: two-run mean), relaxed."""
    r1, rep = RUNS[model]
    res = {}
    for arm in ("raw", "layer"):
        score = {}
        for cell, (rj, lj) in CELLS.items():
            runs = [load(r1, rj)] if arm == "raw" else [load(r1, lj), load(rep, lj)]
            score[cell] = {q: sum(truthy(r.get(q, {}).get("correct")) for r in runs) / len(runs) for q in COVERED}
        w = [c for c in CELLS if "m" in c.split("+")]
        res[arm] = summary({q: (sum(score[c][q] for c in w) - sum(score[c][q] for c in CELLS if c not in w)) / 4
                            for q in COVERED})
    return res


def e4():
    """Answered rate and off-topic refusals: Luna grid (2 runs) vs the two no-off-topic runs, cells none and d."""
    out = {}
    for cell, job in (("none", "sem"), ("d", "sem_note")):
        for name, runs in (("grid", RUNS["luna"]), ("e4", ("ablation-261130-e4-luna-no-offtopic",
                                                            "ablation-261130-e4-luna-no-offtopic-rep"))):
            ts = [t for run in runs for t in load(run, job).values()]
            out[f"{cell}_{name}"] = {"answered_pct": pct(sum(truthy(t["answered"]) for t in ts) / len(ts)),
                                     "acc_pct": pct(sum(truthy(t["correct"]) for t in ts) / len(ts)),
                                     "offtopic_turns": sum((t.get("n_queries") or 0) == 0 and not truthy(t["answered"])
                                                           and bool(OFF_TOPIC.search(t.get("answer") or ""))
                                                           for t in ts), "turns": len(ts)}
        out[f"{cell}_answered_diff_pp"] = round(out[f"{cell}_e4"]["answered_pct"] - out[f"{cell}_grid"]["answered_pct"], 1)
    return out


def v_raw():
    out = {}
    for m in MODELS:
        cells = {c: load(RUNS[m][0], rj) for c, (rj, _) in CELLS.items()}
        out[m] = {"min_raw_answered_pct": min(pct(sum(truthy(t["answered"]) for t in d.values()) / 193)
                                              for d in cells.values()),
                  "errored_raw_turns_per_cell": {c: sum("error" in t for t in d.values()) for c, d in cells.items()
                                                 if any("error" in t for t in d.values())}}
    return out


out = {"q4_x1": {m: q4_x1(m) for m in MODELS}, "e2_covered": {m: e2(m) for m in MODELS},
       "e2_covered_qids": COVERED, "e4": e4(), "v_raw": v_raw()}
(OUT / "values-abstention-x1-e2-e4.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
