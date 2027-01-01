# One ray has the full local cost and a quadratic collective cover

ESCAPE · [slack](../../../../../../OBLIGATIONS.md) · author separation for the [interval systems](../tp-escape-plane/limits.md#rules-and-statement) at `66f3a57a3075df36c7b4fb34349ea95e4537115b`. On the **same required integer input** at every sufficiently large size the following two statements hold.

1. Every cover by individually sound systems admitting this input through the small allowance costs $`\exp(\Omega(r^{1/3}\log r))`$ in interval count or largest expanded square list.
2. There is a fixed collectively sound cover using $`O(r^2)`$ intervals and only the **constant monomial**. At zero allowance its feasible nonnegative inputs are exactly the grid points of one ray. All points of the ray pass at zero allowance in every encoding.

In particular, the improvement for this example is from the full local exponent to polynomial cost. The second statement concerns this one cover and this ray. It does not decide the worst per-cover cost on all required arrays.

## Input with two additional labels

Put $`k=3r`$, $`l=\lfloor r^{2/3}\rfloor`$, $`m=\lfloor(2r+l-1)/l\rfloor`$ and $`N=ml`$, so $`2r\le N\le2r+l-1`$. Take a core of $`r-l-1`$ labels, $N$ data labels in $E$, and two further labels $`z,z'`$ in $Z$. Other labels are unused. Include the entire core, an independent uniform $l$-subset of $E$, and exactly one of $Z$ with

```math
               \Pr(z)=\frac{l-1}{N-1},\qquad
               \Pr(z')=\frac{N-l}{N-1}.
```

This gives $r$-masks. Clear denominators by $`D_0=(N-1)\binom Nl`$, giving entries in $`[0,D_0]`$. These integers fit [the signed fields](../tp-escape-plane/plane.md#incidence-and-first-adverse-tests) since $`D_0\le k2^k`$. The new labels make a conditional expectation exactly integral. The count itself can vary.

## Enforcing an expectation by two tests

At positive mass divide by that mass. Write $u$ for normalized singletons and $Y$ for normalized pair entries with diagonal filled by $u$. Recall $`\sum u_i=r`$ and $`\sum_jY_{ij}=ru_i`$. At zero mass the array is zero.

Use $`U=\varnothing`$ or $`U=\{i\}`$. Write $`c=1`$ and $`d_j=u_j`$ in the first case, and $`c=1-u_i`$, $`d_j=u_j-Y_{ij}`$ in the second. In the latter case $`d_i=0`$. Always $`\sum_j d_j=rc`$. For a subset $A$ and integer $`0\lt a\lt r`$, impose the tests with optional sets $`A\setminus U`$, $`A^c\setminus U`$, and caps $a$, $`r-a`$, respectively. Use only the constant square and constant cap base. At zero allowance they imply

```math
              \sum_{j\in A}d_j=ac .                                  \qquad (1)
```

Indeed both sides of the partition have upper bounds that add to the total. Conversely on a genuine input satisfying (1) these tests both pass. For each side take constant moment $c$, the demands as singleton moments on that side, and zero for all other moments, restoring the grid mass factor. The demands are nonnegative because at a singleton mandatory set they are joint probabilities of inclusion and a miss. The box holds by grid scaling and all pair upper bounds hold by nonnegativity. No claim that these moments are a genuine law is needed. This is why **expected counts** can be used even on variable-size traces. Compare [the deterministic version](counts.md#an-identity-on-every-column).

When $A$ has fixed hit count $a$ on the intended masks, apply (1) unconditionally and at every mandatory singleton. As in the deterministic version this gives $`u(A)=a`$ and $`Y\mathbf1_A=au`$. Use this for every core singleton, for $E$ with count $l$, and for $Z$ with count one. All unused singletons vanish by the total and nonnegativity. Their rows vanish too by the row sums. Core columns equal $u$ and $`Y_{zz'}=0`$ by the count of $Z$.

## The exchanges

For any $d$ strictly between zero and the number of positions in a set, the sums of a vector on $d$-subsets can be forced equal by using just a linear number of subsets. Start with one $d$-subset and a distinguished position inside and outside. Exchange every inside position with the distinguished outside one, and every outside position with the distinguished inside one. Equality with the original sum identifies all entries.

Apply (1) unconditionally with $`a=1`$ to these exchanges on $m$-subsets of $E$. The required array passes. Every admitted array now satisfies $`u_i=1/m`$ on $E$. For each $`i\in E`$ use $`U=\{i\}`$ and apply (1) with $`a=1`$ to the sets

```math
                   \{z\}\cup P,\qquad
       P\subseteq E\setminus\{i\},\quad |P|=m-1 ,
```

using just the exchange list. On the intended law, conditional on missing $i$, the mean count in each such set is

```math
                 \frac{l-1}{N-1}+(m-1)\frac l{N-1}=1 .
```

Thus the lists pass. In an admitted array, $`u_j-Y_{ij}`$ is constant on $`E\setminus\{i\}`$. By the count equation on $E$,

```math
      Y_{ij}=\frac{l-1}{m(N-1)}
             \quad(i\ne j\ \text{in }E),\qquad
      d_j=(1-1/m)\frac{l}{N-1}.
```

The same conditional equation gives $`u_z-Y_{iz}=(1-1/m)(l-1)/(N-1)`$, independent of $i$. Since $`\sum_{i\in E}Y_{zi}=l u_z`$, each $`Y_{iz}=u_z/m`$. Substituting gives $`u_z=(l-1)/(N-1)`$. The count of $Z$ fixes the remaining entries. All readings are exactly the claimed normalized ray.

Include the full interval with cap $r$ and constant base for literal coverage of all words. This last test by itself accepts every nonnegative input by the singleton total. All the systems together force the genuine ray, so every word has nonnegative loss. At most quadratically many systems are used, each with a single listed monomial. Nothing here depends on the representation of zero or the chosen nonnegative encoding.

## Why the local lower bound still applies

Test only words on $E$. Their readings depend only on total mass and the uniform $l$-layer singles and pairs. These are identical to the quantities used in [the previous layer argument](../tp-escape-plane/limits.md#one-required-input-forces-a-large-optional-set), with $N$ in place of the number of outsiders and $`D_0`$ as clearing factor. The following checks identify the hypotheses in that argument.

* On uniform $`\lfloor r^{1/3}\log r\rfloor`$-sets in $E$, either the interval count is large enough or one successful interval has $`U\subseteq E`$, $`|U|\le r^{1/3}/16`$, $`|D\cap E|\ge7N/8`$. The sampling bounds only require $`N\ge2r`$.
* In units of the actual mass the allowance is at most $`3/(8r(r-1)(k+1)^2D_0)`$. Thus for any $`D'\subseteq D`$ the summed demands are bounded above by $`sF_U+1/8`$, with $`F_U`$ in normalized units. The mean mandatory count is at most $`1/16`$ and its second factorial moment at most $`1/256`$ by the uniform data layer. Hence $`F_U\le1+1/512`$, and the demands on $`D\cap E`$ sum to at least $`7l/8-l/16`$. This forces $`s\ge l/2`$ for large $r$.
* When $`|U|\le1`$ the miss probability is at least $`15/16`$. Every missed mask still contains $r$ labels and contributes at least $`r-(k-|U|-|D|)`$ incidences in $D$. Hence $`r-(k-|U|-|D|)\le s`$ by integrality. Also $`|D|\ge7r/4`$ in all cases.

These are exactly the cap, size and padding conditions for [the dyadic separating form and integer completion](../tp-escape-plane/limits.md#a-dyadic-separating-form) at the cited revision. That completion uses arbitrary grid points, with no requirement to preserve the special core or either tag of the required input. It forces $`\exp(\Omega(r^{1/3}\log r))`$ listed monomials for a locally sound test admitting every exact feasible input. The collectively sound cover can reject such a completion elsewhere. In fact the count and exchange tests exclude every normalized array off the ray.

This is a separation between two ways of certifying the same prescribed input, with unrestricted separate moment witnesses. The number of covers needed to handle **all** genuine inputs is a separate issue. The construction makes no improvement claim for $B$ or $V$.
