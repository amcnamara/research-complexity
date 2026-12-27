# What has to be uniform?

## Full target

Given a least fixed-point sentence $\varphi$ with an auxiliary linear order and a unary bound $n$, ask whether its truth is order-independent on every finite structure of size at most $n$ over its vocabulary. A counterexample uses the same structure twice. The order may change, the interpreted relations may not.

The algorithm has to be computable on the pair $(\varphi,1^n)$ and use polynomial time in $n$ for each fixed sentence. The polynomial, including its exponent, can depend on the sentence. There is no promise of an algorithm producing that exponent. A separate algorithm for each sentence can hardwire the first failure size, or declare that none exists. This elementary observation locates the uniformity problem.

## Implication

In [Chen and Flum, Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5), $L_{\le}$ tests all smaller and equal sizes and then evaluates on the supplied structure. An inspector plus ordered evaluation gives that model checker. Conversely, check the sentence and its negation on any one structure of the bound size and take the disjunction. If invariance failed, both checks fail. Otherwise one succeeds. Construct the test structure in time polynomial for that fixed relational signature. Treat size zero separately under the chosen convention.

A p-optimal Cook–Reckhow proof system for TAUT is one to which proofs from every other such system can be translated in polynomial time, separately for each competitor. A bound on proof length alone is weaker. Chen and Flum give equivalence to the checker above. If P equals NP, TAUT is decidable in polynomial time. A system can output its input when it is a tautology and a fixed tautology otherwise. Computing any competitor's output supplies the translation. Thus **failure of this checker suffices for P different from NP**. Finding the checker would leave that class question open.

## Opening status

The [path construction](BASELINE.md) is a hand deduction inspired by an earlier order encoding. The [control program](control.py) checks instances. No general lower bound, formal proof, independent review or novelty clearance is claimed. Results about the expressibility of a single logic require their own transfer before changing this status.

A separate [candidate for two reading heads](TWO-HEADS.md) would retain the full implication even with a square-root distance cap on an automaton reading the comparison word. A logarithmic cap permits a direct reachability algorithm. [Finite checks](heads.py) cover the search and length arithmetic. This comparison is outside the opening review.
