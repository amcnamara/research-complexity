# Independent single-hit tests consume pair directions

**AMPLIFY · structural lower bound · author candidate for [faces](../../../../../../OBLIGATIONS.md).** The [cubic decision](../../../../SPRINT.md) remains open. A direct sum holds for a family of tests read through one list of physical rows. It also holds for the dimension of the price space. The second application rules out obtaining the first by simultaneous independent exposures of the target on shared bits.

## Scope and cost

For $`n`$ binary labels let $`C_n`$ be the convex hull of their singles and unordered pair products, with $`D=n(n+1)/2`$. Let $`Q`$ be any nonempty real polytope, $`R=C_n+Q`$. Fix real lifts of these last two bodies with $`a,b`$ inequalities before prices, allowing free equations, affine outputs, unbounded fibers and arbitrary redesign. Use one face and any common affine projection. Exposure at a given price takes the sum of the two exposed faces, since the two support deficits are nonnegative and add. This remains true in a sequence of exposures.

One actual face uses $`p`$ selector bits and $`m=n-p`$ data bits. Minimize the linearization of $`(\sum_j z_j-1)^2`$. At selector $`j`$ keep the point $`c_{j,B}`$ with just that selector and the data in $`B`$ on. Each selector allows its own linear data prices through $`z_j x_i`$. All selectors share the coefficients on $`x_i x_l`$. The question is how many independently chosen tests can be made on this one face. There is no prerequisite that the added face be small.

* If one list of $`a+b`$ physical slack coordinates supplies the tests below on fixed columns, it pays the direct sum (1), even when **every** coordinate is used at **every** label. For $`p=\lfloor n/2\rfloor`$ and full banks, all independent quadratic tie tests require at least $`p\lfloor(m-1)^2/4\rfloor=(1/32+o(1))n^3`$ coordinates. Calibrated tests on pairs alone give $`p\binom m2=(1/16+o(1))n^3`$. This is where a hypothetical $`a+b=o(D^{3/2})`$ would contradict the charge.
* If the proof tries to **expose these patterns on the target itself**, $`D`$ coordinates already supply all the readings. The same inequalities now forbid the premises, for *every* pair. Even a family of size $`2^{\Omega(pm)}`$ fails for proportional $`p,m`$ and growing column cutoff. On the sprint's shorter shared bank, the order obstruction below needs only columns through size three.
* The physical inference needs one fixed vector of slack values per column and linear readings of that vector. The strongest obstruction below, for true target ties, allows arbitrary optimizer changes. The conclusions have different hypotheses. In particular, losing a target tie test through a change of translation is not evidence of a new physical row.

## Direct sum

Let $`j`$ run through $`p`$ labels. Label $`j`$ has $`m`$ bit positions. For all $`|B|\le h`$ fix vectors $`v_{j,B}`$ in a common real vector space, with $`3\le h\le m`$. Let $`\mathcal A`$ be a family of tuples $`(A_1,\ldots,A_p)`$ of subsets. For every tuple take **one** linear functional $`u`$ and arbitrary label constants $`d_j`$. Require the losses $`g_j(B)=d_j+u(v_{j,B})`$ to be nonnegative, strictly positive at disjointness and zero on single hits, meaning $`|B\cap A_j|=1`$ forces zero. No restriction beyond nonnegativity applies at two or more hits. The functional and constants can change with the entire tuple. Suppose the losses on the tested domain are polynomials of degree at most two in the indicators of $`B`$. This always holds for affine readings of fixed affine images of correlation vectors. No uniformity of the disjoint values is required.

Say $`S`$ is shattered if every pattern of memberships on its label-position pairs is the restriction of a tuple in $`\mathcal A`$. At each label with a nonempty trace $`S_j`$, reserve one of these positions as an anchor. Put the others in disjoint groups $`G`$ of size at most $`h`$ within that label. Split each group into two nearly equal parts. Keep all pairs crossing this split. With $`v_{j,il}`$ denoting the column on the indicated two-element set, put

```math
 \Delta_{j,il}=v_{j,il}-v_{j,i}-v_{j,l}+v_{j,\varnothing}.
```

**Claim.** The kept vectors $`\Delta`$ are linearly independent. In particular, writing $`r`$ for the dimension of the span of *all* pair differences,

```math
 r\ \ge\ \sum_{j}\sum_{G\text{ at }j}\left\lfloor |G|^2/4\right\rfloor .
 \qquad (1)
```

