# Independent review of the two-bit signed comparison

**Confirmed at the [assigned revision](https://github.com/amcnamara/research-complexity/blob/e6be46b5c75db6e6a4f58abe0303144f2424d7b3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-signed/error.md#L93-L104).** For all sufficiently large lengths $N$, with $`d=\lfloor(\log_2 N)^7\rfloor`$, both soundness rules give the same answer to the assignment.

| Quantity | One NOT allowed | Zero NOTs |
|---|---|---|
| Common helper, at most two outputs | One circuit of size $`O(d^2)`$ suffices | Lower bounds allow arbitrarily many gates |
| Merged support $T$ | $`N^{o(1)}`$ | $`2^{\Omega((\log N)^{7/6})}`$ or more |
| Absolute mass $M$ | $`N^{o(1)}`$ for that same list | $`2^{\Omega((\log N)^{7/6})}`$ or more |
| Exact minimum decision size | $`N-1`$ | $`N-1`$ |

The decision is the OR of $d$ disjoint AND pairs, conjoined with all $`N-2d`$ remaining inputs. All inputs are independent. The decision and helper are optimized separately, with free constants, inputs, wires, depth and fan-out. Each binary AND, binary OR or unary NOT costs one, including input complements. The signs in a literal column are legal at either helper budget. The lower bounds quantify over every redesign. They exceed each fixed power eventually.

## Exposure and independent test

This session previously reviewed pair identification and the adjacent-budget reduction. I had seen the sprint questions, the squaring example, general program records, shared history wires, prefix substitution and consistency tests, excess gate counting, fixed savings comparisons and related search results. I knew the general polynomial approximation method. I froze the asymmetric-helper, cancellation and four-range tests before reading the assigned proof.

The [independent proof](independent.md) uses a common bound on $`\sum_i\min\{1,|c_i|\}`$ to test both prices. It groups pairs into twos, leaves exactly one live per group and uses square-node interpolation. The three-level descent I recorded before opening the proof overlaps the parent's argument. My upper bound uses deterministic expansion in four intervals of equal ratio. These checks avoid reliance on the sharper general tradeoff or sampling. They make no separate priority claim.

## Checking the pin

**Two soundness rules.** The [model](https://github.com/amcnamara/research-complexity/blob/e6be46b5c75db6e6a4f58abe0303144f2424d7b3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-signed/exact.md#L7-L19) charges nonzero coefficients after merging on independent $`x,y`$. A raw witness forces the output even before testing the label. Thus every column vanishes at each false input for all labels. Under [collective cancellation](https://github.com/amcnamara/research-complexity/blob/e6be46b5c75db6e6a4f58abe0303144f2424d7b3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-signed/checks.md#L9-L25), only the full sum vanishes there. For instance $`u-u(1-v)=uv`$ uses two terms that can fire on a false word. I kept the original independent columns through restriction. Merging terms that agree only on the helper graph could lose the second guarantee.

**Lower bound.** Set the padding to one and allow two arbitrary increasing helper bits, padding the word with zeros as needed. In [the tree proof](https://github.com/amcnamara/research-complexity/blob/e6be46b5c75db6e6a4f58abe0303144f2424d7b3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-signed/error.md#L22-L66) specialize to $`L=3`$ and $`\delta=2/3`$. For either cost $C$ use the parent's $`A=\log_2(8d(1+C)/\delta)`$, node counts $`P_i`$, width cutoffs $`D_i`$ and branching numbers $`k_i`$.

1. If $`P_3\le d/4`$, an injection assigns distinct pair positions to leaves. For a node at depth $i$ the leaf set is uniform of size $`P_3/P_i`$. For $a$ distinct positions the chance all are included is at most $`(P_3/(dP_i))^a`$, by multiplying conditional probabilities. A touched pair fixed at the random base passes either sign with probability at most one half. A free pair contributes at most $`2P_i`$ to the multiplicative weight. Expanding the product of the nonnegative bounds $`1/2+2P_i I`$, with $I$ the local membership indicator, therefore gives expectation at most one per column for its survival times $`(2P_i)^v`$, where $v$ is live width. This remains valid for both literals on the same pair. Summing over nodes gives one embedding with total weighted cost at most $`2dC`$. This precedes the helper-dependent choice of node.
2. A strict descent decreases the number of high helper bits, initially at most two. Some internal node has no such child. Since the bits are increasing, each child has the parent's label and the same holds throughout every nonempty union of children. The proof needs no equality between unrelated words of equal weight.
3. Freeze that label. The high-width part at the selected node has cost at most $`2dC/(2P_i)^{D_i+1}\lt\delta/4`$. For support, integrality excludes every such survivor, whatever its coefficient. For mass, the loss in absolute value is uniformly bounded by this amount, including at zero. No estimate at incorrect labels on true words is needed.
4. Identify each child group to one bit. After truncation and layer averaging, the polynomial $p$ has degree at most $`D_i`$. With individual witnesses $`p(0)=0`$ and $`p(1)\ge3\delta/4`$. With collective cancellation $`|p(0)|\le\delta/4`$ and $`p(1)\ge3\delta/4`$. In either case integer magnitudes are at most two. Markov's inequality and rounding to a nearest integer give $`\max |p|\le4`$ on the interval, so $`\max |p'|\le8D_i^2/k_i\le\delta/4`$. Even the smaller required jump $`\delta/2`$ is impossible.
5. Hence $`P_3\gt d/4`$. Already $`D_i\le A`$ and $`k_i=O(A^2)`$ give $`A=\Omega(d^{1/6})`$. Subtracting $`O(\log d)`$ gives the asserted growth for the log of each cost. This specialization needs neither a private input estimate nor a growing-depth bound.

**Upper bound.** In [the count construction](https://github.com/amcnamara/research-complexity/blob/e6be46b5c75db6e6a4f58abe0303144f2424d7b3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-signed/error.md#L70-L104) put $`H=\log_2 d`$ and $`\alpha=(d/H^2)^{1/4}`$. For large $d$ the four intervals have endpoints $`1,\alpha,\alpha^2,\alpha^3,d`$. Use any consistent assignment of common integer boundaries. The three index thresholds are positive count tests. Complement the middle one once and use the two exposed bits to distinguish all four codes. Helper tests in the list use both signs.

The bin approximation $`p(t)=1-T_m(1+(a-t)/b)/T_m(1+a/b)`$ on $`[a,b]`$ has zero constant term and error at most $`1/6`$ in its bin. In the first three bins the degree is $`O(\sqrt\alpha)`$. In the final bin the ratio is $`\alpha H^2`$, so the degree can be $`O(H\sqrt\alpha)`$. There the upper endpoint equals $d$, making the coefficient norm bound $`1+7^m`$ at degree $m$. Thus the full expanded mass $V$ has log at most $`O(H\sqrt\alpha)=o(\log N)`$. Powers of the normalized count are averages of products of genuine witnesses. Attaching every padding bit preserves individual soundness.

The sampled terms lie in $`[-V,V]`$. The stated two-sided concentration bound with tolerance $`1/6`$ and a union bound over $`2^d`$ pair patterns suffice. The helper depends only on this pattern and padding failures kill every term. One fixed sampled list attains total error at most $`1/3`$, mass at most $V$ and support $`O((d+1)V^2+1)`$. No evaluation randomness or separate per-input choice remains.

**Decision.** Every input is essential. The connected output cone needs at least $`N-1`$ binary gates even allowing unary gates. The read-once positive formula attains this. In particular a general translation from cheap positive decisions to cheap signed lists under this helper cap fails for both soundness rules.

## Formal and finite coverage

* The pinned [Descent.lean](https://github.com/amcnamara/research-complexity/blob/e6be46b5c75db6e6a4f58abe0303144f2424d7b3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-signed/Descent.lean) checks abstract rank ordering, the numerical contradiction from the supplied bounds, child selection and induction. Its numerical premise asks for $`3\delta/4`$. For collective cancellation the hand proof uses $`\delta/2`$ and the same strict upper bound. [Tail.lean](https://github.com/amcnamara/research-complexity/blob/e6be46b5c75db6e6a4f58abe0303144f2424d7b3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-signed/Tail.lean) concerns exact evaluation. It supplies no constant-error hypothesis. I reproduced all seven axiom reports.
* [Blocks.lean](Blocks.lean) proves the concrete projection from $`q^3`$ variables to a fixed helper label on nonempty words of length $q$. Each substituted variable is zero or a projection, and every bit occurs. [Cost.lean](Cost.lean) proves the local bound and its aggregation into both prices. In `bothPrices`, choose $`r=(3/4)^{D+1}`$ as a survival bound, independent of the notation for the NOT budget. If $E$ is the actual mass discarded at one restriction, interpolation gives $`1-E\le Q(0)\le(3/2)(1/3+E)`$ even when $E$ is large. These inequalities and the per-column survival estimate are hypotheses of the formal aggregation.
* All Lean runs used 4.19.0 at trust zero. Reported axioms lie in `propext`, `Classical.choice` and `Quot.sound`. Random choices, literal substitution, interpolation weights, the analytic estimates, constructions, gate counting, asymptotics and the connection of the lemmas to lists remain hand arguments.
* Pinned [uniform.py](https://github.com/amcnamara/research-complexity/blob/e6be46b5c75db6e6a4f58abe0303144f2424d7b3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-signed/uniform.py) reproduced 4,590 expectation checks, 7,380 raw columns, 3,003 count evaluations, 700 merged columns over 1,024 patterns, and 564,480 helper tables. [pairs.py](https://github.com/amcnamara/research-complexity/blob/e6be46b5c75db6e6a4f58abe0303144f2424d7b3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-signed/pairs.py) reproduced 8,576 weighted restrictions, 1,981 codes and 18,434 exact graph evaluations in addition to tournament controls.
* [audit.py](audit.py) checks all 81 literal patterns in one group of two pairs, two strict descents with asymmetric helpers, a cancellation example, 861 exact interpolation moments, and 28,380 count and label evaluations. It uses forward differences to obtain the merged coefficient for each subset size independently of expanding ordered products. These finite checks establish no asymptotic bound by themselves.

### Replay

Run from the repository root. The two pinned mathlib files and `Cost.lean` use the sibling checkout from the [parent replay](https://github.com/amcnamara/research-complexity/blob/e6be46b5c75db6e6a4f58abe0303144f2424d7b3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-signed/checks.md#verification). The concrete projection needs only `Std`.

```sh
set -eo pipefail
r=e6be46b5c75db6e6a4f58abe0303144f2424d7b3
p=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-signed
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-signed
for f in pairs.py uniform.py
do
  git show "$r:$p/$f" | python3 -B -
done
python3 -B "$d/audit.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/Blocks.lean")
(
  base=$PWD
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  for f in Descent.lean Tail.lean
  do
    git -C "$base" show "$r:$p/$f" | lean -t0 -DwarningAsError=true -j 2 --stdin
  done
  lean -t0 -DwarningAsError=true -j 2 --root="$base/$d" "$base/$d/Cost.lean"
)
```

## Dependencies and next decision

[The prior pair projection](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/projection.md#one-array-of-pairs) already treats the pair target and exact unassisted costs. [The earlier exposed-output comparison](https://github.com/amcnamara/research-complexity/blob/20926929dff9a393ce9ec9da667c78fc191627a7/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-outputs/checks.md) uses tournaments and varies error. The assigned statement holds error fixed and varies the shared inversion budget. Neither earlier result is a premise here.

[Chattopadhyay, Dahiya and Lovett, v1, Theorem 1.8](https://arxiv.org/pdf/2507.13963v1#page=4) compare exact and approximate generalized sparsity and weight on the raw cube. [Liu, v1, Lemmas 3.1 and 3.2](https://arxiv.org/pdf/2608.06256v1#page=7) bound expected monomial weight under restrictions and transfer degree requirements to support. The additional issue here is preserving approximation when the helper can change throughout the restriction. [Špalek, Definition 3](https://arxiv.org/pdf/0803.4516#page=3) uses square nodes in a dual polynomial for OR. The independent calculation supplies the needed constants directly.

I checked lexical and semantic matches for signed subcubes, generalized sparsity and approximate degree, plus references and citations in S2AG CS v2 of 2026-11-10, Crossref-to-arXiv through July 2026 and arXiv through 2026-12-25. Some vectors were stale and the citation data were sparse. I did not reconcile the full [STOC 2026 edition](https://doi.org/10.1145/3798129.3800895) with the available preprint comparisons. Priority is open.

**Decision for reuse.** Reject the general implication from a small positive decision to either cheap signed representation at this cap. To infer a decision lower bound one still needs an extraction that works under every redesign and an obstruction under its actual helper allowance. This review covers just the stated two-bit example under both soundness rules. It assigns no verdict to sharp general tradeoffs, other budgets, tournament variants or local gate extensions.
