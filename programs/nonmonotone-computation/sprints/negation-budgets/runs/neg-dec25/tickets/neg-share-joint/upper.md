# One extra shared NOT suffices

**Upper bound.** Let $k$ total outputs on $n$ bits be given by one input-independent law on DAGs of size at most $s$ and at most $q$ NOTs per draw. Even if the guarantee is just probability at least $`2/3`$ of each individual answer at each input, a single internal DAG of size $`(n+k+1)^{O(1)}(s+1)`$ obtains probability at least $`2/3`$ of the entire correct vector at each input, with at most $`q+1`$ NOTs and $`O(\log(n+2))`$ independent positive fair bits. The exponent is absolute. This is nonuniform. There is no monotonicity hypothesis on the targets or draws. The bound applies to every finite law with arbitrary real weights.

At $`q=0`$ the same cap suffices for exact answers. At $`q=1`$ one extra NOT even gives exact answers with no coins. Together with [the lower bound](obstruction.md) this settles the worst-case extra NOT cost for two increasing outputs, each fixed positive $q$, joint two-thirds success already in the hypothesis and gate overhead polynomial in data length times linear in supplied size.

## One empirical rank for all outputs

Write $`b=2^q-1`$, and first suppose $`b\lt n`$. A draw supplies a rank $r$ in $`[0,b]`$ and bits $`a_i`$, $`1\le i\le k`$. The [frozen comparisons](obstruction.md#positive-tests-of-a-proposed-receiver) compute all cuts of $`2r+a_i`$. These are positive circuits in the data only. Every output shares $r$ in that draw. We use this fact both in summing ranks and in reading them.

Fix a list of

```math
M=O\big((n+1+\log(k+1))(3b+1)^2\big)
```

draws such that every input and each output has average correctness sign strictly above $`b/(3b+1)`$, with signs one for correct and minus one for wrong. This is possible by [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) and a union bound since the gap to $`1/3`$ is $`1/(3(3b+1))`$. One may use just $`n+1`$ in place of the first parenthesis when joint correctness is given, applying the test to the simultaneous correctness sign.

Let $R$ be the sum of the ranks, $`Y_i`$ the sum of the answers to output $i$, and define

```math
w=\lfloor Mb/(3b+1)\rfloor+1,\qquad e=\lfloor (M-w)/2\rfloor,\qquad v=\lfloor R/w\rfloor .
```

Then $`v\le3b`$ by $`R\le Mb\lt (3b+1)w`$. If the target bit $`F_i`$ is zero then $`Y_i\le e`$, and if it is one then $`Y_i\ge e+w`$. Sum the individual even cuts to count $R$ and the odd ones for output $i$ to count $`R+Y_i`$. Thus all cuts of the common integral rank $v$ are positive and so are the following cuts, by considering $`R`$ in its cell.

```math
D_{j,i}=[2v+F_i\ge 2j+1]=
[R\ge(j+1)w]\lor
([R\ge jw]\land [R+Y_i\ge(j+1)w+e]). \qquad (7)
```

In particular $`D_{j,i}`$ is one for $`j\lt v`$, equals $`F_i`$ for $`j=v`$ and vanishes for $`j\gt v`$. This is the [empirical score argument](../neg-share-coins/proof.md#two-positive-sums-per-answer) of `8a3f769a31d621bcd1869125fb84b309f1337f4e` with a **single** rank per draw, as in the [scalar conversion](../neg-share-internal/conversion.md#obtaining-cheap-cuts-from-an-arbitrary-law) at `4fc55ff758c70ec4de0d02add568bc211670c518`.

If $`b=0`$ use $`D_{0,i}`$ directly. If $`b=1`$ bisect the four ranks with two shared NOTs and use $`D_{v,i}`$ at the active rank. This is exact. In both cases use the large-budget alternative below when $`b\ge n`$.

## A simultaneous choice driven by positive wires

Take a power of two $H$ with $`3(3b+1)\le H\lt6(3b+1)`$ and $`L=\lceil 2H/3\rceil`$. Use the unsigned integer $`Z\in[0,H-1]`$ on $`\log_2 H`$ independent fair coin inputs. For $`-1\le j\le3b`$ define

```math
r_j(Z)=\left\lfloor\frac{(j+1)L+Z}{H}\right\rfloor . \qquad (8)
```

Each threshold at a fixed $j$ is a positive binary comparison with a constant, increasing in $Z$. The sequence starts at zero, increases by zero or one at each step, and ends at most at $`2b+1`$. Indeed $`(3b+1)L/H\le2b+2/3+(3b+1)/H\le2b+1`$. For each fixed $`j\ge0`$ precisely $L$ coin values give a jump from $`j-1`$ to $j$, by adding $L$ to a uniform residue modulo $H$.

Compute thresholds of $`r_v(Z)`$ using

```math
[r_v(Z)\ge l]=\bigvee_{j=0}^{3b}([v\ge j]\land [r_j(Z)\ge l]).
```

Bisect the possible values zero through $`2b+1`$ as in [the row decoder](obstruction.md#the-pair-and-its-external-law). This costs $`q+1`$ shared NOTs, since $`2b+2=2^{q+1}`$. When the selected value is $`l\ge1`$, emit for each answer

```math
\bigvee_{j=0}^{3b}\big(D_{j,i}\land [r_j(Z)\ge l]\big). \qquad (9)
```

For value zero emit zeros. Gate each expression by the corresponding leaf flag and OR the results. At a jump at $v$ all indices below $v$ fail the comparison, and all above $v$ fail (7). The term at $v$ gives the correct answer. **The jump event is identical for every output.** Its probability is $`L/H\ge2/3`$ on each input. No circuit has to test for a jump, or negate any coin wire.

Frozen comparisons can share the copy for each proposed transcript between answers. Positive threshold tables on $N$ bits cost $`O(N^2)`$ gates. For $`k\ge1`$ a sufficient overall cost for the small-budget construction is

```math
O\big(M(b+1)(s+k+1)+ kM^2(b+1)^2+(k+\log(b+2))(b+1)^2\big).
```

This includes the cuts, all comparisons in (8), all terms of (9) and the decoder.

## Large budgets

When $`b\ge n`$, a fixed list of $`O(n+1+\log(k+1))`$ draws has correct majorities on all data and coordinates. This gives a small ordinary circuit for the target. Use the data weight as the common rank. At weight $j$ the complement of one variable is the positive test for at least $j$ ones on the other positions. Simulate both signs of the ordinary circuit by dual gates and exchanges at NOTs. Gate its answers by weight at least $j$ and OR with weight above $j$ to give the odd cuts. Take the even cuts from the weight. Bisection of the $`n+1`$ possible weights takes at most $q$ shared NOTs. This is exact and costs $`(n+k+1)^{O(1)}(s+1)`$ without a factor exponential in the declared budget. Constants suffice on zero data bits.

The construction preserves a correctness threshold. It need not preserve any output distribution, across bits at a fixed input or across different inputs.
