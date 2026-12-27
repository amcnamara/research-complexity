# What survives when the number of marked vertices grows?

For a first-point two-variable sentence $`\theta`$ and a nonnegative integer $k$, ask for $k$ true and $k$ false starts on **one** labelled simple graph. For $k=0$ every nonempty graph works. For $`k\ge1`$ use $`s=2k`$ separate unary flags, each a singleton, pairwise disjoint. Instantiate $`\theta`$ with each of the first $k$ flags in place of the first predicate, and its negation with each of the remaining $k$. Share the edge relation in **all** copies. Distinct flags mean distinct vertices, even in a common automorphism orbit. At size $`n\lt 2k`$ reject.

## The fixed-count comparison

Normalize universal quantifiers by negating existential tests. Take $`q\ge1`$ to bound the number of quantified occurrences per copy, put $`u=sq`$, and allow dummy false bits for unused positions. Record flag membership and the truth bit of every quantified occurrence at each vertex. There is at most one free name at a quantified occurrence. For a closed occurrence store its value at each vertex, with the same witness test everywhere. After expanding maximal inner quantified occurrences to their bits, testing a candidate witness uses only the two types, equality and the one edge bit. Check the outer Boolean value at every vertex.

In the [signed count for fixed starts](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/result.md#the-ordered-pair-comparison), forbid witnesses to every false bit. Mark any subset of true bits at each vertex and forbid witnesses there as well, with sign minus per mark. For fixed truth guesses, any missing required witness yields cancellation by toggling its mark. The surviving assignments are the actual truth bits by induction on subformulas. Impose the singleton totals and disjointness. Thus the count is

```math
 \sum_{G\text{ on }[n]}(b_G)_{\underline k}(n-b_G)_{\underline k},
 \qquad (v)_{\underline k}=\prod_{i=0}^{k-1}(v-i).
```

It is positive exactly for the requested existence. Multiplying counts from different graphs would lose this criterion.

There are at most $`D=(s+1)3^u`$ decorated types, with at most one flag and three states per bit. Sum over at most $`(n+1)^D`$ population choices. Use diagonal tests at occupied types, a multinomial for assigning labels, and the number of allowed symmetric edge bits for each type pair raised to its number of distinct unordered vertex pairs. Check prohibitions in both directions. Zero multiplicity contributes one. Even an absolute sum of term magnitudes is bounded by $`D^n 2^{\binom n2}`$. Thus each choice takes polynomial bit cost in $n,D$ and the expanded description. This gives a polynomial per fixed $`\theta,k`$. At $`k=\lceil\log_2(n+1)\rceil`$ the displayed type bound itself is polynomial in $n$ for fixed $`\theta`$, but it is **in the exponent** of the population loop. That estimate supplies no polynomial algorithm there and no impossibility result.

## A small model with all obligations paid for

Drop the cancellation marks. For a positive instance on any finite graph the number of occupied types is at most $`T=(s+1)2^u`$. We prove that a model exists at some positive size at most

```math
 B_\theta(k)=(1+4u)T=2^{O_\theta(k)} .
```

This is a rebuilding argument. It need not give an induced subgraph. Even a quadratic list of flag inequalities does not increase the count of witness tests. Disjointness is local, and each flagged point is retained exactly once.

* Keep each vertex of a type occurring once, called a king. For each king keep one original witness to each true bit, reusing vertices as desired. This first set has at most $`(1+u)T`$ vertices. Keep its induced graph.
* For **each** type originally occurring at least twice make three disjoint pools of $u$ new points of that type. Give each new point an original representative of its type and copy that representative's edges to all kings. Retained points represent themselves. No repeated type carries a flag.
* For each nonking point, retained or new, consult its representative's true bits. A self witness still works on the diagonal. A witness at a king still works by the copied incidence. For any other distinct witness, pick a point of the witness type in a target pool and copy the original edge bit, including a required nonedge. Use the bit index as the slot in that pool. From retained points target pool zero. From pool $i$ target pool $`i+1\bmod 3`$, with indices $0,1,2$. There is no reverse prescription, no use of a loop for a distinct pair and no clash from two requests at one source.
* Fill any remaining pair with a bit from an original distinct pair of these types. For equal types this is possible since only repeated types were multiplied. Every diagonal is legal and every realized pair was legal in both directions. Thus no forbidden witness is introduced. Every positive obligation is met. Induction recovers the intended bits on the rebuilt graph, including closed occurrences. Relabel arbitrarily.

This proves the bound, preserving a repeated type whenever the original had one. It also explains when upward extension is safe. Clone a point of a repeated type, copying its incident bits to the other old vertices. For the new pair with its original take a bit from an original distinct same-type pair. True obligations stay witnessed, and all pairs and diagonals remain allowed. Repeat one point at a time. Cloning a singleton type has no such guarantee. For example let a start pass precisely when it is the unique isolated vertex. One edge and one isolate allow both signs. Duplicating the isolate with no edges destroys every true start.

The exponential scale can be necessary. In the [prefix construction](prefix.md) without the grid tests, $k=d+m$ true starts for $`m\ge1`$ already require at least $`2^k-1`$ points. Equality supplies at least as many false starts as true ones. This holds with **one fixed** sentence and defeats a blanket polynomial size bound in $k$.

## An effective finite cutoff for inclusive bounds

Let $`f(n)`$ be a fixed total computable nonnegative integer threshold for **each** sign, with $`f(n)=o(\log(n+1))`$. It may oscillate. Search positive $K$ in order until

```math
 \max_{1\le v\le B_\theta(K)} f(v)\le K .
```

Each test is finite and the search terminates. Indeed $`\log_2(B_\theta(K)+1)\le c_\theta K`$ for a fixed constant. Beyond some fixed input size, $`f(v)\le\log_2(v+1)/c_\theta`$. All finitely many earlier values fit for large $K$. No modulus of convergence needs to be supplied.

Put $`B=B_\theta(K)`$. If $`f(n)\lt K`$ at some size past $B$, rebuilding for just that value might fail the threshold at the new size. Use distinct cases for the two ranges.

1. First exhaustively check all sizes through $`\min(N,B)`$ at their own thresholds, where $N$ is the input bound. If this succeeds return yes. If $`N\le B`$ return no.
2. For all sizes past $B$ with $`f(n)\ge K`$, a witness would supply $K$ starts of each kind. Rebuilding would give a graph of size at most $B$ passing its own threshold by choice of $K$. Thus no such size can work now.
3. For smaller values of $`f(n)`$, prepare one Boolean per $`0\le h\lt K`$ for existence at **every** size above $B$ with the fixed requirement $h$. At zero this is true. For positive $h$, test all sizes through $`B_\theta(h)\le B`$ for a marked model with a repeated type. A larger model would repeat some type by pigeonhole and rebuild preserving repetition. Conversely a repeated type permits extension to any size above $B$. So consult the Boolean at each $`B\lt n\le N`$ with $`f(n)\lt K`$.

The preprocessing depends only on the sentence and threshold algorithm. For polynomial-time unary $f$, the final scan is polynomial in the unary input. The finite search for $K$ needs only computability. For oscillating thresholds the scan also charges evaluation time. For a nondecreasing $f$ the scan can be eliminated. If $`f(n)\lt K`$ at a larger successful size, rebuilding for that value gives a smaller success by monotonicity, with size one sufficient for value zero. More generally for $`f(n)\to\infty`$ one may stop scanning once all future values are *known* to exceed or equal $K$, if an effective tail is given. An explicit unbounded example is $`f(n)=\lceil\sqrt{\lceil\log_2(n+1)\rceil}\rceil`$.

## Exact-size control

For polynomial-time unary $f$ with $`f(n)=o(\log\log(n+2))`$, there is also an exact-size algorithm. Compute $`k=f(n)`$ and handle zero and insufficient size first. If $`n\le B_\theta(k)`$, enumerate at that size. Otherwise enumerate through $`B_\theta(k)`$ for a repeated-type model, using the preceding equivalence. Apart from reading the input and computing $k$, enumeration through $`B_\theta(k)`$ costs at most

```math
 2^{O_\theta(B_\theta(k)^2)}=2^{2^{O_\theta(k)}}.
```

This includes assigning ordered distinct flags and evaluating the formula and all type bits on each finite candidate. In the stated range the outer exponent is $`(\log n)^{o(1)}`$, hence the cost is polynomial per fixed sentence. This estimate alone does not give the exact-size result over the entire sublogarithmic range. The inclusive algorithm can replace a witness by one at a smaller size. The exact query can require a specific larger size even if no type can be copied.
