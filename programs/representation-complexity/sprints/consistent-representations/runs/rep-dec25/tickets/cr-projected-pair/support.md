# The support cutoff allows a projection on the same source

COINS · `rep-dec25/cr-projected-pair` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate transfer test

Take exactly the source in [the projected obstruction](projection.md#source-and-graph-response), including all visible segments. Change only the powers available to the projected coordinates. Use [SYNTH's support formula](../cr-cluster-prior/supports.md#apply-subset-inversion-after-marginalization) at `f14c46ab766a5420c22ab9a028381ac9866d9081`, extended by the same finite formula to real $`|p|\le1`$. For a set $U$ of internal vertices let $`Z_U`$ evaluate the normalized source with perturbations on $U$ alone. Write

```math
C_p=\sum_{S\ {\rm admissible}}\;\sum_{U\subseteq S}
(-1)^{|S|-|U|} Z_U^p,\qquad
S\ {\rm admissible}\iff
\text{each component of }S\text{ has fewer than }K\text{ vertices}. \qquad (9)
```

Here $S$ can be large in total. The cutoff keeps **all multiplicities** inside the permitted components. This distinction defeats the projection obstruction on this family.

**Claim.** With (9) there is a real projected pair of dimension one with dot product one. Both coordinates use only products of two powers with exponents adding to the required $`\pm 1/2`$. Polynomially many products suffice, and both signs of the correction in (19) admit polynomial compatible square lists with all outputs charged. The proof uses source-specific real coefficients. This is a new family-specific transfer test, independent of any general exact upper bound. SYNTH supplied the support formula and relative approximation, without this projection claim.

## Effect on the segments

Separate regions by the same unmarked spacers. A support involving an inert site has zero coefficient by pairing subsets differing at that site. Distinct components use disjoint hidden indices, so the inner differences multiply over components. Each segment has $`\ell=K-1`$ internal sites. Every subset within it is admissible, and the full subset sum telescopes to the exact segment power. Thus, writing $`Z_s`$ for the product of the exact segment values and $`C_p^g`$ for (9) on the graph, one has

```math
C_p=Z_s^p C_p^g,\qquad C_p C_{u-p}=Z_s^u C_p^g C_{u-p}^g.
```

In particular no visible selection of segments distinguishes the exponent split at fixed $u$. The [probe equation (2)](probe.md#a-curve-of-legal-settings) fails for these powers. We next show the stronger conclusion that the graph part can be made constant by projection.

## The graph as a finite sum of exponentials

Let $V$ be the set of internal vertices of the graph block of height $b$. Write

```math
A=1+\delta/2,\qquad
\epsilon=\prod_{v\in P}\frac{\delta}{2q_v A},\qquad
B_W(t)=\sum_{\substack{S\subseteq W\\ S\ {\rm admissible}}}(t-1)^{|S|}.
```

The product is the same for every edge path $P$, by the level counts in [the graph construction](../cr-fixed-contrast/slice.md#one-common-source) at `b3f74fc58dd0b35a4a27775d97cf63be99beb36a`. Group edge occurrences by their **set of internal path vertices** $P$. Even different endpoint pairs can share that set when the leaves are siblings within each half. Use the integer

```math
m_P=\sum_{ij:\,P_{ij}=P}\sigma_i\sigma_j,\qquad |m_P|\le L=2d ,
```

where $`d=4096`$ is the graph degree counting multiplicities. The bound follows because the left endpoint belongs to a specified pair of sibling leaves. Put $`n_m=\#\{P:m_P=m\}`$, possibly zero, and $`\lambda_m=1+m\epsilon`$ for $`-L\le m\le L`$. For one such $P$, write $W$ for $V$ minus the path and all its neighbors. The induced forests for different paths are isomorphic. Then

```math
C_p^g=
B_V(A^p)
+A^{\ell p} B_W(A^p)
\sum_{0\lt |m|\le L} n_m(\lambda_m^p-1).
\qquad (10)
```

To verify (10), first use only the spin-independent background $`Z_U=A^{|U|}`$. This gives $`B_V(A^p)`$. By the graph contraction, a spin contribution to a restriction requires all of some path. A component containing one path has reached the maximum size $`\ell`$, so it can contain no other *distinct* path. The change to the inner difference for that path is exactly $`A^{\ell p}(\lambda_{m_P}^p-1)`$, since no proper subset sees the path. Remaining admissible components are in $W$ and contribute their background terms because every path meets the root. Summing gives (10). Grouping by path must precede taking the power. A check that grouped by graph edge alone gave a wrong answer on four pairs of sibling leaves.

Write $`\nu=\deg B_V`$ and $`\rho`$ for the lowest exponent of $t$ having nonzero coefficient in $`B_W`$. Both polynomials are nonzero since $`B_V(1)=B_W(1)=1`$. We will use

```math
\nu\gt\ell+\deg B_W. \qquad (11)
```

Indeed the degree is the largest size of an admissible set, as every maximal-size choice contributes positively to the leading coefficient. Start with a largest choice in $W$ and the path $P$. Remove the root from the path, and in each half add the sibling of the bottom internal vertex of $P$. For $`b\ge3`$ each added vertex has no internal child, is outside $W$, and has only its parent on the path as an internal neighbor. The two resulting path components each have $b$ vertices, still below $`K=2b`$. The new set has gained one vertex in total, proving (11).

## Distinct frequencies recover the nonzero counts

Expand (10) as $`\sum_\xi d_\xi(x)\xi^p`$ with positive bases. The possible pure bases are $`A^j`$ for $`0\le j\le\nu`$. The shifted ones are $`A^{\ell+j}\lambda_m`$ for $`\rho\le j\le\deg B_W`$ and $`0\lt |m|\le L`$. Including zero coefficients is harmless. The list has $`O(L|V|)`$ elements. For sufficiently large $b$,

```math
\left(\frac{1+L\epsilon}{1-L\epsilon}\right)^2\lt A,\qquad
L^2\epsilon\lt 1.
```

This holds since $`\epsilon\le(\delta/2)^\ell`$ and $`A\gt1`$ is fixed. The bases are distinct, and equality of two ratios requires the same difference of integer powers of $A$. In view of (11), the coefficient of $`A^{\nu p}`$ is a fixed nonzero constant $`c=[t^\nu]B_V`$. For each $`m\ne0`$, the coefficient of $`(A^{\ell+\rho}\lambda_m)^p`$ is $`n_m c'`$ for the fixed $`c'=[t^\rho]B_W\ne0`$.

For each such $m$ the ratio

```math
\frac{A^\nu}{A^{\ell+\rho}\lambda_m}
```

occurs at just that ordered pair of bases. To see this, write a competing ratio's residual factor as $`\lambda_i/\lambda_j`$, allowing zero indices for pure bases. Equality requires $`\lambda_i\lambda_m=\lambda_j`$, hence $`j-i-m=im\epsilon`$. The left side is an integer and the right has magnitude less than one. Thus $`i=0`$ and $`j=m`$. The required integer difference now forces the highest possible pure exponent and the lowest possible shifted exponent.

For $`u=\pm1/2`$ expand

```math
C_p^g C_{u-p}^g=
\sum_{\xi,\zeta} d_\xi(x)d_\zeta(x)\zeta^u(\xi/\zeta)^p .
\qquad (12)
```

Group by the distinct ratios, say $`N'`$ of them. Use samples $`p=ju/(N'-1)`$ for $`0\le j\lt N'`$. There are at least two ratios, and the bases raised to the nonzero step $`u/(N'-1)`$ remain distinct when applied to this list of positive ratios. Thus this is an invertible Vandermonde evaluation, with both exponents allowed. The coefficient of the isolated ratio gives $`c c'(A^{\ell+\rho}\lambda_m)^u n_m`$. After constant rescaling, **each** $`n_m`$ for $`m\ne0`$ is a real linear combination of the graph products. The coefficients do not depend on the word. With the segments restored this gives $`Z_s^u n_m`$.

The sample $`p=0`$ gives $`Z_s^u C_u^g`$. Subtract the recovered nonzero counts with the coefficients in (10) at $`p=u`$. This leaves $`Z_s^u B_V(A^u)`$. It works when some or even all path scores vanish.

## The background is nonzero

For completeness, put $`z=A^u-1`$, so $`|z|\le\delta`$. On any induced vertex set $U$ in the internal tree let $`F_U=B_U(1+z)`$. We prove $`F_U\ne0`$ and $`|F_U/F_{U\setminus\{v\}}-1|\le1/2`$ for every $`v\in U`$, starting with $`F_\varnothing=1`$. Separate the cases that $v$ is absent or lies in a component $J$ of size below $K$. Then

```math
F_U=F_{U\setminus\{v\}}+
\sum_{\substack{J\subseteq U,\ v\in J\\ J\ {\rm connected},\ |J|\lt K}}
z^{|J|} F_{U\setminus N_U[J]} .
```

Here $`N_U[J]`$ is the closed neighborhood. By induction, removing the remaining neighbors and vertices of $J$ from $`U\setminus\{v\}`$ costs a ratio of at most $`2^{4|J|}`$, since the maximum degree is three. The number of connected $j$-sets through $v$ is at most $`9^{j-1}`$ by walking twice around a spanning tree. Thus the deviation of the ratio from one is bounded by $`\sum_{j\ge1}9^{j-1}(16\delta)^j\lt1/2`$. This proves the induction and permits scaling by the constant $`1/B_V(A^u)`$. No input-dependent reciprocal of a truncated power is needed.

## Exact separate costs

The graph value itself is $`Z_g=A^{|V|}(1+\epsilon S)`$ for the original score $S$ on edge occurrences. Put $`c_0=A^{|V|/2}`$. The extracted products give the scalar coordinates

```math
a=c_0 Z_s^{1/2},\qquad b'=c_0^{-1}Z_s^{-1/2}.
```

They pair to one. Using $`J=1`$ in [the same formula (19)](../cr-fixed-contrast/pairing.md#an-exact-real-pairing) at `4e603a4985f1aa52eb56efe98ee18d2c50711bac` gives $`R_{11}=\epsilon S`$. Each of $`1\pm R_{11}`$ has the constant square $`1-E\epsilon\gt0`$ and an edge square $`\epsilon(1\pm\sigma_i\sigma_j)^2/2`$ per occurrence, with $E$ the number of occurrences. Positivity follows by evaluating $`Z_g`$ at opposite spins on the halves. The plus summand in (3) is $`4Z_s Z_g`$, the minus summand zero. No cancellation between separately expensive scalar outputs is needed.

All segment values are strictly positive. On a segment each real power is a product of singleton powers plus a signed correction times the indicator of the all-ones word. Thus the true powers $`Z_s^u`$ use $`O(n)`$ edges on a tree grouping the segments. The expanded squares require $`O((E+1)(n^2+1))`$ edges on that same tree including a separate quadratic compilation and output link for each. If the projected coordinates are formed literally by (12), there are at most $`O(L^2 |V|^2)`$ distinct samples. Each $`n_m`$ is a sum over paths of indicators on at most four endpoint bits. Such an indicator costs a constant number of singleton products extended by ones, and each $`C_p^g`$ has polynomial size on any common graph tree. Products of two such factors can be compiled on the same tree by expanding their singleton products. The extra cost is polynomial even for separate realization of all raw samples. The argument concerns exact real weights, with no precision or stability guarantee.

## Interpretation and replay

The zero-free comparison and support approximation in [SYNTH's transfer](../cr-cluster-prior/supports.md) give a valid alternative to the component-degree approximation. They cannot simply replace the polynomials in the finite quadrature proof. Formula (10) has exponential dependence on $p$. Here a different interpolation works because all graph interactions saturate an admissible component and each segment fits completely. These properties are specific to this family. The [separate inverse obstruction](../cr-cluster-prior/inverse.md) at `cfc11b9ec986e5dddfe460d2e161b1b3985759a0` concerns the original degree-truncated multiplier. Our exact powers on short segments do not invert that multiplier.

[Support.lean](Support.lean) proves that the finite exponential samples recover any coefficient by one word-independent linear functional given distinct geometric nodes. Its trust-zero report gives `propext`, `Classical.choice` and `Quot.sound`. [support.py](support.py) checks (10) by direct subset inversion for complete blocks of heights three and four, with two different degree-three multigraphs. It verifies 576 words, including 33 with all path scores zero, tests every proposed ratio against all ordered bases and checks the background after subtracting the recovered counts. It uses the stated $`\delta`$ with exact rational bases. The small graphs test the formulas without relying on expansion. The general graph reduction, frequency uniqueness, background estimate and size claims await independent review. Run with [the same Lean setup](probe.md#checks).

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-projected-pair
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Support.lean")
python3 -B -Werror "$ticket/support.py"
node graph/github_math.cjs "$ticket/support.md"
```
