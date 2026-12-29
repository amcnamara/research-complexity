# Sharp conversion between fields at locality one

**Candidate for the mass question.** For every positive $s$ there is a family of unary descriptions of $`N=\Theta(s\log(s+1))`$ bits in which these minima hold simultaneously, even if the three representations give unrelated answers on every mixed input.

| Exact representation | Minimum |
|---|---|
| Terms over the binary field | $s$ |
| Terms over the reals | $`2^s-1`$ |
| Absolute mass over the reals | $`(3^s-1)/2`$ |

This attains both universal upper bounds for converting a sum of $s$ parity terms. The lower bounds allow a complete redesign, including terms that read parts of several wire names together with table entries.

## Model and two parameters

For each fixed pair $`s,r\ge1`$ use the [explicit family](graph.md). The free parameters are two pairs of words. Write $`z=(x,y)`$ for the pair of length $s$ and $`(a,b)`$ for the pair of length $r$. On the full product of these inputs the source is valid. The promised rows are precisely

```math
 f(z)=D(a,b),\qquad
 f(z)=\bigoplus_{i=1}^s x_i y_i,\qquad D(a,b)=\prod_{j=1}^r(1-a_j b_j).
```

The required answer is the common bit, with one for red. There is exactly one other endpoint on each promised input. Every disagreement produces both colours.

Fix one finite list of weighted products of literals of the printed description before seeing any bits. A literal is a bit or its complement. Any width is allowed. The constant one costs one term. There are no helper variables, randomness, error or restrictions on coefficient precision. Only the sum on promised rows is prescribed. Let $`T_F`$ be the minimum number of nonzero terms over a field $F$ and $`L_{\mathbb R}`$ the minimum sum of absolute coefficients over the reals. The list may depend arbitrarily on the two sizes. Substituting the printer takes a product to zero or a data cube. Conversely a fixed printed cell or its complement recovers each data bit. Therefore the optima are identical to those in the data cube basis.

Set $`d=2^r`$ and $`M=(3^s-1)/2`$. In fact

```math
 T_F=\begin{cases}
 \min(s,d)&\text{in characteristic two},\\[0pt]
 \min(2^s-1,d)&\text{otherwise},
 \end{cases}
 \qquad L_{\mathbb R}=\min(M,d).
```

The integer optima agree with the real ones for each measure. Taking $`r=2s`$ gives the displayed sharp rates with $`m=1+30s`$ vertex bits and $`N=2m(\lceil\log_2(m+1)\rceil+3)`$ printed bits at fixed dimension. Smaller suffixes can constrain the two optima differently. For example at $`s=r=3`$ the real support reaches seven but the mass is eight, below thirteen.

## Constructions attaining the upper bounds

For any Boolean cubes $`C_i`$ the exact integer identity

```math
 \bigoplus_{i=1}^s C_i
 =\frac{1-\prod_{i=1}^s(1-2C_i)}{2}
 =\sum_{\varnothing\ne I\subseteq [s]}(-2)^{|I|-1}\prod_{i\in I}C_i
```

uses at most $`2^s-1`$ terms of total absolute mass at most $M$. A product remains a cube or vanishes. These bounds apply to any conversion on the original promise, even if the parity completion outside the promise was arbitrary. The coefficients use $`O(s)`$ bits each before combining terms.

Use $`C_i=x_i y_i`$. The integer expansion gives the real upper bounds. Interpreting its coefficients in a field leaves only the $s$ singletons in characteristic two. Independently, expanding $D$ gives $d$ signed unit terms, including the empty product. Either side alone is correct on every required row.

## Support against arbitrary completions

First replace $f$ by any bit $g$ on a prefix domain with a cube basis. Keep the independent suffix and agreement rule. Suppose $`H(z,a,b)`$ is an exact sum of $t$ cubes on agreement. Index rows by subsets $A$ of $`[r]`$ and columns by complements $`\overline C`$ of subsets $C$. Order both indices $`A,C`$ by increasing size with the same tie order. Then $`D(A,\overline C)=1`$ exactly for $`A\subseteq C`$.

If some $A$ satisfies $`H(z,A,\overline A)=g(z)`$ for every $z$, fixing the suffix gives a representation of $g$ with at most $t$ terms. Otherwise choose a bad $`z_A`$ for each $A$. Necessarily $`g(z_A)=0`$, since the diagonal suffix has value one. Consider the matrix

```math
 \big(H(z_A,A,\overline C)\big)_{A,C}.
```

Every diagonal entry is nonzero by choice. Every entry below the diagonal is forced zero by agreement. Hence the rank is $d$. But each term contributes rank at most one, since all its prefix literals depend only on the row even after the choice of $`z_A`$. Consequently $`t\ge d`$. Together with the two separate representations this proves the exact rule $`\min(T_F(g),d)`$. The same restriction must work for every prefix once $`t\lt d`$.

For the full prefix $f$, identify the supports of $`x,y`$ with subsets of $`[s]`$. Write $`Z[A,I]=[I\subseteq A]`$. The integer expansion gives the value matrix

```math
 Z\,\mathrm{diag}(c_I)\,Z^{\mathsf T},\qquad
 c_\varnothing=0,\qquad c_I=(-2)^{|I|-1}\quad (I\ne\varnothing).
```

