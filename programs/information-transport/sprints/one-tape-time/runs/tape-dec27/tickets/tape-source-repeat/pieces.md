# Why every NO has many unequal neighbors

Use [the fixed source, parameters and machine](test.md#the-actual-source). For each fixed $`0\lt\eta\lt1`$ there is a constant $`c_\eta\gt0`$ such that, on every sufficiently large power of two $n$ and **throughout** the threshold window,

```math
\Pr[\text{accept }y]\le N^{-c_\eta n^{1-\eta}}
\qquad\text{for every fixed }y\notin Y .
\qquad (3)
```

The **same** linear time machine works for all these estimates. In particular $`\eta=1/2`$ already rules out a recurrence guarantee of any fixed inverse power of $N$. The deadline may be $`c_0 N`$ or anything larger. The machine accepts each original donor with probability one.

We give circuits for tables made of a few polynomial pieces. These circuits are existence witnesses used in the analysis. The tape computation never constructs them or decides whether one exists.

## A multiplication budget in the actual power basis

For some integers $`d\le L`$, $`n\le L=O_\eta(n^{1+\eta})`$, there are binary linear maps $`A,H:F\to\mathbb F_2^d`$ and $`C:\mathbb F_2^d\to F`$ such that

```math
uv=C\big((A_i(u)H_i(v))_{i=1}^d\big).
\qquad (4)
```

Each map separately, and the whole multiplication including the intermediate AND gates, has Boolean cost at most $L$ on the given coordinates. Zero is available. Counting scalar products alone would leave a gap here.

**Raw convolution.** Here are the details of the [Toom–Cook recursion](https://www.cs.purdue.edu/homes/jblocki/courses/580_Spring18/Lectures/CS580-Lecture9DivideAndConquer2.pdf#page=7) we need. Fix an integer $`a\ge2`$ large enough that $`\sigma=\log_a(2a-1)\lt1+\eta`$. Fix an auxiliary binary extension $G$ with at least $`2a-1`$ distinct elements. Pad the two binary coefficient arrays to the least power of $a$ at least $n$, less than $`an`$. Perform polynomial multiplication over $G$ with the original binary coefficients embedded as scalars.

At length $h$ split each polynomial into $a$ successive chunks of length $`h/a`$. Regard the result as a polynomial of degree below $a$ in a new variable, with chunks for coefficients. Evaluate this variable at $`2a-1`$ distinct fixed points of $G$, multiply corresponding length-$`h/a`$ arrays recursively and interpolate in the new variable. Finally substitute $`T^{h/a}`$ for that variable, adding the overlapping coefficients. Interpolation works coefficient by coefficient because the evaluation matrix for degrees through $`2a-2`$ is invertible. These fixed transforms and shifts take $`O_a(h)`$ Boolean gates and are binary linear. In particular multiplication by any fixed scalar of $G$ has constant cost depending only on $a$. Binary XOR uses at most four ordinary gates.

At length one expand the product in a fixed binary basis of $G$ as pairwise ANDs of bits followed by fixed XOR sums. All operations before the leaves are separate linear functions of each input. All operations after those ANDs are linear in their outputs. The recurrence with $`2a-1`$ children of length $`h/a`$ and linear extra cost sums to $`O_a(n^\sigma)`$, including the leaf count. The raw answer has binary coefficients, recovered by a fixed projection taking the scalar one to one. No embedding of $G$ into $F$ is needed.

**Reduction.** The [chosen basis](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Source.lean#L80-L88) identifies $F$ with polynomials modulo some monic $f$ of degree $n$. It need not be sparse. For a raw product $w$ write $`w=qf+u`$ with $`q,u`$ of degrees below $n$. Put $`\mathrm{rev}_j(v)=T^jv(1/T)`$ with zero padding. The [reversal identity for division](https://cs.uwaterloo.ca/~r5olivei/courses/2021-winter-cs487/lec5-ref.pdf#page=1) reads

```math
\mathrm{rev}_{2n-1}(w)=
\mathrm{rev}_{n-1}(q)\mathrm{rev}_n(f)+T^n\mathrm{rev}_{n-1}(u).
```

The reversed divisor has constant term one. Its inverse modulo $`T^n`$ is a **fixed** array. A truncated multiplication by that array followed by reversal yields $q$. A second product with the low $n$ coefficients of $f$, keeping the low $n$ terms, and XOR with the low part of $w$ yields $u$. The raw convolution construction with either input fixed reduces every leaf AND to zero or a wire. Both extra convolutions are therefore linear circuits of the same cost order. Compose them into $C$. This proves (4) and the budgets even for dense $f$, uniformly in the choice of power basis.

## Wiring one polynomial

Adapt the [packed construction](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Packed.lean#L29-L72). Tabulate subsets of the **right forms in (4)**. In particular, apply the output transform only once per coefficient group.

Let $`m=\lfloor g/2\rfloor`$. Then $`g\ge2`$, $`g\le3m`$ and $`m2^m\le2^{2m}\le2^g\le r`$. Pad any polynomial of degree below $R$ by zero coefficients to $`6rm`$ slots, possible since $`R\lt2gr\le6rm`$. Denote the row address by $x$. Its bits are input wires and zero. The following are gate counts.

1. Compute the powers through $`x^m`$ and all $`H_i(x^j)`$ for $`0\le j\lt m`$. Charge $`2mL`$.
2. For every $`1\le i\le d`$ and every mask $`v\in\mathbb F_2^m`$ compute the sum $`\sum_{j=0}^{m-1}v_j H_i(x^j)`$. Charge $`4md2^m`$ once.
3. For a fixed group of coefficients $`u_0,\ldots,u_{m-1}`$, wire the sum for mask $`v_j=A_i(u_j)`$ into position $i$ of $C$. Linearity and (4) give $`\sum_j u_j x^j`$ for cost at most $L$. Masks are fixed by the polynomial, so no data-dependent selection occurs.
4. Use Horner evaluation in $`x^m`$ for all $`6r`$ groups. Including the preceding group computation, charge $`6r(2L+4n)`$.

Thus $`2mL+4md2^m+6r(2L+4n)\le42rL`$. For a table bit, [lane selection](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Selector.lean#L62-L94) costs at most $`7n^2`$ more.

## Assembling the table and taking the contrapositive

Split the block indices at the $`b(y)`$ unequal neighbors. On each of the $`b(y)+1`$ consecutive runs the same polynomial of degree below $R$ generates every row. Use one such circuit per run. Test membership in the corresponding interval of table addresses with two comparisons to fixed endpoints, AND with the chosen lane and OR the results. Each comparison needs only $`O(n)`$ gates by updating equality and less-than flags from the high bit down. The outer endpoints zero and $N$ can use constants. Since $`r\ge32768n`$, the total size is at most

```math
A_\eta (b(y)+1)r n^{1+\eta}
```

for a constant $`A_\eta`$ depending only on $`\eta`$. If $`y\notin Y`$, this exceeds $S$, whence

```math
b(y)+1\gt \frac{S}{A_\eta r n^{1+\eta}}
\ge \frac{64}{A_\eta}n^{1-\eta}.
```

Absorb the one for large $n$ and use [the independent edge bound](test.md#a-finite-probability-law) to obtain (3). In particular any **bounded** number of such changes stays inside $Y$ eventually. Going from the zero polynomial to the constant one across one boundary gives a YES word rejected surely, since the difference has no root. This pinpoints the missing completeness condition for any extension to the full decision task.

## Formal boundary

[Forms.lean](Forms.lean) states the exact multiplication and transform interface, proves the cost of the powers and subset tables and checks the masking identity. [PieceCost.lean](PieceCost.lean) proves the group width arithmetic, Horner bound and `RepeatDonor.pieceTable` in the upstream gate model, conditional on that interface. The construction of (4), zero padding the polynomial, interval assembly, asymptotics and the connection to the tape bound are hand arguments. Axiom queries for all seven theorems returned only `propext`, `Classical.choice` and `Quot.sound`.

Use the [same Lean and mathlib pins](test.md#what-has-been-checked) and build Khanukov v1.0.1 through `Selector` in scratch. Add the scratch directory and built libraries to `LEAN_PATH` and run there

```sh
for module in Forms PieceCost
do
  lean -j2 -t0 -DwarningAsError=true -o "$`module.olean" "`$module.lean" || exit 1
done
```
