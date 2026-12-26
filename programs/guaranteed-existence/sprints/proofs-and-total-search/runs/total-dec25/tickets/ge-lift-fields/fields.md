# One binary Index relation with a different exceptional field at each prime

**Claim.** For every sufficiently large odd prime $p$ there is a total two-party search relation $`S_p`$ on $`L=\Theta(p\log p)`$ bits with the following properties. All three protocols and all fields use the same inputs and outputs.

```math
\begin{aligned}
 \mathrm{PPA}^{cc}(S_p)&=\Theta(\log L),&
 \mathrm{PPADS}^{cc}(S_p)&=\Theta(\log L),&
 \mathrm{PPAD}^{cc}(S_p)&=\Theta(L),\\[0pt]
 \chi_K(S_p)&\le 10M\,2^{36r} &&\text{if }\mathrm{char}(K)\ne p,\\[0pt]
 \chi_K(S_p)&\ge 2^{L/18432} &&\text{if }\mathrm{char}(K)=p .
\end{aligned}
\qquad (6)
```

Here $M$ is the edge count in [the sparse graph (1)](selectors.md) and $`r=16\lceil\log_2 p\rceil`$. Thus one polynomial bound suffices for **each fixed field eventually**, including the reals, with at most one exceptional prime per field. The cutoff can depend on the field. There is no polynomial bound valid across all fields at every sufficiently large prime.

## All inputs and answers

Use the [shared XOR subsets (2)–(3)](condensation.md). The number of seed bits is $n=64rp$. Set $k=12$. Take $kn$ independent binary Index gadgets. Alice has one address bit for each gadget. Bob has a table of two independent bits for each. Read the selected bit from each table to obtain a physical word, then take the parity of each consecutive group of $k$ selected bits to get $`z\in\{0,1\}^n`$. Each logical bit is the parity of the $r$ seed bits in its public subset. Equivalently each logical bit is an XOR of $kr$ physical bits before lifting by binary Index.

The input lengths are $kn$ and $2kn$, so $L=36n$. All strings are allowed. The subsets, graph and orders are public, fixed nonuniformly. There is no free input-dependent advice. The answer is the site and clause index of **any** failed logical prefix clause. No auxiliary bit values, addresses, or extra kinds of failure are returned. Each logical bit costs at most $2kr$ deterministic bits to read by communicating all its addresses and replies. A verification costs at most $6kr$ bits. These public tests can have overlapping supports, and one query does not change the word seen at any other site. The alphabet is two throughout. The construction changes the map from the independent word to the graph. [The direct lift](selectors.md) in which each logical graph bit has a separate binary table has a different cost.

