# Where the sparse clamp test breaks

Keep the two closures, size convention and positive frozen description model of [the main proof](proof.md). For every fixed $C$, take $`j\le C\log\log P`$. The following concerns the number of distinct prefix words on the full compatible closures, before making the more extensive substitutions of that proof.

* At depth at most two there is always a fixing on $`O(j\sqrt{v\log P})`$ vertices that preserves a coherent positive and leaves **one** prefix on all compatible positives.
* Already at depth three, for $`j\to\infty`$, complete separators of size below $`P^8`$ can leave at least $`2^j/(2j^8)`$ prefixes on **each sign** after **every** compatible fixing touching at most $`2^{-16}v`$ vertices. This is $`\omega(2^j/\log P)`$. The coefficient $C$ is arbitrary and the clamp fraction is independent of it. These examples use at most $`j+\lceil\log(P+1)\rceil`$ NOTs. They give no growing saving.
* At depth at least four the [multiple-count example](count.md) retains a constant fraction of all prefixes even at $`v/8`$, with a smaller total NOT budget.

## Depth at most two

We work directly on port words. Inductively fix whole tables either to ones or to a single tuple on a compatible row. Each singleton forces the binary addresses of its incident edges. Conversely, any completion of these edge assignments extends to a positive respecting the clamp. Free edge addresses can therefore be sampled independently and fairly. At an untouched vertex any port which is not identically one on these positives has probability at most $1/2$ of belonging to the sampled row. Indeed either the tuple is already impossible or it requires at least one specified free bit.

Process the next test on the previously fixed positive prefix. Remove constants. In its DNF or CNF form the number of terms or clauses is at most $`P^D`$ for a fixed $D$. Write $`p=\sqrt{\ln(P)/v}`$ and $`b=\lceil20(D+2)\ln(P)/p\rceil`$. Size for a term or clause here counts distinct **untouched vertices**.

In a DNF discard the always-true literals on this positive domain. Set any term of size at most $b$ true by fixing the touched tables to ones. If all terms are large, select untouched vertices independently with probability $p$ and at selected vertices fix the singleton tuples of one jointly sampled compatible row. From each term choose at least one fifth of its vertices pairwise nonadjacent, by greedy selection in degree four. At these vertices the events of killing a designated literal are independent, using disjoint edge variables and independent selection. Thus a term survives with probability at most $`(1-p/2)^{b/5}`$. A union bound and Markov give a choice killing all terms with at most $`2pv`$ tables.

In a CNF, if a small clause can fail at any compatible positive, fix its untouched vertices to singletons on a row contained there. It still fails, and this row witnesses compatibility. Otherwise all small clauses already hold on the domain. Selecting untouched vertices with the same probability and fixing their tables to ones satisfies all large clauses with the same cost bound. Each step retains a positive and shrinks the domain, so earlier prefix guarantees persist. This proves the first assertion. It also explains why random singleton assignments used for different literals must agree on their common incident edges.

## Depth three with a selectable partition

Here is an elementary extreme-gap counter and a way to combine several tests **at the same depth**. Write

```math
\ell=\lceil 8\log j\rceil,\qquad d=j-\ell,\qquad r=\lfloor\ell/64\rfloor,\qquad L=j^2.
```

Take $j$ large enough that $d\gt0$. Use two disjoint reservoirs of $`\lfloor v/3\rfloor`$ vertices each and leave the rest unused by the first $j$ tests. Split the first reservoir as equally as possible into $`\ell`$ address groups. On the second choose a list of $L$ partitions, each into $d$ data groups of as nearly equal sizes as possible. A group reads the fraction of its ports enabled. Call a group damaged if more than $1/32$ of its vertices are touched by the fixing. Write $`\delta=2^{-16}`$.

Any fixing on at most $`\delta v`$ vertices damages at most $r$ address groups, since each group has at least $`v/(4\ell)`$ vertices. The list can be chosen before the fixing so there is always one partition with no damaged data group. For a fixed set of touched vertices, sample one balanced partition by a uniform permutation. In a group of $m$ vertices the probability of damage is at most

```math
\binom{m}{a}(4\delta)^a\le(128e\delta)^a,\qquad a=\lceil m/32\rceil.
```

Indeed any $a$ specified positions are all touched with probability bounded by sampling with replacement. A union bound gives failure probability at most $`d\exp(-\Omega(v/d))`$ for one partition. Independent trials to power $L$ beat a union over $`2^v`$ touched sets because $`L/d\to\infty`$.

