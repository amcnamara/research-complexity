# Inclusive and prescribed sizes

Use [the induced subgraph lemma and its one-root consequence](locality.md). A sentence $`\theta`$ of quantifier rank $q$ sees adjacency, equality and the singleton $F$ on a labelled simple undirected graph of maximum degree at most $D$. Neither the labels nor an order are available to the sentence. Let $`A(n,k)`$ assert existence on exactly $`n\ge1`$ vertices with at least $k$ vertices of **each** truth value as first point. Always use one graph, with different singleton interpretations in the separate evaluations. Let

```math
 B=\sum_{j=0}^{q+1}D^j,\qquad
 K=B+D+2,\qquad
 L(s)=s B+2D+6.
```

In particular $`B\ge D+1`$ and $`3\le K\le 2B+1`$. Threshold zero needs only a nonempty graph. Below take $`k\ge1`$.

## Through a bound

For a nondecreasing positive integer threshold $f$, find a positive $h$ with $`f(L(2h))\le h`$. This is a terminating search for every computable $`f(n)=o(n)`$ because $`L(2h)`$ is linear. Then a single cutoff suffices.

```math
 \exists n\in[1,N]\ A(n,f(n))
 \quad\Longleftrightarrow\quad
 \exists n\in[1,\min(N,L(2h))]\ A(n,f(n)).
```

For a larger successful size $n$, mark $`\min(h,f(n))`$ distinct points of each sign. Give the marks separate flags. They are disjoint, and interpreting each flag separately as $F$ yields a sentence covered by the same rank bound. Restrict to the induced subgraph in the lemma. Its size $v$ satisfies $`v\le n`$ and $`v\le L(2h)`$. Hence $`f(v)\le\min(f(n),h)`$, so it works at **its own** threshold. The other implication is immediate.

For both $`f(n)=\lceil\log_2(n+1)\rceil`$ and $`f(n)=\lceil\sqrt n\rceil`$ take $`h=8(B+1)`$. In fact, with $`u=\lceil\sqrt n\rceil`$,

```math
 n+1\le u^2+1\le(u+1)^2\le 2^{2u},
 \qquad L(2h)\le 2(B+1)h=h^2/4 .
```

The first inequality chain uses $`2^u\ge u+1`$. Each threshold is at most $`2u`$, so the second bound proves the required condition. Exhaust all labelled graphs to the smaller of the horizon and this cutoff. A zero horizon returns no. The same finite test through the cutoff decides unbounded existence. This reasoning gives no direct warrant for success at the larger size itself.

## A transfer between exact sizes

Here is a separate statement for exact queries, including the small values of $k$ that can occur at a very large size.

**Claim.** Suppose

```math
 n\ge 2Bk+5,\qquad n'\ge 2Bk'+5,\qquad
 \min(k,K)=\min(k',K)
```

for positive $k,k'$. For $D=1$ only, if $`k\le2`$, also assume $`n\equiv n'\pmod 2`$. Then $`A(n,k)\iff A(n',k')`$.

With $D=0$ all starts are equivalent. Suppose now a witness at $n$ is given. Write $M$ for its number of positive-degree points and $I$ for its number of isolates. All isolates have the same answer by permutation symmetry. In particular $`M\ge k`$ because at least one sign must be supplied entirely by nonisolated points.

**Few positive-degree points, $`M\lt K`$.** Now $`k'=k`$. Keep the full positive-degree subgraph. Set the number of isolates to $`n'-M`$. Both old and new isolate counts are at least $`\max(3,k)`$. Indeed $`M\le 2B`$ and $`2B(k-1)+5\ge\max(3,k)`$. For each retained start the answers agree by the identical positive-part case of [the comparison](locality.md#a-useful-one-root-consequence). Compare an old and a new isolated start in the same way. There are still enough copies of that answer.

**Many positive-degree points, $`M\ge K`$, with $`D\ge2`$.** For each sign occurring at a nonisolated start, select one such root and keep a separate copy of its induced radius-$`q+1`$ ball as a pattern. All vertices in a pattern have positive degree there, by shortest paths and the first edge at the root. Each pattern costs at most $B$ vertices. In the new graph use $k'$ disjoint copies of each selected pattern. Choose the new number of isolates $I'$ as follows.

* With both signs represented by patterns use $`I'=\min(I,3)`$.
* Otherwise the missing sign is provided by at least $k$ isolates. For $`I\le2`$ keep $`I'=I`$, since then $`k'=k`$. For $`I\ge3`$ take $`I'=\max(3,k')`$.

In both cases the number of vertices used is at most $`2Bk'+3`$. In the second case there is only one pattern, and $`\max(3,k')\le Bk'+3`$. The remaining number is at least two, so fill it by disjoint edges for an even remainder and by one three-vertex path and disjoint edges for an odd remainder. The new graph respects the degree cap. Moreover,

