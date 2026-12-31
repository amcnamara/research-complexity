# Actual signs rule out the shortest example but can still hide target directions

**RECURSE · signed · author handback.** **Open for $G$. Open for $V$.** The [earlier return](../ir-recurse/result.md) at `be8ae202d2767d403717fbb980b57bfb49e5ab01` asked whether a short span can arise from actual strict gates on one patch. The specific shortest lists in its unconditional example fail this test on almost all signs, for any fixed decoder. A different construction produces large small-mode target weight on **actual** lists in a graph within a vanishing fraction of minimum. It has many strict gates and another fixed decoder succeeds. The [reviewed rate](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) remains $`\Omega(D_n\log D_n)`$. No matching upper bound or class conclusion is claimed.

## What the ordered circuit adds

Use the [sprint](../../../../SPRINT.md) and [equations (1)–(3)](split.md#actual-prices-and-orientations). Homogenize by recession on the entire price space. All signs, linear operations, fan-out, depth and bypasses are unrestricted. At the current length fix one mixed price reading from the normalized gaps before choosing a sign. Spend $`\ell=\lceil\log_2(2u+1)\rceil`$ labels on the register $`U=u+a\cdot x`$, using $u$ other retained bits $y$ to vary the price by $`(u+a\cdot x-U)(z\cdot y)`$. Use a single open patch per sign. A strict negative gap is charged just like a positive one.

1. **Paid splits.** Stack each actual gap's response to $z$ over the sign queries. The gap row belongs to the span of raw rows and earlier positive responses. Splitting it into its positive and negative occurrences can increase rank by one. If it responds on only two queries, a rank increase creates two separate single-query directions at once. The [potential (5)](split.md#why-the-charge-holds) prices only the other splits. Dyadic sampling gives (4), a count of additional strict positions available at **one** price.
2. **Earlier examples.** For the parent's unconditional dictionary with block length $w$ and $`h=u\lfloor u/w\rfloor`$, the fraction of signs with even one actual matching patch of length at most $`2h+uw/512`$ is at most $`2^{1-w/2}`$ for large $u$. Matching [allows copies, rescaling and decoded zeros](application.md#meaning-of-realization). This excludes the full allowance of the earlier weighted example at $`w=\lfloor2\log_2 u\rfloor`$. It also applies where the available dictionary fits the counting budget. For the conditional transfer's shortest lists on $N$ correlated queries the unchanged tail must change its actual responses by rank at least $`Nu/2-uw`$ modulo raw readings. This rank is a simultaneous representation constraint, never a sum of deletions.
3. **Worst legal change.** [The relay](relay.md) restores all mixed prices at every original consumer, including raw output bypasses. For any grouping allowance $`1\le g=o(\log u)`$, $`u=\lfloor m/3\rfloor`$, let $`K=2^p`$ be the smallest power of two at least $`8192g`$. Starting at a minimum, the exact excess is $`Kp+4Ku^2+2u^2=o(G(m))`$. At any prescribed threshold in $`(0,1]`$, one decoder makes at least $`u/4`$ of the target projection trace fall on small positive eigenvalues for **every** common rank-at-least-half orthogonal projection, on at least nine tenths of signs, for **all** patches and groupings. Changing the patch cannot repair it. Averaging two clamp gaps gives another decoder that works for all signs. Moreover every one of the $`2Ku^2`$ clamp gates is strict. After charging insertion and removing the entire addition, only the original strict saving remains. This rules out a universal guarantee for a supplied decoder and leaves the best affordable presentation open.

## A different deletion on the same descendant

[Equation (21)](erasure.md#the-test) uses any signed combination of the two actual response rows at each position of a group, with coefficients fixed across signs. Agreement with a nonzero polynomial row of degree at most $d except on an $`\varepsilon`$ fraction of signs forces a strict gate in the group with probability at least $`\gamma=2^{-d}-\varepsilon\gt0`$. The tolerance tests responses only. No tolerance is allowed in the resulting support. For $V$, [equation (25)](lift.md) instead uses one signed coefficient of variation per inequality tight throughout the actual optimizing preimage at a common price. This works for arbitrary polytope summands and arbitrary real lifts with possibly unbounded fibers. It does not rely on the ordered circuit argument.

For starting cost $M$, actual current cost $N$ after **all** replacements, total label loss $k$ including the register, and packing weight $L$ at unit capacity per position, the sufficient test is

```math
               M-N+\lceil\gamma L\rceil
                         \ \ge\ M\big(1-f(m-k)/f(m)\big).
```

Take one maximizing sign and price. Keep one derivative maximum per tie and substitute each strict choice at all consumers. Alternatively restrict both lifts by free equations, turning the tight inequalities into equations. Unique completion yields the full retained hull, including every pair. The resulting one graph or pair works simultaneously for all child prices. These steps add no paid positions. A full redesign at the next size starts with a new decoder, new responses and new packing. Neither the alternative decoder nor the cost of another branch is added to this path.

For $`N\le M`$ and $`k=O(\log m)`$, disjoint sufficient groups of size at most $t$ covering an $`\eta`$ fraction of current positions give net fraction at least $`\gamma\eta/t`$. A diverging $`\gamma\eta m/(t\log m)`$ would beat $`Ak/m`$ for every fixed $`A\ge4`$. A constant positive fraction at every large minimum would give exponential growth in $`m/\log m`$. Net savings of order $`m^2/\log m`$ or $`m^2\log m`$ would suffice at the respective near-cubic or cubic record lows tending to zero. None of these sufficient hypotheses is proved universally.

**Next decision.** Test the [simultaneous erasure condition](erasure.md#what-a-cheap-survivor-would-require) on actual affordable descendants at cubic records arising from a hypothetical counting-scale sequence. For every choice of patches, some common set of $`O(m^2/\log m)`$ gates can be set aside. The remaining rows must still span $`u^2-o(u^2)`$ independent mixed directions for $`u=\Theta(m)`$, yet **no** $`\lfloor m/\log^3(2m)\rfloor`$ remaining gates can recover any nonzero affine row even with a quarter of the signs wrong. The exceptional set works for every decoder. The incoming coefficients must have full row rank into that set on each small neighborhood of independent raw rows in (23). The first gap is ruling out this joint property on one paid path, or constructing a cheaper exact child when it holds. The lift test retains the erasure assertion alone. The poor relay decoder does not meet the required budget.

## Attribution and verification

The earlier register, two-slot identity, spectral question and proof of the counting rate are credited in [the parent handback](../ir-recurse/result.md#prior-comparison). The [historical fiber test](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/gradient-fibers/result.md) at `7a5e5d1e7ec7e481288bc8e0c6909abd06397dc5` warns against adding conditional losses. The new charge is by actual occurrence on a common trial.

* [Golovnev, Hirsch, Knop and Kulikov, ECCC TR16-119, Section 3.1](https://eccc.weizmann.ac.il/report/2016/119/download#page=5) allow a substituted Boolean variable to depend on the remaining variables. [Definition 2 and Theorem 2](https://eccc.weizmann.ac.il/report/2016/119/download#page=8) require a composition of disjoint stable gadgets. Pinning outside any at most $`k+1`$ inputs isolates a chosen input up to complement. Repairing affected gadgets controls the loss in gates plus a weight on inputs. Here labels belong to optimizing words, the actual inputs are all real prices, and deleting a label changes its mixed prices with every other label. No such disjoint repair is given. The surviving principle is to charge every repair. See [MFCS](https://doi.org/10.4230/LIPIcs.MFCS.2016.46) and [JCSS](https://doi.org/10.1016/j.jcss.2018.04.005).
* Opposite hinge pairs for injective reconstruction are standard. [Puthawala et al., JMLR 2022, Corollary 6](https://jmlr.org/papers/volume23/21-0282/21-0282.pdf#page=7) characterize the minimally expansive injective single layer by opposite basis rows up to positive scaling. The [preprint](https://arxiv.org/abs/2006.08464) concerns injectivity. The adverse test here couples prefix selection and exact restoration to a quantifier over common projections of **strict** columns. The single-layer width bound is not used to charge the DAG.
* The [cube support bound](erasure.md#the-test) is classical. The step here uses it on signed combinations of gate responses and on rows tight throughout a pair of actual lifted faces. The low-degree and erasure tests do not assume that terminal activations alone implement the original price map.

**Priority unresolved.** Semantic searches of paper and program records and academic title and citation checks included gate elimination, shared residuals, sign-dependent rank, injective ReLU layers and polynomial support on grids. The S2AG CS v2 subset is dated 2026-11-10, with citing years from 2020 and abstracts from 2018. The Crossref to arXiv links are from July 2026 and release 316 has local changes through 2026-12-29. Both graph directions were queried for the grid preprint and publication, the injectivity preprint and the gate elimination publication identifiers. The graph returned no S2AG outgoing edges for some older seeds, did not resolve the JCSS edition and did not give a separate journal identifier for the injectivity preprint. Primary statements were checked directly. No exhaustive search or independent proof review is claimed.

| Evidence | Verified revision |
|---|---|
| [Ordered charge](split.md), [Lean](Split.lean), [exact tree](split_check.py) | `19741de0d49ea1d7375ca4373f6fc2e91da8583c` |
| [Application to the earlier examples](application.md) | `4d57b299c4fbd84a410bc33d4ac45758863a025b` |
| [Exact relay](relay.md), [Lean](Limit.lean), [checks](relay_check.py) | `a41b0c7cff2c92277c9fd1e21383203eb953d604` |
| [Erasure](erasure.md), [Lean](Erase.lean), [lifts](lift.md) | `4f7b2a1952e54810df8a2ca045bce5a0521118c1` |

Lean 4.19.0 checked the two-query potential inequality, the finite witness and joint span bounds and two erasure dimension lemmas with only `propext`, `Classical.choice` and `Quot.sound`. Python used exact arithmetic on all 255 nonempty samples of an eight-query tree, 1,875 price tests, 16 strict register tests and the 256 leaf masks in [the erasure note](erasure.md#verification). These support the local calculations. Sampling, graph correctness, projection limits, budget implications and the two-lift argument are hand proofs.

```sh
set -eu
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-feasible
for f in split_check relay_check
do
  python3 -B "$d/$f.py"
done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Split Limit Erase
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
