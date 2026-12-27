# What a shared prefix would compute

**Claim.** Fix $t$ roles in a common pool of $N\ge 2t$ signs $z_p$. Use ordinary binary selectors or the redundant linear selectors of the [shared-pool family](https://github.com/amcnamara/research-complexity/blob/a9d72b53e57aee7d5900ce9d4f34eee2c1955c91/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-dense/proof.md#family-and-coefficient-model). For an address tuple $a$ write
$`H(a,z)=\prod_{e=1}^t z_{a_e}`$.
Use the formal table polynomial, with a separate pair of variables for **each bit**, including every raw selector bit. Consider a table $F$ equal to

```math
\alpha+\beta H(a,z),\qquad \beta\ne 0,
\qquad (1)
```

where the real constants are independent of the inputs. Known prefix signs can be folded into $\beta$. There are two reductions.

1. For equality on the whole cube, a substitution of constants and variables, followed by one scalar multiplication, gives the permanent of order $`k=\Theta(\sqrt t)`$.
2. Equality just on injections suffices with polynomial overhead if, on each other raw tuple, the table is invariant under permutations of data outside the queried locations. Even the weaker condition (4) below suffices. Arbitrary injection-only completion defeats the fixed-coefficient test.

These are exact arithmetic reductions. They apply even to signed circuits with no scope restrictions computing the **formal polynomial**. They require no bound on $`1/|\beta|`$.

## A single coefficient

Use $`z_p=(-1)^{b_p}`$ for data bit $b_p$. A formal table has a monomial for each bit assignment, the product of the variables for its chosen values. Its coefficient is the table entry. For $`T\subseteq[N]`$, replace the data pairs by

```math
(x_p^0,x_p^1)=(1/2,\,(-1)^{\mathbf 1[p\in T]}/2).
```

Here superscripts label variables. On each fixed tuple of raw words this gives the normalized Fourier coefficient $`\widehat F_a(T)=\mathbb E_z F(a,z)\prod_{p\in T}z_p`$. We suppress raw words in $a$ when there is one chosen encoding per location. For $`|T|=t\gt0`$ and (1) everywhere this is

```math
\beta\,\mathbf 1[\text{the roles map bijectively onto }T].
\qquad (2)
```

Indeed, each location in $T$ needs odd multiplicity, which exhausts all $t$ hits. A constant contributes zero. For whole-word variables one could immediately sum (2) with independent weights per role and location, giving a permanent of order $t$. Raw bit pairs only give **products** of bit weights. The following substitution handles that restriction.

## Two copies of an array

Take the largest power of two $k$ with $`2k^2\le t`$, for $`t\ge2`$. Index $`2k^2`$ locations by a flag, row and column using $`1+2\log_2 k`$ free address bits. Pin all remaining address bits in the array to zero. With a redundant decoder, pin all raw coordinates outside a set of linearly independent columns spanning the output to zero. The remaining bits identify locations bijectively. Use their words as the location labels. This reindexing applies equally to all roles. Pin $`t-2k^2`$ spare roles to distinct locations outside the array. The array and these extra locations form $S$ of size $t$.

Use (2) at $`T=S`$. A fixed bit has weights zero and one in the appropriate order, a free bit weights one and one. Make the following choices.

| Roles | Allowed addresses | Weights |
|---|---|---|
| One per row $i$ | Any left cell in row $i$ | One |
| One per cell $`(i,j)`$ | Left or right copy of that cell | Flag pair $`(1,W_{ij})`$ |
| $`k-1`$ labeled fillers per column $j$ | Any right cell in column $j$ | One |

This uses $`k+k^2+k(k-1)=2k^2`$ roles. Every allowed tuple maps into $S$. At a bijection the row role occupies one left cell in each row. Exactly the corresponding cell roles must switch to the right, as every other left location needs its own cell role. Each column has room for exactly one switch by the filler count. The switched cells therefore form a permutation. Conversely each permutation works with $`((k-1)!)^k`$ choices for the fillers. The evaluated polynomial is exactly

```math
\beta\,((k-1)!)^k\mathrm{per}_k(W).
\qquad (3)
```

All entries $W_{ij}$ are independent indeterminates. Division by the known nonzero scalar is a legal output weight over the reals. Even syntactic multilinearity in the matrix entries is preserved if the input circuit has disjoint bit scopes at products.

## Injections and symmetry of the unused data

Suppose (1) is promised only when the addresses are distinct. For a collision tuple let $D$ be its image. The extra assumption needed here is that for each such tuple with the above allowed words,

```math
\widehat F_a(T)\text{ on }|T|=t
\text{ depends only on }T\cap D.
\qquad (4)
```

The function of this intersection may vary arbitrarily with the tuple. Invariance of $F$ under permuting the unused data suffices by a change of variables. If only the queried signs matter, (2) already holds because $`|D|\lt t`$. More generally (2) works whenever the coefficient of degree $t at $S$ vanishes on collisions.

To use (4), apply the following signed linear functional to the data for each tuple, keeping the same bit weights as above.

```math
L_S(F_a)=
\sum_{|T|=t}\frac{(-1)^{|T\setminus S|}}{\binom{N-t}{|T\setminus S|}}\,
\widehat F_a(T).
\qquad (5)
```

For any proper subset $U$ of $S$ the sum of these weights over $T$ containing $U$ is

```math
\sum_{j=0}^{t-|U|}\binom{t-|U|}{j}\binom{N-t}{j}
\frac{(-1)^j}{\binom{N-t}{j}}=0.
```

Here $`N-t\ge t`$ ensures all denominators exist. On a collision we have $`D\subsetneq S`$. Any function of $`T\cap D`$ is a linear combination of the tests $`\mathbf 1[U\subseteq T]`$ for $`U\subseteq D`$, by inclusion-exclusion. Thus (5) vanishes. On an injection it returns $\beta$, since the unique top coefficient is at $S$. This again gives (3).

There is no exponential summation cost in (5). Substitute $`((1+u)/2,(1-u)/2)`$ at locations in $S$ and $`((1+v)/2,(1-v)/2)`$ elsewhere. For data alone this evaluates the Fourier generating polynomial with powers $`u^{|T\cap S|}v^{|T\setminus S|}`$. Its bidegree is at most $`(t,N-t)`$. Extract and weight the coefficients of $`u^{t-j}v^j`$ by ordinary grid interpolation. A single linear combination of $`(t+1)(N-t+1)`$ evaluated circuits over $\mathbb R$ suffices. Linearity allows the selector substitution in every evaluation. The bound uses only output bidegrees.

### A bounded number of exceptional locations

There is an equivalent description of (5). Choose a uniformly random injection $`\pi:S\to[N]\setminus S`$ and take the inner product of $F_a$ under the uniform measure with

```math
\prod_{p\in S}(z_p-z_{\pi(p)}).
```

Average over $\pi$. For a term replacing $j$ elements, their images form a uniform $j$-subset of the complement. This gives exactly the weights in (5). If the top coefficients depend on intersection with **any** set of fewer than $t$ locations, each pairing has a pair disjoint from this set. Exchanging its two endpoints cancels the terms. Thus that set need not be a subset of $S$.

In particular allow, for each raw tuple separately, arbitrary behavior on up to $c$ additional locations besides $D$, for fixed $`c\ge0`$. Require only that the top coefficients depend on intersection with this enlarged set when $`t-|D|\gt c`$. No symmetry is needed at defects from one to $c$. To see this, write $b$ for the number of equal-address role pairs. Nonempty fibers of sizes $n_i$ give $`b=\sum_i\binom{n_i}2`$ and $`t-|D|=\sum_i(n_i-1)`$. When the defect is at most $c$, we have $`b\le B=c(c+1)/2`$ by concentrating the excess in one fiber. Insert in the role sum the weight

```math
\prod_{j=1}^{B}(1-b/j).
```

It preserves injections and kills these small nonzero defects. Larger defects vanish by (5). Expand the weight as a sum over at most $B$ pairs and enumerate consistent pinned words of the involved roles, keeping their original flag weights. This is linear contraction with polynomial overhead $`(1+t^2 2^{2r})^{O(B+1)}`$ for fixed $c$. No circuit for the unknown exceptional sets is required.

The averaged pairing polynomial itself is classical. Put $S$ last in the coordinate order and use it in increasing order as the top set of [Filmus, Definitions 2.2–2.3 and 3.2](https://arxiv.org/pdf/1406.0142v2#page=4). Every ordered choice of distinct partners outside $S$ is allowed. His basis element divided by their number and multiplied by $`(-1)^t`$ is exactly our average. The application here uses its polynomial evaluation cost and its cancellation on collision tuples.

## Where the promise matters

Without any condition on collisions, the particular contraction (2) can fail even for a sign-valued extension. On all tuples with image inside a fixed $S$ of size $t$, use $`\prod_{p\in S}z_p`$, and use $H$ elsewhere. This is correct on every injection. The top coefficient at $S$ is now the product of the membership indicators $`\mathbf 1[a_e\in S]`$. The same extension defeats (5) for this $S$.

For a single real extension defeating **every** individual top-coefficient test simultaneously, take

```math
F_*(a,z)=\sum_{|T|=t}\left(\prod_{p\in T}z_p\right)
\prod_e\mathbf 1[a_e\in T].
```

On injections this is $H$. At any fixed $T$ the coefficient of degree $t factors across roles. Even summing with separate role weights gives a product of sums, cheaply computed by enumerating the $`2^r`$ words within each role. In (3) this would give $`k^{k^2}\prod_{i,j}(1+W_{ij})`$ before scaling, since there are $`k^2`$ row and filler roles together. One can use $`1\pm\delta F_*`$ with $`0\lt\delta\le 1/\binom Nt`$ to keep entries nonnegative. This example satisfies (4), so (5) still extracts the permanent. These examples demonstrate failures of particular tests. Neither supplies a small circuit for the whole extension.

There is also a cost to a universal linear correction. Keep the array domains and attach $W$ only via the standard cell flags. Allow a sum of $q$ contractions, each with arbitrary **scalar** per-role word weights and a linear functional of the data independent of the words. Suppose this same rule gives a fixed nonzero multiple of the permanent for **every** completion of $H$ on collisions. Apply the rule to tables on these domains of the form $`b(a)\prod_{p\in S}z_p`$, with $`b=1`$ at bijections and arbitrary signs at other tuples. Off the domains extend by $H$. After taking out the flag monomial for each tuple, its scalar multiplier $M(a)$ is a sum of $q$ products over roles. Changing just one collision sign forces its multiplier to be zero. Every permutation monomial must have a bijective tuple of nonzero multiplier. Select one such tuple per permutation and flatten $M$ between the row roles and all others. The selected rows and columns form a diagonal submatrix of order $`k!`$, since mixing different row choices with the wrong complementary roles creates a collision. Hence $`q\ge k!`$. The same bound applies if the two opposite biases are supplied and the rule acts on their difference. This is a bound for that universal linear rule with fixed flag weights. It leaves open more general reductions or arguments that exploit a particular circuit.

## Consequence for the shifted certificate

In the [prefix construction](proof.md), any vertex order has a prefix of size $`\lfloor n/2\rfloor`$ whose cut has $`t\ge h\lfloor n/2\rfloor=\Omega(m)`$ edges. Pin roles outside the cut to distinct locations outside the test pool. Reserve a common subcube of size $`N/2`$ for the test and fix the other data. For the symmetry version one may instead keep all unpinned data in the interpolation pool, excluding locations used by pinned roles. The proof needs only that the array fits and at least $`2t`$ data remain. On injections of the live roles the whole assignment of roles is then injective.

Even for the single gated table $`B_i(1-\epsilon H_{i-1})`$ at the vertex following this prefix, pin its incident roles to distinct fresh locations and their data to a violating assignment. Pin the remaining roles outside the cut away from them. This fixes $`B_i=1`$, loses at most $\Delta$ cut roles and multiplies the surviving sign by a known sign. The reductions apply with $`|\beta|=\epsilon`$ on the remaining roles. For an injection-only promise impose (4) after these pins if using (5).

Here $`k=\Theta(\sqrt m)=\Theta(K^{1/4})`$. A polynomial bound on gates **or** wires would give polynomial binary arithmetic size in $k$. Wires can be binarized directly. For gate count in a syntactically set-multilinear DAG, merge parallel summands with scalar weights, fold constants and note that no product repeats a nonempty scope. Fan-in is then $`O(g+K+1)`$ at $g$ operation gates with ordinary variable inputs, so binary size is $`O((g+K+1)^2)`$. Expand any unary forms first, combining them at sums within the same bit. For arbitrary signed formal circuits outside this scope convention the reduction counts binary gates or wires.

Using [OpenAI, Theorem 1.1, November 24 edition](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/intro.tex#L22-L47) as an external premise over $\mathbb R$, the lower bound for these prefix tables, including the individual gated table, is
$`\exp(\Omega((\log K)^2/(\log\log K)^2))`$.
The polynomial interpolation overhead and binarization preserve this scale. The [separate formal statement](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Computability/VPVNP/Separation.lean#L31-L38) alone gives eventual superpolynomial size. The reductions through (5) do not rely on either external lower bound.

This rules out implementing the individual full prefix biases cheaply under those premises, even for arbitrarily weak nonzero bias. It does **not** lower-bound a circuit for the sum. Its high data coefficients cancel, and the entire shifted count already has a small signed table circuit by direct subtraction of the all-ones table times the shift.
