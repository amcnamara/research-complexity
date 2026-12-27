# Changing one row per batch can raise the exact pair cost by a linear amount

**Supervisor candidate for [reuse](../../../../../OBLIGATIONS.md).** There are two families with the same row count $h$, the same growing batch degree $D$ and a bijection of batches preserving at least $D-1$ rows each. Each family has $h$ distinct batches of size $D$, each row occurs in $D$ batches, and no pair occurs twice. Include every singleton as well. The following bounds hold along the same sequence. Entries are optimal report lengths divided by $h$.

| Task | Groups linked in triples | Groups linked by a tournament |
|---|---|---|
| Exact deterministic, all co-occurring pairs | $1/2+o(1)$ | At least $7/12-o(1)$ |
| Deterministic batches, at most one wrong row | $1/2+o(1)$ | $1/2+o(1)$ |
| Public coins, at most one wrong row with probability at least $2/3$ | $`2^{-3/2}+o(1)`$ | $`2^{-3/2}+o(1)`$ |

Every task includes singletons with zero wrong rows on success. A supplier knows $`x\in[h]^h`$ and sends $h$ private bits before the request. The observer sees these bits, the request $S$ and an arbitrary binary table $V$ of length $h$. The reader gets $S$, $`(x_u)_{u\in S}`$ and a fixed-length report including control. It can ask for any $`V_{x_u}`$ after receipt. Compare all answers together, charging repeated entries by row. The probability guarantee is for each fixed word, table and request before independent public coins. Allow free local work, descriptions and separate optimization of every code. For pairs the reader gets only the requested pair and its two letters in addition to the report.

