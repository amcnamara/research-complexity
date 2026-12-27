# Which extra outputs change the scalar comparison?

Use [the same model and notation](counts.md), including $`n=qk+a`$ and $`k=2^s\ge2`$. An available function is any affine combination of the inputs, constants and AND outputs of **one** circuit. It can be declared as another output at zero cost. These tests constrain the joint computation. They do not assume that the circuit uses a particular adder.

## Grouping the lower places

Partition $`D(a)`$ into $r$ nonempty groups, with sums $`d_1,\ldots,d_r`$. Use no groups when $`a=0`$. Then

```math
 \min_{\deg E_j\lt j}
 M\big((e_j+E_j)_{j\in\{k,d_1,\ldots,d_r\}}\big)
 =n-q-r.
 \qquad (9)
```

Indeed, use [the joint count](counts.md#exact-valuation-from-the-highest-layers) with $`r+1`$ outputs. There are still $q$ largest parts and one of each smaller size at the first possible valuation. The denominator now uses $`\prod_i d_i!`$, with $`\sum_i w(d_i)=w(a)`$, so the partition count is still odd. The carry circuit costs $`n-q-w(a)`$. Form each group by multiplying its weight bits, paying $`w(a)-r`$ more ANDs. The binary factorization of $`(1+z)^w`$ at word weight $w$ proves that this gives the unaltered $`e_{d_i}`$. For example a single auxiliary $`e_a`$, $`a\gt0`$, forces $`n-q-1`$.

For that one auxiliary, the lower bound needs only a function $h$ of degree at most $a$ with an **odd number** of monomials of degree $a$. In the integer expansion each such monomial leaves $`qk`$ names with an odd number of partitions into $q$ blocks of size $k$. Thus the same all-one count has valuation $`q-1`$. This gives no construction for an arbitrary $h$.

## Another sufficient set at twice the degree plus a remainder

Suppose $`n=2k+a`$ with $`0\le a\lt k/2`$. Besides $`f=e_k+E_k`$ require the altered weight bits of places in $`D(2a)`$. Even this set forces $`C(n,k)=n-2-w(a)`$ ANDs. For example, at $`a=4`$ one may use the place **eight** in place of four if $`k\ge16`$.

With $g$ ANDs, for any $r$ available functions $`h_1,\ldots,h_r`$ and coordinate set $I$,

```math
 \deg\left(f\,\Delta_I f\prod_{\ell=1}^r h_\ell\right)\le g+1+r.
 \qquad (10)
```

Here $`\Delta_I`$ denotes successive Boolean differences. Apply the [translated-product induction](weight.md#endpoint-on-twice-the-degree) of CONTEXT to each translation with the extra factors at the original input. With no gates the translated pair has degree at most one, and the remaining factors are affine. On both invariant slices for a first AND, every output is from the same smaller circuit, so recombination costs one degree as before. Taking the XOR over translations gives (10).

For $`t=|I|`$ with $`1\le t\le k/2`$, the layer of degree $`2k-t`$ of $`f\Delta_I f`$ is the elementary symmetric layer on the complement of $I$. For a set of size $`2k-t`$ meeting $I$ in $j$ names, its coefficient is

```math
 \binom{2k-t-j}{k-t}\bmod 2 .
 \qquad (11)
```

The differentiated term chooses $`k-t`$ names outside $I$, and the other term is forced. The summands $`k-t`$ and $`k-j`$ of the upper index have disjoint binary digits for $`j=0`$. For $`1\le j\le t`$ they both contain the place $`k/2`$. This proves the layer claim. The range matters. At $`k=8`$, $`t=5`$, $`j=4`$, the count is $`\binom73=35`$.

Take $`t=a+1`$ and the $`r=w(a)`$ specified extra outputs. Their product has top $`e_{2a}`$, since the degrees sum to $`2a`$ and the genuine bits multiply to it. Use the empty product one for $`a=0`$. Test the monomial on all names except one member of $I$. Its degree $`n-1`$ is the sum of the two degree bounds. The auxiliary product must supply the other $a$ names in $I$ and choose $a$ of the $`2k-1`$ names outside it. This gives the odd coefficient $`\binom{2k-1}{a}`$. By (10) the stated price follows. Ordinary carries attain it.

## What a cheaper circuit would have to hide at the first gap

Now $`n=2k+4`$ and $`k\ge8`$. Assume a circuit with just $`g=2k`$ ANDs computes $f$. For each available $h$ of degree at most four let $`c_S`$ be the parity of the number of its quartic terms containing $S$. Then necessarily

```math
 c_S=0\quad\text{for all } |S|\le2 .
 \qquad (12)
```

The case of the empty set follows from (9) with the arbitrary auxiliary test. For the others take $`I=\{i\}`$ in (10) with the one additional factor $h$. The degree is at most $`g+2=n-2`$. By (11) the coefficient on all names except $v$ is $`c_\emptyset+c_{\{i\}}`$ if $`i=v`$, and $`c_{\{i\}}+c_{\{i,v\}}`$ otherwise. These coefficients all vanish, proving (12). More generally, an available $h$ of degree $d$ with $`4\le d\le k/2+3`$ must have an even count of its degree-$`d`$ terms avoiding $v$ and containing $`I\setminus\{v\}`$ for every $v$ and every $I$ of size $`d-3`$. This is the same test with $`2k-|I|+d=n-1`$.

For instance $`(x_1+x_2)(x_3+x_4)x_5x_6`$ has zero total and singleton parities but fails on the pair $`\{1,3\}`$. The product $`\prod_{j=1}^4(x_{2j-1}+x_{2j})`$ passes (12). There is no proof here that every scalar circuit must expose an offending function.

## A separate restriction on the first three ANDs

Under the same cheap-circuit hypothesis, any elimination of the first $`b\le3`$ ANDs in a topological order, paying at most one affine cut per gate, must lose exactly $`2b`$ ranks. Otherwise the remaining alternating rank, always even, is at least $`n-2b+2\ge2k`$. Apply [the scalar lower bound](weight.md) on a nonsingular subspace of dimension $`n-2b+2`$ after aligning the form. It requires $`2k-b+1`$ further gates and only $`2k-b`$ remain.

If the cut normals span $U$ and $H$ is their joint kernel, then

```math
 \mathop{\mathrm{rank}}\nolimits(B|_H)
  = n-2\dim U+\mathop{\mathrm{rank}}\nolimits(B^{-1}|_U).
```

Indeed the radical is $`H\cap B^{-1}U`$, corresponding to the radical of the dual form on $U$. Here $`B^{-1}=B`$ in the original coordinates. Thus the normals must be independent and mutually orthogonal in the dual form.

Write each AND input as an affine expression in original bits and earlier gates. At each of the first three gates choose a raw linear part in the original bits from either operand or their sum. Force the gate to zero by making the chosen operand zero or the chosen sum one. The earlier gate outputs have been set to zero. If any chosen expression were already constant after these cuts, that AND would be affine without another cut, contradicting the rank loss. All choices therefore work. It follows that the three pairs of raw parts span two-dimensional planes in direct sum, and the planes are mutually orthogonal. Indeed a dependence would select one nonzero vector in each of some planes, and every such selection extends to the allowed choices.

If one plane has internal pairing one, its gate cannot feed any later operand among the three in these expressions. Otherwise take its first such use. Fix a source operand to **one**, leaving the source gate equal to the other operand, and force the intervening gates to zero. Their expressions do not use the source. Cutting the affected operand at the recipient gives a normal pairing to one with the source cut, since the raw recipient plane is orthogonal to the source. An already affine recipient would save a cut. Either result contradicts the required loss. These restrictions on equality give no lower bound above $`2k`$ without a further argument.

[Replay](outputs.py) checks grouped output counts, mixed coefficients directly on the 20-bit cube with asymmetric lower terms, the shifted places by counting disjoint choices, and the dual rank formula. It also evaluates the general upper construction in the comparison note.
