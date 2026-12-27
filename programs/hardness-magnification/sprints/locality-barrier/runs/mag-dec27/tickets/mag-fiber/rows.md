# One query with vanishing error below the exact depth

**Density · candidate hand proof.** At any fixed positive deficit below $2w$ tests per output bit, perfect correctness and vanishing error give different answers for a single polynomial-length map to the exact quadratic decision slice.

The construction uses the [pair blocks of LOCAL](../mag-local/image.md) at `d97dc44be4ede54f82eeac1534dcf4bd26ad01d6`. A true duplicate exposes one entire hard table. For a distinct list, the partial matches of different pairs usually leave many **common rows** unused. A circuit witnessing that the output table is easy can omit those rows once for all the pairs. It pays separately to describe which pairs need each group of rows.

## Claim

Put $`m=2^w`$, $`Q=m^2`$ and $`N=2wm`$. Define

```math
d=\lceil3\log_2 w\rceil,\qquad n=2w+d,\qquad
s=n^2,\qquad L=\lceil\log_2 s\rceil,\qquad T=2^{2w-r}.
```

Fix any $`0\lt\eta\lt 2`$. For sufficiently large $w$, take any integer $`1\le r\le 2w`$ satisfying

```math
T\le(2-\eta)\ln L .
```

There is a nonuniform randomized map to **one** $`2^n`$-bit truth table. Each output bit is a function of at most $r$ fixed affine parity observations once the independent seed is chosen. The only decoder is exact membership in the set of truth tables realizable by at most $s$ binary De Morgan gates, counting NOT and constants as gates and allowing free fan-out. For each individual input,

```math
\begin{aligned}
\Pr[\text{accept a list with a duplicate}]&=0,\\[0pt]
\Pr[\text{reject a distinct list}]&\le
\exp\bigl(-\Omega(w(\log w)e^{-(T-1)}/T)\bigr).
\end{aligned}\qquad (6)
```

The length is at most $`2m^2w^3`$, polynomial in $N$. For $`r=2w-c`$ at any fixed $`c\ge1`$, the second error is $`\exp(-\Omega_c(w\log w))`$, smaller than every inverse polynomial in $N$. By averaging the seed, there is also one deterministic map with these **conditional errors** under the uniform law in [the image bound](fiber.md). This last statement has the seed fixed before the input and only guarantees the false rejection rate averaged over distinct lists. It does not give a deterministic worst-case reduction.

## A hard table with a controlled number of rows

Use the following choices for the clean fraction parameter $`\delta`$, group count $G$, number of columns $B$ and number of rows $R$. Any $`\delta`$ in the indicated interval works. Put $`k=\lfloor\log_2 w\rfloor`$.

```math
\begin{aligned}
\tfrac12 e^{-(T-1)/2}&\le\delta\le e^{-(T-1)/2},
& G&=2^{\lfloor\log_2(\delta kw/(32T))\rfloor},\\[0pt]
v&=\lceil 2\log_2 L\rceil,\qquad B=2^v,
& R&=G\left\lceil\frac{s(L+16)}{GB}\right\rceil .
\end{aligned}
```

In particular $`\delta\ge\tfrac12 L^{-1+\eta/2}`$, so $`(\log L)/L=o(\delta)`$ and $`G\to\infty`$. We have $`GB=O(wL^3)=o(s)`$ and

```math
s(L+16)\le RB\lt s(L+16)+GB,\qquad RB\le 2^d
```

for large $w$. A table $H$ on $d$ bits has a row address $z$ of length $`d-v`$ and a column address of length $v$. Use arbitrary bits in rows $`0,\ldots,R-1`$ and zeros elsewhere. Split these rows into $G$ equal groups by the low $`\log_2 G`$ bits of $z$.

Choose $H$ requiring **more** than $s$ gates, even allowing free constants. Here is the counting detail needed for the leading coefficient. Discard unreachable gates in a one-output circuit on $d$ inputs. Starting at the output, traverse predecessors in depth-first order, assigning gate numbers at first visit. For $`j\ge1`$ reachable gates, at most $2j$ predecessor slots are visited and exactly $`j-1`$ first discover a gate. The remaining at most $`j+1`$ slots reference a previously discovered gate, input or constant. Use three bits per gate for its type, one discovery bit per slot, and $`L+1`$ bits per reference because $`s+d+2\le 2^{L+1}`$. One initial bit distinguishes a gate root from a direct input or constant. The traversal determines its own end by the arities. After padding, at most

