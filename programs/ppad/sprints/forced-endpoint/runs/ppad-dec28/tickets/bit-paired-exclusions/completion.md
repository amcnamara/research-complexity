# From sparse conflicts to many legal completions

Take the [layered printer](layers.md). Fix a core and one term. A term can have the parent's conjunction of arbitrary Boolean predicates on at most $w$ affine bits each, together with arbitrary forbidden sets on single name fields and any conjunction of clauses

```math
(a_s\in A)\ \lor\ (a_t\in B'),\qquad s\ne t.
```

All sets are arbitrary on the $k$ legal absolute background names. List each forbidden pair in the complement of each clause as an edge between literals and take the simple union. Conversely an individual forbidden pair is one such clause. Delete pairs asking for identical labels at distinct slots in the same record since such an assignment is already illegal. Use the full [certificate implication](evidence.md#claim), including the original allowance of $n$ complete records.

## Cost of all bans induced by a witness

The following deletions concern the proof of a hit bound for this term. They never require identifying error certificates in the printer. Let $u_0$ denote the total number of unary bans, after the first step below.

1. Declare any literal with more than $`m z^{200}`$ distinct neighbors banned as well. A print satisfying the conflict conditions that uses such a literal must avoid **all** its neighbors. The [large unary estimate](incidence.md) puts this in a fraction $`o(m^{-a-5})`$ per literal. There are at most $`6m^2`$ literals. Charge these exceptional hits directly and remove conflicts incident with the banned literals.
2. If $`u_0\ge mz^{200}`$ or there are at least $`m^2 z^{600}`$ remaining conflicts, the [avoidance estimates](incidence.md) bound all other hits by $`o(m^{-a-5})`$. Henceforth take both counts smaller. Write $d_v$ for the remaining degree of literal $v$. Put $`\Delta=\lfloor mz^{200}\rfloor`$.
3. For $`1\le j\le\Delta`$ apply [the unary load estimate](incidence.md#upper-bound-on-unary-load) to the set $`B_j=\{v:d_v\ge j\}`$. There are fewer than $m^2$ such thresholds. Outside an additional $`o(m^{-a})`$ fraction of prints, summing over them gives, with $Y$ denoting the set of chosen literals of the print,

```math
\frac1m\sum_{v\in Y}d_v
=\frac1m\sum_{j=1}^{\Delta}|Y\cap B_j|
\le z^{30}\left(\frac{\Delta}{m}+\frac{\sum_v d_v}{m^2}\right)
\le z^{631}. \qquad (1)
```

The finite summation in (1) and the union bound on neighbors appear in [Incidence.lean](Incidence.lean), conditional on the threshold estimates.

Consider a remaining hit. In the records we will be free to change, impose the following **additional** unary bans.

* Ban all neighbors of all chosen literals of $Y$. Their total divided by $m$ is at most $`z^{631}`$ by (1).
* Ban all literals with $`d_v\gt m z^{-2000}`$. Their number divided by $m$ is at most $`2z^{2600}`$ by the degree sum. At most $`z^{2631}`$ selected literals of $Y$ need this second ban by (1). We will preserve their records instead of changing them.

The sum of all unary counts divided by $m$ is at most $`z^{2601}`$ eventually. In the residual graph delete vertices so banned, leaving a literal degree bound $`m z^{-2000}`$. The additional bans apply only in the part we are free to change. A record copied from $Y$ is compatible with every unchanged record because $Y$ passes the term. A changed record respecting the bans is compatible with **every** copied record, independent of how the positions to keep are chosen. This is why the argument does not iterate a possibly growing sequence of induced bans.

## What is fixed at an accepting region

Use an accepting region of [the affine partition](partition.md) containing the hit. This means that at most $C$ records have their selector maps imposed, all other name fields range over the full low-bit cube, the leading and initial bits and the successor tables on $H$ are zero, and there are at most $B$ affine equations of the printed fields. Every point in this region satisfies the affine-predicate part. All other conditions have to be met explicitly.

Reserve the following positions, copying both records at each.

* The certificate records of $Y$, the records with exposed selectors, and all records using a chosen literal subject to the second additional ban.
* Positions of records with unary count greater than $`m z^{-4000}`$, and labels occurring in more than $`m z^{-4000}`$ unary bans. There are at most $`z^{6601}`$ of each kind.
* Labels $j$ occurring in more than $`m^2 z^{-2000}`$ residual conflicts of the form [(1) in the guard proof](guards.md). Each such conflict specifies its $j$, so at most $`z^{2600}`$ labels qualify.

Close the positions under the actual names used by $Y$, including $H$. Substitute these fields and all forced bits in the affine equations. If some combination has nonzero name part on at most $B$ remaining records, add those positions to the starting set, close again and substitute. The dimension of the span projected onto remaining name bits drops by at least one. Thus at most $`B^2`$ more starting positions are needed. In the final equations every combination with nonzero remaining name part touches **more than** $B$ records. The equations are consistent by the hit. This uses the [parent rank reduction](../bit-name-exclusions/completion.md#positions-to-keep) at `08640bbcb545680505fe123c19ff1e2015314e63`.

By [bounded closure](layers.md#choosing-a-record), the final closed set $W$ has size at most

```math
p+\left(n+C+z^{2631}+2z^{6601}+z^{2600}+B^2\right)\sum_{i=0}^{T+1}6^i=O_{a,w,d}(n).
```

In particular the fixed constants in the number of layers do not cost another power of the dimension. The large threshold $`n\ge z^{10000}`$ is used here.

## Independent legal bit choices

Take a basis of the truth columns of the remaining coefficient matrix. Extend this to a basis of all columns using one bit of a name in each of several distinct records. If the span is proper, a functional zero on the chosen span and nonzero on the full column space gives a combination with zero truth part and nonzero name part. It therefore detects a bit in more than $B$ records, so a new record is available. The number of basis columns is at most $B$.

Let $V$ be the positions of these choices, including the truth choices, and let $U$ be the positions outside $`W\cup V`$. Write $`u=|U|=m-O_{a,w,d}(n)`$. Fill **both** records at positions in $V$ with names in $U$. Use a pair of possible labels for each name slot bearing a basis bit. Choose all candidate values greedily, respecting the unary bans and avoiding conflicts with **both** alternatives at every previous choice. Avoid all previously chosen labels in the same record. At each step there are at least

```math
u-m z^{-4000}-O((B+1)m z^{-2000}+1)\gt m/2
```

available labels. Thus there are two differing in exactly the desired low bit whenever needed, by intersection with the permuted set under this flip. A field has no conflict with itself. This uses [the legal-pair lemma](../bit-name-exclusions/Supply.lean). Other names are single choices. Truth pivots may share records with the name pivots, as the table bits are in fixed printed order.

On $U$ ban all neighbors of all choices at $V$, at most $`O((B+1)m z^{-2000})`$ additional unary bans. Use only internal names. In the notation of [the sparse block](base.md) the maxima of the normalized row and column unary counts are $`O(z^{-1800})`$ because the previous thresholds were $`z^{-4000}`$ and the additional total after scaling is $`O((B+1)z^{-2000})`$. The squared row sum is bounded. Before the additional bans it was at most $`(m/u)^2z^{-4000}z^{2601}`$, and afterwards the added vector has vanishing one-norm. The graph has at most $`O(u^2 z^{600})`$ edges with degree at most $`O(uz^{-2000})`$. The exceptional incoming-path counts are at most $`O(u^2z^{-2000})`$ by reservation. All hypotheses of [the guarded supply](guards.md) hold.

## Distinct completions

Take any of the permitted loop backgrounds on $U$ counted there. Give the pivot records a baseline using one label per slot and arbitrary noninitial bits. Subtracting the witness fields shows that the residual right side is in the column space. Thus the basis toggles give a unique solution to all path equations. These toggles keep all names and conflicts legal. The exposed records are unchanged. No name $m$ is used, since it is in $H$, the reserve names are internal to $U$ and the original witness avoided it.

On a mutual tail the closed witness block $W$ and free block $U$ independently force zero. All records in $V$ read only $U$, so the remaining tail coordinates vanish. The origin has its loop. The first three successor tables are zero. The completion is therefore on the required slice. It satisfies both parts of the term and matches the original certificate, so the product is bad.

Read back $U$ to recover the entire choice. With the [parent row count](../bit-name-exclusions/clock.md#distinct-promised-mass) we obtain at least

```math
F_u^{2u}\exp(-O(z^{2601}+z^{600}+\log^2 m))\ \ge\ F_m^{2m}\,2^{-O_{a,w,d}(n\log m)}
```

distinct bad products even at one fixed core. Here $`m-u=O_{a,w,d}(n)`$ and $`\log(F_m/F_u)=O((m-u)/m)`$. Dividing by the upper bound on the promised count would force at least $`2^{-\gamma m-O_{a,w,d}(n\log m)}`$ errors as a fraction of that domain, more than $`2^{-\gamma m-m^\epsilon}`$ eventually. Thus no remaining targeted hit can lie in an accepting region.
