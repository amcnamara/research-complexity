# Nonmonotone computation

How much can a shared NOT gate save? A monotone decision problem can become dramatically easier when a circuit can discard a partial answer or reuse its complement. The case of perfect matching shows how large this effect can be even inside P.

Our goal is a structural lower bound or simulation that survives **unrestricted depth, fan-out and reuse**. The first [eight-hour investigation](sprints/negation-budgets/SPRINT.md) compares two routes. Combine efficient simulations across adjacent weight layers, or find an obstruction to sharing that persists after the obvious monotone restrictions fail.

[Evidence](STATE.md) · [Strategy](STRATEGY.md) · [Frontier](FRONTIER.md) · [Proof register](OBLIGATIONS.md) · [Literature and source pins](../../metrics/2026-12-25-circuits/README.md)

## Why this program

[Kardeş, Corollary 6.4](https://arxiv.org/pdf/2612.00464v1) makes a precisely budgeted lower bound equivalent to NP having no polynomial-size circuit family for some language. That would separate P from NP. The known monotone lower bounds and our matching results do not meet the hypothesis. We can still make measurable progress by finding exactly which kinds of reuse defeat a proposed proof.

**Handoffs.** Ask [representation complexity](../representation-complexity/README.md) whether its common-witness argument controls an entire circuit DAG. Ask the total-search team for a lower bound on a specified certificate transformation. In either case exhibit the actual encoding and its size, then test it on matching before interpreting it for arbitrary circuits. The original class campaign remains inactive. No plan authorizes a run.
