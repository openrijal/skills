## Definition of done

Every change needs all six items. Carry them into delegated work and the PR. Missing evidence blocks completion.

1. Link a GitHub issue before starting. Put `Closes #N` in the PR body with the actual issue number.
2. Implement the scoped change and self-review the final diff against the issue.
3. Have a different model family from the author perform an adversarial review. The reviewer must post a PR comment naming the model and full current head SHA with `APPROVE` or `REQUEST CHANGES`. Fix findings, rerun affected checks and obtain `APPROVE` on the latest head. Self-review cannot satisfy this step.
4. Verify the affected paths. For any UI change, inspect and embed screenshots or GIFs in the PR body. For nonvisual work, explain why screenshots do not apply and provide verification evidence.
5. Pass all required tests and checks. Report local results and CI separately. Pending checks do not count as passes.
6. Write `Merge confidence: N/10` in the PR body with a one-line reason and remaining risk. A vote never authorizes merging.
