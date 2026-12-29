# When the placement of the missing pairs is prescribed

Use a matching $M$ of $r$ forward pairs on $k$ ordered positions. Let $N(M)$ be the maximum number of distinct words in a list witnessing none of those pairs in [the sense of (9)](squares.md). Define the loss in bits by $`\lambda(M)=k-\log_2 N(M)`$. The minimum possible loss over matchings is $`\tfrac32\log_2(1+r)+O(1)`$, uniformly in $`k\ge2r`$. The maximum is exactly $`r\log_2(4/3)`$. With a uniform matching on the designated $2r$ ordered endpoints, **with probability tending to one the loss is $`\Theta(\sqrt r)`$**. The remaining coordinates may be inserted arbitrarily. This probability concerns the structural class. Once fixed, the circuit and every promised answer are deterministic.

## Two rules for a fixed matching

Associate to each pair its interval from the first to the second endpoint, inclusive.

1. **Disjoint intervals multiply the upper bounds on list length.** For disjoint coordinate intervals of lengths $`k_j`$ containing submatchings $`M_j`$ with $`r_j`$ pairs, fix any preceding prefix that occurs. The list of distinct restrictions to the next interval witnesses none of $`M_j`$. Otherwise two words extending the prefix witness the same pair regardless of their later bits. Thus the fraction of all words in the list is at most $`\prod_j\big(N(M_j)/2^{k_j}\big)`$, with the division inside each factor. Every nonempty submatching has fraction at most $3/4$ by fixing all other bits and excluding the simultaneous occurrence of $01$ and $10$ on one pair. By (9) a further upper bound per factor is $`C/(1+r_j)^{3/2}`$.
2. **Groups crossing common cuts multiply the available lengths.** Partition the pairs into groups of sizes $`s_j`$ so that within each group all first endpoints precede all second endpoints. Different groups may overlap in position. On the first endpoints of each large group take [a central weighted level](selector.md#a-large-list-without-a-separate-header) in their order and leave the second endpoints free. For a bounded small group take $00,10,11$ on each pair. Use all choices independently and leave the other coordinates free. A witness to a pair in a large group must have the only gain before its second endpoint at the corresponding start. By lex order there are no changes before this gain. Comparing just the starts of the group contradicts equality of their weighted scores. On a small-group pair the earlier pattern $01$ is excluded. Thus the constructed fraction is at least $`\prod_j\big(c_0/(1+s_j)^{3/2}\big)`$ for a fixed $`c_0\gt0`$, adjusting for small groups. Each group can realize both values at every position and the pattern $01$ on every allowed earlier-later pair, by [the two-pin extension](selector.md#keeping-all-the-other-direct-dependencies).

The first rule leaves any crossing pairs unused. The second rule exploits disjointness of the **endpoints**, even when intervals from different groups cross. Together they give the two extremal losses above. In particular the upper cost $`r\log_2(4/3)`$ is always available by taking all pairs separately, and is necessary for separated intervals.

More generally let $w$ be the largest number of pairwise disjoint matched intervals. For $`1\le w\le r`$ the worst placement at this $w$ has loss

```math
                         \tfrac32 w\log_2(1+r/w)+O(w).                \qquad (11)
```

For the upper bound, take a remaining interval with earliest right endpoint and group all remaining intervals containing that point. They cross a common cut just before it, since no two endpoints coincide. Iterate after removing the group. The chosen earliest-ending intervals are disjoint and every disjoint family uses at most one per group. Thus there are exactly $w$ groups. Apply rule 2 and concavity of the logarithm. For the lower bound put $w$ successive groups of nearly equal positive sizes each crossing its own common cut. Apply rule 1 and (9) separately. In the bounded ratio regime the worst loss is $`\Theta(w)`$ by the $3/4$ bound and the construction.

## A typical matching

Delete all unpaired positions for the following calculation, keeping the order of the endpoints. On $2r$ positions choose a uniform perfect matching. At depth $h$ partition the positions by $`m=2^h`$ successive blocks, obtained by repeatedly halving with rounding. Sizes differ by at most one. Let $`N_h`$ count pairs internal to these blocks.

For $`1\le m\le 2r^{3/4}`$, uniformly as $`r\to\infty`$,

```math
        \mu_h=\mathbb E N_h
          =\frac{\sum_I \binom{|I|}{2}}{2r-1}=\Theta(r/m),
          \qquad \mathrm{Var}(N_h)=O(\mu_h+\mu_h^2/r).
```

Here $I$ ranges over blocks. Individual variances sum to at most $`\mu_h`$. Two candidate pairs sharing one endpoint cannot both occur. For disjoint pairs the joint probability is $1/((2r-1)(2r-3))$, a factor $1+O(1/r)$ above the product. This proves the estimates. By Chebyshev and a union bound, simultaneously through $`h_*=\lceil\tfrac34\log_2 r\rceil`$ all these counts lie between half and twice their means with probability tending to one.

**Construct a list.** For each level $`h\lt h_*`$ use at each node the group of pairs crossing its middle cut with endpoints in that node. This assigns each such pair only at the first split separating its endpoints. The sum of the group sizes at a level is at most $`N_h`$. By rule 2 and concavity, the total loss at that level is at most

```math
                      C_2 m\log_2(1+C_3 r/m^2).
```

Empty groups cost zero, and the additive constant per nonempty group is absorbed by $`\log_2(1+s_j)`$. Summing on powers of two costs $`O(\sqrt r)`$. Below $`\sqrt r`$, the term at distance $d$ doublings from this scale is $`O(\sqrt r(1+d)2^{-d})`$. Above it use $O(r/m)$. Leave at most $`N_{h_*}=O(r^{1/4})`$ remaining pairs to individual treatment. This proves the upper bound on the loss.

**Force the loss.** At $`h=\lfloor\tfrac12\log_2 r\rfloor`$ there are $`\Theta(\sqrt r)`$ blocks of size $`\Theta(\sqrt r)`$. Write $`n_I`$ for the number of pairs inside $I$. We already have $`\sum_I n_I=\Theta(\sqrt r)`$ with high probability. Also with high probability

```math
                       J=\sum_I\binom{n_I}{2}=O(\sqrt r).
```

Indeed a candidate for $J$ is an unordered set of two disjoint edges within a block. There are $`O(\sqrt r\cdot r^2)`$ candidates, each occurring with probability $`O(r^{-2})`$. The diagonal terms in the variance are at most the mean. Distinct compatible candidates sharing an edge have union three disjoint edges in the same block. There are $`O(\sqrt r\cdot r^3)`$ such ordered choices and each joint probability is $`O(r^{-3})`$. Incompatible terms have nonpositive covariance. With disjoint endpoint sets the joint probability is at most $1+O(1/r)$ times the product, by exposing four edges successively. Thus $`\mathrm{Var}(J)=O(\sqrt r)`$ and the assertion follows by Chebyshev with a sufficiently large constant.

Consequently $`(\sum_I n_I)^2/\sum_I n_I^2=\Omega(\sqrt r)`$ with high probability. At least that many blocks contain an internal pair by Cauchy–Schwarz. Those pairs have disjoint intervals, so rule 1 forces the stated loss. Reinsert any unpaired positions. The disjoint intervals remain disjoint, and the group construction still applies to the same matched positions. Both bounds survive uniformly.

## Physical reading

For any placement the constructed list can be thinned to $D$ words when long enough. At $`k=O(\ell)`$ and $`D=1+\lfloor P/g\rfloor`$ with $`g=\Theta(\ell)`$ first retain at most $`2k+\binom k2`$ witnesses for the two values at each position and the required pattern on every allowed pair. There is then room to fill to $D$. The [actual decoder and gate prices](selector.md#exact-synthesis-on-a-prescribed-list) apply. Thus all the order estimates here have physical upper witnesses on both full closures. For necessity one uses the same list bound on **one** long raw chain of the fixed product, as in the [application](application.md). The host is never sampled, and the order of the missing endpoints is the only random object in the typical-placement statement.
