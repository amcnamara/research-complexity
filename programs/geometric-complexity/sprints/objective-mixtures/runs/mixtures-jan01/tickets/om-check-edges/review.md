# Checking the cost of an unknown core and affine subdivisions of triple frequencies

CHECK · [faces](../../../../../../OBLIGATIONS.md) · linked to `om-dense-triples` at `6c7b1d90f5c89cf930c2ccca8c6bc106efa4b547`. All twelve pinned digests matched. The verdicts cover the assigned parts of [the reduction](https://github.com/amcnamara/research-complexity/blob/6c7b1d90f5c89cf930c2ccca8c6bc106efa4b547/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/reduction.md) and [the subdivision argument](https://github.com/amcnamara/research-complexity/blob/6c7b1d90f5c89cf930c2ccca8c6bc106efa4b547/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/walls.md) only.

| Claim | Verdict | Decisive check |
| --- | --- | --- |
| (i) Both cost comparisons | **Confirmed** | One set of column averages handles every possible core and every losing vertex. |
| (ii) One fixed list | **Confirmed** | Full support at three blocks really needs the small case. Word signatures give the stated constant. |
| (iii) Adaptive subdivisions | **Confirmed** | Counting forced pairs gives a uniform deletion estimate. The additive one in the size potential handles odd sizes. |

The domain is the exact common-zero display of the assignment. Write $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$, $`D=n(n+1)/2`$. Each row of $`U(n)`$ is a law on masks consisting of one row-dependent core of size $`c=r-3`$ and three more labels. In $`P(N)`$, the row is the vector $`w\in W_N`$ of pair inclusion probabilities of a triple. Charge the real lift inequalities plus one nonnegative rank for all rows, words and vertices, including all ties and losers. Equations are free. There is no bound on fibers. The edge table adds the support deficit at the vertex to the probability of a monochromatic triple. Write $`b(R)`$ for this rank before minimizing with the lift cost. The edge expression follows since the number of cut edges of a triple is either zero or two. The body and factor columns are fixed over the whole domain. All averages below are exact. Random placement is used only to show existence after the comparisons are given.

**Independence.** I froze the adverse test and disclosure before opening the parent, then pinned the supplied revision. Earlier reviews in this run included mixed cuts, prices, signed rank, bounded patterns, binary arrays, simultaneous ranks, regional redesign, local rank, shifted coefficients, inherited bases and winner lists. I knew the common-zero readings, triple losses, moment exchanges and rectangle methods. Earlier snippets may overlap. This check uses the author's branch and tight-triple constructions. My separate tests use competing presentations of the same law, payments on individual atoms, intersections of word supports, a sharp small-case obstruction and a direct count of forced matchings. The finite tests and formal checks below are distinct from the hand proofs.

## (i) Cost in both directions

```math
P(2r+3)\le U(n)\le O(P(k+3)+k^2).
```

**Projection.** Fix $C$ and put $`a_i=q_{tv_i}-q_{sv_i}`$. Let $`H_0`$ collect the constant part $`-q_t+q_{st}+\sum_{i\in C}a_i-\sum_{\{i,j\}\subseteq C}q_{v_iv_j}`$ and put $`d_i=a_i-\sum_{l\in C}q_{v_iv_l}`$ for outsiders. Send $q$ to the edge vector

```math
z_{ij}=H_0/3+(d_i+d_j)/2-q_{v_i v_j}.
```

Its sum on the edges of any outside triple is exactly the mask reading. This linear image preserves the support values, costs only equations and has $`k-c=2r+3`$ labels. At $`(s,t)=(0,1)`$ with core bits off, the loss is one on constant triples and zero on the others. For each image vertex choose one preimage and interpolate its columns once. If several laws have the same $w$, choose one row representative since all these entries agree. This proves the first inequality.

**Core ambiguity.** With $j$ hits the loss is

```math
f(j)=t(1-s)+(s-t)j+\binom j2=g(s+1-t+j),\qquad
g(a)=(a-1)(a-2)/2.
```

Write $`p_i,p_{ij}`$ for the singleton and pair probabilities, including $`p_{ii}=p_i`$. The sorted marginals $`M_1\ge\cdots\ge M_k`$ have $`M_c=1`$ with $`M_0=1`$ by convention. Since the remaining mass is three, $`M_{c+4}\le3/4`$. One gap after $`c+d`$ for $`0\le d\le3`$ is at least $`1/16`$. Thus clipping $`16(p_i-M_{c+d+1})`$ to the unit interval gives the exact bits of a set $H$ of size $`c+d`$ containing **every** admissible core. In fact all certain labels are in it.

The positive omissions on $H$ number at most $d$. For $m$ positions left and largest remaining omission $L$ positive, one of the $m$ open equal bins in $`[0,L]`$ is empty because $L$ is an endpoint. For that bin the ramp in reduction (3) is either zero or $L$, so the prefix maximum suppresses every eligible entry after the first. The selected entry is removed in full. Empty lists contribute zero. This checks the selection also at boundaries. There are $`\sum_{d=0}^3 d!=10`$ fixed branches. Sorting by insertion, prefix maxima and all joint clips take $`O(k^2)`$ alternatives.

On a successful branch place each uncertain high label in one position and fill unused positions up to $d$ by always present dummies. A mask gives one transformed triple consisting of its labels outside $H$ and the present positions. Indeed if $a$ positions are absent then $`3-d+a`$ light labels occur. For the selected label $i$ and a light $j$ the absent-present mass is $`p_j-p_{ij}`$. For selected $`i,l`$ the both-absent mass is $`1-p_i-p_l+p_{il}`$. Each event is bounded by its required marginal masses, so the minima in reduction (4) pass its value on the selected indices and kill the others. Light pairs use the original pair mass with both high bits excluded. Complement the active absence bits and leave the last $`3-d`$ coordinates unused. These operations give the correct $`W_{k+3}`$ row without choosing a core.

**One body.** I checked the order of choices in reduction (5)–(6). The basic readings for one, singles and distinct pairs exist at $`-e_t,e_{tv_i},-e_{v_iv_j}`$. Thus all clips use scalar maxima of linear readings and earlier values. Write $`F_i`$ for the maxima and $`D_{ih}`$ for value minus alternative. Expand the sum of the ten edge readings as a direct reading plus $`\sum_i c_i(z)F_i`$, where $z$ consists of the ten bounded image points. Set each terminal total to $`K=k+8`$. For earlier totals the sum of the absolute bound for $`c_i(z)`$ and the later mass bounds times the largest absolute incoming coefficients is finite. Adding one to this bound gives the offset $`B_i`$ and guarantees a positive bounded total for **any** later splits. The sign of each incoming term in the total is the sign in the corresponding alternative. Consequently expansion cancels those terms in the sum of deficits and gives

```math
\sum_i B_i F_i+\sum_\sigma h_R(w^\sigma)-u_\lambda(q)
=\sum_{i,h}x_{ih}D_{ih}
 +\sum_\sigma\big(h_R(w^\sigma)-w^\sigma\cdot z_\sigma\big).
```

Choose a maximizer on every copy and split backwards on maximizing alternatives. This attains zero on the right and identifies the actual support of the projected body. The image is a nonempty polytope by boundedness of the images and masses and polyhedral projection. At each of its vertices fix a lifted point once. Even a failed branch has an ordinary deficit factorization with one factor per lift inequality. A tight supporting functional at a lifted maximizer is a nonnegative combination of active inequality normals modulo equation normals. Evaluation at the fixed point gives the claimed slack sum. This uses attainment in the bounded image and needs no fiber bound.

**Column audit.** Terminal mass fractions and convex decompositions of the image points in vertices determine a product distribution fixed for the column. Only the terminal and copy terms are averaged. Earlier masses stay at their original lifted values. No independently sampled choices have to satisfy the mass equations jointly.

For one such tuple let $`y_i`$ predict membership in $H$, and let $`j_a`$ predict the label of position $a$ with sentinel bit zero. A row selects one correct branch. Put $`l=s+1-t+\sum_i y_i v_i-\sum_a v_{j_a}`$. With $N$ hits on the transformed triple using the predicted bits, the predicted loss is $`g(N+l)`$. Complementing the coloring for a negative shift replaces the arguments by $`3-N,-l`$. At zero shift the given edge factors pay this expectation together with that copy's deficit. For a positive shift use $`g(l)+(l-1)N+\binom N2`$ with mass, singleton and pair factors, plus the ordinary copy deficit. All shifted choices depend only on the column within each stocked branch. Use a separate ordinary deficit list for unselected branches, whose readings may lie outside the triple domain.

To check the correction, work on one atom. Keep the $k$ label terms and just the $a$ absent positions. Write $`A_u,\widehat A_u`$ for the actual and predicted signed bit contributions, positive or zero for a label and negative or zero for an absence. Let $`e_u`$ indicate a wrong choice. Then $`|A_u-\widehat A_u|\le e_u`$ even when predictions repeat. At a label the alternatives are the bit and its complement. At a position they are zero and the selected omission masses, at most one of which is positive. The terminal charge equals $`K\sum_u e_u`$ in expectation over these atoms since the wrong position costs its omission probability times $K$. Dummies are never absent.

Let $J$ and $`\widehat J`$ be the two sums of these contributions with the same light hits added. Expanding $`f(J)-f(\widehat J)`$ on that atom costs at most two units per error for the unary term, one per endpoint error for a pair and one per error for each present light label. Indeed the unary polynomial $`(s-t)A+A(A-1)/2`$ varies by at most two within either allowed sign, and a product changes by at most the sum of the two changes. After adding these allowances to the corresponding differences every bracket is nonnegative. Each error has remaining allowance

```math
K-2-(k+a-1)-(3-d+a)=4+d-2a\ge1.
```

The bracket sums plus these remainders give the exact difference plus the terminal charge. Taking expectations uses row probabilities of active indices and their pairs, active indices with light labels, and the expected residual per active index. To make each bracket a column function, stock both possible truth values per label and $`k+1`$ per position. Only the true versions get row weight. Ordered pairs of these versions and their combinations with light labels still cost $`O(k^2)`$. Unused terminal terms and the other scalar deficits stay in the displayed identity. Thus fixed averaging recovers every actual entry. With edge costs $`A,B`$ for inequalities and rank respectively, the costs are $`10A+O(k^2)`$ and $`O(A+B+k^2)`$, with absolute constants.

## Shared geometry for (ii) and (iii)

The hypothesis in both bounds is affinity of $`h_R`$ on each final part of $`W_N`$. A part records the signs of affine forms, with zero as a separate sign. In (ii) there is one list of $M$ forms. In (iii) round $i$ permits at most $`M_i\ge1`$ forms chosen separately on each current part. Intermediate parts need no affinity.

Start by restricting to $`N-6`$ labels. In the stated edge problem unused labels may simply have zero frequency. Maintain a convex copy of all triple laws on the available labels. Each pure alternative has the same fixed background and a common positive scale on its moving triple. Every background triple of positive mass has both colors on every retained word. The free bits determine a word on all old labels. All earlier comparisons have their prescribed signs throughout this **closed** copy.

After any trimming, the value of a current affine form on a pure moving triple $`i,j,l`$ is $`E_{ij}+E_{il}+E_{jl}`$ since a constant can be shared equally across three edges. Forms zero on the copy retain the zero sign. On $`L=2sm`$ labels make $m$ blocks, each with $s$ copies of a bit and $s$ of its complement. Every triple containing an opposite pair within a block has zero loss for every word. Call this family $T$. A remaining form survives if it vanishes on all of $T$.

For disjoint opposite pairs, sum the two equations on one pair with each of the other endpoints. Interchanging pairs preserves the four cross terms and forces the two pair entries equal. Another block connects overlapping pairs. Call the common entry $g$. Same-sign pairs in one block have entry $`-2g`$. Edges from an external label to an opposite pair sum to $`-g`$. Thus each off-diagonal row sum is $`(2-L/2)g`$. Since $`L\ge6`$, use the first row to define this candidate $g$ **before** randomizing the blocks. Set

```math
B_{ii}=-3g/2,\qquad B_{ij}=E_{ij}+g/2\quad(i\ne j).
```

For survival, rows at opposite labels must be negatives, including at their own coordinates. Rows at same-sign copies agree. A nonzero comparison gives a nonzero matrix since a zero diagonal would force $`g=0`$.

For all forms that fail to survive, a single strictly positive law on $T$ makes them simultaneously nonzero. Each excludes at most a proper affine slice of the probability simplex. Mix this law with a sufficiently small positive amount of any retained moving law. The finite list and finite pure alternatives give a uniform choice preserving every strict sign. For the surviving forms we use only new alternatives where they vanish. This keeps exact zeros, including any that were present before the step. The new background remains tight.

When support is affine on the resulting copy, maximize at a positive average of **all** its pure alternatives and take an actual maximizing vertex. Its deficit is affine and nonnegative there, with average zero. It therefore vanishes on every alternative and their convex hull. Ties cause no loss of columns. This reasoning uses no affine continuation beyond the part.

### Counting by word signatures

At a common winning vertex use the four signs up to reversal on each triple of distinct blocks. Each word pays on exactly one pattern per triple. Inside any nonempty positive rectangle group labels by equality of their binary vectors across the chosen words, allowing complementation of a whole vector. A paying triple has to be contained in one class, and at most one pattern works on that triple. For all classes of size $`v_j\ge3`$, the pattern count is at most $`\sum_j\binom{v_j}3`$ and the word count at most $`2^m/\prod_j 2^{v_j-1}`$. One bit fixes every bit in a class for each word.

For $`v\ge3`$, $`8\binom v3\le5\cdot2^{v-1}`$ by checking through five and comparing successive ratios. The sum of the powers over these classes is at most their product, since each is at least four. Hence every such rectangle has area at most $`5\cdot2^m/8`$. The positive entries of each nonnegative rank-one term form a rectangle. Relative to the $`2^m\binom m3`$ positives this gives the factor $`8/5`$. With just one positive representative per block the same area bound applies and exactly one quarter as many positives remain.

## (ii) A fixed list

Assume $`s\ge1`$, $`m\ge3`$, $`2sm\le N-6`$ and $`M\lt m^{2s-1}`$. Place the retained labels uniformly into the signed slots. For a fixed nonzero column of $B$ with proper support, survival requires a union of full blocks. At size $`2sj`$ with $`1\le j\lt m`$, its probability is at most

```math
\frac{\binom mj}{\binom{2sm}{2sj}}\le\binom mj^{1-2s}\le m^{1-2s}.
```

The denominator counts, among other choices, selecting $j$ positions from each of $`2s`$ groups of size $m$.

For full support I counted the signs directly. Half the entries must be positive and each block allows at most two orientations. Thus the probability is at most

```math
\frac{2^m}{\binom{2sm}{sm}}\le\frac{2^m}{\big(\binom{2m}m\big)^s}.
```

For $`m\ge4`$ the central coefficient is at least $`m\cdot2^m`$ by induction from $`70\ge64`$ and the ratio $`m(2m+1)/(m+1)^2\ge1`$ of the normalized terms. Since $`2^m\ge m`$, the required bound follows. For $`m=3`$ and $`s\ge2`$, $`8/20^s\le3^{1-2s}`$ starting at $s=2$ and comparing ratios. For $`m=3,s=1`$ a form really can survive with probability $`2/5`$. Give three labels each sign and set edge values to one across signs and minus two within a sign. A pairing survives exactly when every pair crosses. Only two comparisons are allowed, so even here their union has probability strictly less than one.

There is therefore a placement with no nonzero survivor. Keep both signs for the final moving alternatives, freeze the list as above and apply the common vertex and signature arguments. This proves $`b(R)\ge(8/5)\binom m3`$ including equality strata.

## (iii) Adaptive lists

Use $`m=\lfloor n'/2\rfloor`$ pairs on the current $`n'`$ labels when $`m\ge3`$. Condition only on earlier signs. For a nonzero survivor the nonzero **rows** of $B$ comprise $`2j`$ labels, where $`j\ge2`$. For nonzero $g$ this follows from the diagonal. At zero $g$ a sole pair of rows would have zero diagonal and zero mutual entry. Symmetry and vanishing of all other rows would force that pair to vanish too.

Let $`D_t`$ count matchings on $`2t`$ labels, so $`D_0=1`$ and $`D_{t+1}=(2t+1)D_t`$. Each supported row must be paired to its negative. Orient every line of nonzero rows. A valid matching must join the two sides of size $j$, giving at most $`j!`$ choices, with the remaining $`t=m-j`$ pairs free. The expected cost of deleting all supported pairs on survival is at most

```math
\frac{j\,j!\,D_t}{D_{j+t}}\le\frac{16}{(j+t)^2}.
```

For the last inequality at $`t=0`$ check $`j^3j!\le16D_j`$ through five, then use $`(j+1)^4\le(2j+1)j^3`$ for $`j\ge5`$. Increasing $t$ preserves the bound because $`(m+1)^2(2t+1)\le(2m+1)m^2`$ for $`m\ge t+2`$.

By summing expectations a pairing exists deleting $d$ distinct pairs with $`dm^2\le16M_i`$. If any pair remains, each survivor has $`g=0`$ and is zero on all remaining rows and columns of $B$, hence on all retained triples. Use the tight law from **before** deletion, fix the discarded bits consistently and take one positive representative per remaining pair. Earlier equalities still hold, so the next list may depend on the very zero signs just produced.

Put $`n_0=N-6`$, $`n_i=m-d`$ after such a round, and $`V_i=(n_i+1)^3`$. If fewer than six labels enter a round take its output size to be zero. With fewer than three left there is no further copy needed. For a full step, $`n_{i-1}+1\le2(m+1)`$ and the cube loss from deleting $d$ is at most $`3d(m+1)^2\le8dm^2`$ before multiplying by eight. Thus in all cases

```math
V_{i-1}\le8V_i+1024M_i.
```

For the short step this uses $`M_i\ge1`$. With $`n_h\ge3`$ the positive-only rectangle bound gives $`b(R)\ge(2/5)\binom{n_h}3`$, including zero rounds. Consequently $`V_h\le160b(R)`$ by comparing at three and then decreasing the ratio. This also covers smaller counts since a constant word gives $`b(R)\ge1`$. Telescoping proves, uniformly,

```math
8^h b(R)+\sum_{i=1}^h8^{i-1}M_i\ \ge\ \frac{(N-5)^3}{1024}.
```

Here $`N\ge6`$ suffices. This explicit constant is only a check of the requested order.

## Reproducible evidence

From the repository root, run the following commands with Lean 4.19.0 and the adjacent Mathlib build.

```sh
set -eo pipefail
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-edges
p=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples
rev=6c7b1d90f5c89cf930c2ccca8c6bc106efa4b547
python3 -B "$d/check.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Edges.lean")
git show "$rev:$p/check.py" | sed '/^    spaces()$/d' | python3 -B -
git show "$rev:$p/Triples.lean" | (cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin)
node graph/github_math.cjs "$d/review.md"
```

* [Independent finite controls](check.py) use exact counts. At $`r=6`$, twenty laws admit 112 core presentations. Twelve laws have ambiguous cores and four have both tied winners and losers in the four-vertex example. Every presentation tests zero through three core hits and all four modes. Fixed product averages include repeated predictions. All 147,456 atom payments and 8,960 joint checks agreed. Forcing three dummy positions on the uniform light example gives edge mass fifteen, demonstrating why the ordinary deficit list for a bad branch matters.
* For maximum area one can include every word satisfying all rows of the rectangle, and then every row accepting these words. The intersections on three through seven blocks gave maxima 2, 8, 20, 40 and 80. The balanced sign example survived 6 of 15 and 24 of 105 pairings on three and four blocks. All 1,431 edge tests on 54 labels left 300 permanent zeros on a copy using 2,160 tight triples. In a separate two-round test the second comparison on the first equality uses differences of inclusion indicators within earlier opposite pairs. The tested body is the sum of the three segments along the two comparison vectors and a single edge coordinate. The two tight families had 364 and 60 triples. All four final alternatives shared four winning vertices and four strict losers, with 64 word checks. These samples test identities and signs. They do not enumerate arbitrary real lifts.
* [Independent Lean checks](Edges.lean) prove the signature class estimate, the full and partial support deletion bounds given the matching count, the rounded cubic step and the weighted telescope. All five `#print axioms` results were contained in `propext`, `Classical.choice` and `Quot.sound`. The geometry, factor assembly, matching premise, signature interpretation and transfer to the terminal rank are hand proofs.
* Replaying the [parent script](https://github.com/amcnamara/research-complexity/blob/6c7b1d90f5c89cf930c2ccca8c6bc106efa4b547/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/check.py) with the unrelated spaces call omitted reproduced 283 law checks, 3,396 payments, 36,750 preimages and 10,380 pairing cases. The [parent Lean file](https://github.com/amcnamara/research-complexity/blob/6c7b1d90f5c89cf930c2ccca8c6bc106efa4b547/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/Triples.lean) passed with the same axiom ceiling for all fifteen reports. These replays are corroboration of the author's checks. No verdict extends to the other space, radius or matching projection results in the pinned directory.

## Prior comparisons and decision

The [earlier pool correction](https://github.com/amcnamara/research-complexity/blob/ab75eb34960cfc6992f7499042085ec3e2478f01/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-pools/pools.md#5-paying-the-whole-table) covers two varying labels. The [triangular construction](https://github.com/amcnamara/research-complexity/blob/82679b11ed95c501163d89990f42e3d558935f40/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-descent/profiles.md#3-one-lifted-body-pays-for-all-the-tests) supplies bounded backward totals. The check here needs both the extra dependence on the bounded edge images and exact payment of wrong omissions. The [earlier four-pattern count](https://github.com/amcnamara/research-complexity/blob/9d84989ccc4c1601f8964398bae3daea0d3bc1ea/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel/triples.md#four-columns-per-triple) assumes a common winner. On pair readings the sign restriction supplies that winner on a smaller copy.

For the general connection see Fiorini, Kaibel, Pashkovich and Theis, [v2, Proposition 2.8 and Section 2.4, equation (2), pp. 8–9](https://arxiv.org/pdf/1111.0444v2#page=8) and the [journal identifier](https://doi.org/10.1016/j.disc.2012.09.015). Their support-cover bound applies to the finite restricted matrix. The argument above separately supplies the common columns and counts their positive rectangles.

Lexical and semantic searches covered the program, historical records and papers for monochromatic triples, affine subdivisions, pair frequencies, cut and metric polytopes, slack and rectangle covers. Program results led to the four-pattern comparison. The historical index reported staleness. The academic graph reported S2AG CS v2 of 2026-11-10 with citing years from 2020, arXiv snapshot 316 with metadata through 2026-12-29, and July 2026 Crossref links with selected updates. Under both arXiv 1111.0444 and the journal DOI the partial graph reported 0 references and 20 citations in S2AG, 8 and 7 respectively in Crossref. I sampled those links and checked the primary preprint. Web searches including corrections and recent triangle-slack results did not resolve priority or reconcile the journal text. **Priority remains open.**

The edge cost is the remaining question for this union. The bounds charge a support subdivision. To use them against an unrestricted redesign one would still need to control such a subdivision from the paid lift and joint rank, or obtain a common face by other means. No such control is established here. This review gives no conclusion for the full mixture simplex.
