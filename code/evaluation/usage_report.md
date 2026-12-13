# Token usage and cost report

Run: the full scored run over `dataset/marketing_requests.csv` that produced the submitted `output.csv`, plus the evaluator run over it.
Models are called through the Claude Code CLI (`claude -p --output-format json`), which reports tokens and list-price cost per call; these figures are summed from that log. Input tokens include prompt-cache reads and writes.
The log covers everything spent to produce the submitted file: the planner run was interrupted once and resumed (finished cases were reused from their traces), one case was redone after a JSON parse fix, four cases were redone after post-cutoff citations were filtered, and the evaluator judge ran twice (before and after that fix).

## Scored run

| Step | Provider / model | Calls | Input tokens (incl. cache) | Output tokens | Total tokens | Est. cost USD |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| evaluator judge (one call per request) | Anthropic / claude-haiku-5-5 | 1000 | 3,592,814 | 1,719,316 | 5,312,130 | 1.30 |
| planner (one call per request) | Anthropic / claude-sonnet-5-5 | 505 | 5,447,794 | 698,440 | 6,146,234 | 24.36 |
| **Total** | | 1505 | 9,040,608 | 2,417,756 | 11,458,364 | 25.66 |

Per request (500 requests): 22,917 tokens, $0.0513.

## One-off creative descriptions (cached in `media/descriptions.json`, reused by every run)

| Step | Provider / model | Calls | Input tokens (incl. cache) | Output tokens | Total tokens | Est. cost USD |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| creative description (one-off, cached) | Anthropic / claude-sonnet-5-5 | 88 | 519,551 | 90,183 | 609,734 | 1.85 |
| **Total** | | 88 | 519,551 | 90,183 | 609,734 | 1.85 |

Amortized over the requests above; not repeated on later runs.
