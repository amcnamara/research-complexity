# Algebraic and Tensor Complexity

Which lower bounds on formal polynomials or tensors say something about ordinary Boolean circuits? Two tests separate the cost of recovering a multilinear representative from the cost of a nonnegative factorization at every positive shift.

[Evidence](STATE.md) · [Strategy](STRATEGY.md) · [Frontier](FRONTIER.md) · [Proof register](OBLIGATIONS.md) · [Literature](LITERATURE.md) · [Program map](../README.md)

## Opening sprint

[Which algebraic lower bounds survive Boolean evaluation?](sprints/boolean-transfer/SPRINT.md)

Run `alg-dec27` pairs one supervisor with eight researchers. New tickets close 6 hours after launch. The team has two more hours to finish existing work and review the evidence. The [research dashboard](https://amcnamara.github.io/research-complexity/#tree) tracks published results.

The direct Boolean test uses Hrubeš's bound for a shifted distance matrix. The algebraic test asks what conditions let an efficient Boolean evaluation yield an efficient formal circuit. The output language, field and cost of enforcing those conditions must all survive transfer.

[Candidate calculation](BASELINE.md) · [Reproducible checks](control.py) · [Search record](../2026-12-27-search.md) · [Project goal](../../GOAL.md)
