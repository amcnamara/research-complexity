# Almost every slot can survive while one readout change removes almost everything

**REDESIGN · [signed obligation](../../../../../../OBLIGATIONS.md) · author candidate.** The [sprint](../../../../SPRINT.md) remains **Open** for both $G$ and $V$. The [reviewed baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` stays at $`\Omega(D_m\log D_m)`$. No matching construction, improved asymptotic lower bound or class conclusion is obtained.

## What fails and what survives

Take the exact all-real support of the binary singles and pair products. Allow arbitrary signed affine operations, fan-out, depth, bypasses and redesign. Count each physical binary maximum once. Homogenize first by the all-space ray limit. For each fixed $`c\gt0`$ one graph must face **every** choice of $`1\le k\le c\log_2 m`$, exposing price $q$ and linear projection $P$ carrying its winning face onto the full $`C_{m-k}`$. The child must work for every price at once.

| Test on a supplied representation | Author result |
|---|---|
| Hide reached strict comparisons on incident cells | [Radius](radius.md) extends the historical bypass to all eligible cones by a common rectangle among winners. A single joint pruning saves over $`4/5`$ of this padded cost. |
| Make even the best simultaneous slot pruning lose little | [Construction](proof.md) using [three sign classes](patterns.md) gives a different graph of size $`W=m^{O_c(1)}(M+1)`$ from any $M$-gate parent. At most $`O(W/m^3)`$ gates can be saved on **any** such child by fixing slots, even allowing subsequent linear recovery of the surviving internal readings. This persists after minimizing the parent by joint slot fixes. [Rational additions](rational.md) suffice with polynomial bit length in the enlarged size. |
| Drop the requirement to keep the internal readings | [Change just the final linear map](readout.md#stripping-the-example-just-by-changing-the-output) and keep one terminal. The child costs $`O(W/m^3)`$ including all its ancestors. Full replacement also gives a child of cost at most $M$ by zero padding. Each comparison is between a single parent and a single child. |

The second test rules out inferring the required deletion from the number of strict gates, even supplemented by optimal simultaneous slot fixing and the dimension of the remaining functions. The third test shows why one may still be able to charge a minimum graph. Many independent readings need never reach the scalar after a change of representation. Even a guarantee at *every* center in the first two tests does not supply protection against the third.

## The price of invoking minimality

For a supplied graph of size $W$ let $`e=W-G(m)`$ and let $`\tau=1-f(m-k)/f(m)`$. A child of cost $`M'`$ meets (2) **against a minimum** exactly when

```math
W-M'\ \ge\ e+(W-e)\tau .
```

Even proving a large deletion from the wrapper can pay only its excess. Our examples allow a large $e$. Neither a constant-factor proximity assumption nor irreducibility under slot fixes would in itself account for $e$.

* A counterexample to a specified pruning rule on **every minimum** would require a genuine minimum on which all permitted choices for that rule fail. If the lower-bound argument can select a favorable minimum, failure must hold for every minimum at the counterexample length. An asymptotic claim requires unbounded counterexample lengths.
* To resist **complete redesign** at a length for all allowed $k$, the necessary and sufficient condition is $`G(m-k)\gt(1-\tau)G(m)`$ for each $k$. Indeed any child can be replaced by an optimum and the optimum can be used independently of the old graph. This is a test for a counterexample, not a construction of a cheaper child. For fixed fractional loss replace $`\tau`$ by that fraction. A failure at some lengths by itself does not refute the rate conjecture. The requested refutation requires a verified $`O(D_m\log D_m)`$ family.
* [Equation (13)](readout.md#a-determinant-formula-for-the-best-guaranteed-count-at-the-cut) is a positive deletion rule for arbitrary graphs. It adds savings from one system of linear substitutions to the net savings already obtained at one price. Large individual dependencies can coexist with zero removable gates when all readings share the same ancestors. Force a large sum of joint inclusion probabilities on complete consumer sets in a true minimum, or permit a different interface. The rule needs a fixed positive fraction for the short fixed-fraction recurrence. A net fraction growing faster than $`k/m`$ at the relevant records beats every fixed degree, and $`3k/m`$ suffices for cubic. No such forcing argument is known here.

**Two lifts.** For arbitrary real lifts of $Q$ and $`C_m+Q`$, restricting both to their full maximizing preimages at $q$ and projecting by $P$ preserves the difference of supports. The same excess calculation applies with $V$ and paid inequalities, allowing unbounded fibers. A scalar linear relation does not supply a valid elimination of an inequality on every feasible preimage. No lift analogue of the barrier or (13) is asserted. The [triangular review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) at `51bd3f021dbd662e7dede1b4febe4adab645cb2a` gives $`V(m)\le4(G(m)+1)`$. This direction gives no lower bound on $V$ from our circuit tests.

## Prior comparison

* [Golovnev, Hirsch, Knop and Kulikov, ECCC TR16-119, Definitions 1–2 and Theorems 1–2](https://eccc.weizmann.ac.il/report/2016/119/download/#page=7), [MFCS](https://doi.org/10.4230/LIPIcs.MFCS.2016.46), [extended text, Theorem 4](https://golovnev.org/papers/limits.pdf#page=12), [journal](https://doi.org/10.1016/j.jcss.2018.04.005). For substitution count $r$, the Boolean target is a composition on disjoint fresh blocks. Stability permits fixing the other inputs to leave any chosen one of at most $`r+1`$ designated inputs or its negation. The weighted gate-plus-input loss is at most $`r(\mathrm{gates}(g)+\alpha)`$ for inner function $g$ and input price $`\alpha`$. Substitutions may already depend on all remaining inputs. A register's nonlocality alone does not evade their theorem. Here the labels belong to a maximizing word, the inputs are real prices, and the child is a projected directional derivative. There is no corresponding decomposition into disjoint blocks of those real inputs with a costed restoration of the original scalar. For growing $r$, the Boolean gadget cost also needs tracking. Only the test of *simultaneous* erasures and restoration costs carries over.
* [Serra, Yu, Kumar and Ramalingam, v4, Appendix A5, Proposition 3 and Corollary 4](https://arxiv.org/pdf/2102.07804v4#page=15) ([NeurIPS 2021](https://proceedings.neurips.cc/paper/2021/hash/e35d7a5768c4b85b4780384d55dc3620-Abstract.html)) use affine dependence among stably active neurons in a layer for exact compression. Here the newly counted stages switch on the projected domain. The shared-cut rule tests dependence of whole exported functions and charges their overlapping ancestor sets.
* The [historical bypass and pruning](radius.md#the-historical-test) at `a0d3f5667e1b1a1412a0c2d9ce2bded343afdce0` are prior project work. The common-neighbor count, algebraic dependence by monomial counting and determinantal basis law are standard. Their sources and the changes of hypotheses are given in the respective derivations. **Priority remains open** for the all-projection control and the application of the basis law to shared ancestors.

I compared the published project index by strict comparisons, pruning, persistent ties and linear cuts. Offline lexical and semantic searches included gate elimination, stable functions, redundant ReLUs, neuron merging and determinantal inclusion. The academic snapshots were S2AG CS v2 of 10 November 2026, arXiv 316 through 29 December and Crossref-to-arXiv of July 2026. Sampled citation and reference lists included MFCS 2016 (8 incoming, no indexed outgoing), arXiv 2102.07804 (30/95) and 1102.2789 (31/0). The JCSS identifier and the Lyons journal identifier had no local S2AG match. I checked the primary versions linked above and in the proofs. Coverage of earlier citations, conference versions and later work is incomplete.

## Verification and handback

The new [block](Block.lean), [chain](Tilt.lean) and [readout](Readout.lean) files check the dimension payment, product specialization, exact three-arm identity, simultaneous linear substitutions and single-choice averaging respectively. All five `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound`. The finite [chain check](check.py) finds only the unchanged mask valid on 125 triples out of 2,187 masks, tests 3,840 formal specializations and finds five independent changes of slope modulo affine functions on a constant-output slice. The [cut check](cut.py) tests 272 subsets in three cases. The arbitrary-dimensional sign count, projection and wall reasoning, rational specialization, determinant identity and asymptotic conclusions are hand proofs pending independent review. See [the reproduction](radius.md#replay) for historical coverage.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-redesign
for f in "$d/"*.py; do python3 -B "$f" || exit 1; done
for f in "$d/"*.lean; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$f") || exit 1
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

**Next decision.** Test (13) against a minimum after choosing the cut as well as the exposure. A useful challenge for independent review is whether a third arm could tie throughout an exposed child edge after arbitrary simultaneous slot substitutions. The proof uses both anchor columns in (5) precisely to exclude that failure.
