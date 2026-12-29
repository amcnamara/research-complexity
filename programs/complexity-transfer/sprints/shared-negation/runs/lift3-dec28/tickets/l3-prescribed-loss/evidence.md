# The cost of a prescribed matching of missing NOT dependencies

**PREFIX · candidate for circuit.** The disjoint interval quantity $F$ determines the loss to absolute constant factors for **every prescribed order**. The least common-cut partition cost $J$ can be too large by an unbounded factor. A single weighted sum that works at all scales gives the needed large word list.

Fix an ordered matching $M$ of $r$ pairs on $k$ bit positions. In a lexicographically increasing list, forbid a drop at a matched end between any two words whose only earlier gain is at its mate. Let $N(M)$ be maximum list size, $`\lambda=k-\log_2 N(M)`$, and $`r_I`$ the number of complete pairs inside a position interval $I$. Then

```math
     F=\max_{\text{disjoint }I}\sum_I\log_2(1+r_I),
     \qquad F/10\le\lambda\le24F .
```

[The proof](packing.md) works on the actual order, even with arbitrarily many unpaired positions. [The formal theorem](Product.lean) proves both directions with the same optimal interval product. See [the integer interpretation](integer.md) for the precise interface. The word theorem has no host or complexity assumptions.

For $J$ minimize $`\sum_i\log_2(1+s_i)`$ over partitions into groups of $`s_i`$ pairs crossing a common cut per group. For $`r\ge1`$ the [sharp growth comparison](cuts.md) is

```math
                1\le J/F\le\log_2\log_2(1+r/F)+O(1).
```

The first adverse test put exponentially many bridge pairs around smaller disjoint blocks in a binary tree. With $n$ leaves this gives $`F=\Theta(n)`$ and $`J=\frac12 n\log_2 n+O(n)`$. A second example puts bundles over every consecutive run of cells. It has $`r=2^n-1`$, $F=n$ and $`J=n\log_2 n+O(n)`$, attaining the leading factor above. Both have **actual loss** $`\Theta(n)`$. The failed implication is that one must pay a separate logarithmic cost at each group's cut. Integer digits used to check one group can also constrain smaller groups.

## Consequence for the fixed decision

[The full application](application.md) keeps the labelled Lift2 host, singleton charge, both full closures, shared physical gates and all raw bypasses except for the specified direct path restrictions. Take $P=16v$, $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. The lower direction retains induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree. The upper requires none of these premises.

* At the literal $`P^8`$ and every fixed $`P^b`$ with $`b\gt4`$, if $`0\le r\le P/4`$ the minimum NOT count with this prescribed relative order is
```math
                \max\{2r,\ \ell-L+\lambda(M)\}+O_b(1).
```

The [opposite construction](witness.md) can have precisely these omissions, every other direct arc hit by a pair of words on one full raw chain, and all NOT inputs nonconstant. It uses one positive call at arbitrary nullity. No extra header or reporting input is free.

* The lower estimate works at every positive fixed degree. For a matching of pairs unhit on one extracted residual chain, $`m=\Theta_b(P/\ell)`$, $j=k$, $`\alpha=1`$, $`W\le2^{-F/10}`$ and there is no conditioning. The gain is through the density of the selected words. At $`k\le\ell-L+s`$ every such matching obeys $`F\le10s+O_b(1)`$. An omission requirement with $`F\ge5L`$ forces at least $`\ell-L/2-O_b(1)`$ NOTs. At $`F\ge10L`$ it forces $`\ell-O_b(1)`$. All diverging smaller scores impose a diverging penalty. Subsequence restrictions yield the same conclusions on those subsequences.
* For all-spans orders on $`n=\lfloor L/100\rfloor`$ cells, $J/L$ diverges but the explicit full circuit uses at most $`\ell-0.76L+O_b(1)`$ NOTs. With $`n=\lfloor cL/\log_2 L\rfloor`$ at fixed $`c\gt0`$ the growing penalty is of order $`L/\log_2 L`$ even though $`J\sim cL`$. The unrestricted binary selector hits every pair by carries on a full chain. No universal midpoint survives at eight.
* For an allowed graph with $k$ slots and unused slots permitted, the log of twice the minimum size plus one is $`\Theta(\ell+P2^{\lambda-k})`$. The upper is at most $`4\ell+g+O(\sqrt\ell+\log_2(1+g))`$ with $`g=1+\lfloor P/N(M)\rfloor`$. Thus $`N(M)\ge\rho P/\ell`$ with fixed $`\rho\gt1/4`$ suffices at eight. The factors bounding $`\lambda`$ do not determine a sharp transition constant for size.

## Dependencies and prior work

