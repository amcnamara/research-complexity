# How much can the last NOT save?

**SHARE · reuse · candidate.** A single NOT of a majority threshold can save nearly a square in circuit size on an increasing output. This comparison permits unrestricted rewriting of the entire DAG. It rules out every fixed subquadratic exponent even multiplied by an arbitrary polynomial in the input length. A polynomial with a larger exponent remains possible.

The proof uses the [external sparse matching lower bound](#input-to-the-argument). [Deletion and restriction tests](restriction.md) give positive results that need no external lower bound. [Checks](checks.md) separate the scope of these claims.

## Statement

Use exact total Boolean functions, nonuniform DAGs of unrestricted depth and fan-out, binary AND and OR and unary NOT, free inputs, constants and wires. Count gates once, including NOTs on inputs. Write $`M(f)`$ for the minimum positive circuit size and $`R(f)`$ for the minimum size cap on every draw in an input-independent distribution of positive circuits with success at least $`2/3`$ on each input. All source circuits below are exact.

For any fixed $`\varepsilon\gt0`$ and $`D\ge0`$, at arbitrarily large input lengths $n$ there is an increasing bit $f$ with a circuit of size at most $s$ whose only NOT complements $`[|x|\ge n/2]`$, such that

```math
R(f)\gt n^D s^{\,2-(2+\varepsilon)/\log_2\log_2 s}. \qquad (1)
```

The size caps in (1) satisfy $`n=s^{o(1)}`$. There is also a polynomial-source statement. For every fixed real $`a\gt1`$ and infinitely many even $N$ there are such one-NOT circuits of size at most $`N^a`$ with

```math
R(f)\ \ge\ N^{2a-o(1)}. \qquad (2)
```

Both lower bounds apply to $`M(f)`$ as well. We give a version for each fixed budget $`q\ge1`$, with $`b=2^q`$ in place of two as the leading exponent. In that version all inversion decisions depend only on the weight. One consequence is that a polynomial simulation for each fixed budget would require degrees growing at least exponentially in that budget.

## Input to the argument

We use increasing $`m`$-bit functions $h$ of ordinary size $`m^{O(1)}`$ with $`\log_2 M(h)\ge c m`$ for an absolute $`c\gt0`$ at all large lengths. It suffices to use nonuniformly selected hosts. Specifically, [Cslib Frontier, degreeThree_lower_bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107) supplies a bipartite host of maximum degree three on each side of size $`r=\lfloor m/3\rfloor`$. Give each left vertex three slots, one per available edge and padding as needed. Ignore remaining inputs. Perfect matching on these edge subsets is total and increasing, with polynomial ordinary size by hardwiring the host. A positive slot circuit would solve the all-pairs promise on subgraphs by wiring the corresponding edge inputs and setting unused slots to zero. Paying also for input nodes and constants adds only $`O(m)`$, absorbed into the exponential lower bound. See the [HOST audit](../neg-host/audit.md) and [build receipt](../neg-host/build.md) at `bf6b132256758aaf731d17ec3d3ff73bc102461d`.

This use of the external theorem matters. A lower bound $`\log_2 M(h)\ge m^{\gamma-o(1)}`$ with $`0\lt\gamma\lt1`$ in the same argument gives only $`b^{\gamma-o(1)}`$ as the guaranteed leading exponent. A dense bit count cannot simply be substituted for the sparse one.

## Comparing the logarithms of the actual costs

Fix $q$ and $`b=2^q`$. Take $`m=b^l-1`$, with integer $l$ growing. Partition the $`m+1`$ possible weights successively into $b$ equal consecutive subintervals until reaching singleton weights. On an interval $I$, let $`h_I`$ be $h$ inside, zero below and one above. It is increasing. At a singleton of weight $j$, a negated literal $`\neg x_i`$ can be simulated there by testing whether the other bits have at least $j$ ones. Use both signs of each gate in topological order and clip outside the layer with positive weight thresholds. Each singleton therefore has positive size at most $`m^{O(1)}`$, with the same exponent throughout.

For an arbitrary fixed $`\eta\gt0`$ define

```math
H=l^{1+\eta/2},\qquad
L(I)=\max\{H,\log_2\max(1,M(h_I))\},\qquad
e=\log_b H.
```

Start at the root, always continuing to a child of largest $L$. Denote the resulting values by $`L_l,\ldots,L_0`$ from root to leaf. In particular $`L_0=H`$ eventually and $`L_l\ge cm`$. We claim there is a step with

```math
L_{j+1}\ge b\left(1-\frac{1+\eta}{\log_b L_j}\right)L_j. \qquad (3)
```

If all steps failed, $`L_j\le Hb^j`$ by induction. Thus $`\log_b L_j\le e+j`$. For large $l$ all factors below are positive and

```math
\begin{aligned}
L_l &\le H b^l\prod_{j=0}^{l-1}\left(1-\frac{1+\eta}{e+j}\right)\\[0pt]
&\le H b^l \exp\left(-(1+\eta)\sum_{j=0}^{l-1}\frac1{e+j}\right)\\[0pt]
&\le H b^l\left(\frac e{e+l}\right)^{1+\eta}=o(b^l).
\end{aligned}
```

The sum dominates the integral from zero to $l$ of $`1/(e+x)`$. The last estimate uses $`e=O(\log l)`$ and the extra $`l^{-\eta/2}`$ after multiplying by $H$. This contradicts the root bound. No regularity of minimum circuit sizes or choice of a computable maximizing child was assumed.

Let $I$ be this parent and $`K=2^{L_j}`$. Every child has a positive circuit of size at most $K$. The multiplier in (3) is eventually greater than one, so the parent's $L$ is its actual log cost. We obtain

```math
M(h_I)\ \ge\ K^{\,b(1-(1+\eta)/\log_b\log_2 K)}. \qquad (4)
```

The floor $H$ permits the estimate even when a single split jumps all the way from polynomial size to exponential size. In addition,

```math
\log_2 m=O(l)=o\left(\frac{\log_2 K}{\log_b\log_2 K}\right), \qquad (5)
```

since $`L_j\ge H`$ and $`x/\log_b x`$ is eventually increasing. Thus polynomial factors in the original bit length are cheap compared with the slack in (4).

This is a change to the interval argument in [Fathi, Theorem 30, pp. 21–22](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21). There the product of **size ratios** forces a large multiplicative gap at an uncontrolled baseline. Here we bound the growth of **log sizes**, keeping the child cost in the exponent comparison.

## The source and the price of error

For $`b=2`$, let $A$ be the upper child's clipped function and $B$ the lower child's. Then $`A\le B`$. At the first weight $t$ of the upper child set $`G=[|x|\ge t]`$. We have the exact identity

```math
h_I=A\lor(B\land\neg G).
```

The source uses at most $`2K+O(m^2)`$ gates and one NOT. For general fixed $b$, bisect the ordered child list. Use one NOT per depth on the OR of the splitting thresholds gated by the respective active interval flags. Propagate the flags by both signs of that test. The root flag starts at one. Exactly one leaf is selected, including below and above $I$, where the extreme child's clipped answer is correct. This costs $`bK+O_b(m^2)`$ gates and $q$ NOTs. Every comparison bit is a function of weight alone.

Any positive randomized trial of size cap $u$ for $`h_I`$ gives

```math
M(h_I)\le O\big(m(u+1)+m^2\big). \qquad (6)
```

Indeed fix a list of $`O(m)`$ independent trials with majority correct everywhere by Hoeffding's inequality and a union bound over $`2^m`$ inputs. Take positive majority by sorting. Thus even pointwise error loses only a polynomial in $m$ in (4). We apply (6) **before** increasing the input length.

## Moving the NOT to majority and calibrating the size

For $`b=2`$ take any even $`N\ge4m`$ and pad by $`N-m`$ bits $z$. Let $`d=N/2-t`$ and use the increasing bit

```math
f(x,z)=[|z|\ge d+1]\lor\big([|z|\ge d]\land h_I(x)\big).
```

Here $`0\le d\lt N-m`$. Substitute the one-NOT expression for $`h_I`$, changing its switch to $`[|x|+|z|\ge N/2]`$. When $`|z|=d`$ this is exactly the original switch. Elsewhere the outer gates fix the answer. Apply the outer clipping also to the two positive branches if the normalized form is desired. A restriction to any fixed padding of weight $d$ recovers $`h_I`$, so (6) still uses $m$. The new size is at most $`2K+O(N\log^2 N)`$, using binary AND/OR comparators in a [Batcher sorting network](https://doi.org/10.1145/1468075.1468121). For fixed $`b\gt2`$ one can simply ignore the padding, or mask at any fixed padding weight and shift each threshold by that weight.

First take $`N=4m`$ and $`b=2`$. Use $`s=\lceil 3K\rceil`$ as a size cap. The right side of (1) increases with $s$ for large $s$, so reducing the source size cannot invalidate the lower bound. In fact the majority gate itself forces growing size. Choose $`0\lt2\eta\lt\varepsilon`$. With $`n=N`$, (4)–(6) give (1), since the log slack $`(\varepsilon-2\eta)\log_2 K/\log_2\log_2 K`$ absorbs every fixed multiple of $`\log_2 m`$ and the bounded change from $K$ to $s$.

Next fix $`a\gt1`$. Take the least even $N$ with $`N^a\ge 4b K`$. By (5), $`N\ge4m`$ eventually, and $`N\log^2N=o(N^a)`$. This supplies the claimed size cap. Since $`K=\Theta_b(N^a)`$, equations (4) and (6) give $`R(f)\ge N^{ab-o(1)}`$ along an unbounded sequence of lengths. This proves (2) and its fixed-budget version. All constants and the lengths can depend on the fixed parameters. No effective choice of the intervals or of optimal positive child circuits is required.

## Consequence for the 15-entry reader

Apply the [two-round construction and extraction (4)](../neg-share-coins/monotone.md) at `8a3f769a31d621bcd1869125fb84b309f1337f4e` to the **unpadded** one-NOT parent. The total increasing reader has 13 address bits and 15 entries. Its four equiprobable one-NOT trials have size $`O(K)`$ and success at least $`3/4`$ on each addressed bit. Any simultaneous $`2/3`$-correct trial budget $u$ with four NOTs would imply $`M(h_I)\le O(m(u+1)+m^2)`$. Hence the same near-square cost comparison holds. Padding the reader with ignored data bits only after this reduction gives $`N^{2a-o(1)}`$ joint cost at source size $`N^a`$ along infinitely many lengths. This corollary additionally depends on that earlier hand proof.

Neither comparison proves a superpolynomial gap in the source size. The loss is already large enough to exclude a fixed subquadratic merging estimate for adjacent weight intervals based solely on the positive costs of their two children and a polynomial in the data length.
