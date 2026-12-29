# Short data at fixed common seed

Use the [record definitions and scales](records.md). The reference law makes the short addresses independent uniform variables of at most $`4g`$ bits each. We want a small probability of missing a weighted family of partial assignments, even with some other addresses prescribed. We also need the linear parts of the slot maps to vary after the centers and levels are fixed.

## Enumeration

Take
```math
E_0=10^4(a+10)(1+2^{w+2}w),\qquad N'=40m\ell,\qquad
t=\lceil\log_2(64N'm^{E_0})\rceil,\qquad Q=2^t .
```

There are **three** independent seed pairs, in addition to the [shared seed](palette.md). Use [the modified AGHP enumeration](../bit-variable-names/sample.md#counting-and-bias) at `a017ae3f7c75cb615388f07117d32f3dc6c78da5` for each. Choose every monic irreducible polynomial $f$ of degree $t$ over the binary field, and every nonzero linear functional $y$ on the quotient in the monomial basis. Use successive bits $`y(X^i\bmod f)`$ from $i=0$, dropping unused suffixes. Each layer fits within $`N'`$ bits. Use increasing identifier order for blocks and print order for records and slots.

1. Give all main blocks their levels, then all records their ownership functions and all slots their color codes.
2. Give all slots their raw slopes.
3. Give the free truth bits, then the slot indices. Immediately after the first $`2t`$ free truth bits translate by the shared seed and the two earlier seed pairs in order. Use $t$ lower coefficients and $t$ functional bits per pair. The required $`2t+(h+a+5)\ell+4t`$ free bits fit eventually.

All layers have the same fraction of the total enumeration for each choice of their own seed. The first $`2t`$ free truth bits determine the inner pair. Indeed two distinct moduli producing that prefix would identify the functionals on polynomials below degree $`2t`$, and multiples of either modulus by all powers below $t$ span the quotient by the other. This would force a zero functional. For equal modulus the initial $t$ bits determine the functional. Subtracting the inner output then recovers every other seed. Thus the printed backgrounds are distinct, even if two earlier seeds happen to induce identical name maps.

For each layer any nonzero parity has absolute bias at most
$`\beta=4N'/Q\le m^{-E_0}/16`$. The parity polynomial is divisible by at most $`(N'-1)/t`$ of the at least $`Q/(2t)`$ possible moduli, with average sign $`-1/(Q-1)`$ for each other modulus. Averaging the characters of the defining equations gives the same absolute error bound for any affine region. For the third layer the statement holds conditionally on the first two and the shared seed, because the translation is fixed there.

The translation does not affect any short address. Any nonzero parity on their concatenation still has bias at most $`\beta`$ by independence. Thus on at most $`3P`$ addresses the probability of **each point** differs from its reference probability by at most
$`\beta`$ in absolute value and by at most $`2^{12gP}\beta\le m^{-E_0/2}`$ in relative value. This holds also for any subset of those point coordinates, including just slopes. We use it for a limited number of coordinates at a time.

## Missing a family of commands

A command specifies a full short address and its value. Fix the shared seed and any compatible center of at most $`B_0`$ commands. Take a probability distribution on sets of at most $`B_0`$ commands at distinct addresses outside this center. Suppose each link satisfies

```math
\Pr[\text{contains }i\text{ given commands}]\le m^{o(1)}T^{-i}\quad(i\ge1).
```

The distribution may depend on the shared seed and the specified center. It is fixed before the three layers are drawn. The probability of realizing the center but **no** set in the support is $`O(z^{-P})`$, uniformly for a common subpower loss. Restrict to a most massive cardinality $q$ and renormalize, losing at most $`B_0+1`$. If $q=0$ there is nothing to miss.

For each command $c$ with alphabet size $`d_c\le z^4`$, write
$`V_c=d_c\mathbf1_{\{c\text{ realized}\}}-1`$.
Under the reference law it has zero mean and absolute first moment at most two. Average $`\prod_{c\in F}(1+V_c)`$ over the command sets $F$ of size $q$. This nonnegative function equals

```math
1+\sum_{j=1}^q X_j,\qquad
X_j=\mathbb E_F\sum_{\substack{I\subseteq F\\|I|=j}}\prod_{c\in I}V_c .
```

A miss forces some $`|X_j|\ge1/q`$. Use the [parent's separate even orders](../bit-linear-exponent/moments.md#coordinates-used-by-a-summand)
$`t_j=2\lceil P/j\rceil`$. Thus $`2P\le jt_j\lt 2P+2B_0`$. First work in the reference law. Expand one such power and classify terms by the equality pattern of their active addresses. An address used once gives mean zero. In any surviving pattern the number of uses after the first, summed over the addresses, is at least $`jt_j/2\ge P`$.

For a fixed pattern sum and integrate from the last factor back. At a factor with $l$ old active addresses, their locations have been fixed by earlier factors. The $`j-l`$ fresh ones in this factor integrate in absolute value at cost at most $`2^{j-l}`$. Later factors have already been bounded uniformly. The old variables cost at most $`z^{4l}`$ pointwise. Summing over the $`z^{4l}`$ or fewer possible values commanded there costs at most
$`z^{4l}m^{o(1)}T^{-l}`$ in mass for $`l\ge1`$, up to a fixed factor for ordering and selecting the active subset. This uses only the given link bound inside a single factor. With $l=0$ the mass cost is bounded by a constant. Consequently each old occurrence pays at most $`z^{-990}`$ eventually, aside from fixed factors. There are boundedly many patterns at fixed parameters, giving $`\mathbb E X_j^{t_j}=O(z^{-990P})`$. Including the center indicator costs at most one under the reference law, independently of all the active addresses.

For the actual enumeration, compare **each monomial with the center indicator** before summing. It uses at most $`jt_j+B_0\le3P`$ addresses. The absolute change in expectation is at most
$`m^{-E_0/2} z^{4jt_j}`$ by the pointwise relative bound, even on monomials whose reference means vanish. The sum of coefficient weights is at most $`\binom qj^{t_j}`$, a constant at fixed parameters. The total error is $`O(z^{-2P})`$ since $`z^P\le m^{2(a+10)}`$. Markov's inequality for each even power proves the stated estimate. In particular no division by the probability of an entire history of short data is required.
