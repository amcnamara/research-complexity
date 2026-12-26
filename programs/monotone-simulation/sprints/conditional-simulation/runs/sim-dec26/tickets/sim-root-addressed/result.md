# What one addressed residual can supply to a seed circuit

**ROOT · family · conditional upper criterion and method obstructions.** A shared evaluator can see exponentially many different data words across inputs. On any **one** input each of its scalar outputs has one value. For an interval transfer using positive deletions and shifted unary addresses, some minimal true input of the fixed K3 seed needs at least

```math
\Omega\!\big(\sqrt{\log m}\,\log\log m\big)
```

**distinct child outputs together** at a polynomial price, even with different proof choices per input and ideal children. This is a one-step obstruction with the hypotheses below. It does not assume an explicit list of cumulative sets. Two other tests address partial or inconsistent codes in deeper recursions. The requested seed width for general positive circuits remains open.

## Target and accounting

Use [Kardeş v1, Section 3 and (6)](https://arxiv.org/pdf/2612.00464v1#page=6) at $`\varepsilon=1`$. Keep the actual prime $`m\ge L^2(\log L)^3`$ chosen minimally, $`L=\log_2 n`$, $`\lambda=\log_2 m`$, $`\tau=\log_2\lambda`$. The seed $h$ accepts sets containing a qualifying polynomial image, using $`k=\Theta(\sqrt m)`$ evaluations and degree below $`c=\Theta(L\sqrt\lambda)`$. We seek a single rank $r$ of width $`O(m/L)`$ with **all** cuts of $2r+h$ positive at one ambient polynomial price. [The previous reduction](https://github.com/amcnamara/research-complexity/blob/2d0b9c7e499708cb701612d8e34bad7e18708b70/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/result.md#what-the-target-requires) explains the cost over the $`\Theta(n/m)`$ seed copies, with the native HALF-CLIQUE premise separate.

Assume eventual ordinary K3 size $`n^A`$ only for the upper implications. It gives an ordinary circuit for the seed by [restriction](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md). Propagating both signs costs at most twice that size. Count exact nonuniform binary AND and OR and unary NOT, including on inputs, with free fan-out, constants and wires. Positive circuits use no NOT gates. The following lower bounds do not assume the ordinary upper bound.

## One child and simultaneous requests

For data $x$, unary address $u$ and span $d$, consider

```math
B_d(x,u)=[|x|+u\gt m+d]\lor([|x|+u\ge m]\land h(x)).
```

The start is $m-u$. One comparator works across starts. In [the simultaneous-output test](branches.md#statement), a positive head sees $x$ and $M$ scalar child values. It can use each value arbitrarily often. Child $j$ has shorter span, positive data $`Z_j(x)\subseteq x`$ and positive unary address $`a_j(x,u)`$. Require the following.

* Apart from the address supplied to each child, the head in the interval and the retained data are independent of $u$. At a fixed point $`Z_j(y)=y`$, the sign $`[a_j(y,u)\ge u]`$ is nonincreasing in $u$. Clipped unit-slope shifts satisfy this even for data-dependent offsets.
* The head rejects on the upper no diagonal at $`u=m+d-|x|`$. At each minimal true $S$ on the low diagonal, some accepting proof uses children retaining a true witness and actually answering one. These children necessarily retain $S$. Other children may behave differently. The head may tolerate contradictory signals and the proof can change on every input.

For $`1\le d\le k`$, [the group bound (4)](branches.md#statement) implies that at polynomial price any cover by sufficient subsets needs $`(1-o(1))2^{c\tau/32}`$ subsets. This yields $`M\ge c\tau/32-o(1)`$. If at most $l$ outputs per proof suffice, then $`l\log_2(M+1)\ge c\tau/32-o(1)`$, giving the stated simultaneous cost. This last step counts subsets of **physical outputs**, irrespective of how many histories enter the same gate. No exponential gate bound follows from the exponential subset count.

For one specified group, condition a random polynomial image on success and fix a small set of coordinates to restore joint inclusion bounds. Repeatedly intersect the group's positive retained words. A surviving witness is fixed by every child in the group. [The approximation argument](branches.md#retain-many-coordinates-after-conditioning) on disjoint groups of bits shows that a uniform word with those same pins still has many positions after all deletions. On that common fixed point the constant address $m-k$ would [separate the two laws positively](branches.md#one-head-test-separates-both-laws), contradicting the seed estimates.

[For one child](fixed.md) there is also a stronger price bound $`2^{\Omega(c)}`$ under the stated witness-preservation and sign conditions. Even allowing a general positive unary update, a cheap supplier needs an upward change of sign at an unresolved fixed point on one of two specified input distributions. This forces an increment of at least two in one step of the address. [A span-one control](fixed.md#a-jump-of-two-is-a-real-boundary) under the ordinary premise permits increments of two. It deliberately spends the small positive two-weight comparator. The lower bound does not apply to an arbitrary positive address update or to a separate unrelated head for each start.

## What an upper transfer would need

[The shared circuit](slots.md#construction-and-price) allows a more general positive supplier. It gives each slot one data word, one unary address and guards routing the same child value to many consumers. On two root diagonals, check the signed gate against the **joint** responses. An accepting subset or a rejecting superset of the enabled negatives suffices. Include each actual binding and pay for all masks, counting, choices and routing. The cost for $V$ slots including $`V_0`$ terminals, supplier cost $T$, $E$ routed triples and signed sizes $`s_v`$ is at most

```math
T+2E+\sum_v s_v+O(Vm^2+V_0m^3).
```

At $`d=\Theta(L)`$ polynomial $V,T,E$ would give all the clipped intervals and one seed rank of width $`\lceil m/(d+1)\rceil-1`$ at one polynomial degree. The ordinary premise supplies the signed sources. The first missing implication is existence of the compatible positive bindings and joint responses at this depth.

[The complete-pairs control](slots.md#control-with-one-evaluation-at-each-depth) has a single child serving every negative wire even though its signed source requires all absences on truthful proofs. It passes $`2^{\Theta(m)}`$ different residual data words across inputs at one port. This easy function isolates a real advantage over enumerating semantic states.

[SYNTH at `7cd90a96`](https://github.com/amcnamara/research-complexity/blob/7cd90a9660f9dabd5057ff02d15f62c3504cdf4a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-address/splice.md#why-the-carry-does-not-require-a-negative-wire) obtains a single native comparison by opening the supplied DAG. At the first incorrect replacement the strict order of a total comparison is already decided. Every use of that NOT wants the same bit. Different address queries in readout still need separate evaluations. [The four-bit check](slots.md#comparison-to-a-single-ordered-address) gives identical first conflicting signs on a required low yes and upper no of an interval. A majority override there fails. An assumed selector for which residual to use must itself be realized positively and priced.

## Path-dependent addresses at individual dense starts

These results have different hypotheses from the one-level theorem. For $`2am\le p\le3am`$ and sufficiently small fixed $a$, require [the stated explanations](cap.md#what-counts-as-a-step) on all weight $p$ yes inputs. In brief, a true signed proof gets a continuation for each unexcused live negative, increasing a cumulative deletion set. The witness and source can change. Extra transitions, including those following a spurious negative at a present bit, can be taken without shortening the interval. [The wrong-debit example](variation.md#two-controls) gives a cheap but unsound construction if those transitions count as progress. The signed source must reject heavy residual negatives on complementary signs. The compiled separator only needs the two output endpoints. The terminal and excuse allowances are specified in the proof.

[ROOT at `2b8bef11`](https://github.com/amcnamara/research-complexity/blob/2b8bef1139eef9cfef7921bf52ff814e9a4faa34/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/menu.md#the-representation-tested) bounded the number of cumulative sets **in advance**. [The pinned extension](cap.md) now confines all invocations to words sharing $p-t$ ones. After fixing those pins, either of the following properties implies an effective list bound even if addresses are computed from all the data.

* **Paired addresses on the two layers.** A port supplies polynomially many pairs in $m$, with a bit's two wires indicating support for zero and one. A path may use any supported code and change its choice on another path. Let $b$ count missing pairs at low yes inputs and $g$ conflicting pairs at upper **yes** inputs, maximized per port including idle ones. [The variation bound](variation.md#proof) gives $`(\tau+\log(1+2b+g))H2^{H/d}=\Omega(c)`$ for $`L/\tau\le d\le KL`$, $`H=\log P_*`$ and the price $`P_*\ge n`$ defined there. Thus at polynomial price a span of order $L$ forces $`2^{\Omega(\sqrt\lambda)}`$ missing or conflicting pairs. Unique total addresses and even $`b+g\le\lambda^{O(1)}`$ allow only $`d=O(L/\tau)`$. A cap only on upper no inputs does not imply this premise.
* **Partial addresses on heavier negatives.** Arbitrary silence is allowed. Suppose each prefix of a usable description admits a small positive support test and the mean number of simultaneously supported prefixes at a fixed length is polynomial on uniform seed negatives of weight $`p+\lceil m/\lambda^\gamma\rceil`$, for fixed $`0\lt\gamma\lt1/4`$. [The pruning argument](pruning.md#statement) gives $`d=O(L/\tau)`$ at polynomial price. For $`d=\Theta(L)`$ it instead forces mean simultaneous support at least $`2^{\Omega(L\tau)}`$ for the maximum over lengths. This concerns support, including any unresolved combinations of signs. The extra layer lies outside the required interval, and the argument deliberately makes no inference of an output error there.

For a weight rank, [the earlier positive endpoint estimate](https://github.com/amcnamara/research-complexity/blob/2b8bef1139eef9cfef7921bf52ff814e9a4faa34/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/endpoints.md#explanations-only-at-the-start) leaves $`\Theta(m)`$ dense weights in cells **starting** in that strip. Under either of the two depth exclusions above, suppose every cell starting there with more than $d$ weights has the corresponding explanations and address tests for the first $d+1$ weights, with $`d=\lceil K_1 L/\tau\rceil`$ for a sufficiently large fixed $`K_1`$. Then all such cells have at most $d$ weights and the width is $`\Omega(m\tau/L)`$. This is a method lower bound. It does not supply either hypothesis on arbitrary cut circuits. The [previous upper construction](https://github.com/amcnamara/research-complexity/blob/2d0b9c7e499708cb701612d8e34bad7e18708b70/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) achieves this order under eventual ordinary K3 size without any new premise.

## Evidence and remaining decision

These are candidate deductions. [Cavalar, Kumar and Rossman v2, 5 August 2022, Theorem 1.3 and Section 2](https://arxiv.org/pdf/2012.03883v2#page=4) supply robust sunflowers and the approximation input, with a [published version](https://doi.org/10.1007/s00453-022-01000-3). [Kardeş v1, 30 November 2026, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) supplies the fixed-length interval construction, used as a preprint. [Earlier HOST work](https://github.com/amcnamara/research-complexity/blob/2251b98bb50a2eb70d262348349cac5e027b364d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-easy/barrier.md#which-constructions-the-claim-covers) prices simultaneous partly erased cofactor signals in a sandwich on the whole face. The one-step proof here allows unequal residual data and uses a common fixed point. It does not give that sandwich or HOST's gate multiplicity bound. [The maximizing-core step](branches.md#condition-on-a-frequently-served-group) credits lower HOST and SYNTH separately. The [native implicit-mask construction](https://github.com/amcnamara/research-complexity/blob/be4a0946f74eabec37c5389c3c8f9fdd5d38fe98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-implicit/result.md) instead imposes consistency through bag assignments. [Ikenmeyer et al. v2, 4 April 2018, Lemmas 5.1–5.2](https://arxiv.org/pdf/1711.01904v2#page=14) use hazard-free multiplexing on prescribed unstable coordinates. Our two-rail tests concern positive support and charged simultaneous uses. We assume no hazard-free implementation.

**Priority is open.** I compared committed work at `2f130b1c6` and subsequent public results, the shared semantic and Lean indexes, live primary texts and the [offline academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph). Searches included simultaneous cofactor recursion, positive prefix selection, negation width, pseudo-complements and hazard-free multiplexers. Citation and reference checks covered arXiv 2012.03883 and its journal DOI, and 1711.01904 with [conference](https://doi.org/10.1145/3188745.3188912) and [journal](https://doi.org/10.1145/3320123) identifiers. Numbers refer to the linked preprints. The 10 November 2026 S2AG CS v2 subset has citing years from 2020 and incomplete references. July 2026 Crossref-to-arXiv links and arXiv metadata updated through 25 December leave gaps. The local citation graph did not resolve a corpus ID for Kardeş v1. No independent review is claimed.

**Verification.** The six finite replays include 211,060 actual slot evaluations, 19,142 steps between low inputs and 5,026 conditional core inequalities. Twenty Lean 4.19.0 lemmas check local implications in [Slots](Slots.lean), [Fixed](Fixed.lean), [Branches](Branches.lean), [Variation](Variation.lean) and [Pruning](Pruning.lean). Axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The probability and size arguments and their assembly remain hand proofs. Run from the repository root.

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-addressed
for f in cap variation pruning slots fixed branches
do
  python3 -B "$p/$f.py" || exit 1
done
for f in Variation Pruning Slots Fixed Branches
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$p/$f.lean") || exit 1
done
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```

**Next decision.** A distinct test is a small supplier of upward address jumps depending on both data and the requested start. It must avoid paying for the full interval comparator inside the supplier as in (7) of [the jump control](fixed.md#a-jump-of-two-is-a-real-boundary). Another escape uses many changing groups with no inexpensive positive tests of partial addresses. None of the results proves that eventual ordinary size alone supplies either escape or that arbitrary positive rank cuts have the tested form.