The [earlier two placement rules](../l3-omitted-arcs/placements.md) at `212b39e6d88f33b26c9d0a94d87458b1cef65727` already give the necessity from disjoint intervals and sufficiency from common cuts. The [supervisor's erasure argument](../../reports/2026-12-29-070129-missing-pairs.md) at `7cbe7a37a033cb0842d4aa40d81f8d877365f3ca` is used in both versions of the lower proof. [Lift2's list criterion](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-synth/contexts.md#exact-criterion) at `ced9308d926552ac8bc2299f93a186d533e376c9` and [the hour-eight theorem](../../reports/2026-12-29-073129-hour-eight.md#new-supervisor-deduction-for-circuit-reuse-and-compare) at `44723d65cd9cb9815afb3f1f991731e3470677bf` supply the graph interface. For the improved width coefficient and the physical decision use [the one-call review](../l3-review-width/review.md) at `799403e877bde559ed06c6eb1d52d21765f54b8e` and its exact pin `7a15697a0edb11ab287dd0b7770cfdbade5a993f`. The new deductions here are the list construction for each prescribed order, the distortion comparison, simultaneous hits and the resulting specialization of the physical prices.

I searched the program index and cumulative history using matching, missing arcs, interval stabbing, concave costs and clique partitions. The literal search located the preceding result, and semantic matches included clique constructions for other objectives. I checked the following primary statements separately.

* [Gijswijt, Jost and Queyranne, 2006 report, Theorems 4.1 and 5.1 and Lemmas 5.2–5.3](https://egres.elte.hu/tr/egres-06-14.pdf#page=6), [journal record](https://doi.org/10.1051/ro:2007024). The exact interval clique recurrence used for $J$ is theirs. The word objective and the comparison with $F$ require different deductions. [Interval scheduling with economies of scale, introduction](https://optimization-online.org/wp-content/uploads/2021/09/8604-1.pdf#page=1) places nonoverlapping jobs together. A common-cut group here has intersecting intervals.
* [Gunby, He, Narayanan and Spiro, Theorem 1.1](https://arxiv.org/pdf/2212.08406#page=2) use antichains and a symmetric distance requirement. The present order permits comparable words, for instance the increasing unary count list. The [previous comparison](../l3-omitted-arcs/evidence.md#earlier-results-and-comparison) gives examples in both directions. [Kovačević, 2017, v2 abstract](https://arxiv.org/abs/1706.04540) considers errors that only increase symbols. Here a forbidden pair has both a specified gain and a specified loss, with other losses and an arbitrary suffix allowed.

The academic graph used S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv snapshot 316 updated through 25 December and Crossref to arXiv from July 2026. I searched titles by clique partition, minimum entropy coloring, ordered codes, antichain codes and asymmetric error detection. Reference and citing queries for `10.1051/ro:2007024` gave zero outgoing and six incoming S2 entries, and those for `10.1016/j.cor.2022.106056` gave 31 and three. For `2212.08406` and `10.1112/blms.12909` the linked records gave one outgoing S2 entry, zero incoming S2 entries and one incoming Crossref link. For `1706.04540` and `10.1109/lcomm.2017.2716972` the corresponding counts were zero. These are partial discovery counts with limited historical coverage. Priority remains open. No new external theorem is needed for the proofs.

## Verification and boundary

Run from the checkout root with the adjacent mathlib build. The driver uses the pinned repository Lean directory, an isolated temporary module directory and trust zero with warnings fatal.

```sh
set -e
s=programs/complexity-transfer/sprints/shared-negation
b=$s/runs/lift3-dec28
t=$b/tickets/l3-prescribed-loss
o=$b/tickets/l3-omitted-arcs
test -f "$t/Product.lean"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for file in "$o"/*.lean "$b/reports/AllowedArcs.lean"; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$file")
done
for file in "$t"/*.py "$o"/*.py "$`b/reports/allowed_arcs.py"; do python3 -B "`$file"; done
python3 -B "$s/control.py"
python3 -B "$b/reports/missing_pairs.py"
python3 -B "$b/tickets/l3-packed-drops/check.py"
python3 -B "$b/tickets/l3-review-cut/check.py"
python3 -B "$b/reports/stem.py"
python3 -B "$b/tickets/l3-review-width/verify.py"
node graph/github_math.cjs "$t"/*.md
```

**Formal.** [verify.py](verify.py) checks seven Lean files. The 40 printed axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. In particular the [combined theorem](Product.lean) has just the ordered matching hypotheses. The two integer inequalities are checked on finite sets. The elementary logarithmic interpretation, the cut estimates, the large examples and the conversion from list length to full physical size are written proofs. [Witness.lean](Witness.lean) checks the local comparisons for simultaneous hits. There is no independent verdict on this ticket.

**Computational.** [packing.py](packing.py) tested 1,069 small matching layouts. They gave no within-color collisions, so I added a nested example with 558,592 nontrivial comparisons and an explicit failure of dropping parity. Seeded checks went through 1,024 pairs. [cuts.py](cuts.py) compared both recurrences against enumeration through ten endpoints and tested the growth calculations through 256 cells or leaves. [physical.py](physical.py) checked 2,139 orders and 121,848 weights with the original gate counter. In two larger cases every one of 512 and 544 allowed pairs respectively was witnessed on a single chain and present in the selector. These checks reach the padding interface. The proof on the entire host uses the pinned positive receiver.

**Replays.** The previous matching, selector, hard-product, guard and stem controls passed, including 65,809 descending sequences and 11,494 local region checks. The hour-eight graph replay checked 76 ordered graphs and 45,144 weight cases. The width driver matched all 18 parent hashes and reported 49 axiom checks, 7,480 exact destinations and 267,766 selector paths. Its deliberate failures of weakened premises remain in the controls. The construction uses the complete reviewed guarantees.

**Next decision.** A finer target would be a computable placement formula with additive error bounded independently of $F$. In particular the limiting loss per leaf in the nested example exists by (8) and the child product argument. Its value is not determined by the factor bounds. This question is distinct from changing the unrestricted endpoint.
