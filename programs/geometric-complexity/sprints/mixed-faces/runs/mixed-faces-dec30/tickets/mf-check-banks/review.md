# The cost of preserving all mixed winners

**Confirmed for one block.** For integers $`p\ge1`$, $`m\ge128`$, a single outer polytope preserving all the specified minimizing faces forces

```math
 b \gt pT,\qquad T=\frac{m^{3/2}}{1024\sqrt{\ell}},\qquad
 \ell=\log_2(2b+2).
```

Here $b$ counts inequalities in any real polyhedron mapping affinely onto the outer polytope. Equations are free. Fibers may contain lines. The balanced consequence is $`\Omega(D^{5/4}/\sqrt{\log D})`$ with the stated full correlation dimension parameter $D$.

This is the independent CHECK linked to `mf-intersect` for [two banks, sections 1–4](https://github.com/amcnamara/research-complexity/blob/8e7b3be30e7f21f022d82383f89a891b633d44c5/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md) at `8e7b3be30e7f21f022d82383f89a891b633d44c5`, restricted to the outer claim. I had no prior exposure to the argument. I froze the shared-matrix test, tight-row span question and reuse challenge before the brief, sources and search. The proof below uses the source's sparse intersection idea after disclosure. It replaces the prefix argument by a single maximizing test, uses feasible motions in place of duality and eliminates the correction space at the label under examination.

## A false winner despite exact projections

Write $`Z_{ac}`$ for the displayed product $`X_aY_c`$. The other coordinates are the singles, distinct selector pairs and all selector-bank products of binary words $`(s,X,Y)`$ of lengths $`p,m,m`$. Each label independently chooses a side $`B_j\in\{X,Y\}`$ and an $m$-bit word $`q_j`$. On binary atoms the loss is $`(\sum_j s_j-1)^2`$ plus the sum of Hamming distances to the prescribed banks at active labels. Expand this loss using $`s_j^2=s_j`$ to get the affine test. Its minimum on $P$ is zero. At each label $j$ the winners have $`s=e_j`$ and the chosen bank $`B_j=q_j`$, with every opposite word allowed. Their convex hull is the minimizing face of the binary hull $P$, assumed also to be the entire minimizing face of the same $`K\supseteq P`$ at every test. In particular, on the face,

```math
 A_{ac}= Z_{ac}
 -\sum_{j:B_j=X}q_{ja}(s_jY_c)
 -\sum_{j:B_j=Y}q_{jc}(s_jX_a)=0.
```

Consider imposing both exact projections of $P$, one dropping $Z$, the other retaining only $`(X,Y,Z)`$. They share the bank singles. Their joint constraints contain $P$ and give every prescribed minimum, since the loss ignores $Z$. On a pure winning label the chosen bank is deterministic in either projection, so the products are forced correctly.

Take two labels fixing respectively $`X=0^m`$ and $`Y=1^m`$. The uniform average of all winners gives every $X$ bit mean $`1/4`$, every $Y$ bit mean $`3/4`$ and every $`s_2 X_a`$ mean $`1/4`$. Keep its entire first projection. For the second use $`(1^m,0^m)`$ with probability $`1/4`$ and $`(0^m,1^m)`$ otherwise. The singles agree, but now every $`Z_{ac}=0`$ and every $`A_{ac}=-1/4`$. This defeats sharing through the singles alone, even at a relative interior mixture. It leaves room for stronger coupling. For example, the [paired candidate, equation (2)](https://github.com/amcnamara/research-complexity/blob/8d6aef0cda9519b38b63a5a01118a93526c5f044/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-red/paired.md) includes a bound from the second label alone, $`Z_{ac}\ge 1/4+1/2-1/2`$ here. That comparison carries no verdict on the construction.

## A charge that cannot count one inequality twice

Choose one lift point above each binary atom $`(e_j,x,y)`$ and use that same point across all tests. Let $`z_i(j,x,y)`$ be its slack in inequality $i$. For choice $q$ (a side and a word) let $`H_j(q)`$ consist of all rows positive somewhere on that label's winning atoms. At a list of choices $f$ set

```math
 O_j=\bigcup_{k\ne j}H_k(f_k),\qquad
 C_j(q)=H_j(q)\setminus O_j.
```

Choose $f$ maximizing the size of the union over all labels. Changing only label $j$ to $q$ gives union size $`|O_j|+|C_j(q)|`$. Thus $`|C_j(f_j)|`$ is at least the cost of every replacement at that label. The sets $`C_j(f_j)`$ are pairwise disjoint, even if an inequality is positive at every label. It suffices to show that with the other labels fixed arbitrarily, some replacement costs strictly more than $T$. This includes $`p=1`$, with $`O_j=\varnothing`$.

### One simultaneous reading for all pairs

For this step fix label $j$ to **the zero word on the left**, keeping the other choices. This test need not maximize anything. Take the average of all chosen preimages of its winning atoms. In the solution space of the free equations translate this average to the origin. Each slack has the form $`a_i+r_i(v)`$ with $`a_i\ge0`$ and $`r_i`$ linear. The rows with $`a_i=0`$ vanish at every selected winning preimage by nonnegativity. In particular none belongs to $`O_j`$.

For any direction killing all these tight rows, sufficiently small steps of both signs are feasible by finiteness of the remaining inequalities. Minimality forces the loss to be constant on the segment. By whole-face equality, every $`A_{ac}`$ vanishes along it. Hence the pulled-back linear part of each reading kills the common kernel and lies in the span of the tight rows. Its constant part is zero. This argument requires neither a bounded fiber nor tightness everywhere on the lifted face.

At selector $j$ the two correction sums vanish on **every** atom of this label, including losers. Collecting all coefficients gives fixed matrices $`v_i`$ with

```math
 xy^\top=\sum_{i:a_i=0}z_i(j,x,y)v_i
 \quad\text{for every }x,y\in\{0,1\}^m .
```

Set unused matrices to zero. Write $`S_x=C_j((X,x))`$ and $`R_y=C_j((Y,y))`$. Any row contributing at this pair lies in $`S_x\cap R_y`$, since the same chosen atom wins at both proposed replacements and the row escaped $`O_j`$. The matrices were fixed before varying the pair. The replacements need no common price.

### The two sides cannot both be cheap

Suppose all proposed replacements cost at most $T$. Draw independent uniform binary words $x,y$. For each row put $`\alpha_i=\Pr(i\in S_x)`$, $`\beta_i=\Pr(i\in R_y)`$. Each family sums to at most $T$. Let $`u=m^2/8`$ and $`H=\{i:u\alpha_i\gt T\}`$. Then $`|H|\le u`$, and for $`N=|(S_x\cap R_y)\setminus H|`$,

```math
 u\,\mathbb E N=\sum_{i\notin H}u\alpha_i\beta_i
 \le T\sum_i\beta_i\le T^2,\qquad
 \mathbb E N\le \frac{m}{2^{17}\ell}.
```

With $`h=\lfloor m/(8\ell)\rfloor`$ we have $`\Pr(N\gt h)\le\mathbb E N/(h+1)\lt 1/2`$, even when $h=0$. Therefore more than half the pairs have product in a union of at most $`(b+1)^h`$ linear spaces. Each is spanned by the matrices in $H$ and at most $h$ others, encoded by a padded list of row indices. Its dimension is at most $`u+h\le m^2/4`$.

To check this cover, take any affine space of dimension at most $`m^2/4`$. For each left word $x$, group the right words whose product with $x$ lies in the space. A group of more than $`2^{m/2}`$ words has differences spanning more than $`m/2`$ dimensions, since an affine flat of dimension $d$ injects into $d$ pivot coordinates. For linearly independent such left words, the corresponding matrix difference spaces add directly by applying dual functionals on the left. Their total dimension is at most $`m^2/4`$. Thus the left words with such large groups span at most $`m/2`$ dimensions and number at most $`2^{m/2}`$. This count includes the possible zero left word. Counting all right words at exceptional left words and at most $`2^{m/2}`$ elsewhere bounds the probability by $`2^{1-m/2}`$.

Consequently the entire union has probability at most

```math
 (b+1)^h\,2^{1-m/2}\le 2^{1-3m/8}\lt 1/2.
```

This contradicts the cover. Every label therefore has a replacement costing more than $T$. The maximizing list realizes those strict lower bounds simultaneously on disjoint sets, proving $`b\gt pT`$.

## Checks against the pinned argument

* **Section 2.** For the outer case both signs of each small price perturbation preserve the face because the projected polytope has finitely many vertices and the reading vanishes on the face. The lifted optima are attained at preimages and finite. Optimal nonnegative slack multipliers vanish on rows positive at any winning preimage. Subtraction gives the stated common signed coefficients. The motion proof above bypasses these multipliers.
* **Sections 3–4, one block.** The preceding affine-space count implies the source's weaker $`2^{-m/5}`$ bound. Its prefix can be completed once for all proposals because the chosen columns are fixed. For nonempty cheap sets the two independently conditioned words still give a product distribution on their rectangle. After deleting the $`s=\lfloor m^2/16\rfloor`$ most frequent left rows, or all if fewer, the residual mean is at most $`T^2/(s+1)\lt m/(65536\ell)`$. Thus at least half the rectangle needs at most $`h_0=\lfloor m/(64\ell)\rfloor`$ additional rows. Here $`2m+s+h_0\le m^2/8`$, allowing the correction space. Measuring the resulting union under the **unconditional** law gives rectangle density at most $`2^{1+m/64-m/5}\le 2^{-m/8}`$. Both cheap sets cannot be full. A row charged by a prefix is removed for good. I found no failed premise in the scoped proof.

## Balanced consequence and boundary

For $p=m$ the parameter is $`D=3m(3m+1)/2\le6m^2`$. If $`b\ge m^3`$, the desired order already holds. Otherwise integrality gives $`2b+2\le2m^3\le m^4`$, so

```math
 b\gt \frac{m^{5/2}}{2048\sqrt{\log_2 m}}
 \ge \frac{D^{5/4}}{2048\cdot 6^{5/4}\sqrt{\log_2 D}} .
```

This uses $D$ as a scale, without restoring either bank's internal products. No norm bound, degree assumption or symmetry is needed. The conclusion concerns the `faces` obligation for one outer body. If an added summand changes its optimizer with the test, a fixed point above an original atom need no longer project to a winning sum on each proposed fiber. The shared supports in the replacement comparison then need a new justification. The review excludes that transfer, the upper construction, multiple blocks, signed circuits and subsequent work on the linked ticket.

## Coverage and attribution

[Exclusive.lean](Exclusive.lean) verifies `tight_span` on a translated equation space given nonnegative loss and vanishing readings at its zeros, and `exclusive_charge` given the local replacement bound. [Overlap.lean](Overlap.lean) verifies `small_tail`, the unnormalized double count and deletion estimate for two finite families with a common cap. Divide by the square of the number of words to obtain the expectation inequality. All three report only `propext`, `Classical.choice` and `Quot.sound`. The geometric instantiation, affine-space counting, probability comparison, constants and asymptotic deduction are hand arguments. There is no end-to-end Lean theorem.

[check.py](check.py) independently compares all binary minimizers to the predicted lists for two labels and $`m=1,2,3`$ (336 tests), checks every mixed reading and constructs the false mixtures. These are small controls outside the theorem's range. It also checks 40 exact rounding examples starting at $`m=128`$, including zero list lengths. Replay from the repository root with the pinned Lean 4.19.0 and sibling Mathlib build.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-banks
python3 -B "$d/check.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Exclusive Overlap; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
)
```

**Priority open.** The [earlier endpoint argument, section 1](https://github.com/amcnamara/research-complexity/blob/63303b0d005cf0c4a10ddb36562960cb22c4cfb1/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-180002-bank-rows.md) already subtracts two slack representations. The two-bank argument uses entire intersecting winning fibers. [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) relates sandwich complexity to nonnegative rank. Using only the original loss inequalities in a sandwich would allow the false winner above. [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) treats the full correlation polytope. [Pelleriti and Pokutta, v2, Theorems 1.1–1.2](https://arxiv.org/pdf/2612.14834v2#page=2) compare numerical slacks for spanning trees. None of these comparisons supplies a premise for this check.

I searched the program and historical indexes for winning fibers, outer formulations and column supports, and the academic and semantic indexes for polyhedral pairs and correlation polytope extension complexity. I checked citation records for the first two papers under arXiv and their journal DOIs `10.1287/moor.2014.0694` and `10.1007/s00454-014-9655-9`, and the tree preprint under arXiv. Coverage included arXiv changes through 29 December 2026, the 10 November 2026 CS snapshot, July 2026 Crossref links and selected 30 December citation updates. References and recent citations are incomplete. The comparison uses the indicated preprint versions and leaves journal changes and the separate December tree edition unaudited.
