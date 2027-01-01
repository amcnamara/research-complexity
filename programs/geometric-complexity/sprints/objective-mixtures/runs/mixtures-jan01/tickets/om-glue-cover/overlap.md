# A cost for reusing inequalities across different pairings

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author proof. Use the [actual triple price, definition of contacts and one-way transfer](contacts.md). This adapts the signed matching and active-coordinate argument of [SWITCH, sections 1–3](../om-switch/intersections.md#3-intersecting-the-actual-row-sets) and [DENSE, equation (2)](../om-dense-triples/spaces.md#a-consequence-after-projection) to a hypothesis on contacts alone. It allows arbitrary subdivisions, arbitrarily many ties and unconstrained real coefficients.

## Result for the negative lift

Let $R$ be a negative edge body on $N$ labels. Take **any** lift with $a$ inequalities. Write $k$ for its dimension minus $`\dim R`$, measuring dimension in its affine hull after quotienting out lineality. Suppose $`H(R)\le cN^3/\log^3 N`$ for a sufficiently small absolute $`c\gt0`$. Then for all sufficiently large $N$,

```math
       a\big(k+N(1+H(R))^{1/3}\log N\big)=\Omega(N^4).                \qquad (1)
```

In particular, if $`a\le K N^2\log N`$ and $`k=o(N^2/\log N)`$, then

```math
                      H(R)=\Omega_K(N^3/\log^6 N).
```

The hypothesis on $H$ in (1) matters, since a point body can have zero inequalities. Larger $H$ already gives the stated contact conclusion. In this range (1) needs no bound on $a$. If $`H(R)=O(N^2\log N)`$ and $`k=0`$, it gives $`a=\Omega(N^{7/3}/(\log N)^{4/3})`$ even with arbitrarily many new price vertices. More generally any counterexample at counting cost needs $`\Omega_K(N^2/\log N)`$ independent directions lost under projection. The proof will require this even among certain actual differences of winning lifts. Adding unused dimensions cannot supply those differences.

There is a separate [joint consequence](#the-joint-table-with-no-assumption-on-contacts) with no restriction on $R$ or $H$. If either nonnegative factor of the joint table has ordinary rank equal to that of the table, the joint width is $`\Omega(N^3)`$. The main question permits higher ranks on **both** sides.

## An incidence calculation with two spaces per pairing

Let $`s\ge2`$, $`t=s^2-s-D\ge 0`$ with $`D\ge0`$ integral. For each of $s$ indices $i$ take two subspaces $`U_i,V_i`$ of $`\mathbb R^a`$. Assume the following conditions.

* At the same index their coordinate supports are disjoint. A coordinate belongs to the support of a space if some vector in it is nonzero there.
* At any two distinct indices $i,j$, the dot product pairing of $`U_i`$ with $`V_j`$ has rank at least $t$.

For $`V=\sum_i V_i`$, if $`\dim V\le 2s^2+k`$ then

```math
                         t^2\le a(k+2D+3s).                          \qquad (2)
```

The same bound holds for the sum on the $U$ side with its own $k$.

For each $i$ take $t$ coordinate functionals on $V$, independently spanning $t$ dimensions, from the support of $`U_i`$. This is possible since pairing against $`U_i`$ has rank at least $t$ already on any other $`V_j`$. Denote the chosen set by $`J_i`$. These coordinates vanish on $`V_i`$. For different indices $i,j$, their common coordinates are independent functionals annihilating $`V_i+V_j`$. This sum has dimension at least $`2t`$. Indeed the pairing on the two formal direct sums of the local spaces has zero diagonal blocks and two off-diagonal blocks of rank at least $t$. It factors through the actual sum on each side. Thus

```math
                  |J_i\cap J_j|\le\dim V-2t\qquad(i\ne j).
```

For independent uniform $i,j$ the expected intersection is the sum of squared inclusion probabilities, at least $`t^2/a`$ by Cauchy–Schwarz when $`a\gt0`$. It is at most $`\dim V-2t+t/s`$, including the diagonal, hence at most $`k+2D+3s`$. This proves (2), also immediate at zero width. This argument lets every coordinate reappear arbitrarily often and chooses different coordinate bases for different indices.

## Actual rows on each pairing

By Bertrand's postulate choose a prime $`N/8\lt s\le N/4`$. Use $s$ left labels $`L_i`$, $s$ right labels $`R_i`$ and $s$ opposite pairs $`B_b^+,B_b^-`$. These indices run modulo $s$. Any remaining labels are extra positive copies of $`B_0`$. For shift $c$ let $`\pi_c(i)=i+c`$ modulo $s$. Give $`L_i,R_{\pi_c(i)}`$ opposite signs of variable $i$, and give the $B$ pairs their own $s$ variables. Let $`T_c`$ contain all permanently nonmonochromatic triples for these words.

At a generic positive law $`\mu_c`$ on $`T_c`$, the full winning face $`F_c`$ has every tight reading constant. Hence **all** of it still wins at every sufficiently close law on $`T_c`$, by the finite strict gaps at external vertices. For $`i,b`$ use the following two laws with one common sufficiently small $`\epsilon\gt0`$.

```math
     \lambda^\pm_{cib}
        =(1-\epsilon)\mu_c+
          \epsilon\delta_{\{L_i,R_{\pi_c(i)},B_b^\pm\}} .             \qquad (3)
```

In any nonnegative factorization under consideration let $`U_c`$ be spanned by the row factors for the plus laws minus those for the corresponding minus laws, divided by $`\epsilon`$. These signed differences are only used to measure ordinary rank after factoring actual nonnegative rows. The edge price differences divided by $`\epsilon`$ are

```math
      p_{cib}= e_{L_i B_b^+}-e_{L_i B_b^-}
           +e_{R_{\pi_c(i)} B_b^+}-e_{R_{\pi_c(i)} B_b^-},
```

with $`e_{ij}`$ the unit vector of that physical edge. Their span has dimension at most $`2s^2`$. The pair within the first two banks cancels exactly.

## Whole winning faces give the column spaces

Use the negative deficits $`h_R(w)-w\cdot q`$ for the laws (3) and all vertices $q$. Take fixed preimages in the lift and their $a$ inequality slacks for column factors. Linear duality supplies nonnegative row factors. The projected polytope is bounded, the maximum is attained, equations contribute zero residual and each recession direction projects to zero. One can use any optimum multipliers.

Put

```math
  u=\min\{j\ge3:4\binom j3\gt H(R)\},\qquad
  L=\lceil2u\log(4N^3)\rceil,\qquad D=4sL+1 .
```

Here and below $`\log`$ is natural. The direction space of $`F_c`$ lies in the arrays vanishing on $`T_c`$ with codimension at most $D$ in that space, by the [single-space argument](incidence.md#why-the-dimension-bound-survives-on-every-branch) applied to $`2s`$ bits. The same argument works with the larger bound on $H$ here. Indeed $`u=O((1+H)^{1/3})`$, so by taking the constant in that bound small, $`L\le s/16`$, $`2s/(2u)\ge 16\log(4N^3)`$ and the error terms in the signed identification estimate still sum to less than one. If the projected deficit on one representative per bit exceeded $`4sL`$, a further signed identification would leave zero variation there, giving $`4\binom u3`$ contacts by actual small moves. Including the one extra scalar of the opposite-pair equations gives $D$. We also have $`t=s^2-s-D\ge s^2/2`$ for large $N$.

For shift $d$ consider arrays $`E_d(X)`$ indexed by $`s\times s`$ real matrices $X$. Between a left label $`L_j`$ and any copy of $`B_b`$ of sign $`\eta`$, put $`\eta X_{jb}`$. Between $`R_{\pi_d(j)}`$ and the same copy put $`-\eta X_{jb}`$. Set every other entry to zero. Every tight triple for shift $d$ reads zero, since the two opposite labels have opposite entries to the third and zero mutual entry. The arrays for **all** shifts lie in one fixed $`2s^2`$ dimensional space given by arbitrary independent left and right tables.

Consequently the matrices $X$ for which $`E_d(X)`$ belongs to the direction space of $`F_d`$ form a subspace of codimension at most $D$ in the matrix space. On a basis of this subspace, express each such array as a linear combination of vertex differences of $`F_d`$. Apply the same combinations to the column factors and take the span $`V_d`$ of the resulting vectors. At equal shifts $`U_d,V_d`$ have disjoint coordinate supports. Indeed every actual row used at that shift vanishes on every actual column used there. Each term in the nonnegative factorization must separately vanish there, before taking differences and combinations.

For shifts $c,d$, pairing one of the signed row changes with a lifted array gives

```math
       -p_{cib}\cdot E_d(X)
                    =-2(X_{ib}-X_{i+c-d,b}).                         \qquad (4)
```

The support height cancels on column differences. At distinct shifts, translation by $`c-d`$ is a single cycle because $s$ is prime. On all matrices (4) has kernel dimension $s$ from one constant per column. Restricting the inputs therefore leaves rank at least $t$.

The column combinations lift into the affine direction space of the original lift. Their projections have span of dimension at most $`2s^2`$ and the projection kernel has dimension $k$ after removing lineality, which contributes zero slacks. Thus $`\dim\sum_d V_d\le2s^2+k`$. More precisely it suffices to take $k$ equal to the dimension of the kernel **within the span of these lifted combinations**. Apply (2).

```math
                 s^4/4 \le a(k+2D+3s).
```

This proves (1) and the claims after it. In particular for counting cost and negligible $k$ at least order $`N^2/\log N`$ must come from $D$, giving the asserted sixth power of the logarithm after cubing. The estimate is independent of how one chooses the winning lift points. It uses both signs at each pairing and the whole exposed face there. No common wall description was assumed.

## The joint table with no assumption on contacts

Here use [the entire joint table](contacts.md#applied-price-and-resource), with nonnegative width $w$. Denote the spans of its row and column factors by $`U,V`$ and the ordinary rank of their pairing by $r$, the rank of the table. Define

```math
                k_U=\dim U-r,\qquad k_V=\dim V-r .
```

This is ordinary linear algebra in width $w$, including when the set of rows is infinite. For any selected subspace of row factors, evaluation against all columns can lose at most $`k_U`$ dimensions, and similarly on the other side. We have

```math
       (s^2-s)^2\le w(k_U+3s+1),\qquad
       (s^2-s)^2\le w(k_V+3s).                                       \qquad (5)
```

This time keep the row changes (3), with any body $R$. For each shift $d$ take one vertex $`q_d\in F_d`$. On independent uniform signs $`z_1,\ldots,z_s,y_1,\ldots,y_s`$ give $`L_j`$ sign $`z_j`$, $`R_{\pi_d(j)}`$ sign $`-z_j`$ and every copy of $`B_b`$ its prescribed sign times $`y_b`$. Use indices modulo $s$ as before. Write $`f_d(z,y)`$ for the actual column factor at this word and $`q_d`$. Take for $`V_d`$ the span of

```math
                         2\mathbb E_{z,y} z_j y_l f_d(z,y)
                         \qquad(j,l\bmod s).
```

Every such word has zero target loss on every row used at its own shift. The chosen negative vertex wins too, giving the same disjoint supports as above. Against any row, the negative deficit is constant on these words and drops out. A physical triple on signs $`x_1,x_2,x_3`$ has loss $`(1+x_1x_2+x_1x_3+x_2x_3)/4`$. Averaging thus gives half the edge price applied to $`E_d(X)`$ at the matrix unit $`X_{jl}=1`$. The pairing with the row changes (3) becomes

```math
             {\bf1}_{b=l}\big({\bf1}_{i=j}
                         -{\bf1}_{\pi_c(i)=\pi_d(j)}\big).
```

This gives rank $`s^2-s`$ across distinct shifts, with zero dimension error and no contact hypothesis. On evaluation against all rows, the column changes span at most $`2s^2`$ dimensions by the fixed array space. On evaluation against all columns, the row changes span at most $`2s^2+1`$ dimensions. Their prices belong to the stated edge space and the only other term is one scalar per change common across all columns, from the height difference. The target part is linear in edge prices since total edge mass divided by three supplies the constant. Applying (2) on both sides proves (5).

Thus even with arbitrary redesign, width $`O(N^2\log N)`$ requires **both** excesses to be $`\Omega(N^2/\log N)`$. Zero or $`O(N)`$ excess on either side forces cubic width. This applies to factors on the full table after all permissible signed changes in the kernel. Testing some winning columns for a lower bound leaves all losing columns in the definition of cost. No upper bound is inferred.

For the negative loss at arbitrary mixtures with $H$ as in (1), the same dimension argument for arbitrary factors gives (5) with $`s^2-s`$ replaced by $`t`$ and $`2D`$ added inside both parentheses. Indeed the column combinations from (4) evaluated against all rows still give just the linear edge differences. A single fixed word with all left labels positive, all right labels negative and the prescribed signs on $B$ also gives these negative entries on the rows (3) for every shift.

## Local precedents

Use the assigned revision `3f3376a4f86bde944fa91a25a657cf7ba607685d`. The pairwise method and the counting-order negative exponents already occur in these sources. I made this comparison explicit after revisiting [the matching projection](../om-dense-triples/projection.md) for the many-way test.

* [DENSE](../om-dense-triples/spaces.md#a-consequence-after-projection) already proves the negative dimension tradeoff at counting-order joint width. Its proof uses joint width in the input dimension estimate. Here the same signed identification only needs the contact bound, and the resulting inequality (1) also quantifies the dependence on that bound. The shift choice here uses one physical sign per left and right label and loses one constant per matrix column.
* [SWITCH](../om-switch/intersections.md#3-intersecting-the-actual-row-sets) counts common indices even on arbitrary subcollections, including changes in the joint column factors invisible on all mixtures in the direct test. Its signed shifts give zero intersection between different graph spaces. Equation (5) here works on actual triples and treats the two opposing factor spans simultaneously. In particular one can charge the excess in the row factors directly by using the changes of actual laws (3). The common scalar on the row side is paid in (5).
* [The many-way calculation](shared.md) uses the same source of pairwise rank. It specifies how many original indices must persist on a single list of shifts and treats simultaneous sharing on both factor sides. The comparison with these prior results is retrospective. This is no independent review of them.

## Verification and scope

[Overlap.lean](Overlap.lean) checks the dimension addition for the crossed ranks, the common coordinate bound from surjectivity of evaluation onto them, the reuse second moment, (2) including the diagonal contribution, and the existence of the required prime via Mathlib's `Nat.exists_prime_lt_and_le_two_mul`. All five axiom checks report only `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19 with trust zero and warnings as errors. The geometric and factor interpretations, extraction of the independent functionals, input rank after restriction, the one-cycle fact and asymptotics remain hand arguments.

[overlap.py](overlap.py) checks the permutation difference ranks by binary minors and the constant-on-cycles upper bound through eight positions, and all coordinate deletions through three. It checks 11,920 pairings of actual changes at sizes two and three with zero to three extra copies, including vanishing on the full respective tight lists. At zero extra copies it also uses every sign word in (5). There are 2,661 checks of reuse on ordered triples of equally sized sets through five indices. Reproduce using [the earlier commands](contacts.md#evidence-and-scope) with these filenames.

For terminology compare [Gillis and Glineur, Definition 1](https://arxiv.org/pdf/1009.0880#page=3), which constrains the rank of the left factor to the rank of the matrix. Transposition exchanges the sides in the finite case. The span definition above applies without finiteness of the row set. A semantic search on dimension loss and overlap returned earlier rank and incidence records. A joint title check on extension complexity and dimension tradeoffs gave no direct match. In [the partial sources](contacts.md#evidence-and-scope) both `arxiv:1009.0880` and `doi:10.1016/j.laa.2012.06.038` had one linked Crossref citing record and one linked reference, with no S2AG corpus identifier resolved. I checked the primary definition in the preprint. Complete journal comparison and priority remain open.

The [previous basis count](basis.md) allows many possible bases even at small cost. Here the common coordinate estimate charges individual inequalities, including indices reused across different winners. The unpaid case is a lift spending many genuine projection-kernel dimensions on these changes. The stronger estimate (5) concerns the joint factors and leaves both large excesses possible. Neither proves an unrestricted super-counting lower bound.
