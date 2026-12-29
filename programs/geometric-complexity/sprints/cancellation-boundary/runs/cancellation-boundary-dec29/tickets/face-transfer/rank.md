# How much of the cut face must the summand span?

**Independent of a network assumption.** Let $`U_N`$ be the complete cut polytope and let $`U_N+Q=R`$ with any nonempty polytopes in its edge coordinates. Let $`c=\binom N2-\dim Q`$. For $`2\le t\le N`$ put

```math
L=\lceil\log_2(8t)\rceil,\qquad M=128tL .
```

The following implication concerns a single arbitrary real pair.

```math
c\ge16NM \quad\Longrightarrow\quad
\mathrm{xc}(R)\ge (3/2)^{t-1}.
```

Consequently polynomial ordinary size on the positive side requires the negative summand to have codimension $`O(N\log N\log\log N)`$ as $N$ grows. Take $t$ just large enough that the lower bound exceeds the polynomial. This assertion also holds for the projected negative face of **every** [mixed correlation copy](paths.md), in dimension $`\binom{n+1}2`$ with $`N=n+1`$, by the common-pair map and the invertible [cut correspondence](directions.md#a-family-of-disjoint-direction-spaces). No hypothesis on the number of edges, coordinate axes, bit lengths or auxiliary variables is needed.

## The linear algebra needed

Quotient the edge space by $`V=\mathrm{span}(Q-Q)`$. Write $W$ for the quotient, of dimension $c$, and $`z_{vw}=z_{wv}`$ for the images of the coordinate units. Set $`z_{vv}=0`$. Define the symmetric bilinear map

```math
B(a,b)=\sum_{v,w} a_v b_w z_{vw}.
```

We will find $t$ nonempty blocks partitioning the labels and signs on the labels such that, for their signed indicator vectors $`a_i`$, all $`B(a_i,a_j)`$ with $`i\lt j`$ are linearly independent. Here the inputs are in $`\{0,1,-1\}^N`$ with disjoint supports.

Why this suffices follows directly from the cut geometry. Within each block require same-side placement for equal signs and opposite-side placement for opposite signs. Penalize each mismatch by the appropriate cut coordinate or its complement. This face is an affine copy of $`U_t`$. On a cross pair the cut indicator is the block cut indicator or its complement according to the product of signs. Consequently its direction space $D$ maps injectively to $W$ by the asserted independence, so $`D\cap V=0`$. The relative interior of its exposing cone in $`D^\perp`$ contains a direction nonorthogonal to every edge of $Q$. In fact every such edge is in $V$ and nonzero. As in [the direction test](directions.md), the sum exposes a translate of this cut face and its ordinary cost follows from [Kaibel and Weltge](https://arxiv.org/pdf/1307.3543v6#page=3). A translation or complement in the description of this face is used only for ordinary extension complexity.

## Choosing signed blocks

We give the rank argument with slack in the constants. Assume $`c\ge16NM`$. After choosing $j$ blocks let $U$ be the unused vertices and set

```math
H_i=\mathrm{span}\{B(a_h,e_v):h\le i,\ v\in[N]\},\qquad H_0=0.
```

These spaces use **all** vertices and never change once defined. Let $d$ be the rank of the edges inside $U$ modulo $`H_j`$. For each $`i\le j`$, let $`r_i`$ be the rank of the columns $`B(a_i,e_v)`$ with $`v\in U`$ modulo $`H_{i-1}`$. We maintain
$`d\ge c/2`$ and $`r_i\ge M`$ until the final step. Initially $d=c$.

For the next block $b$ we require simultaneously, for all $`i\le j`$,

```math
B(a_i,b)\notin H_{i-1}+\mathrm{span}\{B(a_i,a_h):i\lt h\le j\}.\qquad (1)
```

These requirements prove independence when the construction ends. In a dependence, use the largest first index $i$ with nonzero coefficients, then the largest second index with that first index. Every term with smaller first index lies in $`H_{i-1}`$, contradicting (1).

### Each step except the last

Pick a vertex $`v_0\in U`$ whose edges into $U$ have rank $`A\ge d/N\ge8M`$ modulo $`H_j`$. This exists since the union of the stars spans those edges. Set $`p=1/(32t)`$. Independently on each other unused vertex choose $`\xi_v`$ equal to zero with probability $1-p$ and equally likely to be either sign otherwise. Take $`\xi`$ zero elsewhere. The candidates are $`b=\xi\pm e_{v_0}`$. Write $U'$ for $U$ after removing the common support of these candidates.

The following events can be achieved together.

1. **Preserve the edge rank.** Choose a basis from the $d$ edges. Removing the anchor loses at most $N$ basis elements. The expected number lost to the random support on the other vertices is at most $`2pd`$. With failure probability at most $`1/4`$ this latter loss is at most $`8pd`$ by Markov.
2. **Preserve each column rank.** Choose witness bases among the $`r_i`$ columns and among the $A$ anchor columns. In a basis of size $r$ the anchor costs at most one. If $X$ counts the other deletions, $`\mathbb E[2^X]\le(1+p)^r\le e^{pr}`$. Thus $`\Pr[X\gt8pr]\le e^{-4pr}`$, since $`8\log_e2-1\gt4`$. Sum this bound over at most $t$ bases, all of rank at least $M$.
3. **Satisfy (1) for both signs.** For each $i$ quotient the map $`v\mapsto B(a_i,e_v)`$ by the space on the right of (1). After omitting $`v_0`$ it still has at least $`r_i-t\ge M/2`$ independent columns. For either fixed sign condition on all random coordinates outside a chosen independent set. Vanishing in this quotient specifies at most one tuple of the remaining coordinates. Its probability is at most $`(1-p)^{M/2}\le e^{-pM/2}`$. Use a union bound over at most $2t$ tests.

The total failure probability is at most $`1/4+t e^{-4pM}+2t e^{-pM/2}\lt1`$ since $`pM=4L`$. The bases and quotient tests precede the random choice. No independence across tests is required.

Choose such a support and signs. On $U'$ the difference of the two candidate column maps modulo $`H_j`$ is twice the anchor map. By rank subadditivity some choice of sign yields new column rank at least $`(A-1-8pA)/2\ge3M`$. Keep that sign. The new block is nonempty. Enlarging $`H_j`$ to $`H_{j+1}`$ costs at most another $N$ dimensions in the unused edge rank. Consequently

```math
d_{\rm new}\ge (1-8p)d-2N,\qquad
r_{i,\rm new}\ge (1-8p)r_i-1\quad (i\le j).
```

For clarity, these updates maintain the claimed bounds cumulatively. In at most $t$ steps the edge rank is at least $`(1-8pt)c-2Nt\ge c/2`$. A column family starts at rank at least $`3M`$ and retains at least $`(1-8pt)3M-t\ge M`$. This closes the induction.

### Last block

Use all remaining vertices with independent fair signs. They are nonempty by the edge rank. For any earlier $i$ the quotient in (1) still has at least $`M-t`$ independent columns. The same conditioning now gives failure probability at most $`2^{-(M-t)}`$ for each of fewer than $t$ requirements. Thus a simultaneous choice exists, proving the assertion. Randomness was used solely to prove existence of a face. There is no search over objective optima.

## Scope, near failure and use in the mixed face

* **Why coordinate counts miss this.** For variation consisting of all $`(s_i+s_j)_{i\lt j}`$, every coordinate can move. In blocks of size at least three, zero internal variation already forces all $`s_i=0`$ by triangles. Thus even the unsigned test works. The general lemma needs no axis with constant value.
* **Where the method runs out.** Let the variation subspace be all coordinates away from a fixed set of $`t-2`$ hubs. Its codimension is $`\binom N2-\binom{N-t+2}2`$, of order $Nt$ for $`3\le t\le N`$. Any partition into $t$ blocks has two blocks avoiding the hubs. Their cross direction, with any choice of signs, lies entirely in this subspace. Thus the sufficient codimension is within a logarithmic factor for this injectivity argument. This example supplies no cheap positive lift.
* **Generic mixed faces.** For any specific affine copy $F$ in the [path construction](paths.md), perturb its exposing direction within the relative interior of its cone to avoid every edge direction of the original summand outside $`\mathrm{span}(F-F)`$. These are finitely many proper hyperplanes. The resulting auxiliary face has all its differences in $`\mathrm{span}(F-F)`$ by edge connectivity. The selector is injective there. Thus small positive cost forces an actual face of the original summand in that direction space of dimension at least $`\binom{n+1}2-O(n\log n\log\log n)`$. The claim holds separately for every such copy. It does not add inequality counts across faces.
* **Adding a common summand.** Dimension can be made maximal just by adding a box. But if a summand splits into a component with polynomially many edge directions and a residual component, one can first remove the former on a linear-size cut face by [the shift test](directions.md), then apply this bound to the residual projection. This continues to hold for a component with polynomial-budget bounded-depth support by the repeated version. No decomposition into such components is forced. The missing step is still a cost for all these high-dimensional tied faces in one lift.

[rank.py](rank.py) checks all 1701 partitions of eight labels into four blocks with two or three hubs, the dense star example and all signed block cuts for one twelve-label instance, a fixed grouping where signs restore rank from zero to three, and 6561 two-by-two tests of the anchor inequality (448 tight at rank two). Run `python3 -B rank.py` in this directory. These are exact checks of particular steps, not a formal proof of the rank lemma. The argument is independent of the signed network depth comparison and carries no priority claim.