This settles a converse suggested by [the forward transfer](https://github.com/amcnamara/research-complexity/blob/1621c53f7d03e3d46887b0ad239e16658a7fff07/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-vanishing-loss/proof.md). Optimal batch cost with one permitted mistake does not imply cheap exact pairs. Both examples admit a fixed partition capturing all but one row in every batch. Whether optimal batch codes force a suitable partition remains open.

## The two families

Take a prime $`r\ge5`$, $`s=r^2`$, $g=2s+1$, $h=gs$ and $D=r+1$. Index groups cyclically from zero. Each group contains the $s$ points of the affine plane over $`\mathbb F_r`$. For each slope $a$ and intercept $b$, make a batch of the $r$ points of $y=ax+b$ and one point in another group. Number the lines and points in each group from zero by the lexicographic order of their two parameters, using residues from zero. Write $t=ar+b$ for the line number.

* Since $g$ is divisible by three, in each consecutive triple of groups give line $t$ point $t$ of the preceding group, cyclically within the triple.
* In the second family give line $t$ of group $j$ point $t$ of group $j-t-1$ modulo $g$. Each unordered pair of groups is now linked exactly once. The forward distances $`1,\ldots,s`$ pick exactly one orientation.

Each point occurs locally once per slope and once abroad. Local pairs occur once precisely when their first coordinates differ. An external point visits one batch and the reverse direction between these groups is absent. Thus cross-group pairs cannot repeat either. This proves the degree and incidence claims, including distinctness of all batches.

## Why the exact pair lower bound increases

Fix any exact pair protocol on the tournament family, of report length $dh$ bits. Some supplier message is taken by at least $`h!/2^h`$ permutation words. For each row $u$ let $`A_u`$ consist of letters appearing there among those words. For co-occurring rows $u,v$ one has $`|A_u\cup A_v|\le dh`$. Indeed two tables differing anywhere in the union must have different reports for this message and pair. Use a witnessing word for the differing index in both tests. Singletons give $`|A_u|\le dh`$.

Put $`e_u=d-|A_u|/h`$, and let $e$ be the mean over rows. The normalized symmetric difference of the two supports on any edge is at most $e_u+e_v$. For each letter $i$ let $f_i$ be the fraction of rows whose supports contain it. Then $`\mathbb E_i f_i=d-e`$. Two independent uniform rows $U,W$ have mean normalized support distance

```math
M=\mathbb E_i[2f_i(1-f_i)] .
```

Condition on distinct groups. Between the two groups use the extra point and the point of the receiving line whose first coordinate is its slope. These points form an edge. Each point serves once in the first role and once in the second, since $`(a,b)\mapsto(a,a^2+b)`$ is bijective. Hence each endpoint, put in the order of the two sampled groups, is marginally uniform. Connect $U,W$ locally to their respective endpoints. Each local link fails the distinct-first-coordinate test with probability $1/r$. On valid paths the two intermediate deficits are each paid twice and the two outside deficits once. Average the nonnegative charges over all distinct-group draws, counting distance at most one on failures and on equal groups. Thus

```math
M\le 6e+\delta,\qquad \delta=1/g+2/r. \qquad (1)
```

**Permutation comparison.** Put $`B(j)=(j!)^{1/j}`$ for $`j\ge1`$, $`a_i=B(hf_i)/B(h)`$ and $`c=2(1+\ln h)/h`$. All columns are nonempty because there is a permutation. The support matrix admits at least $h!/2^h$ permutations. Apply [Brégman's inequality in Radhakrishnan, 1997, p. 161](https://www.sciencedirect.com/science/article/pii/S0097316596927272/pdf#page=1) to its transpose. The product of the $`B(hf_i)`$ bounds this count from above. Hence $`\mathbb E_i\ln(2a_i)\ge0`$. Monotonicity of the geometric means gives $a_i\le1$. Also $a_i\le f_i+c$ by integrating the increasing logarithm to obtain

```math
j/\mathrm e\le B(j)\le (j/\mathrm e)\exp((1+\ln j)/j),
```

then using $`\exp(t)\le1+2t`$ on $[0,1]$. This is the full-set version of the [earlier injection test](https://github.com/amcnamara/research-complexity/blob/5cdf4f4f0da97c991fefea627ad780dbf0b62a26/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partitions/proof.md).

For $`0\lt x\le 2`$, $`\ln x\le 2(\sqrt x-1)\le x-1-(x-1)^2/6`$ since $`(\sqrt x+1)^2\le6`$. At $x=2a_i$ the last polynomial has derivative with respect to $a_i$ between zero and $8/3$. Replacing $a_i$ by $f_i$ therefore costs at most $8c/3$ in the upper bound. Average and use (1).

```math
\begin{aligned}
0&\le \mathbb E_i\ln(2a_i)
\le 2(d-e)-7/6+M/3+8c/3\\[0pt]
&\le 2d-7/6+\delta/3+8c/3.
\end{aligned}
```

Consequently $`d\ge7/12-\delta/6-4c/3`$. The gain comes from the three-edge paths with uniform intermediate points. Only one point of each batch was available for crossing groups.

## Matching controls and the common batch rate

For the exact pair control, put all the rows of each triple of groups in one block. For either batch family use individual groups, serving the local line and allowing its external row to be wrong. Serve a singleton in its own group. The following one-list construction works in all these cases. Let $B$ now be the block size, at most $3s=o(h)$. Activate $k$ consecutive blocks from a uniform cyclic start. Use all blocks for deterministic tasks and the ceiling of two thirds of the block count for public coins. Put $m=kB$ and

```math
p=2^{-(h-\log_2(1+h\ln h))/m},\qquad
L=\lceil ph\rceil+B .
```

Eventually $`L\le h`$. For each public outcome and each possible private message choose independent uniform $L$-subsets of letters for the active blocks. A block with $`j\le B`$ distinct required letters is covered with probability at least $`p^j`$ by sampling without replacement. Thus each word is covered by one given message with probability at least $`p^m`$. The chance any word lacks a message is at most $`h^h\exp(-2^hp^m)\le\mathrm e^{-1}`$. Fix a successful collection. The supplier sends a covering name before the request.

As in the [common decoder construction](https://github.com/amcnamara/research-complexity/blob/1621c53f7d03e3d46887b0ad239e16658a7fff07/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-vanishing-loss/proof.md#finite-transfer), $`L+\lceil\log_2(1+h\ln3)\rceil`$ bits name a binary table agreeing with $V$ on the one active list needed. Choose one independent uniform table for every possible name. The probability that some partial assignment on at most $L$ positions lacks a match is at most $`3^h\exp(-(1+h\ln3))\lt1`$. On an inactive request send a default name. Every fixed local block is active with probability at least $2/3$ in the randomized case. No information about the list has to reach the reader.

For deterministic lower bounds, a supplier cell of at least $`(h/2)^h`$ words has a coordinate with at least $h/2$ possible letters, which the exact singleton report must cover. For the public lower bound use the [constant-column converse](https://github.com/amcnamara/research-complexity/blob/1621c53f7d03e3d46887b0ad239e16658a7fff07/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-vanishing-loss/proof.md#converse-for-every-vanishing-allowance). Within this model its counting argument needs regularity and a loss of $1=o(D)$. It bounds successful tuple counts per batch using several tables with one report, then sums their conditional entropy deficits with each row counted $D$ times. It uses no pair upper bound. This input is an author candidate pending independent review. The upper constructions have $`m/h\to1`$ and $`m/h\to2/3`$ respectively, giving the claimed rates.

## Checks and scope

Run `python3 -B port_rows.py` in this directory. The [exact checks](port_rows.py) verify both designs, degrees, pair uniqueness, intermediate marginals, path counts and repeated binary letters for primes 2, 5 and 7. The smaller prime also satisfies the divisibility condition. The checks include all 135,828 pairs per design at 4,851 rows, and the column estimates for 2,079 positive sizes through 64. These checks do not optimize protocols. [Lean](PortRows.lean) checks the log comparison, three-link inequality and the final finite estimate given the count and routing bounds. Use the repository Lean toolchain with the sibling Mathlib build and trust level zero. The design, permanent application, averaging, codes and limits are hand arguments.

The exact cost on the tournament side above the lower bound remains open. This result concerns a change of request family and error allowance with all messages charged. It gives no unrestricted consequence. Independent review and priority are open.
