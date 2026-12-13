# Are the Campaigns Working? — campaign budget agent

For each request the agent gathers the evidence with tools, lets a model plan the spend, checks that plan against hard limits, and writes one `output.csv` row. An evaluator then reviews every case.

## Setup

- Python 3.10+ and Pillow (`pip install -r requirements.txt`).
- The Claude Code CLI (`claude`) signed in. Every model call goes through `claude -p --output-format json` (see `llm.py`). No API key is stored in this repo. To use an API key instead, swap `llm.call` for the `anthropic` SDK.
- macOS `swift` (AVFoundation) is used only to re-extract video frames for the creative descriptions. They are already cached in `media/descriptions.json`, so a normal run doesn't need it.
- Put the kickoff `dataset/` folder beside `code/`, as in the starter repo.

## Reproduce

Run these from the repository root:

```bash
python3 code/main.py                                   # 500 scored requests -> ./output.csv, traces -> code/runs/traces/
python3 code/evaluation/main.py                        # -> code/evaluation/evaluation.md (one verdict per case)
python3 code/evaluation/usage.py                       # -> code/evaluation/usage_report.md
python3 code/test_planner.py                           # no-model self-check against the 37 worked samples
```

To check the agent against the worked samples:

```bash
python3 code/main.py --requests dataset/sample_marketing_requests.csv --out code/runs/sample_output.csv --traces code/runs/sample_traces
python3 code/evaluation/main.py --requests dataset/sample_marketing_requests.csv --output code/runs/sample_output.csv \
  --traces code/runs/sample_traces --expected dataset/sample_output.csv --report code/runs/sample_evaluation.md
```

`python3 code/media/describe.py` rebuilds the creative descriptions. It only describes files that aren't in the cache yet.

## How it works

1. **Tools (`tools.py`, `evidence.py`).** These read the request, the campaign brief, the case scopes, deliveries, outcome and secondary reports, ad limits, A/B arms, video segments, the ad catalog and peer ads. Every query is cut off at `as_of`. The latest snapshot per delivery and event wins, so a signed review replaces a cumulative count. Reports published after the cutoff are only used to say a result is still pending. Results are pooled per (ad, scope): spend, qualifying outcomes for the request's success event only, cost per outcome, the secondary rate from its numerator and denominator, its status (confirmed, pending or unavailable), and the limit check using the request's operator.
2. **Creative inspection (`media/`).** Each image and video was described once by Claude Sonnet with vision. Videos are turned into a one-frame-per-second contact sheet labelled mm:ss, so the descriptions include timestamped scenes and on-screen text, and the planner can cite "00:03–00:04 Order ahead in the app". Video segment metrics give the playback and CTA-click windows.
3. **Baseline (`planner.py`).** In each eligible scope, the cheapest campaign ad with a confirmed result that meets the secondary limit is funded up to the scope cap, the latest ad limit and the budget. Leftover scope room goes to the next ad. This rule alone reproduces all 37 worked sample allocations (`test_planner.py`).
4. **Model planner (`agent.py`, `prompts/planner_system.md`).** Claude Sonnet gets the full evidence pack plus the baseline. It reads the question for rules the tables don't carry, such as shared or dated caps, signed block bookings ("no partial blocks", projected outcomes rounded down), per-ad contribution terms and incentives for net value, minimum confirmed outcomes, placement approval that needs a creative feature, and "test only if" notes. It returns allocations, creative recommendations, comparisons and a rationale.
5. **Verifier (`agent.verify_allocations`).** This enforces the hard limits: eligible scope, a campaign ad for this campaign, a confirmed primary result, a secondary value that meets the limit, the ad limit, the scope cap and the budget. If the model's allocation breaks any of them, the baseline allocation is used and the trace records why. Decision metrics and the core citations are computed in code, so the numbers in the CSV always match the records.

### How comparisons are used

The A/B arms (with their deliveries, changed element and held-fixed list) are in the evidence pack. The planner reports each completed test as `analyzed`, giving each arm's spend, outcomes and secondary result against the limit. It credits a specific element only when the test isolated it, and checks copy and audience language for language tests. When the question asks for a follow-up, or more evidence would change the decision, it proposes a test with its arms, what varies, what is held fixed and a decision rule. When the request prices the test or sets a deadline, it adds the cost, the money left after rollout, and whether the test fits the budget and the timeline. A proposed test never changes today's allocation.

### How the evaluator reviews decisions (`evaluation/main.py`)

- **Evidence:** the brief was retrieved, every cited id exists and was published by `as_of`, and every funded scope is cited.
- **Reasoning:** the decision metrics match an independent SQL recomputation that doesn't reuse the agent's code. Analyzed comparisons exist and finished by the cutoff. Proposed tests have arms, a varied element, held-fixed items and a decision rule, plus cost and fit when the test is priced.
- **Decision:** the budget reconciles, only eligible scopes are funded, caps hold, funded ads are settled and within the limit, and the agent's verifier kept the model plan.
- **Judge:** Claude Haiku reads the request, scopes and plan and flags rationale, comparison or creative claims that don't follow from the evidence.
- **Verdicts:** pass, review (a soft issue) or fail (a hard check failed). On the samples it also scores exact allocation matches against the worked plans.

## Nondeterminism and cost

The model calls are not seeded, so the rationale and creative text vary between runs. Allocations are stable because the baseline and verifier bound them: the sample runs matched 37/37 worked allocations. Token counts and cost are in `evaluation/usage_report.md`. Traces for every scored case are in `runs/traces/`. Each one holds the baseline, the model plan, any verifier problems, which plan was used and the final row.
