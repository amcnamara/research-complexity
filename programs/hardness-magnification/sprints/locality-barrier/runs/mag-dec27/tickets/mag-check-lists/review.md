# Two zero-fiber counts under a raw-pin budget

**Verdict on the two statements in [equation (1)](https://github.com/amcnamara/research-complexity/blob/d50aaf055e5e00b76cee37dda6ba41dac735e5aa/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-lists/lower.md#L10-L23) under `cost`.** For each fixed $`\delta>0`$, the conclusions concern the log number $`b_0`$ of accepted tables with the record of zero.

* **First implication confirmed.** $`W\le(4-\delta)N`$ implies $`b_0\ge(8/3-o(1))n\log_2^2 n`$.
* **Second implication confirmed.** $`W\le(3-\delta)N`$ implies $`b_0\ge(1/2-o(1))H`$.

Both hold at unrestricted depth in the model below. Each uses affinity of the transmitted vector on the full cube. The verdict does not cover other parameter regimes, later bounds, optimality, priority or ordinary decision size.

The [hour-seven supervisor report](https://github.com/amcnamara/research-complexity/blob/c3dd477d30572384de1bc03abd1779ff514420ed/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-102444-hour-07.md#L101-L115) identified the first two implications and excluded the subsequent estimates. I pinned `mag-synth-lists` once at `d50aaf055e5e00b76cee37dda6ba41dac735e5aa`. The sole pinned file was `lower.md` and its SHA-256 matched `8a53001de8d6bf4886c1f144b9a5bdc243548170979a91b0edc000147de7d255`.

## Frozen test and prior exposure

At 10:27:52 UTC on 2026-12-27 I froze the following test before reading the parent evidence.

> Try to spend most pins on the prefix and use its affine record to avoid a near-full suffix read. On zero test every change confined to raw positions the suffix misses. After removing taps and high-degree raw sites, look for many independent small changes preserving the transmitted value. Test whether low raw degree really controls affine columns after unrestricted nonlinear sharing, especially when two raw sites feed the same later gate or a suffix rereads them. For degree one test repeated columns, and for degree two examine graph cycles and parallel edges. Count distinct cheap tables, not just representations or differences of two positive tables. Check the address circuitry for arbitrary scattered sites, constants, rounding and both leading coefficients at fixed small slack.

The prior exposure recorded at the same time was as follows.

> I previously reviewed deterministic affine, depth, error, linear De Morgan, capped cut, balanced affine, menu, incidence projection, hybrid, direct mixing and fixed-round advice questions in this run. I know the sparse patch and grouped lookup constructions, parity incidence comparisons, and shared graph, transcript and affine fiber arguments from those assignments. I have no recalled proof of these two zero-fiber bounds with a nonlinear prefix and fresh suffix reads.

I completed the independent derivation and its Lean checks before seeing the supervisor’s comparison and opening the parent. The post-freeze report also summarized later estimates, which I excluded from the verdict. The short-path argument needs a strict excess over the reader count. The circuit budget has to apply to the unions themselves.

## Model and adverse test

Use base-two logs and let $n$ tend to infinity. Write $`a=\log_2 n`$, $`N=2^n`$, $`s=n^2`$, $`B=\Theta(n^4a)`$, $`L=N/B`$ and $`H=s\log_2 s=2n^2a`$. The set $Y$ consists of exactly the tables computed by address circuits with at most $s$ paid gates. Binary AND and OR, unary NOT and constants each cost one. Inputs, fanout and output choice are free. The outer fixed nonuniform DAG decides membership on the whole cube. It has $`O(L)`$ arbitrary one-bit gates. The suffix receives only selected prefix answers, $`\tau=o(N)`$ distinct raw taps and any raw positions it reads itself. The vector $f$ of answers and taps is affine over $`\mathbb F_2`$ on the full cube. The charged raw pins $W$ count multiplicity across both stages with the tap transmission exempt.

Identify a table with its support. Write $`Y_0=\{A\in Y:f(A)=f(\varnothing)\}`$ and $`b_0=\log_2|Y_0|`$. For supports $A,B$ the only consequence of affinity used below is

```math
f(A)=f(B)\quad\Longrightarrow\quad f(A\triangle B)=f(\varnothing).
```

The affine offset cancels. This also closes the zero record under disjoint union. An arbitrary nonlinear map need not have this property. For example, OR on two bits has an image deficit but the zero input is alone over zero.

### Can the suffix save a linear number of reads?

Let $q$ be the number of prefix gates. Let $U$ consist of untapped positions never read raw in the suffix. On supports in $U$, the taps are zero and the prefix has at most $`2^q`$ possible answer strings, including any repeated transmissions. Every such support with the zero record must be accepted by exactness. Indeed the suffix sees the same data as on the empty support, which costs one constant. For each record realized there choose one representative supported in $U$. A support in $U$ is recovered from its record and its symmetric difference with that representative. The latter belongs to $`Y_0`$. Thus

```math
2^{|U|}\le |f(\mathcal P(U))|\,|Y_0|\le 2^{q+b_0}.
```

A topological description of at most $s$ address gates uses $`O(s\log_2(n+s))=O(H)`$ bits, including the output. Consequently $`|U|\le q+O(H)=o(N)`$. At least $`N-\tau-|U|=N-o(N)`$ suffix pins are charged. This argument allows the suffix to reread those positions arbitrarily.

Fix $`\delta>0`$, take $`d\in\{1,2\}`$ and suppose $`W\le(d+2-\delta)N`$. Replacing $`\delta`$ by $`\min(\delta,1)`$ suffices. For an untapped raw site $i$ let $`G_i`$ be its distinct direct prefix readers. Then

```math
\sum_{i\ \mathrm{untapped}} |G_i|\le(d+1-\delta)N+o(N).
```

It follows that at least $`\delta N/(d+1)-o(N)`$ untapped sites have $`|G_i|\le d`$. Call these sites light. Repeated pins at one reader only strengthen the inequality.

### Can internal nonlinear gates evade the count?

For light sites $S$ let $`G(S)=\bigcup_{i\in S}G_i`$. On supports within $S$, fixing the answers of those gates fixes the entire record. Every other prefix gate sees fixed raw inputs and predecessors already determined in topological order. No gate needs to be linear. In particular

```math
|f(\mathcal P(S))|\le 2^{|G(S)|}.
```

Whenever $`|G(S)|<|S|`$, two distinct supports there have equal records. Their symmetric difference $`D_S`$ is nonempty, contained in $S$, and has the zero record. This argument does not require sparse columns of the final affine map. For a concrete failure of using a cycle alone, put three sites along a triangle and let each reader output its incident site on the clockwise side. Each reader can ignore the other pin. The record is a permutation of the three bits, hence injective. Even a pair of parallel edges can be read injectively this way.

### Many disjoint choices

Use the following block size limits.

```math
r_1=2,\qquad \ell=\left\lceil\frac{n+2}{4a}\right\rceil,\qquad r_2=3\ell.
```

Among any remaining $`\Omega(N)`$ light sites, we can find a set $S$ of at most $`r_d`$ sites with more sites than readers. A site of degree zero suffices. Two degree-one sites sharing a reader also suffice. Otherwise the degree-one sites number at most $`q=o(N)`$, settling $`d=1`$ and leaving $`\Omega(N)`$ degree-two sites for $`d=2`$.

Represent these sites by edges on the $q$ readers. Each edge has two distinct endpoints. Three parallel edges already suffice. Otherwise keep one edge per pair, retaining $`\Omega(N)`$ edges. Repeatedly removing vertices of current degree below $`2n^4`$ costs at most $`2n^4q=O(N/a)=o(N)`$ edges. From a fixed surviving vertex, extend simple paths to length $`\ell`$. At each step at least $`2n^4-\ell\ge n^4`$ choices avoid earlier vertices. There are at least $`n^{4\ell}\ge 2^{n+2}>2q`$ paths, so three distinct paths share their endpoints. Their union is connected and has more edges than vertices. A tree has unique simple paths, and adding just one edge gives a unique cycle with trees attached and at most two simple paths between any two vertices. This reasoning permits arbitrary overlap of the three paths. Their edges give the required $S$.

Start with all light sites, removing just the sites of each selected block until at least half the initial sites have been removed. This gives $`M=\Omega(N/r_d)`$ disjoint blocks. Readers may be shared across blocks. Each block supplies one fixed nonempty $`D_S`$. Taking any $k$ blocks gives a union of weight at most $`kr_d`$ with the zero record. Intersecting the union with each block recovers every choice. Membership of those unions in $Y$ still needs proof.

### Gate budget for arbitrary scattered changes

Here is a direct count, uniform in the locations. For large $n$ put

```math
T=\left\lfloor 2na(1-a^{-1/2})\right\rfloor,\qquad h=\left\lfloor 2a-6\log_2 a\right\rfloor,\qquad p=\lceil a\rceil,\qquad R=\left\lceil\frac{T}{ph}\right\rceil .
```

Fix at most $T$ addresses. The empty support costs one gate. For the others, choose $`\lceil 2\log_2 T\rceil+1`$ linear forms distinguishing the listed addresses. Independent uniform forms leave the expected number of colliding pairs below one. Hardwire a successful choice. Each parity uses $`O(n)`$ paid gates since XOR of two bits costs at most four with AND, OR and NOT. Make an equality flag for each listed label, sharing negations. This costs $`O(na+Ta)`$ so far.

Arrange the addresses without repetition in $R$ rows of $`ph`$ columns, leaving all unused slots blank. OR the flags to identify the row, the column and whether any flag is set. Every flag is used once in each of these three collections, costing $`O(T+R+ph)`$ gates with shared constants. Two distinct listed labels cannot both match. Even on an unlisted input with a listed label, the row and column select the same listed address.

Divide the columns into $p$ groups of $h$. Within each group precompute every subset OR of column signals for $`O(ph2^h)`$ gates in total, including the empty choice. For each of the $n$ output bits of the stored address and each row, select one such signal per group according to the entries having that bit set. Combine them by $`p-1`$ ORs, AND with the row signal and OR across rows. Free fanout allows the same group signals in all rows and outputs. These operations cost at most $`nR(p+1)`$. Compare the resulting address with the actual input in $`O(n)`$ gates and require a flag. A collision of an unlisted input with a listed label fails this comparison.

Thus even charging all tests and constants, the size is at most

```math
\begin{aligned}
nR(p+1)+O(na+Ta+R+ph2^h)&\le \frac{nT}{h}(1+1/p)+O(na^2+n^2/a^4)\\[0pt]
&\le n^2\left(1-a^{-1/2}+O((\log_2 a)/a)\right).
\end{aligned}
```

For sufficiently large $n$ this is below $s$. This is a separate existence argument for each table, so an address circuit never has to locate the blocks of the outer DAG.

### The two coefficients

Set $`k=\lfloor T/r_d\rfloor`$. All $k$-block unions are now in $`Y_0`$. Since $k$ is polynomially bounded, $`M\ge k`$ eventually. The product formula gives

```math
b_0\ge \log_2\binom{M}{k}\ge k\log_2(M/k)\ge k(n-O(a)).
```

* For $`W\le(4-\delta)N`$, use $`r_2=(3/4+o(1))n/a`$. This yields $`k=(8/3+o(1))a^2`$ and hence $`b_0\ge(8/3-o(1))na^2`$.
* For $`W\le(3-\delta)N`$, use $`r_1=2`$. This yields $`k=(1+o(1))na`$ and hence $`b_0\ge(1/2-o(1))H`$.

No gate depth occurs in the count. The resulting tables may disagree at fresh suffix reads. They need only have the same transmitted value and small address circuits. These implications alone do not bound the size of an ordinary decision circuit. To force a contradiction at either pin budget one would still need a sufficiently small upper bound on the same zero fiber or a further restriction on how the suffix handles it.

## Cross-check of the pinned steps

In [equation (2)](https://github.com/amcnamara/research-complexity/blob/d50aaf055e5e00b76cee37dda6ba41dac735e5aa/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-lists/lower.md#L25-L45) the parent uses a different grouping. In its notation $`\ell=\log_2 s`$, $`R=\Theta(\ell^3)`$ and $`u=\lfloor\ell-6\log_2\ell\rfloor`$. Write $t$ for its support cutoff and $M$ for that cutoff rounded up to a multiple of $R$. The subset catalog costs $`O(\ell^2 2^u)=O(s/\ell^4)`$. Rounding the number of batches and padding to a multiple of $R$ add $`O(nM/R+nR)=O(s/\ell)`$ gates. Label setup is $`O(n\ell^2)`$. The slack $`s-tn/u=\Omega(s\log_2\ell/\ell)`$ pays these costs. An unmatched label is rejected by the presence test and a match at an unlisted address is rejected by the last comparison.

In equations (3)–(5) the zero table is essential for the suffix argument. When the record and all fresh positions agree with the zero table, exactness forces acceptance over that entire slice. The pinned proof uses rank and the proof above uses a representative per record. Both permit rereads and repeated prefix pins. The binomial sum in (5) uses one fixed nonzero change per block. The single term of size $k$ in my count suffices. Internal gate answers may change when several of these changes are added. Only the transmitted vector has to retain its value.

For [equation (6)](https://github.com/amcnamara/research-complexity/blob/d50aaf055e5e00b76cee37dda6ba41dac735e5aa/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-lists/lower.md#L82-L97), [Bujtás and Tuza, Corollary 6, pp. 11–12](https://arxiv.org/pdf/1309.6506#page=11) allows multigraphs. Set their excess parameter to zero and their size cutoff to $`3d`$ in the parent's notation. For $`v\ge3d\ge6`$ their bound becomes $`v(2+(2v)^{1/d})`$. For $`v<3d`$ any $`v+1`$ edges suffice. Padding zero or one reader with distinct dummy endpoints preserves the implication from edge excess. Deleting selected edges alone therefore allows the packing in (7). With $`d=\lceil(n+1)/(4\log_2 n)\rceil`$, $`v=q+2\le N`$ eventually and $`(2v)^{1/d}\le n^4`$. The leftover is $`o(N)`$. This verifies the fixed-deficit use of (8). In the one-reader case at most one unpaired site per reader class or dummy is lost, leaving linearly many pairs. Neither argument restricts the suffix further.

## Comparisons and formal coverage

The three-path test has a precedent in the [proof of Theorem 2.8, pp. 7–8, of Friedman, Izsak and Silberman](https://arxiv.org/pdf/1511.03678#page=7). Their statement concerns abelian girth for fixed regular degree. The elementary simple-path count above handles growing minimum degree after deletion and only asks for an excess of edges over vertices.

[Chashkin's 2024 publisher abstract](https://library.keldysh.ru/mvk.asp?id=2024-152&lg=e) gives a general weighted circuit bound for prescribed weight on a partial domain. With the full domain and unit costs for AND, OR and NOT the reduced weight is one. At weight $`T\sim 2na`$ the logarithm of the binomial coefficient is asymptotic to $`nT`$ and its logarithm to $`2a`$. This gives the same leading scale. I verified the published abstract only and use the explicit count above for uniform slack and basis conventions. The [CSLib sparse indicator theorem](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/SparseSynthesis.html) covers at most $`2^p`$ points on $`2p`$ bits. Directly setting $`2p=n`$ there would give an exponentially larger budget.

The shared obligation index maps this test to `cost`. Local and public searches for sparse Boolean synthesis and partial functions located the CSLib special case. The local vectors were stale. I checked title and citation records including arXiv 1511.03678 and DOI 10.20948/mvk-2024-152 against the partial S2AG CS snapshot of 2026-11-10 (citing years from 2020), Crossref to arXiv from July 2026 and arXiv changes through 2026-12-25. The index linked both arXiv 1309.6506 and DOI 10.1016/j.dam.2015.01.006 for the batch-code paper. I checked the arXiv corollary directly. The graph lacked a linked S2AG record for Friedman, Izsak and Silberman and had limited reference coverage for the circuit article. The Zhang deposit cited by the parent was unavailable through the web reader. The proof here is independent of that deposit. Priority and other editions remain unresolved.

[CountFiber.lean](CountFiber.lean) represents Boolean tables by finite supports. The four lemmas verify the missed-position inequality, the image bound from the topological dependence assumption, the nonempty change and the binomial count. In `count_fiber` take the block index type to consist of the selected blocks and take the pool to contain them all. The formalization assumes the difference property stated above, the acceptance implication for missed positions, the gate dependence and record conditions, and for the counting lemma disjoint blocks with the stated size and image bounds plus membership of every sufficiently sparse support. The circuit interpretation, extraction of the blocks, synthesis bound and limits are justified here by hand. No end-to-end decision theorem is formalized.

Replay from the repository root with the project Lean 4.19.0 toolchain. All four axiom reports list only `propext`, `Classical.choice` and `Quot.sound`.

```sh
dir=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-lists
file="$PWD/$dir/CountFiber.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file")
node graph/github_math.cjs "$dir/review.md"
```
