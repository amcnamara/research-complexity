# Comparing negation budgets

Both programs ask about the **same Boolean output**. How many NOT gates still leave every circuit too large? How few would suffice if the problem already had small ordinary circuits?

## Opening scoreboard

Write $L$ for a witnessed budget at which polynomial size is ruled out, and $U$ for a witnessed budget sufficient at polynomial size under the stated assumption. These are bounds, with no claim of optimality. All logs are binary. The table uses the [Kardeş preprint v1](https://arxiv.org/pdf/2612.00464v1), pending the teams' source and version checks.

| Target | Lower bound at L | Conditional upper bound at U | Gap U − L |
|---|---|---|---|
| K3, the fixed family below | $j(n)$ from `3, equation (6) | $\lceil\log n\rceil-1$ by Theorem 5.2 assuming K3 has polynomial circuits | $2\log\log n+3\log\log\log n+O(1)$ for these witnesses |
| HC, native HALF-CLIQUE | Record the verified integer budget in **edge bits** before scoring | $\lceil\log n\rceil-1$ under the same assumption for HC | Pending normalization |

**K3.** Take Theorem 3.2 with $\varepsilon=1$ throughout, including its seed, recursive majority branches, HALF-CLIQUE root input and ignored bits. Use the paper's choices at each length, holding any admissible seed choices fixed across both runs. Before comparing results, pin the same seed conventions. Complete the finitely many undefined small lengths by zero. With $w=\lfloor\sqrt{n/8}\rfloor$, $Q=\binom{w}{2}$ and $m$ the least prime at least $(\log n)^2(\log\log n)^3$, the paper's budget is $j=\lfloor\log(Q/m)\rfloor$ for large $n$. The monotone lower bound on the seed and the root restriction yielding NP-completeness serve different purposes. Check both.

**HC.** Use every unordered pair of $v$ labelled vertices once, $n=\binom v2$, with the paper's half-clique threshold. Preserve the rounding convention. Compare on triangular lengths only. Use zero elsewhere for a total family. HC as an input to K3 and HC on its own have different lengths. Carry the projection and its cost before transferring a statement. Start with the [source ledger](../metrics/2026-12-25-circuits/README.md) and check subsequent work before assigning priority.

## Comparison rules

Count every binary AND, binary OR and unary NOT in a nonuniform directed acyclic circuit, including input negations. Count a shared gate once. Wires, fan-out and constants are free. Require one exact output on the entire cube with arbitrary depth, sharing and redesign. Restricted templates, promise inputs, randomization and multiple outputs get separate rows. Work on circuit size and necessity only. No search procedures or cryptographic applications.

1. The lower paper must exclude **every** polynomial on one fixed family. The upper paper must give one polynomial independent of length for each fixed source exponent. Theorem 5.2 allows each fixed saving separately. Its exponent may depend on the saving. Substituting a growing saving is invalid.
2. For each matched length with $U\le L$, the hypothesized small upper circuit is admissible at the lower budget. To contradict polynomial size, such lengths must carry lower bounds exceeding every fixed power. An eventual lower bound of $n^{\omega(1)}$ and infinitely many overlaps suffice. Two independent subsequences can be disjoint.
3. If the upper implication assumes polynomial circuits for the same NP family, a valid contradiction excludes that family from P/poly, hence separates P and NP. If it assumes only P = NP, record only the contradiction of that premise. [Corollary 6.4](https://arxiv.org/pdf/2612.00464v1#page=14) is a separate route requiring feasibility at every length for the one-below-Fischer budget. No separation is claimed here.

## Independent reporting

Each supervisor owns its side in its **own** dated reports. Keep this opening comparison fixed during concurrent runs. At each hourly review cite the newest compatible published report by full commit and path, or retain the baseline if the peer has not started. Do not depend on synchronized clocks or another team's unpublished work.

| Target and revision | Input count and lengths | L and size excluded | U, premise and size supplied | Gap or first mismatch | Sources and independent verdict |
|---|---|---|---|---|---|
| K3 or HC | Include padding and rounding | State quantifiers | State dependence on source exponent | Compare only compatible lengths | Cite each side separately |

Show the old and new expressions at the same lengths. Distinguish a stronger theorem, a correction, a method obstruction and an attribution update. A proposed overlap needs independent checks of both proofs and a third comparison of the models and quantifiers before any class claim. Preserve negative results. A methodological advance can merit follow-up even when the numerical gap is unchanged.
