# One payment for every large zero face of the fixed mixture table

DUAL · [slack](../../../../../../OBLIGATIONS.md) · [Direct mixtures](../../../../MODEL.md), their fixed known zero winner and the supplied reversed-slot [SWITCH body](../om-switch-local/local.md). Use the [loss, transfer and normal-cone checks](payment.md) at `a6465cc9e4db66a32aa18ebc4c62b15cc588ec23`. Here $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$, $`L=r(r-1)`$, $`G_x(w)=b_x^\top w/L`$ and $`T_z(w)=h_H(w)-z^\top w`$.

## Coverage

For a vertex $z$ write $`N_z`$ for its normal cone. Consider the zero face

```math
 W_z=N_z\cap\{y:b_x^\top y\ge0\ \text{for every direct word }x\}.
```

It is a face because all these signs are uniform on the cone. Equivalently it is the part where the [least word at this vertex](columns.md#1-exact-equality-before-any-change-of-scale) has zero loss. The dual vectors in this definition never enlarge the price family.

**Theorem.** Fix any constant $c$. Put $`s=\min(d,\lfloor c\log_2^2 r\rfloor)`$ for $`c\ge0`$. Retain simultaneously **every** vertex satisfying

```math
                       \dim W_z \ \ge\ d-s .                         \qquad (1)
```

Under the supplied intermediate comparison premise, one polynomial-width nonnegative factorization pays $`G_x+\gamma T_z`$ for all these vertices and all words on the **whole** mixture simplex at one real $`\gamma\ge1`$. The polynomial may depend on $c$. No particular representation of the new factors or bounds on their precision are required.

In particular a vertex whose actual winning pair vectors span dimension $`d-s`$ qualifies. This includes the boundary-only endpoints of **every generic tight facet edge** from the [volume argument](volume.md#1-from-volume-to-distinct-missing-vertices), by their relatively open winning patch on the facet. Condition (1) also covers strict losers. For example take the [strict contrast](subface.md#2-one-line-of-dual-contrasts) at `23592392f06aefd2b6837bc74bede8bfadf30163` and add a small positive multiple of the mean of all masks tight for one chosen word there. The strict separator remains negative. All nonproportional word slopes now have positive reading. In a relative neighborhood within the tight hyperplane the signs remain nonnegative. Take a generic point in this patch, avoiding ties of vertex differences not parallel to the word slope. A vertex winning on approach from the negative side wins on a relative neighborhood in the patch. Its zero face has dimension $d-1$, yet the separator excludes every actual winner. This example uses $`s\ge1`$.

The first missing case consists of vertices with **thin** $`W_z`$, including possible $`W_z=\{0\}`$. The test below uses late comparison signals, which were not free inputs to the [prefix lower bound](prefix.md). It does not supply a factorization for that whole outstanding family.

## 1. A negative direct profile has a late first nonzero pairing

Use [SWITCH checks](../om-switch-local/checks.md#what-the-external-input-supplies) and the intermediate property of [Black et al., Hexagon v1, Lemma 4.3](https://hexagonmath.org/pdf/2612.00451v1#page=10), [formulas (19)–(20)](https://hexagonmath.org/pdf/2612.00451v1#page=16), [(27) and Lemma 8.1](https://hexagonmath.org/pdf/2612.00451v1#page=18) and [Lemma 8.3](https://hexagonmath.org/pdf/2612.00451v1#page=19). Write $`H_*=2dU_0`$ for the common one-norm bound, $`C=2(8H_*+1)`$. As in [the sign proof](payment.md#2-one-orientation-per-word-on-each-normal-cone), on the full-dimensional cone $`N_z`$ there is one copy and one set of integers satisfying throughout

```math
 R_0=y,\quad A_i=\|R_{i-1}\|_\infty,\quad
 R_i=q_iR_{i-1}-A_i v_i,\quad q_i\ge1,\quad
 C A_{i+1}\le A_i,\quad R_d=0 .                                    \qquad (2)
```

Here $`A_{d+1}=\|R_d\|_\infty`$. The represented bits of $`q_i,v_i`$ are the corresponding endpoints throughout, even if a scale becomes zero. Indeed a single label succeeds on a spanning set, from which all linear identities extend. Unrolling the recurrence shows the $`v_i`$ span these initial vectors, so all $d$ rounds are needed in the spanning label and the $`v_i`$ are independent. The strict contractions on successful witnesses suffice for the weak inequalities throughout by the additional retained comparisons. The unused copies need no success guarantee.

Suppose $`b_x^\top y\lt0`$ at a point of this cone, and let $j$ be the first index with $`b_x^\top v_j\ne0`$. It exists by spanning. At every point of the cone,

```math
   \left(\prod_{i\le j}q_i\right)b_x^\top y
         = A_j b_x^\top v_j + b_x^\top R_j,\qquad
         |b_x^\top R_j|\le H_* A_j/C.                              \qquad (3)
```

Thus at the violating point $`A_j\gt0`$ and $`b_x^\top v_j\le-1`$. On $`W_z`$ the left side must vanish, by (3) and nonnegativity there. Hence $`A_j=0`$ there, so $`R_{j-1}=0`$ there. Unrolling again gives

```math
       W_z\subseteq\mathop{\mathrm{span}}\nolimits(v_1,\ldots,v_{j-1}),
                 \qquad j-1\ge d-s.                                \qquad (4)
```

Impose $`y_e\ge0`$ for all pairs. Only mode $01$ with at least one marked label can now violate a direct sign. We need to control (3) only at the last $s$ indices and only with the preceding rank at least $`d-s`$.

## 2. Size of the direct label spaces

Fix one of those indices $j$ and one marked pin $p$ in mode $01$. This is just a cover of the specified direct columns by $k$ lists. The other $k-1$ membership bits $`x_i`$ have moments $`1,x_i,x_ix_l`$ for distinct $`i,l\ne p`$. In these coordinates the loss numerators are

```math
 b_{pi}=2-r+r(r-2)x_i,\qquad
 b_{il}=2-r(x_i+x_l)+L x_i x_l.                                   \qquad (5)
```

On the $d$ nonconstant slots this is an invertible triangular change. Consequently the linear space in the $d+1$ moment coordinates cut out by $`b^\top v_i=0`$ for $`i\lt j`$ has dimension at most $`s+1`$ whenever the preceding rank is at least $`d-s`$. Constants here are coefficients on the initial slot.

Project this space to the initial slot, the first $l$ unpinned singles in a fixed order and their pairs. Let $`E_l`$ be the set of binary patterns on these $l$ slots whose actual moments with initial coordinate one lie in the projection. Then

```math
                 |E_l|\le M=1+k\,2^{\lfloor\sqrt{2(s+1)}\rfloor}
                           =r^{O_c(1)} .                            \qquad (6)
```

In fact the evaluation rank of degree at most two on $`E_l`$ is at most $`s+1`$. Consider a basis of square-free monomial functions obtained in order of increasing degree, breaking ties by lexicographic order and keeping only independent functions. They span all functions, by expansion of point indicators. They form a down-set. If a monomial is a combination of earlier ones, multiply by the disjoint additional variables of any superset and use idempotence. A term with an overlap drops degree and an equal-degree term remains earlier. Thus the kept pairs are edges of a graph with at most $`s+1`$ edges, and every kept monomial is a clique. In each induced subgraph a minimum-degree vertex has degree at most $`\sqrt{2(s+1)}`$, by counting edges. Deleting such vertices successively, each nonempty clique is determined by its first deleted vertex and a subset of the remaining neighbors. This proves (6), also immediate for empty sets. The bound is needed at **each** projection, as the final cardinality alone need not dominate the earlier ones.

## 3. A small determinant identity for the retained signals

We give the size accounting for one relation on the recorded bits in (2). No price or objective is passed to this relation. It uses only $`q_i,v_i`$ through $j$ in the given comparison list, for the fixed dimensions (4) and the direct coefficients (5).

On binary endpoint data impose the following implication. If all $`q_i\ge1`$ through $j$ and the preceding rank is at least $`d-s`$, then the polynomial

```math
                  \prod_{x\in E_{k-1}}(t+b_x^\top v_j)              \qquad (7)
```

has nonnegative coefficients. Here the pin is understood and the empty product is one. This condition is exact for nonnegativity of the indicated factors' constant terms. A negative one would give a strictly positive root of a monic polynomial with nonnegative coefficients. In particular a first negative pairing as in section 1 violates this condition at any pin of that word.

For completeness, the following dimension count justifies why enforcing (7) at Boolean endpoints takes only polynomially many gate identities. A list of all the physical words in advance would not give this bound. Work with rational vector spaces of functions on $`E_l`$. Use a basis of zero-one-valued functions, and retain the matrices for multiplication by each of the first $l$ coordinate indicators in this basis. Only these matrices and the dimension are needed, without naming any point or diagonalizing any matrix.

* At $l=0$ the space has dimension zero or one according as the first slot can be one. At the next projection the function space on $`E_l\times\{0,1\}`$ is a direct sum of two copies. The old coordinate matrices act on both copies, and the added coordinate acts by zero and identity respectively.
* The image of the linear moment space on the next slots has defining linear equations, by rational linear algebra. For each equation form the multiplication matrix of its left side using the constant, single and pair matrices on the direct sum. Quotient the direct sum by the **sum of the images** of those matrices. Indeed every pattern at the next stage projects into $`E_l`$. In the point basis a multiplication image is exactly the space of functions supported where that equation fails. The sum therefore consists of all functions vanishing on $`E_{l+1}`$. The quotient is precisely restriction to $`E_{l+1}`$, and all old and new coordinate matrices descend. Select independent cosets of the direct sum basis. Their restrictions are again zero-one valued.
* On the final space let $D$ be multiplication by $`b^\top v_j`$ from (5). Then (7) is $`\det(tI+D)`$, independently of the basis, by looking in point coordinates for the proof.

All these spaces have dimension at most $2M$ during a step. In a restricted basis of size $m$, the coordinate matrices have rational entries with numerators and denominators at most $m!$ in absolute value. In point coordinates each column is the solution of a change of basis with a nonsingular zero-one matrix and a zero-one right hand side, so Cramer's rule applies. This prevents growth across projections. The original linear equations have polynomial bit length by the supplied word sizes. The projected equations can each be taken directly from that original space by minors, with polynomial bit length. Image spans, coset bases and descended matrices use rational rank and basis changes on polynomial size matrices. The same minor bounds apply within each step after clearing denominators. For (7) even the values at the integers from zero through $m$ and interpolation suffice. Ordinary elimination with reduced fractions has polynomial bit size here, since pivot entries and Schur complements are ratios of minors. All dimensions and bit bounds are polynomial in $r$ at fixed $c$. Thus these matrix identities and coefficient signs have polynomial-size Boolean tests by bounded integer arithmetic, with rank choices resolved in a fixed slot order. The implication is vacuous at ineligible rank or nonpositive $q_i$. No word identification is required.

## 4. One polyhedral lift, including inexact copies

Start with the supplied comparison epigraph and the nonnegative pair inequalities. At a graph contact every retained value is forced by [componentwise minimality](refit.md#4-one-polynomial-refit-with-all-words-and-actual-losses). For **each** copy and each of the final $s$ indices $j$, put $`a=A_j`$. Write $u$ for each represented bit of $`q_i,v_i`$ at its original scale $`A_i`$ for $`i\le j`$. At true signals these satisfy $`0\le u\le A_i`$. Use the retained contraction comparisons

```math
           D_0=\sum_{i\le j}(C A_{i+1}-A_i)_+ .
```

For each bit introduce $`e_u,c_u`$ and impose

```math
     0\le e_u\le u,\quad e_u\le A_i-u,\qquad
     0\le c_u\le a,\quad c_u\le u,\quad a-c_u\le A_i-u+D_0 .          \qquad (8)
```

Here $`a-A_i\le D_0`$ follows by telescoping with $`C\ge1`$. Thus at true signals we can always take $`e_u=\min(u,A_i-u)`$ and $`c_u=\min(u,a)`$. At clean endpoints with $`D_0=0`$ the bit $`c_u`$ is forced to the corresponding endpoint at scale $a$, and $`e_u=0`$.

For each pin put the implication of section 3 on the $`c_u`$ at this scale. Concretely use variables in $`[0,a]`$, complement $`a-x`$, and for a conjunction of $x,y$ require $`0\le z\le x,y`$ and $`z\ge x+y-a`$. These are linear inequalities and give the unique intended Boolean values at scaled endpoints. Denote the output indicating **failure** of the implication by $F$. Require

```math
                    F\ \le\ M_0\left(D_0+\sum_u e_u\right).          \qquad (9)
```

We verify that one finite $`M_0`$ works in all extra systems simultaneously.

**Actual mixtures.** Use true signals, the choices after (8) and the minimum for each conjunction. These give nonnegative continuous piecewise affine functions on the compact direct price simplex. If the right-hand parenthesis vanishes, all original bits in the prefix are endpoints and contraction holds. At $a=0$ the output is zero. Otherwise all preceding scales are positive. The residual equation in (2) is exact for endpoint bits even without success of this copy, by (20) and (27) of the supplied graph. When the implication is active, all $`q_i\ge1`$. For each direct profile of (7), all earlier pairings vanish and (3) holds at $w$. Its left side is nonnegative by the known winner on **every** mixture. The residual bound therefore precludes a negative integer $`b_x^\top v_j`$. Thus $F=0$ in all cases of zero parenthesis. On a common finite subdivision take the maximum ratio at all vertices with positive denominator, including zero as an option. Affinity on each part proves (9) throughout. Take one such constant over the finite indices, copies and pins. There is no bit-cost or uniform-in-size claim for it.

**Contacts to be tested.** At any nonzero contact with a retained winning $z$, use the copy from section 1. If a word sign failed there, a nonempty mode $01$ word would fail. Choose one of its pins and the index $j$ in (3). In that system $`a\gt0`$, $`D_0=0`$ and all $`e_u=0`$ by (8). The preceding rank qualifies by (4). The failed sign forces $F=a$ by (7), contradicting (9). At zero the signs hold directly.

The lift is homogeneous and has polynomial cost, since the graph has $`d(d-1)+1`$ copies, polynomial bit lengths and a polynomial epigraph lift, with at most $`sk`$ systems per copy. By the [contact argument](contact.md#1-an-exact-contact-condition) at `f1b87864983e3a38c79374621cf80d03c950fbcd`, use finite conic generators to choose one dilation paying every retained pair of word and vertex. Supporting multipliers give the fixed columns and preimage slacks give one common row dictionary. This includes arbitrary small positive gaps, ties and changes of optimizer. The proof requires no effective selection of a successful copy on a row.

## Checks, provenance and remaining issue

[Dimension.lean](Dimension.lean) checks the endpoint contradiction, zero-scale implication, dimension inequality in (4) given the expansion, sign implication for a monic product and two clipping facts. The six axiom reports used only `propext`, `Classical.choice` and `Quot.sound` at trust zero. In [finite controls](dimension.py), seven fixed direct profiles have eight possibilities at the first three projected labels and only seven after the fourth. The check verifies 196 multiplication identities in a nondiagonal basis, 12,159 direct mixture entries, 579 signed contrasts of actual rows for the polynomial sign identity, 21 moment rank cases and 224 clipping cases. They check the indicated components, without instantiating the external graph or the full extension. The supplied intermediate premise is external. The spanning-label extension, general down-set bound, matrix restriction, representation size, lift and common-scale application are hand arguments.

The monomial count is elementary. Compare the relationship between [shattering and the Hilbert function, Moran and Rashtchian, Sections 1–3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol058-mfcs2016/LIPIcs.MFCS.2016.70/LIPIcs.MFCS.2016.70.pdf#page=3), and the stronger edge-count estimate in [Wood, Theorem 2](https://users.monash.edu/~davidwo/papers/Wood-GC07.pdf#page=3). The [single-round test](refit.md) at `d24b6a8278575f5daf80445000cbb2f88f99647e` uses separated pin frequencies. Here there is no such separation assumption. Instead the dimension of the zero face forces a long block of vanishing pairings and controls the dimensions of the projected direct label spaces. The argument gives no polynomial bound for all possible low-dimensional zero faces. It concerns the named mixed losses and this one body only.

I checked the program and historical indices for moment projections, spans, shattering and clique bounds, with a staleness warning on local history. Academic comparisons included Hilbert functions and clique counts and citation checks for arXiv `1511.08245`, `math/0602191`, DOI `10.4230/LIPIcs.MFCS.2016.70` and `10.1007/s00373-007-0738-8`. Reference results were sparse. The arXiv supplement went through 29 December 2026, S2AG CS through 10 November and Crossref links through July. The [source limits on the external graph](payment.md#6-verification) remain. Priority and independent review are open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/dimension.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Dimension.lean")
node graph/github_math.cjs "$d/dimension.md"
```