```math
1+5s+(s+1)(L+1)\lt s(L+16)
```

bits suffice, including the direct-root case. This is strictly shorter than $RB$, so some such $H$ works. It is fixed once and for all lists and seeds of this size. The argument is nonconstructive.

## Encoding and false acceptance

Use $2w$ output address bits for an ordered pair of word positions, with blocks only at $`i\lt j`$. For each such pair $e$ and each group $g$ independently choose a uniform invertible binary linear map on $2w$ bits. Define a hit $`Z_{e,g}=1`$ if the first $r$ coordinates of the transformed difference of the two words are zero. For fixed seed these are $r$ nonadaptive parity tests, even when a parity touches many coordinates.

At the address for pair $e$, row $z$ in group $g$ and column $y$, output

```math
H(z,y)\, Z_{e,g}.
```

Unused addresses give zero. If a pair is equal, every one of its groups hits. Fixing its address in any proposed $s$-gate witness would compute $H$ with at most $s$ gates and free constants. Thus no seed accepts a repeated list. The hard template is advice for the map. It is never provided as a free gate to the circuit witnessing membership.

## How many rows are needed?

Fix an arbitrary distinct list. There are $`P=\binom m2`$ pairs. The $PG$ indicators are independent over the seed, even for pairs sharing a word, because the input is now fixed and each pair and group uses fresh randomness. Each hit has probability $`\theta=(T-1)/(Q-1)`$ by transitivity on nonzero differences. A group is clean if no pair hits it. Its probability satisfies

```math
p_0=(1-\theta)^P
\ge\exp\left(-\frac{P(T-1)}{Q-T}\right)
\ge e^{-(T-1)/2}\ge\delta ,
```

using $`\ln(1-x)\ge-x/(1-x)`$ and $`T\le m`$. Let $C$ be the number of clean groups and $Z$ the total number of hits. The two binomial moment bounds give

```math
\begin{aligned}
\Pr[C\lt\delta G/2]
&\le e^{\delta G/2}(1-p_0+p_0/e)^G
\le e^{-(1/2-1/e)\delta G},\\[0pt]
\Pr[Z\gt GT]
&\le 2^{-GT}(1+\theta)^{PG}
\le e^{-(\ln2-1/2)GT}.
\end{aligned}
```

The second bound uses $`P\theta\le T/2`$. The sum is $`\exp(-\Omega(\delta^2 kw/T))`$ since $`G\gt\delta kw/(64T)`$ and the exponent tends to infinity. We now provide a small circuit whenever neither exceptional event occurs.

**Fair coins also suffice.** Independently sample an $`r\times 2w`$ matrix of fair bits per pair and group and use its rows directly as the parity queries. For a nonzero difference $`\theta=T/Q`$, so $`P\theta\le T/2`$ and $`P\theta/(1-\theta)\le T/2`$ since $`T\le m`$. Choose $`\delta=e^{-T/2}`$, in the allowed interval. Then $`p_0\ge\delta`$ and the same tail estimates hold. A zero difference still passes every equality test. No full-rank condition is needed in this variant.

## Size of a witness for the whole table

For this particular list and seed, write a mask on the pair address and group bits with a minterm for each hit. It is zero at unused pairs. To share address tests, divide the $`2w+\log_2 G`$ bits into $`U=\lceil(2w+\log_2 G)/k\rceil`$ chunks of at most $k$ bits. Build all minterms of each chunk along its binary prefix tree with fewer than $`2^{k+1}`$ AND gates, using shared input negations. Combining the chunk indicators for a hit takes $`U-1`$ AND gates. OR the hits together or use a zero constant for the empty case. Since $`U\le 2n/k`$,

```math
U Z\le (2n/k)GT\le \delta nw/16\le \delta s/32,
\qquad U2^{k+1}=O(s/L).
```

Compute one common table $`H'`$ on the row and column address by zeroing the clean groups in $H$. At most $`R'\le(1-\delta/2)R`$ rows need to be supplied. The output function is the AND of the mask and $`H'`$. This identity holds also outside the first $R$ rows, where $`H'`$ vanishes. The mask and choice of rows are hardwired **only in the witness**, which may depend on the output table. The encoder does not find the clean groups or test the number of hits.

Here is the synthesis budget. Put

```math
\ell=L-\lceil5\log_2 L\rceil,\qquad A=\lceil B/\ell\rceil .
```