No summand dimension or multiplicity has been charged in advance.

**Proof.** Use one row per kept pair $`e`$ at its label. Shatter the pattern selecting every anchor and just the two ends of $`e`$ among all remaining traced bits. Outside the trace accept any completion. Make the matrix $`M`$ of these functionals on all kept differences.

Within a label suppress the index and write the loss as

```math
 g(B)=a_0+\sum_{i\in B}b_i+\sum_{\{i,l\}\subseteq B} c_{il}.
```

Here $`a_0=g(\varnothing)\gt0`$, and $`c_{il}`$ is the entry of the row on that pair difference. At any selected bit $`i`$ the singleton gives $`b_i=-a_0`$. For an unselected bit $`t`$ the single hit at $`\{i,t\}`$ gives $`c_{it}=-b_t`$. For two unselected bits $`s,t`$ evaluate on the anchor alone, with each of them separately, and with both. All four losses vanish, so $`c_{st}=0`$. A selected pair has coefficient at least $`a_0`$ by its two-hit inequality.

Consequently, in the row for $`e`$ all columns off its group vanish. In its group the diagonal $`c=M_{ee}`$ is positive. Apart from the diagonal only edges incident to an end of $`e`$ can contribute. **Each outside bit occurs at most once** among these edges, because the ends lie on opposite sides of the split. Given any subset $`J`$ of the off-diagonal columns, take $`T`$ to be those outside bits on the incident edges in $`J`$. Then $`|T|\le h-2`$. At the active label the two tests give

```math
 \begin{aligned}
 0 &\lt g(T)=a_0-\sum_{f\in J}M_{ef},\\[0pt]
 0 &\le g(e\cup T)=c-a_0+\sum_{f\in J}M_{ef}.
 \end{aligned} \qquad (2)
```

Indeed, each $`t\in T`$ contributes $`b_t`$ at disjointness and $`b_t-2b_t`$ in the second test. Use the first line on the positive entries and the second on the negative entries. This gives $`\sum_{f\ne e}|M_{ef}|\lt c`$. A nonzero kernel vector is impossible by taking the row of a coordinate of largest absolute value. Thus the matrix has full rank, proving (1).

**Calibrated variant with arbitrary columns.** Drop the degree hypothesis and take $`h\ge2`$. At each label and tuple let the disjoint value be $`d`$ and the single-hit value $`s`$. Require $`t-2s+d\gt0`$ for every double-hit pair value $`t`$ there. This condition is invariant under additive shifts and positive scaling, and holds for the squared single-hit loss. For a shifted partial table with unspecified double hits it must be checked. No anchors or splits are necessary. Select just the endpoints of one pair on the entire trace. The second differences are zero for every other pair and positive for that pair. Hence

```math
 r\ge\sum_j\binom{|S_j|}{2}. \qquad (3)
```

For all independent **nonempty** choices the full-bank counts at the start still apply. In (1) use an anchor selected at every label and vary all other bits freely. In (3) use a singleton at every inactive label alongside the active pair. Each inactive pair still has at most one hit.

In particular a common row shift alone cannot evade (3). If the disjoint and single-hit values are $`1+\delta,\delta`$ and double hits are only known to be nonnegative, the argument works for $`\delta\lt1`$. At $`\delta=1`$ a zero double hit need not give a positive difference.

## How much independence is lost

Let $`d_*`$ be the maximum shattered size. Taking as many full groups as possible in (1) gives

```math
 d_*\le 2p+2\sqrt{pr}+16r/h . \qquad (4)
```

Indeed, after removing anchors, a label with $`s\lt h`$ bits contributes at least $`(s-1)_+^2/4`$, so their total size is at most $`p+2\sqrt{pr}`$ by Cauchy–Schwarz. For $`s\ge h`$ there are at least $`s/(2h)`$ full groups, each paying at least $`h^2/8`$. Add at most $`p`$ anchors. Under (3) the corresponding bound is $`p+\sqrt{2pr}`$.

The number of tuples is at most $`\sum_{i=0}^{d_*}\binom{pm}{i}`$ by Sauer–Shelah. To recall the proof, split a family by a last bit and remove that bit. The sum of the sizes of the resulting union and intersection equals the original size. The union has shattering dimension at most $`d_*`$, and any set shattered by the intersection extends by the last bit. Induction with Pascal's identity gives the bound, starting with the empty family or no bits. Thus $`d_*=o(pm)`$ gives $`|\mathcal A|\le 2^{o(pm)}`$ by the binomial bound $`(e pm/d_*)^{d_*}`$ for $`1\le d_*\le pm/2`$.

