# Linear cost for fixed proposal probes after setup

[Conventions and exchange](exchange.md) · [One-bit changes on controls](coupling.md#a-direct-linear-scale-test-on-controls) · [Finite checks](check_local.py)

Fix the target locality $K'$ independently of input size. Allow arbitrary adaptive setup and decoding. Suppose that after setup each target label specifies the set of printed positions available to evaluate each of its two proposals, with at most $q$ per direction. Sets can be different for every label, with no bound on their total union. Then, on the actual redundant prints,

```math
p+4q+e=\Omega_{K'}(N).
```

This holds with **arbitrary** multiplicity on failures at success probability $2/3$ on each promised print. The result also applies to adaptive proposals if each label has such a set containing every possible probe after the given setup history. More generally use the expected size $Q$ of the union for both directions at a uniform label, taking the worst such expectation over coins and setup leaves. We show

```math
p+4q+e+Q=\Omega_{K'}(N).\qquad (1)
```

Here $q$ in (1) pays for the actual observations of one whole proposal. An adaptive procedure can have $Q$ much larger than $q$. The conclusion without a condition on $Q$ is [the two-budget estimate](labels.md).

## What locality supplies

Fix the coins and setup. At target label $z$ let $F(z)$ be the concatenation of both target proposals. On promised words, every component as a function of $z$ is a polynomial over the binary field of degree at most $K'$. This follows by summing the indicators of the accepting rows of its truth table. Pins and tables can depend on the printed word.

Write $b=K'+1$ and $`r=2^b-1`$. For any target labels $`z,h_1,\ldots,h_b`$ of this width, put $`z_S=z+\sum_{i\in S} h_i`$, summing over the binary field. On every promised input,

```math
F(z)=\bigoplus_{\varnothing\ne S\subseteq\{1,\ldots,b\}} F(z_S).\qquad (2)
```

Indeed the pullback to the $b$ direction bits is a polynomial of degree strictly below $b$. Each multilinear monomial omits a bit, so the XOR over all $2^b$ choices vanishes. Repeated labels are allowed. With independent uniform directions, each of the $r$ other labels separately is uniform, even for a fixed $z$.

We can also use (2) on the single-sink controls. Work in the case $`p+2q(r+1)\lt nk/4`$, as otherwise (1) already holds. Use capped deterministic trees off the promise as in [the exchange](exchange.md#printed-model-and-witness). The [red spare construction](coupling.md#a-direct-linear-scale-test-on-controls) provides at least $nk/4$ choices, with disjoint pairs of address positions. In any one control filling, the setup and the evaluations on $r+1$ specified labels miss one such pair. Toggle that pair to get a promised red table without changing these transcripts, including the setup. Thus the setup is valid and (2) holds for that list on the control. The same reasoning on just one label shows that the declared probe sets apply there. We may take the sets to contain only the distinct underlying address positions, discarding constant bits. If the source check fails on a control we retain the auxiliary name of the exchange.

## Which positions can affect the whole target?

Use any one of the three [filling comparisons](exchange.md#counting-the-three-applications). The changed rows are a subset of the monitored rows and there are at most six changed rows. Fix outside words and a setup transcript with fewer than $w/4$ distinct reads in each monitored row. For each target label $z$ let $U_z$ be the union of the two available probe sets after setup. For a row $j$ put

```math
m_j=\mathbb E_z |U_z\cap\mathrm{row}(j)|,\qquad
\sum_j m_j\le Q .
```

Declare a position frequent if $`\Pr_z[i\in U_z]\gt1/(4r)`$ for that position $i$. Require for now that $`m_j\le w/(192r^2)`$ in every monitored row. The number of frequent positions in each such row is then at most $`4r m_j\le w/(48r)`$.

**Claim.** With the outside words and the setup fixed, the full function $F$ is determined on both sides by the bits in frequent positions of the changed rows.

To prove the claim, allow all assignments to the changed rows consistent with setup, including assignments that are not reciprocal. Call $z$ light for this step if in **each changed row** its set $U_z$ contains at most $w/(8r)$ positions. By Markov's inequality and a union bound the fraction of other labels is at most $`6\cdot 8r/(192r^2)=1/(4r)`$.

At a mixed assignment, any list of at most $2r$ light labels has well-defined replies matching one common promised word. To see this, fix the setup bits and all positions in their sets. At most $`w/4+2r\cdot w/(8r)=w/2`$ bits per changed row have been specified. Use the red deletion as the promised table in **all three comparisons**. It agrees with the chosen outside words. By [the address property](exchange.md#transport-across-at-most-six-rows) the specified bits extend to a filling of it. Each reply is determined because its entire available set has been specified. In particular this does not require valid proposals at a mixed assignment.

For any $z$, choose directions such that all $r$ other labels in (2) are light. This is possible by the union bound. Use their XOR as the completed value at $z$. Any two choices have at most $2r$ light labels together. Their common promised extension satisfies (2), so both give the same value. At each actual filling on the two sides this completion equals $F$ by (2), including on controls.

Now change one infrequent unfixed bit in the mixed assignment. For each $z$ choose directions with all $r$ labels light **and** avoiding that bit in their available sets. The probability of failing either requirement somewhere is at most $`r(1/(4r)+1/(4r))=1/2`$. Using this choice on both assignments proves equality of the two completed values at $z$. Connect any two assignments agreeing on the frequent bits by such one-bit changes. This proves the claim.

## Replay and count

On every filled table choose a canonical accepting name, for example the first in a fixed order, testing the auxiliary failure case first. The name depends on the setup and $F$ alone. The report is evaluated afterwards. This is a choice for counting with no computation of the name charged or assumed available.

Mark a row when any of the following holds.

* Setup reads at least $w/4$ bits there.
* Its $m_j$ exceeds $w/(192r^2)$.
* The subsequent complete test at the canonical name, including the report, reads at least $w/4$ additional bits there.

A control thus has at most

```math
D_*=\frac{4p+192r^2 Q+4(4q+e)}w
```

marks. In a comparison, the event that all monitored rows are unmarked has identical probability on the two sides. One may also require a red report. Indeed after identical outside words, couple the setup by [adaptive replay](coupling.md#exact-replay-for-one-preselected-test) up to any threshold violation. Heavy setup or excessive $m_j$ makes the event false. Otherwise reveal the frequent bits of the changed rows together. The claim gives identical target functions and therefore the identical canonical name. The complete test now runs at this one common name, and can be coupled until it ends or would meet its threshold. At all of these steps fewer than $`w/4+w/(48r)+w/4\lt w`$ distinct positions per changed field suffice. A test reaching a threshold can be stopped before the offending probe. Every coupled continuation can be sampled uniformly given its replies. This argument conditions on a name only when it is determined by the information already fixed.

Use these canonical events in [the exchange count](exchange.md#counting-the-three-applications) with zero transfer loss. On success on the red deletion the canonical name reports red. If both sets of rows are unmarked then so is their union, and a red report with the union unmarked transfers to the blue completion, forcing failure there. The four charges per mark give

```math
4D_*\ge(n-2)/3 .
```

Together with the initial easy case, this proves (1). In particular $Q\le2q$ for fixed probe sets. An unrestricted explicit read can spend the entire budget at setup, so the conclusion is about observations even for these fixed-locality targets.

## Limits of sampling and of the set bound

For unrestricted adaptive evaluations, a label may read an index of $j$ bits and then the bit it selects from an array of $2^j$ bits. The number of possible positions in this tree exceeds the number on a path by an exponential factor. The example only concerns the union of a tree's probes. A shared index could be moved to setup. In (1) the probe sets may also be reduced whenever fewer bits suffice to specify the same replies.

One tempting alternative uses the fact that two distinct proposal functions at fixed locality differ on at least a $`2^{-2K'}`$ fraction of labels. Indeed take a differing output coordinate and fix the union of its two pin lists to a differing assignment. This separates a **fixed pair** with few random samples. It gives no such bound for distinguishing arbitrary laws of targets.

For an integer $m$, take target labels consisting of one leading bit and $m$ suffix bits. For a permutation $`\pi`$ on $m$ places, set the forward proposal to one followed by the permuted suffix. Set the backward proposal constantly to zero. These are locality-one source-valid targets, each with just the edge from zero to the leading one with zero suffix. Distinct permutations disagree on the whole reply at least half the time because, at some output, they use different suffix bits.

The uniform even and odd permutation laws nevertheless have **identical** transcript laws for every adaptive procedure making $t$ whole evaluations with $`2^t\lt m`$. Fix its randomness. On each transcript two input positions have the same sequence of queried suffix bits. Choose the first such pair in a fixed order and exchange their roles in the permutation. All replies are unchanged, so by determinism the same queries and the same pair are selected. This pairs the realizing permutations with opposite parity. The argument also allows observation of both proposals in one evaluation.

This is a control for the sampling argument alone. The two laws have the same endpoint. We have no realization of these opposite permutation laws on the two given address fibres by a low-cost transformation. The example does not decide the adaptive bound.

## Verification

[Completion.lean](Completion.lean) proves (2) per output coordinate using a collision of direction subsets on the visible pins. Toggling by their difference pairs the full set of summands. It also proves agreement of mixed values given the two-reconstruction extension property, and invariance under a chain of changes given a reconstruction avoiding each single changed bit. The union bounds, joint extension to the red deletion, choice of directions and actual exchange are hand deductions. All four reports use a subset of `propext`, `Classical.choice` and `Quot.sound` at trust zero on Lean 4.19.0.

[check_local.py](check_local.py) tests 4,096 binary pin tables with choices of base and directions, and 3,968 reconstructions avoiding an unavailable and an additional forbidden label in an affine example. It compares opposite permutation laws on 49,920 transcripts counting repetitions for a two-query rule with each possible initial query at suffix widths five and six.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-redundant-seeds
python3 -B "$d/check_local.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Completion.lean")
```
