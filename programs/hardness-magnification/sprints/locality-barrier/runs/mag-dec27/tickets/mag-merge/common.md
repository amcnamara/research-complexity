# One set of accepted tables for every coordinate merge order

MERGE · [decision model](decision.md) · Candidate hand proof. All logarithms are binary. Put
```math
s=n^2,\qquad N=2^n,\qquad \ell=\log s,\qquad L=s\ell,\qquad
K=\log |Y|\le L+O(s).
```
Here $Y$ is the set of truth tables computed by circuits on $n$ inputs with at most $s$ gates, with all gates charged as in the [count](decision.md#smaller-oracle-interface). The outer predicate is exact membership. Write $`[x,y]_P`$ for the table using $x$ on positions $P$ and $y$ on the complement. A coordinate subcube fixes some of the $n$ point coordinates and leaves the rest free.

**Joint claim.** For all sufficiently large $n$ there is a single $`F\subseteq Y`$ with
```math
\log |F|\ge L-O(s\log\ell)
```
such that for **every pair** of disjoint coordinate subcubes $P,Q$ of size at least $L$ each, and every $`x,y\in F`$,
```math
\big(\exists z\in Y\quad (z_P,z_Q)=(x_P,y_Q)\big)\quad\Longleftrightarrow\quad x=y. \qquad (1)
```
Subscripts denote restrictions. The labels outside $P,Q$ are unrestricted. In particular at every proper such $P$ the complement contains a disjoint subcube of the same size, obtained by flipping one fixed coordinate. Thus $`[x,y]_P\in Y`$ exactly when $`x=y`$. This holds at once for the two opposite orders in [the comparison](decision.md#two-subcube-trees), for **all** permutations of the point coordinates, and even for trees that choose the next free coordinate separately at each node. Arbitrary permutations of the $N$ table positions are a different quantifier. Below we also obtain one probability law that forces high information for each fixed arbitrary cut.

In particular both children at the root can be live and still fail to merge. When (1) is tested with the two root children, both local success bits are always true. Only the diagonal pairs are compatible. An exact decision message from $P$ alone that suffices for every completion must distinguish every member of $F$. Otherwise the same completion accepts and rejects the same message. All those messages on the same uniformly random element of $F$ determine one another, even for different trees and unrelated encodings. This is a joint information requirement with no specified certificate syntax. It also applies to transcripts partitioning acceptance into rectangles, since such a rectangle can contain at most one diagonal pair. The number of required bits matches the projection-index upper bound to leading order. Overlapping gate charges still cannot be added.

## A linear family inside the yes set

The following construction is nonuniform. All random choices are hardwired **inside** the witness circuit. They are a means of putting a law on positives. The decision circuit receives only the table. Work over the two-element field.

Set
```math
\begin{aligned}
u&=\lfloor\ell-6\log\ell\rfloor,& M&=2^{\lfloor\log(s/\ell^5)\rfloor},\\[0pt]
g&=\lfloor s(u-2)/M\rfloor,& D&=Mg,\\[0pt]
t&=\lfloor(1-4/\ell)D\rfloor,& b&=\lceil10\ell^2\rceil.
\end{aligned}
```
Thus $`g=\Theta(\ell^6)`$, $`D-t=O(s)`$ and $`t=L-O(s\log\ell)`$. The payload $Z$ is an arbitrary array of $M$ rows of $g$ bits. Choose a uniform random binary linear map $E$ from $n$ to $b$ bits. On $b$ bits take independent random functions $A$ to $`\log M`$ bits and $V$ to $g$ bits. Each output bit is a multilinear polynomial of degree at most $`\lfloor\log g\rfloor`$, with all allowed coefficients independent and fair. Interpret $A$ as a row index. Use the same maps at every point $x$ and set
```math
X_Z(x)=\langle Z_{A(Ex)}, V(Ex)\rangle . \qquad (2)
```
For fixed maps this is a binary linear function of the $D$ payload bits.

**Independence needed below.** Every set of at most $g$ distinct arguments gets independent uniform output vectors from each polynomial map. Otherwise the evaluations of a single polynomial on some nonempty subset of those arguments would sum identically to zero. Isolate one point of that subset by repeatedly keeping a smaller nonempty side of a splitting coordinate. The product of the corresponding literals, of degree at most $`\lfloor\log g\rfloor`$, sums to one there. This proves full row rank of the evaluation map. It works on the compressed points without any general position assumption.

**Gate budget.** The linear forms cost $`O(nb)`$ gates using four gates per XOR. On $b$ bits there are at most $`(b+1)^{1+\lfloor\log g\rfloor}=s^{o(1)}`$ monomials of the stated degrees. Computing them once and taking the required XORs costs $`s^{o(1)}`$ gates, including shared constants. The last dot product costs $`O(g)`$.

For completeness, here is the full table cost in (2). Choose $`R=2^{\lceil3\log\ell\rceil}`$. Split the row address into $`M/R`$ high settings and $R$ low settings. Compute their individual indicators using $`O((M/R+R)\log M)`$ gates. Divide the low indicators into groups of size at most $u$. For each group form all subset ORs, adding one literal to a previously computed OR. The empty case uses one shared zero. This costs at most $`\lceil R/u\rceil 2^u`$ ORs. For each high setting and each output position in a row, OR one chosen subset per group, mask by the high indicator and OR over high settings. This takes at most
```math
g(M/R)(\lceil R/u\rceil+1)\le D/u+2D/R
```
further gates. This is a multi-output Shannon–Lupanov construction. The indicator and subset costs, $`2D/R`$ and all other overhead together are $`o(s/\ell)`$. Since $`D/u\le s-2s/u`$, the total is at most $s$ eventually, with charged NOTs and constants. This proves $`X_Z\in Y`$ for **every** payload and seed.

## Getting full rank on a prescribed set

Fix up to $t$ distinct table positions. The chance that $E$ identifies a pair is at most $`t^2 2^{-b}`$. Given distinct images, consider the number $J$ falling into a particular bucket of $A$. Put $`h=\lfloor(1-2/\ell)g\rfloor`$ and $`k_0=\lfloor g/\ell\rfloor`$. By the independence above, for a set of size $`m\le t`$,
```math
\Pr[J\ge h]\le
\frac{\binom{m}{k_0}M^{-k_0}}{\binom{h}{k_0}}
\le\left(\frac{t/M}{h-k_0+1}\right)^{k_0}
\le\left(\frac{1-4/\ell}{1-3/\ell}\right)^{k_0}
\le e^{-k_0/\ell}.
```
Indeed the numerator of the first ratio is the expected number of $`k_0`$-subsets in the bucket. If all loads are below $h$, condition on $A$. In each bucket the corresponding vectors of $V$ are independent uniform $g$-bit words. A union bound over nonzero combinations gives probability at most $`2^{h-g}`$ of linear dependence in that bucket. Different buckets use disjoint payload coordinates, so full row rank in all buckets suffices. Conditional on any $E$ injective on the chosen positions, the total failure probability is at most
```math
\delta=M(e^{-k_0/\ell}+2^{h-g})=2^{-\Omega(\ell^4)}. \qquad (3)
```
Independence across buckets is unnecessary.

In particular, choose the seed as above and then a uniform independent payload. For any fixed $S$ use a predetermined subset of $`\min(|S|,t)`$ positions. On full rank their labels are independent fair bits conditional on the seed. Conditioning reduces Shannon entropy, so this **one law** on accepted tables satisfies
```math
H(X_S)\ge (1-t^2 2^{-b}-\delta)\min(|S|,t)
           \ge\min(|S|,L)-O(s\log\ell). \qquad (4)
```
Here $X$ denotes the random whole table. The choice of $S$ can depend on a proposed circuit or cut, independently of the realization of $X$. Equation (4) does not fix one successful seed for every arbitrary subset.

## A simultaneous choice for coordinate trees

Put $`d=\lceil\log t\rceil`$. First select $E$ with no nonzero kernel vector of weight at most $d$. Such a choice exists since the union bound is at most $`n^{d+1}2^{-b}=o(1)`$. This makes $E$ injective on every coordinate subcube of dimension $d$. In each such cube take the first $t$ assignments to its free coordinates, using increasing coordinate indices. Their images are determined by the set of free coordinates and a translate in $b$ bits. Hence there are at most $`\binom nd 2^b=2^{O(\ell^2)}`$ different image sets. This is the reason for compressing the points first. Applying (3) to these sets fixes one pair $`A,V`$ that makes every chosen restriction have rank $t$.

Every coordinate subcube of size at least $t$ contains a subcube of dimension $d$. Its projection of (2) therefore has fibers of size at most $`2^{D-t}`$ on payloads.

Use the equality graph of [Li, Lemma 5](https://rstation.ai/problems/computer_science/papers/2) with two changes. Work on the $`2^D`$ payloads, allowing multiplicities in each projection, and include edges from **all** pairs. Join distinct payloads if their labels on some disjoint pair $P,Q$ as above have any common extension in $Y$, in either orientation. For one ordered pair of subcubes and one prescribed accepted table, at most $`2^{2(D-t)}`$ ordered payload pairs can match its two restrictions. There are at most $`3^n`$ subcubes, hence at most $`9^n`$ ordered pairs of them. Thus the graph has at most $`9^n |Y|2^{2(D-t)}`$ edges. The expected number of vertices preceding all their neighbors in random order gives an independent set of size at least the sum of reciprocal closed degrees. By Cauchy this is at least
```math
\frac{2^{2D}}{2^D+2\cdot9^n |Y|2^{2(D-t)}}
\ge 2^{L-O(s\log\ell)} .
```
Two payloads yielding the same table would be adjacent. Their independent set therefore gives distinct accepted tables proving (1), even at the smaller cutoff $t$. No off-diagonal pair admits **any** size-bounded completion, even outside (2).

**Scope of reuse.** For any specified collection of at most $`2^{\ell^2}`$ further disjoint pairs of sets with each member of size at least $t$, include one fixed subset of size $t$ from each member. Add at most $`2^{1+\ell^2}t^2 2^{-b}`$ to the first union bound and at most $`2^{1+\ell^2}\delta`$ to the second. The edge bound only gains those extra pairs in the count of constraints. Thus one can include any prescribed pair of large arbitrary cuts. The family may depend on this collection. There cannot be one growing family working for all cuts with sides of size at least $t$. Among any three binary tables, two agree on at least $`N/3`$ positions, by counting agreeing pairs pointwise. Select $t$ of those positions. The splice there reproduces an accepted table.

## Checks

Run `python3 -B checks.py` here. The [finite checks](checks.py) verify 27,044 sets of evaluation rows on four bits and three dependencies just outside the guarantees. They compare ranks on 4,096 small bucket matrices and audit the integer cost and probability estimates at $`\ell=8192,16384,32768`$. These are spot checks using integer arithmetic on bounds, without constructing enormous circuits.

On eight positions, take tables labeled by two bits according to the parity of the point, together with one extra singleton table. Add one unused payload bit to exercise nontrivial fibers. The extraction gives three tables satisfying (1) on all 138 ordered pairs of disjoint subcubes of size at least two. Across six orders and 256 inputs, propagated validity agrees with exact membership throughout. A dummy zero after failure leads to 1,002 wrong answers for the raw root flag alone. Testing just the two propagated child flags gives 90 wrong answers. This toy set is supplied explicitly. It tests the argument without asserting that it is an MCSP slice.

[Splice.lean](Splice.lean) verifies that the final output of a deterministic two-party protocol with local bits and mixed AND/OR queries partitions acceptance by transcript into rectangles. Its `separates` lemma shows that a diagonal such as (1) forces distinct transcripts. From the repository root use

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/Splice.lean)
```

Lean 4.19.0 printed only `propext` for the six checked statements. The code assumes a protocol or an identity restriction as appropriate. The circuit translations, the random construction, the counting argument and entropy estimates are hand proofs.

## Prior comparisons

* [Hongmin Li, Tight Ordered Width for Exponential-Threshold MCSP](https://rstation.ai/problems/computer_science/papers/2), public manuscript displayed 8 November 2026, Propositions 1–2 and Lemmas 3–5, gives the gate enumeration, high-entropy selectors and identity extraction at a **balanced** partition for $`s=\lfloor 2^{\mu n}\rfloor`$ with fixed $`0\lt\mu\lt1`$. Its witness can depend on the partition. The [related restricted-program study](https://rstation.ai/problems/p_vs_np/papers/2) also uses limited independence for localization. These are attribution leads with no independent audit here. I give the needed counting and construction above.
* The [supervisor's opening comparison](https://github.com/amcnamara/research-complexity/blob/37d1884212d4cba5dd329b51a8b8c2c46dfd31d2/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-032444-startup.md) uses a common law at a smaller constant scale for a sum over disjoint blocks. Its aggregate deficit statement is separate. Here the near-full payload and the union over compressed translates serve intersecting tree cuts. The upper gate count uses standard shared table synthesis, and the independence argument uses the elementary evaluation property of binary Reed–Muller polynomials.
* I adopt the source distinction in [SYNTH's comparison](https://github.com/amcnamara/research-complexity/blob/9641bf467cd3f80874340ab28035acefa0aa901c/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth/endpoint.md). Deleting the root witness preserves the child interface of that merge construction. Equation (1) forces distinctions even if the interface is redesigned. It does not require every implementation to compute the least certificate. Independent review and priority for the combined statement remain open.
