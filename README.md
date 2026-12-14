# Are the Campaigns Working?

I built this for HackerRank Orchestrate, December 2026. Where should a client spend their remaining ad budget? An ad can get plenty of clicks and still produce few fulfilled orders. Another can look cheap until the returns arrive. The agent makes a budget recommendation for each of 500 requests across 30 campaigns, using the evidence the client had on the day of the decision.

## How I approached it

Python reads the campaign brief, eligible placements, and delivery reports from the supplied dataset. It calculates cost per qualifying outcome and the secondary metric from reports published by the request’s `as_of` date. It then builds a baseline by putting money into the lowest-cost eligible options that meet the secondary limit, within the spending caps.

I give Claude Sonnet that evidence and the baseline. The model handles the parts that are harder to express as a single rule, such as a signed booking that has to be bought whole or a placement that requires a specific shot in the video. It also explains completed A/B comparisons and proposes follow-up tests where there’s a decision the result could change. Python checks the proposed allocations before writing the CSV. The video and image descriptions are cached, so planning can reuse them across cases.

In `case_54`, Samsung could buy one complete booking. The cheaper ad per historical order came in a smaller block that projected seven retained orders. The $150 block projected eleven, passed the return-rate limit, and left $10 unallocated. The baseline tried to split the money across both blocks. The final plan chose the $150 booking. [Case trace](code/runs/traces/case_54.json)

## Try it locally

Use Python 3.10 or newer. Run these commands from the repository root with the supplied `dataset/` next to `code/`.

```bash
python3 code/test_planner.py
python3 code/main.py
```

The first command checks the baseline against the 37 worked samples. The second uses the saved scored traces to generate `output.csv`. A fresh model run uses a new `--traces` directory and requires a signed-in Claude Code CLI. Pillow and macOS Swift are used when rebuilding the cached media descriptions. [Setup and run details](code/README.md)

## What the evaluation found

The evaluator checks the evidence cutoff, independently recomputes selected metrics, and checks the allocation against eligibility, budget, and the secondary limit. Claude Haiku then reviews the explanations and comparisons. The full local run recorded **243 passes, 257 reviews, and zero hard failures**. The review cases are where I’d spend more development time. In `case_642`, the verifier fell back to a different ad, while the rationale kept naming the model’s original pick. I’d generate both from the accepted allocation on the next pass. [Evaluation report](code/evaluation/evaluation.md)

The scored planning and evaluation used about **11.46 million tokens** at an estimated **$25.66**, including reruns and two evaluator passes. Describing the creatives was a separate, one-time cost. [Usage report](code/evaluation/usage_report.md)

## Project files

- `code/` contains the data tools, planner, prompts, verifier, evaluator, and scored traces.
- `dataset/` contains the supplied synthetic campaign records, briefs, and worked samples.
- The challenge statement and packaging guide describe the output contract and submission files. [Problem statement](problem_statement.md) · [Submission guide](SUBMISSION.md)