For $`p,m=\Theta(n)`$, $`r\le D`$ and any $`h\to\infty`$ this rules out even a positive exponential rate of joint choices. A menu of $`2^{o(pm)}`$ separately chosen systems of columns, faces, projections and label encodings with the same parameters also fails by a union bound. No inequality is charged merely for changing menus. If the readings are instead on arbitrary physical coordinates with $`r\le a+b=o(n^3)`$, the same conclusion follows at $`h=\Theta(m)`$, or at $`h\ge2`$ under (3).

## Actual shared labels

Use the same physical data bank for every selector, allowing any fixed permutations and complements at each label, and any fixed values off the bank. At a common price the absolute quadratic coefficients on the physical pairs are shared, since complementing a bit only reverses the sign of its mixed coefficients. Positive rescaling of an entire loss preserves their order. The next test concerns the uncalibrated losses of (1).

If $`|A_j|\ge2`$, **the pairs inside $`A_j`$ form a strict upper level set** of these magnitudes after returning to physical coordinates. Indeed, for any inside pair with coefficient $`c`$ and outside bit with linear coefficient $`b_t`$, use

```math
 a_0\gt0,\qquad a_0+b_t\gt0,\qquad c\ge a_0,\qquad
 c-a_0-b_t\ge0.
```

The last test uses the inside pair and that bit. Hence $`c\gt |b_t|`$. All crossing coefficients have magnitude $`|b_t|`$ for their respective outside bits, and all outside pairs vanish. This uses only columns through size three.

Two strict upper level sets on one ordering are nested, since incomparable sets would order two edges in opposite ways. A set of size at least two is recovered from its inside pairs. Thus the physical selected sets of size at least two form a chain. If the larger had two new bits, their pair would be positive in magnitude for it and zero for the smaller one. The chain therefore has **at most two distinct sets, differing by at most one bit**. This applies directly with $`m=4k`$ and $`h=k`$ in the sprint when $`k\ge3`$. Under (3), every nonempty set of inside pairs coincides, since exactly those pairs have nonzero differences.

For different, partly overlapping physical banks the ordering argument applies to their common edges. There is also an exact label budget. In any shattered trace remove one anchor per nonempty label. A physical pair on the remaining trace at one label cannot occur on the remaining trace at a different label. Select just that first pair and all anchors. The second label would require zero on the same coefficient, regardless of bit complements. If $`L`$ physical bits are used for data in total, this proves

```math
 \sum_j\binom{(|S_j|-1)_+}{2}\le\binom L2 .
```

For the ordinary unmixed one-hot encoding using $`p`$ separate selectors, $`L\le n-p`$. This last pair count is specific to coordinate banks, while (1) allows arbitrary affine images of correlation vectors.

## What the lifts pay

For the target obstruction, each prescribed column is a target point on the chosen face. If a common price is required to expose the single-hit columns and exclude the disjoint ones **on the target**, the losses satisfy the sign hypotheses. The degree premise holds on the one-hot face above and on fixed affine encodings of the correlation vectors. For arbitrary encodings, (3) instead needs the calibrated values. This can equivalently be tested by membership of a translate in the sum face. For any point $`x`$ of the first summand,

```math
 x\in F_C(w)\quad\Longleftrightarrow\quad
 (x+Q)\cap F_{C+Q}(w)\ne\varnothing .
```

Here $`F`$ denotes maximizers and $`Q`$ can already be an exposed face of the original addition. This follows by adding the two nonnegative deficits, using a maximizer of $`Q`$ for the forward direction. The optimizer need not be fixed across prices or columns. Taking further faces or a common projection preserves the argument. Any proposed price can be pulled back to the original $`D`$ coordinates. The selector construction above is one such choice. Neither padding to $`(Q+R,2R)`$ nor replacing either lift changes this obstruction.

For the physical charge one may instead take $`v_{j,B}`$ to be concatenated slack vectors on **chosen** preimages in the two lifts, fixed across the tests. Their span has dimension at most $`a+b`$. Reading with one linear functional per tuple includes signed coefficients, arbitrary reuse, and disjoint blocks for the two sides. These rank bounds count each coordinate just once. A bounded affine output on a lift factors affinely through its inequality slacks. Indeed a direction preserving the equations and all slacks can be followed both ways indefinitely, so boundedness kills its image. No boundedness of the fibers is used.

