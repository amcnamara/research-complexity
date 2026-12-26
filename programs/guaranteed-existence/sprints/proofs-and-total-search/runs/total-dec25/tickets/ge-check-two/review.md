# Independent check of the signed ordering construction

**Confirmed for all $n\ge3$.** The [pinned proof](https://github.com/amcnamara/research-complexity/blob/bd69bae5f5b897701484e3b7e60b639450b4a55f/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal/proof.md) and [generator](https://github.com/amcnamara/research-complexity/blob/bd69bae5f5b897701484e3b7e60b639450b4a55f/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal/verify.py) for `ge-primal` give a static identity of the claimed degree and exact signed unit count. The prescription of a vertex in each smaller block matters for that count. At twelve labels a changed prescription gives the same identity with 24 fewer surviving terms.

I previously checked the historical dual comparison in `ge-check` and knew the published exponential construction and small LP benchmarks. I froze the new test before opening the parent, then reconstructed the split and identified the risk of cancellation at an omitted vertex before inspecting the pinned files. This verdict covers only the quoted claim at `bd69bae5f5b897701484e3b7e60b639450b4a55f`.

## What is being counted

Use one independent bit for each pair. Write $`x_{ij}`$ for $i$ beating $j$, with $`x_{ji}=1-x_{ij}`$. A column fixes a consistent set of directed edges containing a full outgoing star or a directed triangle. Distinct such sets give distinct functions. An opposite direction separates them outright, and a free bit can be set against a requirement of the other set.

[Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), Definitions 5–9, Remark 10 and Definition 30, allow these literal products. The cost below is exactly the sum of absolute coefficients in the **displayed column expansion**. It upper bounds a cost minimized over multiplier decompositions or over alternative proofs. In particular the [authors' v1, §4.2](https://arxiv.org/pdf/2205.03577v1#page=15) reports a real optimum of 52 at six labels, below this construction's 56. None of the proof uses that reported value.

## Reconstructing the pointwise identity

For any nonempty block $A$ set $`s_i(A)=\prod_{k\in A\setminus\{i\}}x_{ik}`$ and $`D(A)=1-\sum_{i\in A}s_i(A)`$. Use $A+i$ for adjoining a fresh label. With two disjoint blocks $B,R$ write $`B_i=s_i(B)`$ and $`R_j=s_j(R)`$. Inserting $i$ changes the deficit on $R$ by

```math
D(R+i)-D(R)=\sum_{j\in R}R_j x_{ij}-\prod_{j\in R}x_{ij}.
```

Weight this expression by each $`B_i`$ and sum. The cross sum cancels against the corresponding term in $`\sum_{j\in R} R_j D(B+j)`$. The two remaining products with local stars are the negative global stars. Thus

```math
D(B\cup R)=D(R)+\sum_{i\in B}B_i\big(D(R+i)-D(R)\big)
 +\sum_{j\in R}R_j D(B+j).
```

To expand the difference, put $`R=S+r`$. The identity for inserting two outside vertices can be checked one old star at a time. For $k\in S$, set $`p=x_{ki}`$, $`q=x_{kr}`$ and $`z=x_{ir}`$. The correction to the two weighted deficits is

```math
zp+(1-z)q-pq=pz(1-q)+q(1-z)(1-p).
```

The right side consists of the two cyclic orientations. Call their sum over $k$, weighted by $`s_k(S)`$, $`M(i,r;S)`$. The global stars at $i,r$ already have their proper factors $z,1-z$. This proves the first line below, and subtraction gives the second.

```math
\begin{aligned}
D(S+i+r)&=zD(S+i)+(1-z)D(S+r)+M(i,r;S),\\[0pt]
D(R+i)-D(R)&=z\big(D(S+i)-D(R)\big)+M(i,r;S).
\end{aligned}
```

These equalities require no promises about local winners or cross edges. They even hold algebraically for complementary integer entries. Expand the first line on orders three through five, ending at the zero deficit on a pair. From order six use the block formula with the second line. Adding the full stars gives one. All multipliers are literal products on the original edges. Every triangle persists as an axiom through expansion.

## Recovering each column from its edges

For orders three through five the two recursive groups have opposite pivot directions and one of the two pivots is a leaf. The mixed group has neither pivot as a leaf, and their common neighbor and the orientations recover its index. Removing the leaf edge in a recursive group recovers the smaller term. Every term touches every vertex, has degree $n$ and contains a triangle. The count starting at zero on two labels obeys $`T(n)=2T(n-1)+2(n-2)=2^n-2n`$ here.

For $n\ge6$ put $`a=|B|=\lceil n/2\rceil`$ and $`b=|R|=\lfloor n/2\rfloor`$. Prescribe $r$ in $R$ for the current call and its $R$ children, $i$ in $S+i$ and $j$ in $B+j$. Each term touches the prescribed vertex by induction. The bare group inherits this, the difference terms touch $r$ on a cross edge, and each $`R_j`$ touches all of $R$.

Here is an inverse using internal edges and cross endpoints. Work on triangle terms before appending the global stars.

1. **No edge inside $B$.** This identifies the bare $D(R)$ group. The difference terms contain a $B$ star. A triangle on $B+j$ needs at least two vertices of $B$.
2. **Inside $R$ there is exactly a full star, and the cross edges use at most one endpoint on the $R$ side.** This identifies $`R_jD(B+j)`$. The center recovers $j$. In the difference groups the internal $R$ edges either omit $r$, contain a triangle, or come from a mixed term with two distinct $R$ endpoints on cross edges.
3. **All remaining terms have exactly a full star inside $B$.** Its center recovers $i$. If $r$ is isolated inside $R$, the child is on $S+i$. If there is an internal $R$ triangle, the child is the subtracted copy on $R$. Its prescribed vertex ensures $r$ is not isolated. Otherwise the mixed term has an internal edge between $k$ and $r$ and a star on $S$ centered at $k$. Its cross edges identify $k$ and the orientation.

Deleting the identified multiplier always recovers the child edge set, so induction gives injectivity even across signs. All added edges use pairs disjoint from the child's. The guards add $a$ edges to children of order $b$, the last group adds $b-1$ to order $a+1$, and each mixed term has $`(a-1)+(b-2)+3=n`$ edges. Thus maximum degree is $n$. Global stars contain no directed triangle, and there are $n$ distinct ones.

The exact count of triangle columns follows by adding the bare copy, two guarded copies per $i$, two mixed orientations per $(i,k)$ and one child per $j$.

```math
T(n)=(2a+1)T(b)+2a(b-1)+bT(a+1).
```

All coefficients have magnitude one, so both support and mass equal $`C(n)=n+T(n)`$. Encoding a sign, a length and at most $n$ ordered pairs per column costs $`O(C(n)n\log n)`$ bits. A depth-first traversal can keep a stack of attached literals and write each expanded column once. Each non-base call has multiple productive branches, with $`O(n\log n)`$ bits of work per call or branch under ordinary indexed access to labels. There are no shared references in the resulting identity.

## Comparison and growth

At orders six through nine the costs are $56,107,192,327$, giving savings $2,14,56,176$ against $`2^n-n`$. For $n\ge10$ use the inductive comparison for both children. Direct subtraction gives

```math
2^n-n-C(n)\ \ge\ 2^n-(2a+1)2^b-2b\,2^a+4ab+2b.
```

The two subtracted powers together divided by $`2^n`$ are at most $`(4b+1)/2^b\le21/32`$, since $a\ge b\ge5$ and the ratios decrease. This proves strict improvement for every required order.

**Independent growth check.** One can keep even the term linear in $`L=\log_2 n`$ in the logarithm of this particular count. For a call of size $m$ use the same letters $a,b$ for its local split, and let $`s(m)=2a+1+b`$. First $`T(m)\ge m^2/5`$ for $m\ge3$. Check the bases directly and use $`s(m)\ge3m/2`$ and both children of size at least $m/3$ in the induction. The additive term is at most $`m^2/2\le23T(b)`$. Consequently

```math
s(m)\min\{T(b),T(a+1)\}\le T(m)
\le(s(m)+23)\max\{T(b),T(a+1)\}.
```

Follow the minimizing or maximizing child, respectively, to depth $d$ ending in a base. For either path the size $`m_j`$ at depth $j$ satisfies $`z_j-1\le m_j\le z_j+3`$ for $`z_j=n/2^j`$, by iterating the rounded split. Each internal $`z_j\ge3`$, and $`3/2\le z_d\le6`$, so $`d=L+O(1)`$. The logarithm of each internal factor differs from $`\log_2(3z_j/2)`$ by $`O(1/z_j)`$. Indeed the factors lie between $`3z_j/2-1/2`$ and $`3z_j/2+29`$. These errors sum to a bounded amount by the geometric progression. The base cost is bounded above and below by positive constants. Both paths therefore give the same estimate, also valid after adding the stars.

```math
\begin{aligned}
\log_2 C(n)
 &=dL-\frac{d(d-1)}{2}+d\log_2(3/2)+O(1)\\[0pt]
 &=\frac{L^2}{2}+\left(\frac12+\log_2(3/2)\right)L+O(1).
\end{aligned}
```

The lower estimate applies only to this recursion. It implies no lower bound against other certificates.

## Exact tests, formal coverage and remaining scope

The original pinned checker passed separately. The [second-moment check](residual.py) loads only the pinned source after checking its digest, takes its raw triangle outputs, and adds the global stars independently. It checks directed bit masks before merging. It verifies consistency, prescribed incidence, the presence of exactly one directed triangle in each triangle term, degree, distinctness, signs and support through order sixteen.

For the residual include the constant column with coefficient $-1$. Each pair of columns contributes zero if their directions conflict, and otherwise contributes its coefficient product times $`2^{-d}`$, where $d$ is the number of pairs fixed by their union. Summing over ordered pairs gives the uniform mean of the squared residual. Scaling by $`2^{2n}`$ makes the computation integral. A zero result certifies equality on every tournament at that order because every assignment has positive probability.

| Test | Outcome |
|---|---|
| All orders three through sixteen | Zero squared residual, including 5,800 columns at sixteen |
| Swap opposite signs at degree six on six labels | Same support, sign counts and mean, but scaled squared residual 384 |
| Put the replaced vertex last in both guarded children at twelve labels | Zero residual, 1,322 raw terms but only 1,298 after merging |

In the last test the guarded children both keep the same three-label bare subblock that omits the last vertex. Both orientations cancel with their opposite-signed copies for each of six choices of $i$. This removes $`2\cdot2\cdot6=24`$ entries. This modified construction illustrates why evaluating the sum alone cannot certify exact support.

[Block.lean](Block.lean) works over integers with unit diagonal and complementary off-diagonal entries. The diagonal just supplies a factor one in each star. The declarations `pair`, `pivot`, `difference`, `split` and `assembled` check the two-vertex base, the two insertion formulas, the block split and its evaluation with the child deficits. At trust zero, `#print axioms` gives `propext` and `Quot.sound` for the first three, plus `Classical.choice` for the last two. The recursive enumeration, injectivity, resource accounting and growth proof are handwritten.

To reproduce from the repository root with the pinned sibling math checkout, run the following commands with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The Lean invocation uses the dependency libraries and excludes the sibling project's own build objects.

```sh
ticket="$PWD/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-two"
python3 -B "$ticket/residual.py"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean -t 0 -DwarningAsError=true -j 3 --root="$ticket" "$ticket/Block.lean"
```

**Prior work and decision.** The comparison is to Potechin and Zhang's Appendix C, Theorem 32, and addresses the upper-bound direction of §4 question 2 in that edition. The local program and academic searches used ordering principle, unary Nullstellensatz and total coefficient size, with citation checks for the preprint and the proceedings DOI. The S2AG CS snapshot of 2026-11-10 did not resolve the proceedings DOI. The arXiv metadata window through 2026-12-23 and targeted web searches give partial coverage. Priority is unresolved.

For the **primal** obligation, the prescribed construction achieves an explicit quasipolynomial upper bound. A polynomial upper bound or a superpolynomial lower bound against arbitrary replacements remains a separate question. This review gives no binary versus unary separation.
