# Fixing the missing scalar on actual sections

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author result on a proper family.** The [SWITCH trace proof](../om-switch-outer/trace.md) at `d1ce277fa` admits the following transfer to the [specific centered addition](radial.md#domain-and-premises). We use the [DUAL contact test](../om-dual-losers/contact.md#1-an-exact-contact-condition) and its [treatment of comparison endpoints](../om-dual-losers/conditional.md#4-imposing-the-test-in-one-cone) at `f7042b78f`. Only the existing V4 zero-function signals on the given copies of $L$ are assumed. All price rows are the original mixtures.

Let $`\mathcal F`$ be a nonempty finite list of integer coefficient vectors $f$ on pairs satisfying

```math
                    0\lt f^\top e,\qquad \|f\|_1\le n^4 .
```

Keep every actual mixture $w$ satisfying $`f^\top w=0`$ for **some** list member. Include every segment from the uniform tie to any such row. For $`1\le s\le k-2`$ write $`h_*=\lceil k\log(d+2)/(s+1)\rceil`$. On this entire union one dictionary pays all the joint columns with all true losing deficits on one dilation of $L$, at width

```math
                     |\mathcal F|\, k^{O(s+h_*)}.                     \qquad (45)
```

The same order suffices on the normalized table by [projection](radial.md#equality-of-orders). With $`s=\min(k-2,\lceil\sqrt{k\log(d+2)}\rceil)`$ the factor beyond the list is $`\exp(O(\sqrt{k}\log^{3/2}(k+2)))`$. This covers simultaneously **all rows with an absent pair** and, for example, every row with any tight nonzero word on at most $s$ labels. Use the coordinate vectors and all such [integral word coefficients](../om-kernel-boundary/center.md#a-fixed-comparison-on-differences), numbering $`k^{O(s)}`$. No assumption is placed on the number, incidence rank or weight ratios of supporting masks.

## Returning from differences

Fix one $f$ and a least pair position $j$, using the notation of [equation (3) of the centered proof](../om-kernel-boundary/center.md#a-fixed-comparison-on-differences). Work on the original epigraph of $L$ with variables $`(y,t)`$. Impose $`y\ge0`$, $`y_i\ge y_j`$ for every $i$ and $`f^\top y=0`$. For a vector $z$ in the padded difference space, let $E$ drop the padding and insert a zero at $j$. Set

```math
          Bz=Ez-\frac{f^\top Ez}{f^\top e}e,\qquad
          z_0=I_0 A_jy,\qquad Bz_0=y .                               \qquad (46)
```

Indeed $`Ez_0=y-y_je`$. Without the section equation, $`Bz_0=y-(f^\top y)e/(f^\top e)`$. Write $`b_x`$ for the integral coefficient vector of the direct word loss multiplied by $`r(r-1)`$. Then $`\|b_x\|_1\le n^4`$, and the form

```math
                  p_x^\top z=(f^\top e)b_x^\top Ez
                                 -(b_x^\top e)f^\top Ez               \qquad (47)
```

has integral coefficients of one-norm at most $`2n^8\le H_0`$. Its sign is the sign of $`G_x(Bz)`$. This uses the existing size $`N=12n^2`$ of the centered comparison, without changing the input.

We seek a homogeneous lifted cone inside that epigraph containing the graph of every actual row on this section and chart, and such that **every graph contact in the cone has nonnegative direct word readings**. This suffices by the [contact test](../om-dual-losers/contact.md#1-an-exact-contact-condition). To recall the argument, test finite generators including both signs of any lineality. For each $l$, $`t-y^\top l`$ is nonnegative and vanishes only at contact. A single finite multiple added to each word reading gives nonnegativity at all generators simultaneously. Cone duality expresses these shifted columns by the lifted inequality slacks at actual rows. This uses no other price rows.

## Sign transfer on one live prefix

At graph contact the comparison epigraph forces the retained signal values. Indeed each summand must attain its support and each comparison maximum in its epigraph is then minimal, as in [the epigraph check](../om-dual-losers/refit.md#4-one-polynomial-refit-with-all-words-and-actual-losses). For the copy indexed by $j$ the input is $`z_0\ge0`$. On nonzero input the pointwise comparison premise supplies a successful sequence through termination. In [the original notation](../om-kernel-boundary/center.md#a-basis-on-this-chamber), use $`R_0=z_0`$, $`a_i=\|R_{i-1}\|_\infty`$, $`P_i=\prod_{j'\le i}q_{j'}`$,

```math
      R_i=q_iR_{i-1}-a_i v_i,\qquad
      q_i\ge1,\quad v_i\text{ integral},\quad C a_{i+1}\le a_i,\qquad
      C=16H_0+2 .
```

At prefix $i$ ending with $`a_i\gt0`$ call $z$ admissible when

```math
          \left\|z-v_i-\sum_{j'\lt i}\lambda_{j'}v_{j'}\right\|_\infty
                     \le1/C,\qquad \lambda_{j'}\ge0 .                \qquad (48)
```

We require that for every direct mode $01$ word there be an admissible $z$ with $`G_x(Bz)\ge0`$. The array may depend on the word. At the first nonzero integer pairing $`p_x^\top v_i`$, this requirement forces that pairing to be positive by (47)–(48), since the possible error is at most $`H_0/C\lt1`$. Also

```math
        P_i p_x^\top z_0 = a_i p_x^\top v_i + p_x^\top R_i .
```

The last term has magnitude at most $`H_0 a_i/C`$. Thus the original contact has positive word value. Vanishing through termination gives zero. The other modes hold by $`y\ge0`$, and $`z_0=0`$ implies $y=0$.

Conversely at an actual point in this chart and section, for **any** prefix with valid endpoint data, positive scales and weak contractions, the vector $`z=P_i z_0/a_i`$ satisfies (48) by unrolling. The array $`Bz=(P_i/a_i)y`$ is a positive multiple of the actual mixture. This conclusion uses exactness of the retained recurrence at endpoints, even for a copy whose other steps are inexact, as in [DUAL's endpoint argument](../om-dual-losers/dimension.md#4-one-polyhedral-lift-including-inexact-copies).

## Forcing the requirements

At unit scale for a binary prefix use [SWITCH sections 2–4](../om-switch-outer/trace.md#2-a-certificate-for-one-family-of-words) with the following single substitution. The pair array for (5) there is $`Y=Bz\ge0`$ for some $z$ satisfying (48). The short intersection inequalities, output bits, counts of mandatory labels and changes of the optional sets are unchanged. In detail, at a leaf with mandatory $U$ and optional $D$ the certificate has nonnegative masses on traces $`S\subseteq D`$ of size at most $s$. Total mass is bounded above by $`G_U(Y)`$, each singleton mass below by its incident frequency less the pairs to $U$, and each pair mass above by the corresponding entry of $Y$. Here $`G_U`$ denotes the mode $01$ reading. Expansion against the nonnegative hit loss on a trace proves every required sign on that leaf. If every supporting mask missing $U$ has at most $s$ optional hits, the scaled actual masses on those misses satisfy the inequalities at the actual representative above.

The two polyhedral witnesses of [SWITCH (6)](../om-switch-outer/trace.md#3-why-the-bit-has-a-small-polyhedral-description-at-contact) force the true feasibility bit of the leaf at fixed binary data. The section substitution is linear, so the system still has only affine dependence on the bits. The recursive test at positive depth removes labels whose child with that label mandatory has bit one. It uses $k$ rounds, then the leaf on the stable remaining set. By the first removal among a word's optional labels, or the final leaf if none, acceptance gives the required sign for that word. At an actual representative fix a decomposition on at most $d+1$ masks. If $N'$ of them miss the mandatory set and have more than $s$ optional hits at stability, some remaining label meets at least $`(s+1)N'/k`$ of them whenever $`N'\gt0`$. Thus [the depth estimate (8)](../om-switch-outer/trace.md#4-nested-word-families) still gives acceptance on every actual representative by depth $`h_*`$. The cost per prefix is $`k^{O(s+h_*)}`$.

For precision on the row side, include a system at **every** copy and prefix of the retained signals for the chart. Follow [DUAL (8)](../om-dual-losers/dimension.md#4-one-polyhedral-lift-including-inexact-copies) through that prefix with scale $`a=a_i`$. For each original bit $u$ at scale $`a'`$ (its step's scale) require

```math
 \begin{aligned}
    D_0&=\sum_{j'\le i}(Ca_{j'+1}-a_{j'})_+,\\[0pt]
    0&\le e_u\le u,\qquad e_u\le a'-u,\\[0pt]
    0&\le c_u\le a,\qquad c_u\le u,\qquad a-c_u\le a'-u+D_0 .
 \end{aligned}
```

The positive parts in $`D_0`$ are the **retained** contraction values. Use the unrelaxed scaled validity flags of [the conditional proof](../om-dual-losers/conditional.md#4-imposing-the-test-in-one-cone) with output $F$ for invalid integer data, in particular a nonpositive $q$. The additional leaf and depth systems, including root acceptance, are homogenized at $a$ with input bits $`c_u`$. Allow error $`K(D_0+\sum_u e_u+F)`$ on each of their inequalities, both ways on equalities. At successful live endpoints every preimage forces this allowance to zero. The scaled bits are the forced true bits. Thus the contact proof applies.

For completeness take the finite vertices of the section of the actual mixture simplex on each closed winning cell in the chart. Use true comparison signals there. Set $`e_u=\min(u,a'-u)`$, $`c_u=\min(u,a)`$ and use the smaller input for each conjunction. This is feasible by telescoping the contraction terms. At zero allowance with $`a\gt0`$ all earlier scales are positive, original bits are endpoints, the data are valid and (48) has the true representative. The recursive systems are therefore feasible. At $a=0$ zero additional variables suffice. For positive parenthesis take a common finite $K$ large enough to permit zero additional variables at all such vertices. Interpolation of entire feasible preimages extends the lift on each cell. This proves completeness without a uniform separation along the continuum.

There are only polynomially many copies, bits, prefixes and charts. Combine the groups for the charts and list members by row restriction, appending ordinary deficit factors to equalize all scales. [Uniform interpolation (3)](radial.md#equality-of-orders) costs one more factor. This proves (45).

## A boundary test that the list can miss

A subexponential list need not contain an equation for every actual boundary even if the norms were unrestricted. In fact any list covering all such rows and their uniform segments must be exponential when every member has $`f^\top e\ne0`$.

Fix a set $V$ of size $r$ and take the face of all mixtures on masks with one or two hits in $V$. The word on $V$ in mode $01$ is tight. Its equation is the **only** homogeneous equation up to scale on this face. To see this, write $Z$ for the $2r$ labels outside $V$, and suppose an edge weighting sums to zero on all the indicated masks.

* With one label of $V$ fixed, varying it shows that differences of two cross rows sum to zero on every $`(r-1)`$-subset of $Z$. Thus all cross rows agree by exchange and summation. Write $`z_j`$ for the common entries.
* The weights on $Z$ are then $`-(z_i+z_j)/(r-2)`$. This gives the needed sum on every $`(r-1)`$-subset, and uniqueness follows from [the pair spanning argument](../om-kernel-boundary/center.md#a-fixed-comparison-on-differences), since $`2\le r-1\le2r-2`$.
* On fixing two labels of $V$, the remaining contribution on any $`(r-2)`$-subset of $Z$ equals $`(r-1)/(r-2)`$ times the sum of its $`z_j`$. Thus they too are constant. The internal weights on $V$ are now determined.

The face has positive mixtures containing every pair. Its points cannot be obtained by a strict interpolation from uniform since the word is tight. A finite union of hyperplanes covering its relative interior must include its equation. The faces for different $V$ are distinct. Indeed the one-hit and two-hit requirement for another $r$-set cannot hold on all these masks. If $V$ differs from that set, pick one label in the difference and $r-1$ labels outside their union, giving zero hits in the other set. Thus at least $`\binom{3r}r`$ equations would be needed. This is a limitation of the list transfer alone. The full body could pay a collection of such sections simultaneously by other means.

[Section.lean](Section.lean) checks the scalar reconstruction, sign conversion, size estimate and two first-nonzero implications. Five declarations passed at trust zero on Lean 4.19.0 with warnings as errors, using only `propext`, `Classical.choice` and `Quot.sound`. The comparison premise, lifted substitutions, rank assembly and boundary count are hand arguments using the cited author results. Priority and independent review remain open.
