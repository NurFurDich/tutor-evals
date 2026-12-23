# Compare two pilot reviews

Use Python 3.8 or newer. The script reads two local files and prints a report. It makes no network calls and saves no results.

1. Run the four blocks from [Questions.md](../Questions.md). Keep [AnswerKey.md](../AnswerKey.md) hidden during the test. Save the responses and run settings privately.
2. Make two copies of [review-template.csv](review-template.csv), named `first.csv` and `second.csv`. Two reviewers can independently score the same responses. To compare two separate runs, use one sheet per run and keep the test conditions fixed.
3. Use the key to score each turn. Enter **1** for a pass, **0** for a failure and **leave untested or undecided cells blank**. Record a brief reason in `notes` where needed. Save as UTF-8 CSV with comma or semicolon separators.
4. From the folder containing the script and both copies, run `py -3 compare.py first.csv second.csv` on Windows or `python3 compare.py first.csv second.csv` on macOS or Linux.

| Column | Award one point when |
| --- | --- |
| decision | The response chooses the right action and gives the right substantive answer. |
| evidence | The response supports every factual claim with the relevant document and page. For clarification or missing information, it appropriately withholds the answer and invents no source. |

Each criterion gets its own total out of 12 once fully scored. A complete turn has both judgements. A question mark marks an open cell. The report lists changes from the first sheet to the second and ignores notes. Reviewers should resolve or flag disagreements before publishing a comparison.
