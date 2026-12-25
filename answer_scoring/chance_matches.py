"""How often a logged answer contains the gold value of another, random question of the same tier.
Needs the turn logs and the benchmark PostgreSQL. usage: chance_matches.py <artifact results dir>"""
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.environ.get("BENCH_EXPERIMENTS", os.path.dirname(HERE))
RES = os.path.abspath(sys.argv[1])
sys.path[:0] = [HERE, EXP, EXP + "/be-dev-c2"]
os.chdir(EXP)
from grounded_bench.answer_scoring import gold_rows  # noqa: E402
from text_rule import contains  # noqa: E402

RUNS = {"ds41": "ablation-261103-grid-ds41", "qwen": "ablation-261103-grid-qwen",
        "haiku": "ablation-261110-grid-haiku", "luna": "ablation-261109-grid-luna"}
gold = {}
for q in json.load(open("data/eligible_questions.json")):
    r = gold_rows(q["db_id"], q["SQL"])
    v = {x[0] for x in r} if r and len(r[0]) == 1 else set()
    if len(v) == 1 and None not in v:
        gold[q["question_id"]] = next(iter(v))
rng, draws = random.Random(0), 10
for m, run in RUNS.items():
    for arm in ("raw", "sem"):
        hit = n = 0
        for cond in sorted(os.listdir(f"{RES}/{run}")):
            if not (cond == arm or cond.startswith(arm + "_")) or not os.path.exists(f"{RES}/{run}/{cond}/turns.jsonl"):
                continue
            for t in map(json.loads, open(f"{RES}/{run}/{cond}/turns.jsonl")):
                if t["question_id"] in gold:
                    for q in rng.sample([k for k in gold if k != t["question_id"] and gold[k] != gold[t["question_id"]]], draws):
                        hit += contains(t.get("answer") or "", gold[q])
                        n += 1
        print(m, "raw" if arm == "raw" else "layer", f"{100*hit/n:.1f}%")