* Build all $B$ column minterms and the row indicators for the first $R$ rows in $`O(B+R+n)`$ gates. For the latter test the common zero high bits once and build the full binary prefix tree on the low $`\lceil\log_2 R\rceil`$ bits. Each tree edge adds at most one AND using shared literals. Charge the input negations and both constants.
* Split the column minterms into $A$ blocks of at most $`\ell`$ terms each. Precompute all subset disjunctions within each block with at most $`2^\ell`$ gates per block. Start with zero and add one term to a smaller subset already built.
* For each supplied row OR one selected wire from each block to realize that row. Use at most $`A-1`$ gates for this disjunction, one AND with the row indicator and at most one further OR in the final accumulation. Fan-out allows all supplied rows to reuse the block disjunctions.

Thus the whole witness has size at most

```math
U Z+U2^{k+1}+R'(A+1)+A2^\ell+2B+5R+d+n+3 .
```

Here $`2B`$ pays for the column prefix tree. The row tree costs at most $`4R`$, with $R$ more gates to attach the common prefix and at most $d$ for that prefix. The last $`n+3`$ covers negations, two constants and the final AND. We have $`A=O(L)`$, $`2^\ell\le 2s/L^5`$, $`B\ge L^2`$, $`R=O(s/L)`$ and

```math
R'(A+1)\le(1-\delta/2)(RB/\ell+2R)
\le(1-\delta/2)s\bigl(1+O((\log L)/L)\bigr).
```

Since $`(\log L)/L=o(\delta)`$, the total is at most $`s(1-\delta/2+\delta/32+o(\delta))\lt s`$. This gives (6) with the exact gate price at the target.

## Scope and cost

The encoder can store the seed in $`O(PG w^2)`$ bits. It may evaluate all $PG$ flags in $`O(PG r w)`$ ordinary gates for a fixed seed, using shared copies at each template entry and a zero constant. The $`2^n`$ input positions of the target decision are separate from this preprocessing price. Substituting a target circuit of size $`C(f_{n,2})`$ costs at most $`O(PG r w)+C(f_{n,2})`$ gates for the resulting source decision at fixed seed. This does not transfer an ordinary gate lower bound. No oracle is needed for each group. Membership is asked once for the assembled table.

**What sharing can save in this construction.** Suppose $`1\le c=2w-r`$ and use the invertible maps. We can require at least one 1 in each group of $H$ by prescribing the entry in its first row and first column. This leaves $`RB-G`$ free bits, still more than the description bound since $`G=o(s)`$. All $PG$ flags are now actual output functions.

For each pair of positions, count the unordered pairs of groups with identical projection kernels. Write $W$ for the sum of these counts. Given the first kernel, choose any nonzero vector in it. The second kernel must contain this vector to equal the first, an event of probability at most $`\theta`$. Thus

```math
\Pr[W\gt P]\le \mathbb E W/P\le \binom G2\theta=o(1).
```

Restrict the seed law to $`W\le P`$. For each fixed input this can increase the failure bound by at most a factor $`1/(1-o(1))`$, preserving (6). Independence was used **before** conditioning. This restriction is optional and only concerns the following gate count.

For every retained seed at least $`PG-P`$ flags are distinct, since a kernel repeated $j$ times loses $`j-1\le\binom j2`$ functions. Different kernels on a fixed pair differ on some word difference. For two different pairs, change just a word belonging only to the first pair to put that difference outside its kernel, starting with all words zero. All flags agree at the all-zero list, excluding complements. Under the uniform input each has mean $`2^{-r}`$, so it is nonaffine for $`r\ge2`$. Each distinct flag needs its own gate even with free fan-out. The same count applies to a seed fixed by averaging over the retained law. This is a lower bound for computing these particular maps. The [LOCAL boundary argument](../mag-local/boundary.md) at revision `ed1b4b4052fd45373d52e507cae602adbbece06f` treats **all** exact encodings at depth $2w$. Here we have no such rigidity for arbitrary approximate maps.

Counting reachable circuits and grouping truth-table patterns are classical methods. Compare the [CSLib Lupanov construction](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Circuit/Boolean/LupanovConstruction.lean#L15-L65). The application here needs the leading coefficient for a selected fraction of the rows, including the cost of the pair mask. A full-table bound up to constant factors would not give the required slack. The proof above is self-contained. Independent review and priority remain open.
