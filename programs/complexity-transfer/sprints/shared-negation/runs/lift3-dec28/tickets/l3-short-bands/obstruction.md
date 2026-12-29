# How much can overlapping repairs have in common?

**PRODUCT · circuit · candidate structural obstruction.** Use the [full model and middle margins](band.md#model-and-placement) at `38dd1c475a467c036bfe4e2268965a4fefaed5c4`. Keep the original alphabet, the three [Lift2 lower inputs](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) at `c060812c806717c8acbca153a2de1d39121b3dfc` and the [physical placement](../../reports/2026-12-29-003129-core.md) at `570dc500ef509dfb9874f879449eeaba8e9ff428`. The test below applies inside **one** band, to each correct monotone DAG of any fixed polynomial size, in particular at $`P^8`$. It permits raw access, arbitrary sharing and arbitrary answers off the band. The conclusion counts sets of permissions that can be disabled together. It gives a size obstruction for schemes that represent those sets by a small list. A shared gate may realize many such sets.

## Statement

Let $`w=d+1`$ with $`1\le d=o(\ell)`$. For each fixed size exponent there is a positive wire restriction, chosen before the circuit, with data bits $x$, a set $Y$ of $`p=\Theta(M/\ell^2)`$ further permission positions and a spare bit. Every one of the $p$ positions can change the answer in a comparison at a **single** legal weight. Start with all of $Y$ enabled, the spare off. Write $`A(x,D)`$ for the circuit output after deleting $`D\subseteq Y`$, without changing anything else. The data include a set of rows $R$ such that

```math
 x\in R,\quad |D|\le d \quad\Longrightarrow\quad
 \text{weight }a+d-|D|\text{ and required answer }1 .
```

Fix $`1\le u\le d`$. A list $`\mathcal L\subseteq 2^Y`$ serves the test if

```math
 \forall x\in R\quad\forall D\in\binom Yd\quad
 \exists U\in\mathcal L\quad A(x,U)=1,\qquad |U\cap D|\ge u . \qquad (3)
```

Here and below both conditions on $U$ are required of the same choice. We allow **any** successful recomputation on the jointly disabled set $U$, including off-band. The list can be tailored to the whole DAG. The choice can depend jointly on the data, all failures, and every internal gate. There is no need to implement the choice. Sets can overlap without limit. Up to $`d-u`$ failures can be left to separate repairs.

For a parameter $g$ of the restriction, $`d\lt g=O((d+1)\ell)`$, every serving list has length at least

```math
 \frac{\binom p d}{\binom{g-1}u\binom{p-u}{d-u}}
 =\frac{\binom p u}{\binom d u\binom{g-1}u}
 \ \ge\ \frac{1}{\binom d u}\left(\frac{p}{g-1}\right)^u . \qquad (4)
```

In particular its logarithm to base two is at least $`u(\ell-O(\log_2\ell))`$ since $`\binom d u\le d^u`$. Even retaining a **diverging number** of the deletions together forces a superpolynomial list. For $`u=d`$ the trivial list of all $d$-subsets gives the matching leading logarithm. For every individual $x$ these legal tests differ from its top in only $d$ bits. We do not fit an unconstrained hard cube inside $d$ weight steps.

## Two controls used to choose the data

On a single layer $b$, every opposite input $`1-x_i`$ equals $`[|x_{-i}|\ge b]`$. Monotone threshold tables on the other inputs supply all signs at cubic cost. Keeping both signs of internal wires by De Morgan's rules preserves sharing.

For a band $`[b,c]`$ on $n$ bits, clip the increasing predicate to zero below and one above. In its signed circuit replace each negative literal by the clipped predicate with that bit fixed to zero and upper endpoint reduced by one, using the one-layer rule at the base. Indeed this replacement on the other bits lies between the zero and one restrictions of the current clipped output. For true inputs every required negative literal of a zero bit remains one. For false inputs every negative literal of a one bit remains zero. The remaining changes can only help the correct answer by monotonicity in the rails. This is [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). One state per set of cleared bits suffices. A single-column binary span predicate has signed size $`O(n^3)`$ by binary elimination after dimension reduction. Use a first unused pivot by prefix tests in each column and broadcast its bits to update all other unused rows, with at most quadratic gates per column. Thus $`O(n^3\sum_{i=0}^{c-b}\binom n i)`$ gates suffice including thresholds. This works on the full permission cube at every **fixed** width. The degree varies with width.

Now take an auxiliary packed socket graph on

```math
 t=\lceil C(d+1)\ell\rceil
```

owners with sufficiently large fixed $C$. This is an available packing scale of the original skeleton. Only its abstract span predicate is needed, with $`m=\Theta(t)`$ input bits. It need not be nested in the large piece. Take coherent rows $R$, all of one weight $r$, and all original table columns as in [the direct test](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. A monotone separator of these costs more than $`2^{2\gamma t}`$ for some fixed $`\gamma\gt0`$ eventually. Indeed the middle boundary is at least $`\lambda t`$ and a separator with $s$ gates would give boundary at most $`768\lceil\log_2(4s+2)\rceil`$ by the cited inputs.

Some class of columns of **one** weight $`r+g`$, $`g\gt d`$, still costs more than $`2^{\gamma t}`$ against $R$. The clipped control at weights $`[r,r+d]`$ handles every column of weight at most $`r+d`$ in $`2^{O((d+1)\log_2 m)}=2^{o(t)}`$ gates. If all heavier classes were cheap, AND their at most $`m+1`$ tests with this control, contradicting the preceding lower bound. Fix such a class $Q$. We have $`g\le m`$. Increase $C$ in advance so $`2^{\gamma t}\ge P^{4(d+1)}`$.

## Active permissions shared by many failures

On the data bits use this auxiliary span predicate. In conjunction require that at least one of $`d+1`$ edge-disjoint, internally disjoint paths with common endpoints be intact. Give each path the same length $h$, taking $`p=(d+1)h`$ as large as possible up to a sufficiently small constant times $`M/\ell^2`$. The positions $Y$ are the path edges. Use a zero column for the spare bit. Path incidence columns over the binary field with target the sum of the endpoints realize the path requirement. A path sums to the target and a cut separating the endpoints witnesses failure. Direct sum of the two matrices and concatenation of their targets require both predicates.

Use [the sparse projection](band.md#finite-comparison) **inside** the one large socket graph. There are at most $`4m+2p`$ nonzero entries. Set the unused exterior increment so $x$ of weight $r$, all path edges high and the spare low give weight $`a+d`$. The increment $`a+d-B-r-p`$ is available by the two margins. Each data, path and spare bit is a distinct raw permission. All further words in this argument use the same fixed exterior.

Any $d$ deletions leave a path. Yet each position occurs in $`h^d`$ cut constraints, one for each way of picking one edge of every other path. For any such transversal, erase its other $d$ edges. On a coherent data row, swapping the remaining transversal edge for the spare changes acceptance to rejection at the same bottom weight $a$. The spare cannot help the path equations. In particular **every** accepting proof at a tested row with the spare off must require a whole path of permissions. Otherwise it misses one position per path. Erasing that transversal and enabling the spare retains all positive literals used by the proof but gives a legal rejection. This also explains why counting the local constraints as separate gates fails. A path AND witnesses all of them at once.

For $`y\in Q`$ and any $g$ deleted positions the weight is $`a+d`$ and the data task fails, so $`A(y,D)=0`$ there. By monotonicity the same holds for every larger deletion set, without any off-band correctness assumption.

## Proof of the count

More generally let the circuit have size $s$ and the list have length $L$. Either

```math
 L(s+1)\gt 2^{\gamma t}
 \quad\text{or}\quad
 \binom p d\le L\binom{g-1}u\binom{p-u}{d-u}. \qquad (5)
```

In fact freeze the path bits separately for every listed $U$ of size at least $g$, retaining every data wire. OR the resulting circuits, using constant false for an empty family. This is sound on **all** of $Q$ by the preceding argument. If the first inequality fails, the OR misses at least one row $x$. For that row the entire family of requests must be served by sets of size at most $`g-1`$. One such set covers at most $`\binom{g-1}u\binom{p-u}{d-u}`$ requests by first choosing $u$ hits then completing. Overcounting is allowed. This proves (5), including lists chosen after the circuit. The same argument bounds the fraction served on this row if some requests can be skipped.

Fix the size exponent $b$ in advance, including $`b=8`$. Choose $C$ so $`\gamma C\ge b+4`$. If $`s\le P^b`$ and $`L\le\binom p d`$, then $`L(s+1)\le P^d(P^b+1)\le 2^{\gamma t}`$ eventually. If $L$ is larger, (4) already holds. Otherwise use (5), rearrange factorials and compare the $u$ successive factors of $`\binom p u/\binom{g-1}u`$. This proves (4). For $`d\to\infty`$ the same sufficiently large constant $C$ independent of $b$ works eventually for each fixed $b$.

## What this forces in a shared DAG

Choose any accepting subgraph on each tested positive input. Retain both predecessors of every reached AND and any true predecessor of each reached OR. One choice per physical OR suffices, even if shared. If $T$ is the set of path positions used by that subgraph, it still proves acceptance with **only** $T$ enabled there. Also $`D\subseteq Y\setminus T`$. Thus the family of all recorded complements $`Y\setminus T`$ is a serving list for $`u=d`$. This forces at least $`2^{d(\ell-O(\log_2\ell))}`$ distinct projected supports for **every** such selection. The same count applies to arbitrary single sets of path literals sufficient for each acceptance with the data fixed. No derivation tree is charged.

Here are two implications for compressed descriptions.

1. A common dictionary can name arbitrary sets of path positions. Suppose that for each proof its required path literals can be covered by the union of at most $j$ named sets, with at least $u$ of the actual deletions still outside that union. Then all complements of such unions serve (3). With $N$ names one must have
   $`j\log_2(N+1)\ge u(\ell-O(\log_2\ell))`$.
   For example, with one description per physical gate or input and polynomial size, some proof needs $`\Omega(u)`$ names. This permits arbitrary intersections between the named sets, adaptive choices of their indices and arbitrary uncovered failures up to $`d-u`$. It also works if a selected union enables a new successful subgraph.
2. Suppose a bit string together with the fixed DAG and restriction specifies all choices relevant to the projected support. The encoder may inspect the full input. With at most $j$ bits on every input there are fewer than $`2^{j+1}`$ possible supports, so $`j+1\ge d(\ell-O(\log_2\ell))`$. A writer can always use the deletion indices themselves if allowed to name a sufficient set, since $`Y\setminus D`$ suffices. The leading logarithm is sharp even though useful local choices need not be unique.

Both conclusions concern representations of successful computations. There is **no** assumption that a charged list is supplied, decoded or printed. For any proposed polynomial circuit, compressing those projected supports to polynomially many patterns is impossible on this restriction.

## Where an inference to gate cost fails

On the **same** two data classes $`R,Q`$, take every path assignment and either spare setting within the band. Let $j$ be the number of enabled path positions plus the spare. A row has $`j\ge p-d`$ and a column has $`j\le p-g`$. The monotone test

```math
 [j\ge p-d]\ \wedge\ \bigvee_{\text{paths }H}\ \bigwedge_{i\in H} y_i
```

is exact there, including the transversal failures. It costs at most $`(p+1)(p+2)+p`$ binary gates by the threshold recurrence and path trees. On every tested row with $d$ deletions and spare off, the threshold itself requires all $`p-d`$ surviving permissions. Their support varies over $`\binom p d`$ possibilities in one shared circuit. Even an unbounded list of overlapping cut tests need not be represented individually. The first failed premise in charging a separate gate for each pattern is already visible in this correct restricted implementation.

This escape covers only those two data classes. For example, delete one permission from a coherent row at a socket with no other enabled tuple. Leave all paths intact and turn on the spare. This word lies at the top weight, has a failed data task and passes the displayed test. Hence it cannot replace the permission decision on **all** words. Conversely every full-band circuit must pass the restricted tests and satisfy (4). Only such a full-band circuit qualifies for [the single-copy return](band.md#one-copy-back-on-the-whole-host). The obstruction excludes a polynomial common list even below the previous logarithmic scale. Unrestricted monotone gate cost there remains open.