```math
 n'-I'\ge 2Bk'+5-\max(3,k')\ge 2B+2\ge K .
```

Each designated root in its copy has the very same ball as before. Removing more distant vertices shortens no path, and all shortest paths to ball vertices stay inside. Isolated roots have singleton balls. Thus the one-root comparison applies **separately** to every designated start. The graph is shared, and these roots are all distinct. Other points may vote either way.

**Many positive-degree points, $D=1$.** Every positive-degree point lies on a single isolated edge, and all such points are equivalent. Both signs require isolates, so $`I\ge k`$. If $`I\le2`$, keep their count. The parity assumption makes $`n'-I`$ even. Otherwise take $`\max(3,k')`$ isolates or one more to leave an even number. Fill entirely with edges. The number of nonisolated points is at least $`2Bk'+5-\max(3,k')-1\ge 2B+1`$ and at least $k'$. The one-root comparison for each class proves the transfer. The parity caveat is real for the requirement of one start on each side. A sentence accepting precisely the unique isolate has such a graph of maximum degree one at odd sizes from three onward, and at no even size.

Exchanging the two instances proves the claim. All graphs used here can be labelled by any bijection. The proof does not assert that an arbitrary named list can be copied jointly or that the truth values at undesignated vertices are preserved.

## Exact algorithm and growth

For $`n\ge2Bk+5`$, put $`k'=\min(k,K)`$ and take $`n'=2Bk'+5`$, adding one when needed to match parity. Evaluate $`A(n',k')`$ by finite enumeration **with this fixed count**. In particular do not replace $k'$ by the threshold function of $n'$. For $`n\lt2Bk+5`$ enumerate at $n$ itself. Tests of $`2k\gt n`$ may reject immediately.

For either assigned threshold the enumerated sizes are bounded by $`(8B+5)^2`$. Indeed for $`n\ge (8B+5)^2`$ we have

```math
 2Bk+5\le 4B\lceil\sqrt n\rceil+5\le8B\sqrt n+5\le n .
```

The representative size is at most $`2BK+6`$. For all

```math
 n\ge \max\{(8B+5)^2,\, 2^{K-1}\}
```

both thresholds are at least $K$. Thus both exact spectra are constant there, with the **same** eventual bit $`A(2BK+5,K)`$. This gives an effective finite-or-cofinite conclusion. The representative size can be much smaller than the onset of the constant answer.

Enumerating a size $v$ uses $`2^{\binom v2}`$ bit strings, one per labelled graph. Check degrees. For each of $v$ first points evaluate the input formula by subformula tables over at most two free names. A quantifier needs at most one remaining free name and tries at most $v$ choices for the bound name. This uses $`O(|\theta|v^3)`$ elementary table operations for all starts, with polynomial bit overhead even by scans. Count each start once. Integer tests use $`2^k\gt n`$ at the first qualifying integer for the logarithm, equivalently the binary digit length of positive $n$, and the least integer with square at least $n$ for the square root. All cutoff and size computations are effective. For the two assigned thresholds a conservative time bound is

```math
 \mathrm{poly}(N+1,|\theta|,D+1)+2^{O(B^4)}\,\mathrm{poly}(|\theta|,D+1,B)
```

with $N$ the unary input size bound or the prescribed size. For the inclusive version use the first cutoff directly. There is one deterministic algorithm and no need to infer any polynomial exponent from another inspector.

More generally take any polynomial-time unary threshold $`f(n)=o(n)`$, even with dips. At exact size compute $k=f(n)$ and use the transfer or direct enumeration. For fixed $D,\theta$ only finitely many sizes need the latter. No modulus of convergence is needed by this algorithm. The inclusive version may loop over the sizes. If in addition $`f(n)\to\infty`$, both conditions $`k\ge K`$ and $`n\ge2Bk+5`$ eventually hold. The eventual bit is again the same. For thresholds that oscillate back to small values the truncated count and the degree-one parity clause can matter.

## An exact-size failure after an inclusive success

Take degree two and fixed $`r\ge2`$. A start passes if nonisolated and every nonisolated vertex is within distance $r$ of it. The ball is a unary formula obtained by adjoining neighbors to $F$ for $r$ rounds. The test is two-variable. Put $`p=2r+1`$. Any successful start forces $`M\le p`$ by the sharper ball bound for degree two, so at most $p$ starts can pass. For every $`n\ge2p`$, the cycle of length $p$ and $`n-p`$ isolates gives $p$ true starts and at least that many false ones. Thus the last successful sizes for the logarithmic and square-root thresholds are exactly $`2^p-1`$ and $`p^2`$, respectively. Each next size fails the exact test and passes the through-bound test.