We use [Göös, Kamath, Robere and Sokolov, ITCS 2019, Remark 9 and Definitions 15–17](https://doi.org/10.4230/LIPIcs.ITCS.2019.38) (GKRS). The protocol cost is $`\log_2|W|+q`$ on vertices $W$ with a fixed answer per vertex and deterministic local proposal protocols of maximum bit cost $q$. All bounds are worst case with zero error. A $K$-partition is an exact sum of rank-one matrices over $K$ equal to the all-ones matrix, each nonzero support a rectangle with its own fixed valid answer. Minimize the number of summands to obtain $`\chi_K`$. Arbitrary field entries and all valid choices of labels are allowed.

## Upper bounds at every field except one characteristic

At each site the following identity holds for arbitrary incident bits and prefixes, with $`s_0=0`$ and site degree $d$.

```math
1-\sum_{i=1}^d x_i = 1-s_d+\sum_{i=1}^d(s_i-s_{i-1}-x_i).
```

Expand each update term on its at most three bits. Only locally illegal patterns have nonzero values. Give each such pattern the first failed update clause as label, and the final term its own terminal label. There are at most two patterns for the first update, five for every subsequent update, and one terminal pattern. Sum over the right side of the graph and subtract the left side. Every selected edge cancels, leaving $p$. Divide by $p$ whenever it is invertible in $K$. This uses at most $10M$ logical terms of width at most three, rational weights of magnitude at most $2/p$ and $`O(\log p)`$ bits per weight before specialization.

A logical pattern involves at most $3kr$ binary reads. Split by the addresses of the distinct reads. Alice checks these addresses. Bob computes the required parities using the corresponding fixed table entries. This is a rectangle with its original label. One logical term gives at most $`2^{3kr}`$ terms on the full input domain. Overlaps between XORs cannot increase this bound. Enumerating the list and writing the local tests takes polynomial time in the output list bound and public data size. The displayed bound in (6) follows. The corresponding total absolute rational mass is at most $`20M\,2^{36r}/p`$.

## A lower bound at the moving characteristic

Here is a direct version of [the earlier binary rank calculation](../ge-lift-alphabet/alphabet.md) at [this revision](https://github.com/amcnamara/research-complexity/commit/385decc0f0224d4d8a1fa94df4fa83d17b4a8354). Work first in $`\mathbb F_p`$, or in any extension by scalar inclusion. Put $`m=2^k=4096`$. This counts possible Alice words **per seed**. Each physical table still has just two bits. Use $h$ from [the conclusion of (5)](condensation.md) and set $`H(a,b)=h(z(a,b))`$.

**Full rank.** For a chosen mask $`c_i\in\{0,1\}^k`$ at seed $i$, Bob can make $`z_i=c_i\cdot a_i\bmod 2`$ by using identity and constant-zero tables at the specified positions. Complement both entries in the first table of that seed to obtain the complementary value. Take the difference of these columns in that seed, complemented minus original, and iterate over all seeds. In the multilinear expansion of $h$ every proper monomial disappears. The full coefficient one leaves $`\prod_i(-1)^{c_i\cdot a_i}`$. Varying the masks gives the Walsh basis on Alice words, since its Gram matrix is $`2^{kn}I`$ in odd characteristic. Thus $`\mathrm{rank}(H)=m^n`$.

**Rank on a labelled term.** On the support of a rank-one term with label $C$, we may replace $h$ by $`h(z)a_C(A^\top z)`$. This is valid for the whole support, regardless of how it certifies failure. By (5) it has degree at most $n-D$. Holding Bob's input fixed, every monomial depends on at most $n-D$ of Alice's seed words. The sum of the function spaces on all subsets of exactly $n-D$ words has dimension at most $`\binom nD m^{n-D}`$. This bound still holds after multiplying columns by the fixed row factor and scaling by the column factor. Multiplying the partition identity entrywise by $H$ and adding ranks gives

```math
\chi_K(S_p)\ge \frac{m^D}{\binom nD}
 \ge \left(\frac{mD}{en}\right)^D
 = (8/e)^D \ge 2^D,\qquad D=n/512=L/18432 .
\qquad (7)
```

This lower bound applies to any algebraic partition. In particular, a shorter rational partition must have some **matrix entry** with denominator divisible by $p$. Otherwise reducing entries gives a partition over $`\mathbb F_p`$, since vanishing minors stay zero, zero summands may be deleted, and supports only shrink. The eventual fixed-field upper bounds cannot all be specialized at the exceptional characteristic.

## Endpoint protocols on the very same relation

**Shared wiring.** Make one site per graph vertex with a distinct port for each incident edge and one permanent port. Orient active selection wires right to left, present exactly on selection. Direct a permanent wire from every left site to a distinct right site. Supply the remaining $p$ right sites from $p$ separate roots, the first distinguished. Every root has one outgoing edge. At each site have two extra vertices for each of its clauses, bearing that clause's fixed label. All other fixed labels can be arbitrary where reporting is never required.

At a right site with $j$ selected edges the counts of incoming and outgoing ports are $1,j$. At a left site they are $j,1$. Whenever they differ, at least one local clause fails, even if the prefixes are inconsistent. The gap is at most two. Start directed paths at the active incoming ports and end them at the active outgoing ports. Append the required number of copies of the first failed label to the shorter list. Pair in public order and insert all unused site vertices in the first path. A first path always exists because of the permanent wire. All ports have one predecessor and one successor when external wires are included. The only new endpoints are the appended vertices, bearing valid labels. This wiring uses at most six logical bits at any site, so $`q\le12kr`$.

* For PPADS propose those predecessors and successors, using the vertex itself for a missing proposal. No vertex is isolated, so there is no mutual self-loop. Internal proposals agree. Both ends of each external wire agree on the same bit or on permanence. Each sink carries a valid label. The distinguished root remains a source with an outgoing edge. The other roots are allowed sources.
* For PPA forget directions and pair the last $p-1$ roots with additional edges. The first root has degree one. Every other degree different from two occurs at an appended label vertex. Wires use distinct ports and the internal paths are simple, so no opposite arcs collapse into a single edge.
* In each protocol also include an independent three-cycle per label, directed consistently for PPADS. Delete one fixed edge exactly if that label is valid. A broken cycle gives a sink in PPADS and two degree-one vertices in PPA. This makes the set of reportable outputs **equal** to all actual violations for each input.

There are $`O(M)`$ protocol vertices. Conversely the fixed labels in any correct endpoint protocol cover every input by totality of its graph guarantee. Every seed word is realizable. If there are $j$ labels, their predicates depend together on at most $3rj$ seed bits. Partition on those seed bits and pick one valid label per cell. Each cell indicator is unchanged by multiplication by its selected failure indicator. If $`3rj\lt D`$, (5) kills each cell indicator although they sum to one. Hence $`|W|\ge j\ge D/(3r)=p/24`$, proving the matching logarithmic lower bounds.

**All PPAD graphs.** For each vertex in any proposed PPAD protocol, query it and its proposed predecessor and successor to determine the actual mutual indegree and outdegree. This costs at most $3q$ bits per vertex. Weight each transcript rectangle at $v$ by
```math
1[v=v_*]+\deg^-(v)-\deg^+(v).
```

A nonzero weight requires a source or sink away from the root, and a sink or non-source at the root. Thus every retained rectangle has the fixed valid output required by GKRS Definition 15, including when the root weight is two. The weights sum to one on every input. Reduction to $`\mathbb F_p`$ gives $`\chi_{\mathbb F_p}\le |W|2^{3q}`$. By (7) the communication cost is at least $`D/3=L/55296`$. In the reverse direction both parties can learn the whole input, select a failure in public order and open its own dedicated three-cycle into a path starting from the distinguished root, leaving the other cycles intact. The last vertex bears the selected label. This costs $`L+O(\log L)`$. Together these prove (6).

For equal party lengths $b$ at every sufficiently large length, choose the largest prime with $`2kn(p)\le b`$ and pad both sides, ignoring surplus bits. By Bertrand's postulate the next prime is below $2p$, so its seed size is at most four times the current one. Therefore $`b=\Theta(n)`$. Restricting padding to fixed values preserves the lower bound and extending the tests preserves the upper bounds. A fixed positive characteristic is exceptional at only finitely many such lengths. No uniform construction of the public subsets or ordinary class separation is asserted.
