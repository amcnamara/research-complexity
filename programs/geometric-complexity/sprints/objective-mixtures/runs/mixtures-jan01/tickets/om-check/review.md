# Both width products hold for the numerical mixture table

[Statement](../../../../SPRINT.md#first-independent-review) · [Pinned historical proof, (4)](https://github.com/amcnamara/research-complexity/blob/37eca07c921aacacf8b7458c253a48b0ae2c019b/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-cuts.md#L50-L56) · [Selection check](selection.md)

| Claim for $`b\lt 2^{\delta n}`$ | Independent verdict |
|---|---|
| (i) $`b\,w(L_+)\ge cD^2`$ | **Confirmed.** One selection suffices. The offset cancels at one fixed column even if it later loses. |
| (ii) $`a\,w(L_-)\ge cD^2`$ | **Confirmed.** Two selections suffice. There is no cap on $a$. |

Both hold for all sufficiently large $n$. For example take $`\delta=c=2^{-120}`$. This review of the historical source linked through `om-split` covers the two stated implications only. It gives no verdict on that ticket's current work or the sprint's model transfers. The file at `37eca07c921aacacf8b7458c253a48b0ae2c019b` had SHA-256 `4a07e415e4ecf57ef0384291c39f7523380a60909030cd5bdb768b0e182a9175`.

I had no prior exposure to the proof or result. Before opening the proof I recorded a test involving independently switching pairs, additional null directions, a full-support mixture, the sum of cut dimensions and the uncapped side. Full support on the entire simplex works for width zero. For general cuts it would destroy the required target zeros. I instead use full relative support on selected tight tests. The proof below uses the source's sparse checks and rank argument, with fixed fillers, smaller ranks, a direct second test on finite columns and a separate argument for zero width.

## Scope and the common-column test

Use $`D=n(n+1)/2`$, $`r=\lfloor n/12\rfloor`$, $`k=3r`$. On every distribution $`\lambda`$ on $r$-sets in $`[k]`$ let $`G_\lambda(V)=\mathbb E_\lambda g(\lvert A\cap V\rvert)`$, $`g(j)=(j-1)(j-2)/2`$. Use the exact nonnegative real factorizations of $`G_\lambda(V)+T_\lambda(z)`$ and $`T_\lambda(z)`$ of lengths $b,a$ for **all** words and all columns of the same finite nonempty $Z$. The minimum offset is always zero. The fixed column differences belong to the respective spaces. On each space the row pairing is affine on mixtures and quadratic or lower on pure masks, as are all offset differences. Individual row coefficients are unrestricted subject to these assumptions. No smoothness, bit-cost, sampling or approximation premise is used.

If one $z$ minimizes over a family of rows indexed by $`B\subseteq[s]`$ with fixed words indexed by $`Y\subseteq[s]`$ and losses $`\rho g(\lvert B\cap Y\rvert)`$ for $`\rho\gt0`$, then $`b\ge(3/2)^s`$. Each positive factor's support rectangle avoids singleton hits. Its disjoint pairs number at most $`2^s`$, and all $`3^s`$ must be covered. To see the bound, project disjoint entries by deleting the last position, splitting into classes $`D_{00},D_{10},D_{01}`$. The last two projections are disjoint since crossing their lifts would give one hit. The two unions of $`D_{00}`$ with the other classes each come from fixing one side's final bit zero and projecting, still avoiding one hit. Their sizes sum to at least the old count. Induct from one entry on zero positions. This is the [Kaibel–Weltge counting argument](https://arxiv.org/pdf/1307.3543v6#page=3), Theorem 1, also used in [the earlier check](https://github.com/amcnamara/research-complexity/blob/495474b10c2286363154359abe58c33057adac47/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-check-target/review.md). Extra zeros at two hits cause no problem.

## Width zero and reducing the budget

For either side write $N$ for its length. If the width is zero, every leaf cut has zero charge, hence projection to each individual coordinate preserves $L$. This also holds for zero or one coordinate. Thus $L$ is a coordinate space. Every varying column coordinate belongs to it in the sense that its unit vector is present, so the associated row coefficient is affine.

The other coordinates have a common nonnegative contribution independent of column. This contribution vanishes at each pure row. Indeed, choose a minimizing $z$ there and on the positive side a word hitting the pure mask once. At the uniform mixture fix a minimizing $`z_*`$ and on the positive side an arbitrary word. The contribution of the varying coordinates equals the average of the **entire** pure entries for this fixed column. The remaining contribution is nonnegative. Subtract the averaged target term, which is zero on the negative side by convention. This yields

```math
 0=T_{\mathrm{unif}}(z_*)\ge\mathbb E_A T_{\delta_A}(z_*)\ge0.
```

Thus $`z_*`$ minimizes at every pure row. Shatter $r$ positions by padding each subset to size $r$ away from the words. The common-column test gives $`b\ge(3/2)^r`$, impossible. This deals even with an arbitrarily large coordinate space containing null or unused directions.

Hence width is a positive integer. A side with $`N\gt D^2`$ already satisfies its conclusion. On either remaining side $`N\le D^2\le r^5`$ eventually. We never need a bound on the size of the other side for this reduction.

## Tree cuts and the first selection

For a partition $`\mathcal B`$ put $`\kappa(L)=\dim L-\sum_{J\in\mathcal B}\dim L_J`$. A restriction to any support $I$ can only decrease this charge. The map of quotients induced by inclusion is injective, because a sum of disjointly supported parts vanishing outside $I$ vanishes there separately. This applies to each binary split too.

Take a minimizing tree and put $`H=\lfloor r^2/8\rfloor`$. Root at a subdivided edge. While the remainder exceeds $H$, detach a deepest subtree with more than $`H/2`$ remaining leaves. Each child has at most $`H/2`$ remaining leaves, so the detached part has at most $H$. The cut count is at most $`2N/H`$. Each increment of the partition charge is the charge of the original edge split restricted to the current remainder. Thus the final nonempty parts have size at most $H$ and

```math
 \kappa(L)\le (2N/H)w(L).
```

There is no cut for $`N\le H`$. This is the grouping of [PAIR, Section 5](https://github.com/amcnamara/research-complexity/blob/d5fa0be8e661e9f8bea3fe5cf2e67dda1f708e2c/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair/partition.md#5-from-physical-groups-to-a-width-product).

For each part $J$ prescribe the space of pure readings of vectors in $`L_J`$. Its dimension is at most $`\lvert J\rvert`$ regardless of any kernel. Apply the [fixed-filler selection](selection.md#a-sufficient-selection-statement) to this list, obtaining tight tests $`\mathcal T`$, words $`V_Y`$, and endpoints $`w_B`$ on $`t=\lfloor r/2^{40}\rfloor`$ bits. Choose a strictly positive combination $`\lambda_0`$ of the tight tests with weights summing to one, avoiding every equality of offset columns that does not hold identically on this simplex of weights. Finitely many proper affine hyperplanes cannot cover its relative interior. The minimizing set $`Z_0`$ is therefore locally constant in those weights, even if some columns agree throughout.

Let $I$ consist of the coordinates positive somewhere on columns $`f(V_Y,z)`$ with $`z\in Z_0`$, or $`j(z)`$ for these $z$ on the negative side. Every such column is zero in value throughout this neighborhood. By nonnegativity every row coefficient indexed by $I$ vanishes there. For $`v\in L_I`$ the **pairing** is affine, so it vanishes at every tight test. We do not infer that each row coefficient does so or that the same columns minimize there.

Take one sufficiently small $`0\lt\epsilon\lt1`$ and set $`\lambda'_B=(1-\epsilon)\lambda_0+\epsilon w_B`$. Every outside column keeps a strict gap to a fixed member of $`Z_0`$ by finiteness and affinity, also on the whole new convex hull. The loss on the chosen words is $`\epsilon g(\lvert B\cap Y\rvert)`$. Write $P$ for the linear map sending $`v\in L_I`$ to its vector of pairings on these rows. All outputs are quadratic in $B$. Every vector also supported on one part has zero output by selection. Consequently

```math
 \mathrm{rank}\,P\le\kappa(L_I)\le\kappa(L).
```

Additional null directions pose no problem. First prescribe the readings of the full spaces on each part, then apply the implication to the smaller supports chosen after the tests.

## (i) Positive side

Fix any $`z\in Z_0`$. Subtract $`f(V_\varnothing,z)`$ from $`f(V_Y,z)`$. These differences are in $`L_I`$, and their readings are $`\epsilon(g(\lvert B\cap Y\rvert)-1)`$. A singleton trace supplies a nonzero multiple of a single bit. A doubleton minus both singleton readings supplies the corresponding pair product times $`\epsilon`$. On the whole subset cube these are independent by evaluation at singletons and doubletons. Therefore

```math
 b\,w(L_+)\ge Ht(t+1)/4.
```

The offset cancels even at new rows where this particular $z$ loses.

## (ii) Negative side

Put $`r'=\lfloor t/3\rfloor`$, $`H'=\lfloor (r')^2/8\rfloor`$. Assume $`\kappa(L_-)\le H'`$. Keep $B$ of size $`r'`$ in the first $`3r'`$ positions and every mixture of those rows. The traces are zero outside these positions. On this new slice all functions

```math
 B\longmapsto T_{\lambda'_B}(z)-T_{\lambda'_B}(z'),\qquad z,z'\in Z_0,
```

belong to a **single** quadratic space of dimension at most $`H'`$, the restriction of the image of $P$. This includes any constant terms. It uses the same fixed $j$ on the tied columns. All other columns remain excluded.

Apply selection at $`r'`$ to this one space. Choose a generic positive combination of its tight tests as before. Fix a minimizing column there. Every tied difference from it vanishes on each of these tight tests, hence at every second endpoint. All strictly losing columns keep a strict gap for one common sufficiently small step $`\epsilon'\gt0`$ to those endpoints. This uses only affine differences on actual mixtures and the zero minimum. Thus the chosen column minimizes on the entire second test cube. The words are first-stage words with the second-stage traces as their labels, fixed for all rows. Their losses are exactly $`\epsilon\epsilon' g(\lvert B'\cap Y'\rvert)`$ on $`s=\lfloor r'/2^{40}\rfloor`$ bits by linearity of target loss. We get $`b\ge(3/2)^s`$, impossible since $`s/n\to1/(36\cdot 2^{80})`$.

This proves $`a\,w(L_-)\gt HH'/2`$ in the remaining size range. Both product bounds suffice since $`HH'/(2D^2)\to1/(32\cdot9\cdot12^4\cdot2^{80})`$ and the positive lower bound is larger. The contradiction uses only the limit on $b$.

## Checking the original parameters

I also checked both uses of the [historical selection](selection.md#audit-of-the-stronger-selection-used-in-the-pin) without the fixed-filler simplification. Here revert to the pin's notation. Choose a linear representative of the quadratic readings on the slice by lifting a basis. For parts of size at most $`\lfloor k^2/8\rfloor`$ the codimension in pair coefficients is at least $`k^2/32`$. Thus $`L\ge\lfloor k/128\rfloor`$ suffices for $`t=\lfloor k/2^{52}\rfloor`$ and $`\log_2(2M)\le k/2^{52}`$. The resulting implication holds on all supported vectors as required by (5).

For the negative restriction in the pin let $`r_0`$ be the rank on tied differences after dropping constants, $`u=3\lfloor t/3\rfloor`$, $`s=1+\lfloor\log_{3/2} b\rfloor`$. The **pair** coefficients on the first $u$ positions have dimension at most $`r_0`$ because the expansion is first taken on the whole cube. Keep constants for all winner comparisons. If $`\binom u2-r_0\ge4u\,2^{40}(s+1)`$, the one-space condition holds even after flooring. Apply the linear implication directly to those differences, then use the same finite-column tie argument as above. Equivalently, taking the coefficient hull preserves the comparisons since its generators include their constant coordinates. The contradiction is $`b\ge(3/2)^s`$. As $`t(t+1)/2-\binom u2\le3t`$, the loss term in (3) follows. With the displayed small $`\delta`$ the remaining rank is at least $`t(t+1)/4`$ eventually, and one partition on a side of length at most $`2^{\delta n}`$ fits the list budget. Larger lengths are covered by positive integral width. No unresolved selection hypothesis remains for (4).

## Stress tests and verification boundary

A width-one control uses affine preferences $`h_i`$ with quadratic pure values and all binary choices $z$. Use $`(1-z_i,z_i)`$ with coefficients $`((h_i)_+,(-h_i)_+)`$ per pair. The difference space splits into the pair lines, with leaf charge one. At a tie the absolute coefficients need not be affine. For any fixed polynomial number of pairs, list each preference line separately. The exponential tail in the selection proof still beats the list size. At the generic tight mixture each preference is either strict or zero on all tight tests. In the latter case selection kills it on the endpoints. The same optimizer therefore works after a small step.

Reversing the order fails. After seeing two trace words choose their loss difference as a preference. It vanishes on all tight tests but can take opposite signs at singleton endpoints. [The rational fixture](stress.py) gets incompatible second-bit winners in this example. It also checks 944 tight masks with repeated occurrences, 10 core column equations and 171 pairs of copies by exact linear elimination on padded coefficients. All 10 equations fail the span test when ordinal masks are removed. The asymptotic sampling probability is checked by hand.

[Contacts.lean](Contacts.lean) proves preservation of all minimizing ties at one common positive step given endpoint flatness and affine differences, and the weighted argument for zero width given the split into affine and constant-coordinate contributions. Lean 4.19.0 at trust zero reported only `propext`, `Classical.choice` and `Quot.sound` for both. Replay from the root with

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check
python3 -B "$d/stress.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Contacts.lean"
)
```

I replayed `mixed_cuts.py --lean`, `mixed_faces.py` and `MixedFaces.lean` matching the historical revision, including the imported `Crossing.lean` at `e3d4680005456b29e9ae5a303443d2be76fe344a`. All passed with only the same standard axioms in the printed declarations. The selection, dimension arguments, application of the formal lemmas and asymptotics are hand proofs.

## Comparison and remaining decision

[PAIR](https://github.com/amcnamara/research-complexity/blob/d5fa0be8e661e9f8bea3fe5cf2e67dda1f708e2c/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair/result.md) treated polynomial-size physical pairs and a weaker exponential rate under a polynomial negative budget. [Kashyap, equations (23)–(24)](https://arxiv.org/pdf/0711.1383v1#page=18) gives the underlying cut parameter for codes. [Kaibel and Weltge, v6](https://arxiv.org/abs/1307.3543v6) supply the rectangle estimate. Neither input by itself controls a moving offset. This review verifies the passage to the numerical table with all mixtures, arbitrary admissible containing spaces and uncapped $a$.

I checked the programs index for branchwidth and the paper index with semantic expansion for extension complexity and branchwidth. The offline academic graph included arXiv 316 with updates through 29 December 2026, S2AG CS v2 of 10 November 2026, July 2026 Crossref matches and selected OpenAlex updates of 30 December. I searched titles and inspected citation and reference matches under both arXiv IDs and the publication DOIs [10.1007/s00454-014-9655-9](https://doi.org/10.1007/s00454-014-9655-9) and [10.1109/TIT.2009.2023718](https://doi.org/10.1109/TIT.2009.2023718). I used the preprint statements, without comparing every journal revision. Coverage of references and recent citations is partial. Priority remains open.

The open decision is whether large cut dimensions can be sustained by the same inexpensive inequalities across different mixtures. The two products permit large widths at low total cost. Adding charges from several cuts still needs a proof limiting reuse. No unrestricted size improvement or class conclusion follows.
