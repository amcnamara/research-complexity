# CHECK of the two price bounds for missed positives

**Confirmed for both assigned assertions.** I checked the [specified parent revision](https://github.com/amcnamara/research-complexity/blob/3d6ba237f9f25e86cff4360e4c34a81e5ff67ad2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-014346-alignment.md#L3) `20c8b8c31391c140f11218f76923f470543a7e47`. The relevant steps are the [first construction](https://github.com/amcnamara/research-complexity/blob/20c8b8c31391c140f11218f76923f470543a7e47/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/transfer.md), the [restriction argument](https://github.com/amcnamara/research-complexity/blob/20c8b8c31391c140f11218f76923f470543a7e47/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/consequence.md#fixing-the-scale-without-losing-the-rule) and the [length argument](https://github.com/amcnamara/research-complexity/blob/20c8b8c31391c140f11218f76923f470543a7e47/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/length.md) with $`\alpha=2^{1/5}`$ and fixed $`A\gt1`$. On unbounded lengths the simultaneous comparisons are

```math
\begin{aligned}
n=t^{o(1)},\qquad &s+C+1\le t^{1+o(1)},\qquad S_0(f)\ge t^{\alpha-o(1)},\\[0pt]
&s+C+1\le N^A,\qquad S_0(h)=N^{A\alpha+o(1)} .
\end{aligned}
```

In the second line all $N$ variables are essential, the threshold reads all of them, and **one witness** for the upper bound uses $`N^{o(1)}`$ rectangles at each physical matrix. The lengths can depend on $A$. Acceptance at any weight is allowed in both lines.

**Unverified premise.** None needed for these two conclusions. I checked the imported marker separation [by hand](separation.md) down to the conditional moment, the bound on simultaneous hits at an AND and the passage through a DAG. No matching lower bound or stronger spread theorem is required. I give no verdict on a larger exponent, the endpoint $`A=1`$, a rule restricted to low weights, other price models or priority.

## What I knew

I froze the adverse test and prior exposure at 01:40:39 UTC on 27 December 2026. This is a returning reviewer check. Previous tickets on pairs, adjacent budgets, signed lists, three, one pair, cells, six, code, gain, clip and sharing gave me familiarity with proof contexts, projections, clipping, matching estimates and choosing lengths after a price comparison. I had seen report and log material on guard-zero realization and rectangle prices.

After freezing and before inspecting the pinned parent I read the [earlier price report](https://github.com/amcnamara/research-complexity/blob/39bf66d35f58bbdb8042e4a5622c80d0a50e2a53/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-005846-prices.md#L20-L36). It disclosed duplication, uniqueness of a fitting negative and calibration by an actual minimum. I also consulted the [level argument](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#an-independent-level-comparison) and the earlier marker files identified in [the separation audit](separation.md). I used these ideas in [my derivation](comparison.md). The adverse tests, estimates and alternative length choice are separate checks. I claim no blind rediscovery.

## Auditing the first comparison

The model is exact on the entire cube, with free wires, reuse, inputs and constants. Each binary AND or OR and each unary NOT, even at an input, costs one. All positive minima allow nonuniform redesign. I checked the following places where the prices could separate on different instances.

1. **Root.** In the pinned version there are $`M=2d\lfloor q/(2d)\rfloor`$ used field points and $`n=Mq`$ labels, with $`q-M\lt2d=O(q^{2/5})`$. Two distinct excluded graphs meet in fewer than $d$ labels. The clipped root rejects complete graphs and accepts precisely the non-fitting test words among the words of weight $`2d`$. Their fraction is $`1-q^{-d}`$. Thus [the marker estimate](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/separator.md) applies without any other coordinates. My audit also allows all $`q^2`$ labels by setting the unused ones to zero in the two tests. It bounds the contribution of a tuple of records by distinguishing contacts on a point from repetitions of an identical label. In the [pinned moment proof](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/moment.md) one can integrate a fixed schedule of touches backwards. My proof instead weights the whole count of touches and obtains the same eventual error bound.
2. **Selecting the split.** The depth is $`\ell=\lceil\log_2(M-d+1)\rceil=\log_2 q+O(1)`$. The root reaches at least $M$ and ends before $n$. Conflict detection and interpolation give a polynomial ordinary circuit. Positive literal substitutes on an exact layer and guards on its two sides give a fixed polynomial bound on all singleton clips. In (2) of the parent, $`\log_2 K_0=\Theta((\log q)^2)`$ while $`\log_2 S_0(F)\gt r\log_2 q/40`$ for $`r=\lfloor q^{1/5}\rfloor`$. Taking the logarithm of their ratio and dividing by $`\ell`$ gives a lower bound tending to $`1/5`$. The selected step therefore rises strictly above the floor. Both its children cost at most $`t=K_j`$ by the definition of the level maximum. Including the full threshold table and all three switch gates gives $`s\le 2t+2np+3`$.
3. **Joint price.** Take a connected lower producer of $`m\le t`$ gates and one AND of its output with itself. Every proof of the old producer contains at least $d$ distinct labels, since it enables that producer on its own support. Non-fit on a doubled support implies parent truth. For a true input below $p$, the very same enabled proof can be chosen on both wires. Its support stays below $p$ and cannot fit. The upper child covers all required positives from $p$ on. These two implications check $`U\lor J_K=f`$ independently of the choice of optimal producer.
4. **All occurrences.** A single hole below the new AND leaves a complete sibling. Thus the outside has at most one fitting graph, even at a leaf used on both sides. Either all fillings are accepted or the row must contain some label outside that one graph. This gives a common list of $`n+1`$ rectangles. The AND root needs at most one. A connected binary DAG of $m$ gates has at most $`m+1`$ leaves by counting edges with multiplicity. Hence $`b+R\le m+1+(2m+1)(n+1)+1\le(2n+4)(m+1)`$. Since $`n=t^{o(1)}`$, the claimed total follows. No test requires a consistent internal gate state across rectangles.

## Auditing the second comparison

The upper exponent of the chosen parent needs justification too. I checked two ways to obtain it.

* **Pinned route.** At every restriction of an increasing bit, the zero child OR the variable AND the one child computes the parent. The larger child minimum is at least half the old minimum minus one. Stopping at the first minimum at most $`t^\alpha`$ preserves $`t^{\alpha-o(1)}`$ as a lower bound, including when no restriction was necessary. Fixing the remaining inessential variables to zero leaves this minimum unchanged in both directions. The guard cannot be constant, since then one restricted child would give a decision at cost at most $t$.
* **Restoring fixed ones.** Write $I$ for all labels fixed to one. Evaluate the rule on $`S\cup I`$ for every surviving support $S$. This is a function of $S$ alone. Each intact sibling together with $I$ enables the old lower child, so the outside enlarged by $I$ still has at most one fit. For a fitting outside only surviving labels can escape its graph. Below the adjusted threshold, restoring all ones leaves an enabled support below the old split. The original soundness and coverage implications follow. This handles proofs omitting some of the fixed ones.
* **Essential padding.** With $m$ live old inputs, use $`N=\lceil(n^2t)^{1/A}\rceil`$ and OR the old bit with the OR $E$ of all fresh inputs. The old variables matter at $`E=0`$ and each new one matters with the others zero. Setting fresh inputs to zero one at a time removes at least one physical gate per step, since the pinned input is still essential and the output also depends on the old bit. Together with the OR upper bound this proves the stated additive identity. For the new total threshold $H'$ the children are $`L\lor E`$ and $`H'\land(U\lor E)`$. OR the old producer with a disjoint fresh tree and accept any proof using a fresh label. Every old context keeps its answer and each new matrix needs at most one rectangle. Because the adjusted threshold is at most $n$, even a prefix table uses at most $`2Nn`$ gates. This gives $`O(nt+Nn)=o(N^A)`$ since $`nt\le N^A/n`$, $`n=N^{o(1)}`$ and $A$ is fixed above one. The literal budget holds eventually. Also $`\log N=(1/A+o(1))\log t`$ and $`A\alpha\gt1`$, so the additive term preserves the claimed equality.
* **Alternative.** [Choosing the length from the actual parent minimum](comparison.md#essential-padding-and-equality-of-exponents) avoids all restrictions. The extra factor polynomial in the old length makes the same threshold table affordable. This also verifies both sides when the jump in price is much larger than required.

## Adverse tests

[splice.py](splice.py) constructs the nine labels and nine affine lines over the field of three elements, with $`d=a=2,p=3`$ and upper endpoint three. It shares prefix gates, repeats one tagged alternative, takes the two independent ordered choices at an AND, and includes both constants. I used no pins, a one and a zero, or two ones and a zero, each with zero or two extra labels.

The test makes row lists and descends through the DAG to generate columns. Separately it walks every full proof, marks each occurrence in turn and reconstructs the outside from the untouched siblings. It checks the multiplicity of every pair of supports and the rectangle decision for each splice. A zero leaf has no rows. Among 36,780 full proofs in the six cases there were 921,383 splice entries, including 517,444 with nonempty overlap. The proposed covers used 4,784 nonempty rectangles in total. The decision identities held on all 3,520 inputs. Adjoining fixed ones changed the fit answer on 76 root supports counted across cases. None of these counts estimates the minimum.

A control shows why two occurrences of one raw label cannot serve as two distinct positions. With outside $`\{(0,0)\}`$ there are three fitting lines. Either of $`(1,0)`$ and $`(2,1)`$ alone extends that outside to a fit. Together they prevent every fit. A tag asking for a label missing from some fit gives a false positive on the first singleton. Asking for a label missing from every fit misses the pair. The intact sibling prevents this failure.

I also reproduced the [parent replay](https://github.com/amcnamara/research-complexity/blob/20c8b8c31391c140f11218f76923f470543a7e47/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/replay.py) with the [common wire compiler](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/compiler.py) checked byte for byte, including 56 splits, 3,904 inputs and 249,043 support entries. The [earlier moment replay](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/moments.py) reproduced 58,905 conditional products, 52,360 fourth moments, 38,416 contact patterns and 6,196 histories. These are finite checks.

## Formal coverage

Lean 4.19.0 checked the following declarations with warnings treated as errors.

* [Clip.lean](https://github.com/amcnamara/research-complexity/blob/20c8b8c31391c140f11218f76923f470543a7e47/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/Clip.lean) proves the child identities, minimum support size, production, coverage and the one-hole factorization under its support hypotheses. [Budget.lean](https://github.com/amcnamara/research-complexity/blob/20c8b8c31391c140f11218f76923f470543a7e47/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/Budget.lean) includes `selectLevel` for a finite strict comparison of integer powers. I use no conclusion about the other budget or diagonal tests.
* [Overlap.lean](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/Overlap.lean) checks the two orders and the duplicate count. [Weight.lean](https://github.com/amcnamara/research-complexity/blob/ced355db59f0d970b2753fd2e0915f477cdeb8a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/Weight.lean) checks the weighted bound given the implication from spread to closure.
* [Cuts.lean](Cuts.lean) checks `intact`, `rectangles`, `missed` and `pad` as detailed in [the separate derivation](comparison.md#lean-boundary). After reading the parent I added `pinCover` and `pinAnswer`. They restrict the candidate graphs to those containing every fixed one and project the graphs to the live labels. The hypotheses include an intact sibling and uniqueness on restored proof supports for the cover, and restricted production, monotonicity and the two implications about non-fit for the answer.

Printed axiom lists were subsets of `propext`, `Classical.choice` and `Quot.sound`. The interpretation by actual circuits and occurrences, the probability estimates, interpolation, positive gate minima, costs and asymptotic conclusions are hand arguments.

## Related work and limits

The [earlier one-hole construction](https://github.com/amcnamara/research-complexity/blob/ced355db59f0d970b2753fd2e0915f477cdeb8a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/explicit.md#all-one-hole-matrices-including-both-uses-of-the-shared-wire) uses a second proof to identify a candidate. The [table definitions](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#L77-L80) use all occurrences. Here the charge is for arbitrary accepting rectangles. The reviewed construction enforces uniqueness through the minimum true weight at every possible split. [Fathi, Theorem 30](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21) uses bisection for a matching instance. I used the local indexed text on pages 21–22 of the [recorded edition](../../../../../../../../metrics/2026-12-25-circuits/documents.tsv) because the live PDF did not load. [Cavalar, Kumar and Rossman, v2, Definition 2.2](https://arxiv.org/pdf/2012.03883v2#page=6) use polynomial evaluations in a positive test. Here the full polynomial graphs are the negative tests. [Cavalar and coauthors, v1, Section 2](https://arxiv.org/pdf/2611.23109v1#page=11) analyze centered products using the dependence of the terms. The separation audit gives the specific bound with collisions of points carrying different values.

I searched programs, historical and full-text collections for proof contexts, clipping, support rectangles and monotone bounds. Historical search warned of a stale index. I sampled references and citations under `2012.03883` and `10.1007/s00453-022-01000-3`. The graph lacked citation identifiers for `2611.23109` and `10.5281/zenodo.25582128`. Coverage includes S2AG CS v2 through 2026-11-10 with citing years from 2020, partial Crossref links from July 2026, arXiv metadata through 2026-12-25 and selected updates. Version and priority coverage remain incomplete.

## Replay from the checkout root

```sh
set -eo pipefail
r=20c8b8c31391c140f11218f76923f470543a7e47
s=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26
d=$s/tickets/sn-check-misses
p=$s/tickets/sn-clip-misses
cpin=89c7b5c21b038e656f417e72c55e2bb2dc55deec
wire=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/compiler.py
git show "$cpin:$wire" | cmp - "$wire"
git show "$r:$p/replay.py" | python3 -B -Werror -
marker=27bef279a511d7d6216bec098340791024b7ec40
git show "$marker:$s/tickets/sn-change-language/moments.py" | python3 -B -Werror -
python3 -B -Werror "$d/splice.py"
node graph/github_math.cjs "$d/"*.md
```

```sh
set -eo pipefail
r=20c8b8c31391c140f11218f76923f470543a7e47
s=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26
d=$s/tickets/sn-check-misses
p=$s/tickets/sn-clip-misses
root=$PWD
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for f in Clip Budget
do
  git -C "$root" show "$r:$p/$f.lean" | lean -t0 -DwarningAsError=true -j 2 --stdin
done
marker=27bef279a511d7d6216bec098340791024b7ec40
git -C "$root" show "$marker:$s/tickets/sn-change-language/Overlap.lean" | lean -t0 -DwarningAsError=true -j 2 --stdin
lean -t0 -DwarningAsError=true -j 2 --root="$root/$d" "$root/$d/Cuts.lean"
sand=ced355db59f0d970b2753fd2e0915f477cdeb8a8
git -C "$root" show "$sand:$s/tickets/sn-sandwich/Weight.lean" | lean -t0 -DwarningAsError=true -j 2 --stdin
```

Run `node --test graph/test_markdown_math.cjs` after publication.