There is a stricter limit for *complete* price readings. If the tuple functional only reads the two output points on fixed columns, it already factors through at most $`2D`$ coordinates, even if their encodings are arbitrary. This forbids a large calibrated family by (3). If one uses the same translation in both terms of a difference, the output difference can be read in $`D`$ coordinates. If translations vary with the row and the disjoint loss can come solely from the negative summand, neither target exclusion nor a fixed column follows. The proof cannot identify that loss with a physical charge.

The [overlapping deletions](https://github.com/amcnamara/research-complexity/blob/da4b188c5d52262e3e7399b5fb25710026ada755/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/overlapping-bases/common.md) illustrate the difference. A shared block can survive many deletions. The tag prices change which blocks survive and leave all entries in a surviving block free. This gives no independent switches of the same inside pair. The [paired-column example](https://github.com/amcnamara/research-complexity/blob/102b0e243cdecb9628ce77ceb4baa7d0a79a1776/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/result.md) also separates local mixed spans from their joint dimension. Here the common test matrix supplies the missing independence when the hypotheses hold. The [mixed-face review](https://github.com/amcnamara/research-complexity/blob/6dd708330572f4ef982f24e467cb1251dfa4b244/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-sharp/review.md) allows independent *linear* private choices and a shared mixed reading, which does not require independent pair switches. The [padding argument](https://github.com/amcnamara/research-complexity/blob/9a6915411e271543cc4797fdfd0969ec83aba1d9/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) explains why requiring a small added face would lose generality.

**First missing implication.** A structural proof via (1) or (3) would have to force genuinely separate readings in the extra coordinates of arbitrary lifts, or exploit dependence between selector tests. The existence of the simultaneous target prices needed by the direct application is refuted. This leaves the unrestricted lower bound open.

## Comparisons and coverage

[Braun, Fiorini, Pokutta and Steurer, v3 of 16 May 2014, Theorem 5 and the following correlation example](https://arxiv.org/pdf/1204.0957v3#page=16) bound nonnegative rank for a shifted partial table. The [grouped review](https://github.com/amcnamara/research-complexity/blob/b68593cc3391d01059190648b0045c729fdae37e/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) needs common columns within groups. Here the issue is the ordinary rank needed for simultaneous choices across labels, including nonuniform disjoint losses under the quadratic hypothesis. [Tiwary, Weltge and Zenklusen, v1 of 7 February 2017, Theorem 1](https://arxiv.org/pdf/1702.01959#page=1) prove extension complexity additivity for a Cartesian product with a pyramid. There is no Cartesian product premise or additivity theorem invoked here.

Search covered the shared programs and historical indexes, semantic paper records and academic graph under direct sum, overlapping faces, Cayley embeddings, Cartesian products and rank of unique-disjointness completions, with external primary text checks. The local history graph reported staleness. Citation and reference checks used `1702.01959` and [its DOI](https://doi.org/10.1016/j.ipl.2017.07.011), `1204.0957` and [its DOI](https://doi.org/10.1287/moor.2014.0694). Local coverage included arXiv 316 with updates through 29 December 2026, S2AG CS v2 of 10 November 2026 and July 2026 Crossref links. Some reference lists were empty. Other editions and later corrections remain unresolved. No priority or independent review is claimed.

[Charge.lean](Charge.lean) checks the outside and crossing identities, calibrated differences, strict dominance from (2), the rank charge for an arbitrary common matrix product, the magnitude comparison and nesting of strict level sets. All seven declarations report only `propext`, `Classical.choice` and `Quot.sound` as axioms (Lean 4.19.0). The choice of columns, trace and edge sets, geometric reductions, derivation of the subset tests, entropy estimates and asymptotics are hand arguments.

[Exact replay](check.py) uses 24 kept pairs in three labels with two groups each. It checks 660 admissible integral rows, including 630 with nonconstant disjoint losses, and 5,280 subset tests after ignoring off-group zeros. It also tests 59,049 assignments of three possible magnitudes on five positions, including 55 with two admissible masks under the necessary order and zero conditions. These are finite checks only.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-amplify
python3 -B "$t/check.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Charge.lean"
)
node graph/github_math.cjs "$t/independence.md"
node --test graph/test_markdown_math.cjs
```