The subset matrix is unit triangular in size order. In characteristic two exactly $s$ diagonal coefficients survive and in other characteristics all nonempty ones survive. A prefix cube is a rectangle in this cut, so rank gives the corresponding lower bounds. The integer support lower bound follows by embedding into the reals.

## Mass on the two agreeing sets

Rank alone cannot give the required absolute mass. Construct a signed array supported on the promise, of pairing $`L=\min(M,d)`$ with the answer, whose sum on every cube has absolute value at most one. For an array $W$, let $`W(C)`$ denote its sum on a cube $C$. Start from the [one-pair test for disjointness](https://github.com/amcnamara/research-complexity/blob/43d336757055c7b1b705923735faf2d61f464eb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/choices.md#one-indicator)

```math
 Y=\begin{pmatrix}0&1\\[0pt]1&-1\end{pmatrix}.
```

Each local rectangle has sum zero or signed one. A cube factors across pairs, so the same bound holds for each tensor power.

### Balancing the prefix

On the nonzero entries of $`Y^{\otimes s}`$, negative signs have $`f=1`$ and positive signs have $`f=0`$. The signed total is one and the absolute total is $`3^s`$. Let $`R_0`$ indicate the $M$ negative points. Let $`B_0`$ indicate the positive points **after deleting** the two words $`(01)^s`$ and $`(10)^s`$. It has total $`M-1`$. We have

```math
 |R_0(C)-B_0(C)|\le1
```

for every prefix cube. A cube missing the two points inherits the original tensor bound. If it contains just one, every local rectangle contains an off-diagonal entry and has sum zero or one. Deleting that point thus leaves a sum of minus one or zero. A cube containing both opposite words is the entire cube, whose signed sum falls from one to minus one.

Define $`\alpha=(L-1)/(M-1)`$ when $`M\gt1`$ and $`\alpha=1`$ otherwise. Scale to $`R=(L/M)R_0`$ and $`B=\alpha B_0`$. These nonnegative arrays have totals $L$ and $`L-1`$. On every prefix cube,

```math
 R-B=\alpha(R_0-B_0)+(1-\alpha)R_0/M,\qquad
 |R(C)-B(C)|\le1,\qquad 0\le B(C)\le d-1.
```

The first bound follows by convexity and the second from the total.

### Two tests on the suffix

Let $P$ be uniform on the $d$ complementary pairs $`(a,\overline a)`$ and let $`Q=Y^{\otimes r}`$. Both have total one. On $`D=1`$ we have $`Q=dP`$ pointwise, since any pair $00$ kills the tensor. Thus $P$ is supported on $`D=1`$, while the signed array $`T=(dP-Q)/(d-1)`$ is supported on $`D=0`$.

For each suffix cube $U$ write $`p=P(U),q=Q(U)`$. We claim

```math
 |p|+|q-p|\le1.
```

For one pair the possible values $`(p,q)`$ are $`(1,1),(1/2,1),(1/2,0),(0,0),(0,-1)`$. In particular a rectangle containing both complementary points must be the full square. Coordinatewise products of admissible pairs $`(p,q)`$ and $`(a',b')`$ are admissible, since $`|b'|\le1`$ and

```math
 |pa'|+|qb'-pa'|\le |p|(|a'|+|b'-a'|)+|q-p||b'|\le1.
```

Both arrays factor over pairs, proving the claim.

### Coupling and testing every term

Set $`\Lambda=R\otimes P-B\otimes T`$. The two products are supported on the red and blue required rows respectively, so every exact completion $H$ has $`\langle\Lambda,H\rangle=L`$. For every product cube,

```math
 \Lambda(C\times U)=(R(C)-B(C))p+\frac{B(C)}{d-1}(q-p).
```

The two prefix multipliers have absolute values at most one. The suffix inequality now bounds the absolute pairing by one, regardless of the number or location of literals in either part. Applying the triangle inequality to any representation of $H$ gives $`L\le\sum_j|c_j|`$. The upper bounds were integral, so this settles both real and integer mass.

A failure test explains the deletion in the prefix. At $`s=r=2`$, retaining all five positive points for blue and all four negative points for red gives the desired red total but fails the cube bound. Leave the prefix free and fix one suffix pair to $11$, leaving the other free. Then $`p=0,q=-1`$ and the absolute pairing is $`5/3`$.

## Consequence and boundary

The sharp conversion already occurs at the smallest allowed locality. The proof uses a **family** of printed inputs with agreement enforced by the actual endpoint promise. No choice of off-promise values or rearrangement of terms reduces these minima. A representation for the full unary promise restricts to the family, so the lower bounds also apply there at these lengths. The small parity upper bound is only for this family. On the whole promise, the cyclic disjointness subfamily alone has full rank even in characteristic two.

Reading the $s$ visible pairs and taking parity of their products costs $`O(s)`$ Boolean gates. Any conclusion requiring all such circuits to flatten into real literal sums of polynomial mass already fails on these inputs. A transfer for general separators would have to use constraints across families or a measure compatible with sharing. See [the projection obstruction, sources and checks](evidence.md).