For every pair of a possible damaged address set $U$ and a partition index $a$ choose a string in $`\{0,1\}^\ell`$, with all chosen strings pairwise at Hamming distance greater than $`2r`$. Indeed

```math
L\sum_{i=0}^r\binom{\ell}{i}\le L2^{\ell/8},\qquad
\sum_{i=0}^{2r}\binom{\ell}{i}\le2^{\ell/4}
```

by the binomial entropy bound. Greedy deletion of radius-$`2r`$ balls suffices since $`L\le 2^{\ell/4}`$. Replace all coordinates in $U$ in this pair's string by wildcards. These partial strings remain disjoint, since any pair has a disagreement outside both erased sets. An address can now select at most one pair. Only the coordinates outside its wildcard set need to be controlled.

### Common indices for positive tests

For each group $G$ and $`1\le s\le P^2`$ form $`Q_{G,s}`$, an AND of $`P^2`$ ORs each of $`\lceil\log P\rceil`$ independently sampled ports of that group with replacement. All choices are independent. They can be fixed to have the following two properties for **all** port words and groups.

1. At density at most $1/8$ every $`Q_{G,s}`$ is zero.
2. At density at least $7/8$ at most a $`1/(2j)`$ fraction of the $`Q_{G,s}`$ are zero.

For the first property a single bottom OR fails with probability at least $`(7/8)^{\lceil\log P\rceil}\ge P^{-1/4}`$ eventually, so a specified AND passes with probability at most $`\exp(-P^{7/4})`$. For the second property an OR fails with probability at most $`P^{-3}`$, hence an AND with probability at most $`1/P`$. With $`b=\lceil P^2/(2j)\rceil`$ the chance at least $b$ indices fail is at most $`(2ej/P)^b`$. Both estimates permit a union bound over $`2^P`$ words, all groups and, for the first, all indices. Thus the first property excludes even one spurious index, while any at most $j$ high groups share a successful index.

The first $`\ell`$ NOT inputs are $`p_i=\bigvee_s Q_{G_i,s}`$ for the address groups. For a partial string $z$ let $`D(z,l)`$ be group $l$ of its partition. For each $`1\le l\le d`$ the next NOT input is

```math
p_{\ell+l}=\bigvee_{z,s}\left(\bigwedge_{i:z_i=0}\neg p_i\ \land\ \bigwedge_{i:z_i=1}Q_{G_i,s}\ \land\ Q_{D(z,l),s}\right).
\qquad (13)
```

Here $z$ runs over the selected partial strings. The complemented bits are wires from earlier NOTs. After substituting their outputs, the ANDs of the $Q$ terms merge into the middle AND, so each description is positive of depth at most three, including at unreachable prefixes. Even with all $`2^j`$ descriptions the size is polynomial. In physical binary expansion the sampled gates and their uses cost $`P^{4+o(1)}`$ since the number of groups and partial strings is polynomial in $j$. There is exactly one NOT per produced bit.

A contributing string in (13) must match the actual address on all its fixed positions. The zeros are checked explicitly and a successful $`Q_{G_i,s}`$ implies $`p_i=1`$. If all its fixed zeros are low and fixed ones high, that string is the only possible contributor. A low selected data group gives zero. A high one gives one since all required high groups have a common index. This avoids using a new circuit level to intersect the address tests. No guarantee is required about the outputs of damaged address groups.

### Realizing all data bits on each sign

Given the fixing, choose its damaged address set and an undamaged partition. Set the specified intact address groups high or low as required, and all selected data groups independently high or low. On a positive, keep one compatible coherent row and use just its tuple at each untouched vertex of a low group, or all ports in a high group. On a negative use a hole at one untouched vertex of the unused reservoir, keeping all other untouched tables arbitrary. The constant Bob construction in [the count test](count.md#why-no-compatible-sparse-fixing-suffices) applies. In both cases complete touched vertices compatibly. The low densities are at most $`1/32+1/16\lt1/8`$ and high densities at least $`31/32\gt7/8`$. The data outputs run through $`2^d\ge2^j/(2j^8)`$ values despite arbitrary responses in wildcard groups.

Finally binary-search the ordinary weight over all $`P+1`$ possibilities and use the [two-polarity continuation](count.md#a-legal-continuation-using-the-first-register). This may be gated on the full prefix flags and recombined with all flags sharing the same weight circuit. The total is below $`P^8`$. The counter is therefore feasible inside a complete separator with the stated additional negations. The sparse clamp obstruction alone places no such separator below the budget in (2).
