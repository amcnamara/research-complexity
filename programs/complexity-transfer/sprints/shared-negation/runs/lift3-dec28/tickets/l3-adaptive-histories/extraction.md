# Obtaining a small cut from short proofs

The [producer theorem](merge.md) allows arbitrary reuse in each color. Here is a sufficient condition involving the earlier proof reads. Even if a proof is very large, only a small selected part must travel without the earlier double choices. We will choose that part after seeing the proof.

Use $n,M,D,s,a,b,P$ as there, put $`\ell=\log_2 P`$, and let $`R\ge1`$ be an integer. Define

```math
 r=2R,\qquad K=\lfloor n^{1/(256r)}\rfloor,\qquad K\ge1024r.
 \qquad (2)
```

This allows all fixed $R$ and growth up to a sufficiently small constant times $`\ell/\log_2\ell`$. Set $`B_0=256r^2+1`$ and $`T=64B_0`$. Use the [simultaneous matching list](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/splice.md#many-pairs-separated-by-the-same-two-colors) for $r$ in each copy. Include a designated heavy set in the simultaneous choice. In detail, for any sets of labels from $`[B_0]`$ at the $n$ positions, with at most $rn$ incidences in all and at most $n/(128r)$ per label, designate at most $n/16$ heavy positions including all with more than $16r$ labels. Some matching has at least $n/32$ pairs of light positions with disjoint sets. Empty sets are permitted. In the first $n/4$ pairs of a random permutation the conditional probability of such a pair is at least $1/2$. The first position is heavy with probability at most $1/8$, and given a light first position, at most $n/16+16r n/(128r)$ positions are excluded. At least $n/2$ positions remain. The moment of two to the negative number of successes is at most $`(3/4)^{n/4}`$, so failure has probability at most $`\exp(-n/32)`$. Taking $T$ independent matchings beats the union over $`2^{(B_0+1)n}`$ assignments including the heavy sets. Fix the list before choosing the proofs.

## Read condition

At each required history suppose the [joint certificate](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-varying-reads/chains.md#signals-and-proof-cost), or just its [pruned roots](merge.md#a-certificate-that-can-be-combined), has at most $RMn$ ordinary occurrences in total. Thus there is an untouched copy with at most $rn$ such occurrences, since at most half the copies exceed that bound and fewer than a quarter were touched. It suffices directly to have one such copy with the following additional property.

For the selected copy unfold the joint high proof as one tree with the virtual AND. Permit stopping at occurrences of a collection of high physical producers whose chosen proofs there contain **no ordinary read in the selected copy**. Use at most $p$ distinct names for these stops, or names from a fixed alphabet of $w$ wires, or both kinds together. They can be used any number of times. A stop can even be an old port. The alphabet is common in the same sense as the record list in the theorem. We use at most polylogarithmic $p,w$.

After stopping, require at most $K/256$ occurrences of extra ports of the history in the remaining tree. Count the newly enabled tuple only. The other tuple was available at the common base. No bound is required for any raw leaves inside the stopped proofs other than their specified avoidance of fresh ordinary reads. No other information reads are counted.

In particular with no stops, a sufficient extra premise is at most $K/256$ reads on all newly enabled tuples combined. This may be a polynomial in $P$ at fixed $R$. This premise is additional to the previous total ordinary read bound. An arbitrary proof can spend nearly all of its reads on the new tuples, or use information terminals without limit. Allowing stops covers a repeatedly used common past signal with arbitrarily long internal proofs even if every use would touch the new tuples.

## Select one set of pieces

Mark the ordinary occurrences in the chosen copy. Cut the remaining tree into pieces by repeatedly removing a deepest residual subtree with at least $`\lceil n/(2K)\rceil`$ marks, leaving a hole of mass zero. It has fewer than $n/K$ marks by binary fan-in. Keep the root piece even when just a hole. The pieces form a tree with at most $2rK$ edges. Each cut is counted once at each end in the degrees of this tree.

At a position $i$ write $`S_i`$ for its set of incident pieces and $`h_i`$ for the sum of their tree degrees. A piece is incident if it reads an ordinary port at $i$. Counting by pieces gives

```math
 \sum_i |S_i|\le rn,\qquad
 \sum_i h_i\le(n/K)\,4rK=4rn.
```

Call a piece contaminated if it reads any remaining extra port. The positions incident to contaminated pieces number at most $(K/256)n/K=n/256$. Those with $`h_i\gt1024r`$ also number at most $n/256$. Exclude both sets when selecting the blue endpoint.

Greedily group consecutive pieces, in any order, to have at most $n/(128r)$ marks per group. Every closed group except possibly the last has more than $n/(256r)$ marks, since each individual load is below $n/K$. Thus there are at most $`B_0`$ groups. Use these group numbers as the labels in the matching property. Designate the positions with $`|S_i|\gt16r`$ heavy. Their count is at most $n/16$ and coarsening cannot increase any set size. Grouping is for the matching only. Each good pair has disjoint sets of **pieces**, because its groups are disjoint. Discarding pairs touching the two excluded sets still leaves at least $n/64$ pairs.

Orient these pairs arbitrarily. There are at most

```math
 (2rK+2)^{16r}\le K^{32r}\le n^{1/8}
```

possible sets $`S_i`$ for the second endpoint, by listing the piece numbers with padding. Fix the most frequent set $S$. It works at at least $`n^{7/8}/64`$ edges. Color just its pieces blue and everything else red. Every occurrence at the second endpoint of those edges is blue, and every occurrence at their first endpoint is red. No chosen blue piece is contaminated. If the common set is empty, the second endpoints have no occurrences, which is sufficient.

## Restore shared wires

Each crossing between these pieces is incident to the selected set, so the total number of such cuts is at most $1024r$ by $`h_i`$ at any one of the selected second endpoints. Only their physical producer names and directions need recording, even if the repeated piece set arose in many ways. Restore every stopped subproof entirely in red, attaching it by its physical name when the consumer is blue. This introduces at most $p$ additional names and a subset of the $w$ fixed candidates, all with red supplier. They have no fresh ordinary reads, and can contain any earlier demands. One may represent the stopped proof by a hole directly at the consumer before cutting, so this last attachment introduces no other crossing. The same choice of root color is used if the proof stops right at the root.

Thus [the producer theorem](merge.md#change-bound) applies with

```math
 \lambda=O_a(R+p+w/\ell),\qquad
 g+1=O_{a,b}\left((R+p+w/\ell)(H+1)\right)
 \qquad (3)
```

for its coverage and $`D=H+1\le\lfloor P^{1/16}\rfloor`$. For example, one may set $`\lambda=(a+4)(1024r+p+1)+w/\ell`$ for all sufficiently large orders, by encoding at most $1024r+p$ directed wire names, the root color and the subset of the fixed alphabet. Width $`w=O(\ell)`$ at constant $R,p$ still gives linear dependence on $H+1$.

This count would change if all $2rK$ cuts were recorded. Only the cut around the selected blue set needs to be aligned. Excluding previously added raw demands on **that side alone** is what prevents the union of two adaptive histories. Without this requirement the [two fixed children](requests.md#same-gate-opposite-requests) can have a very small cut and still require both old histories.
