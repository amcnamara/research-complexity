# One exact quadratic-slice query with one-sided error

**Confirmed for each fixed positive integer $c$.** For all sufficiently large integer $w$, put $`m=2^w`$, $`r=2w-c`$, $`d=\lceil3\log_2 w\rceil`$ and $n=2w+d$. On ordered lists of $m$ words of $2w$ bits, there is one nonuniform map with input-independent fair coins and at most $r$ fixed parity tests per entry once the seed is fixed. Its only output is a complete $`2^n`$-bit table. Its only test is exact De Morgan size at most $`s=n^2`$. Every repetition is rejected for every seed. For every fixed distinct list the rejection probability is at most

```math
\exp(-a_c w\log_2 w),\qquad T=2^c,\qquad a_c=\frac{2^{-2T}}{2048T}.
```

I checked the fixed-deficit part of [(6) in the pinned proof](https://github.com/amcnamara/research-complexity/blob/6834c6d366f40fe5f3cc71faa2977f30c83aca84/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-fiber/rows.md#L7-L136) for `mag-fiber`. Earlier exposure included the deterministic reviews and their hard pair blocks, the opening sprint and an index excerpt about adaptive sparse queries. I froze the repeated-difference and gate-budget tests before disclosure. I found no unsupported step in the assigned claim. This verdict excludes the growing-deficit, low-depth and separate encoder-cost claims.

## Adverse test and independent count

Use the pinned arrangement of a common hard table and row groups. The following check counts hard tables by relabeling gates, uses powers of two for both tails, and builds the surviving rows by grouping their common column patterns. For simplicity I use the smaller clean-fraction bound $`\delta=2^{-T}`$ and choose the group count accordingly.

Write $`Q=m^2`$, $`P=\binom m2`$, $`k=\lfloor\log_2 w\rfloor`$ and $`L=\lceil\log_2 s\rceil`$. Choose

```math
G=2^{\lfloor\log_2(\delta kw/(32T))\rfloor},\qquad
B=2^{\lceil\log_2(L^2)\rceil},\qquad
R=G\left\lceil\frac{s(L+16)}{GB}\right\rceil .
```

For fixed $c$, eventually $`G\ge1`$ and $`GB=O(wL^3)=o(s)`$. Hence $`s(L+16)\le RB\lt s(L+16)+GB\le2^d`$, since $`s=O(w^2)`$ and $`2^d\ge w^3`$. The last $d$ address bits index rows and $B$ columns, using $`\log_2 B`$ bits for the column. Allow $H$ to vary on the first $R$ rows and set the rest to zero. Group rows by their low $`\log_2 G`$ row bits. Each group has $R/G$ potentially nonzero rows.

**Hardness with free constants.** Put $D=d+2$ for the available terminals. A minimum circuit with $j\ge1$ gates has distinct functions at its gates. Otherwise replace the later copy in topological order by the earlier one and delete it. Consequently no nonidentity permutation of gate labels preserves a minimum circuit, since such a permutation would preserve every gate function. Count arbitrary numberings, including those that are not topological. The $j$ output choices, three gate types and at most two predecessor slots per gate give the following upper bound on the number of functions of minimum size $j$.

```math
\frac{j[3(j+D)^2]^j}{j!}
\le j[3e(j+2D+D^2/j)]^j
\le j(6es)^j \qquad (1\le j\le s).
```

Here $`j!\ge(j/e)^j`$ by integrating the logarithm and $`2D+D^2\le s`$ eventually. Including terminals, the count is at most $`(D+s^2)2^{s(L+5)}\lt2^{RB}`$ for large $w$. Fix one $d$-input table $H$ outside this class for all lists and seeds at this width. This argument also checks the leading coefficient in the parent's traversal count. In that count each nonroot gate consumes one discovery slot, leaving at most $j+1$ references.

**Seed and adversarial input.** Index blocks by the first $2w$ bits, using only pairs $e=(i,j)$ with $i\lt j$. For each pair and group independently sample an $`r\times 2w`$ matrix of fair bits. Its flag is one when all rows annihilate the bitwise XOR of the two words. Each addressed entry is the fixed template bit AND the corresponding flag. All unused pairs give zero. Equality passes every row, so a repeated pair exposes $H$ by fixing its address. Even if this substitution makes constants free, an $s$-gate witness would contradict the choice of $H$.

For a distinct list forming a $w$-dimensional binary subspace, each nonzero difference occurs on $m/2$ unordered pairs. Reusing **one matrix everywhere** would expose a full hard block with probability at least $`2^{-r}`$ from any one such difference, too large asymptotically. With the stipulated fresh matrices, after fixing the list, even identical differences are evaluated on separate seed coordinates. Flipping a coefficient at a nonzero bit pairs the two outcomes of each row. Thus the $PG$ flags are independent with probability $`\theta=2^{-r}=T/Q`$ of a hit.

Let $Z$ count hits and $C$ count groups with no hit from any pair. Each group is clean with probability

```math
p=(1-\theta)^P\ge\exp(-P\theta/(1-\theta))\ge e^{-T/2}\ge\delta ,
```

using $`m\ge T`$. For this single fixed list, independence across groups gives

```math
\mathbb E 2^{-C}=(1-p/2)^G,\qquad
\mathbb E 2^Z=(1+\theta)^{PG}.
```

Markov's inequality, $`P\theta\le T/2`$ and $`2/3\lt\ln2\lt3/4`$ give

```math
\Pr[C\lt\delta G/2]\le e^{-\delta G/8},\qquad
\Pr[Z\gt GT]\le e^{-GT/6}.
```

Their sum is eventually at most $`e^{-\delta G/16}`$. Since $`G\gt\delta kw/(64T)`$ and $`k\ge(\log_2 w)/2`$, this proves the displayed exponent if all remaining patterns fit. No independence between $C$ and $Z$ is required.

## A witness for the entire table

The witness may depend on the realized table. It has no seed inputs. Use one mask on the pair and group address for the $Z$ hits and one shared template retaining only the rows of groups with hits. Their AND is the whole table. In particular, the encoder never has to detect that a group is clean.

Let $`U=\lceil(2w+\log_2 G)/k\rceil`$, $`\ell=L-\lceil\log_2(L^5)\rceil`$, $`A=\lceil B/\ell\rceil`$ and let $R'$ count retained rows. The following bound charges each binary AND, binary OR, NOT and constant one gate.

```math
U2^{k+1} + UZ + 2B + 5R + d + A R' + 2A2^\ell + n + 3 .
```

* Divide the mask address into $U$ chunks. A binary prefix tree generates all minterms of each chunk in fewer than $`2^{k+1}`$ ANDs. Assemble and disjoin the hits in at most $UZ$ gates. The empty mask uses the common zero.
* The column minterms cost at most $2B$ gates. For the row minterms test the common high zero prefix in at most $d$ gates. The tree on the low $`\lceil\log_2 R\rceil`$ bits costs at most $4R$, plus at most $R$ attachments.
* Split column minterms into $A$ chunks of size at most $`\ell`$. Build every subset OR in each chunk by adding one term at a time, for at most $`A2^\ell`$ gates. In each chunk, group the retained rows by their patterns. For a pattern used by $h$ rows, OR those $h$ row indicators and AND with its subset wire, costing $h$ gates. This totals $AR'$ gates. Disjoin at most $`A2^\ell`$ products. Empty collections use zero.
* The last $n+3$ covers shared negations, both constants and the final AND. Wires, fan-out and output selection are free.

For $`C\ge\delta G/2`$ and $`Z\le GT`$ we have $`R'\le(1-\delta/2)R`$ and

```math
UZ\le (2n/k)GT\le\delta s/32,\qquad
AR'\le(1-\delta/2)(RB/\ell+R)=(1-\delta/2)s(1+o(1)).
```

Here $`U\le2n/k`$, $`n\ge2w`$, $`R=O(s/L)`$, $`A=O(L)`$, $`2^\ell\le2s/L^5`$ and $`U2^{k+1}=O(s/k)`$. All other costs total $o(s)$. The bound divided by $s$ is at most $`1-15\delta/32+o(1)\lt1`$ eventually for each fixed $c$. The pinned row-by-row synthesis instead uses $`R'(A+1)+A2^\ell`$ for the two pattern terms. Its additional per-row cost is also $o(s)$. Both constructions meet the exact $`n^2`$ cutoff.

## Reproduction and coverage

[SeedMoments.lean](SeedMoments.lean) proves the all-pass probability from a row flip and both exact moments over independent uniform finite coordinates, allowing identical predicates on many pairs. Instantiating the flip on a nonzero difference, the hard-table count, synthesis and asymptotic estimates are hand proofs. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports `propext`, `Classical.choice` and `Quot.sound` for both new theorems. The pinned `RowBudget.lean` replay reported no axioms for `sharedMask` and the same three for `cleanLower`, `tail` and `witnessCost`. The latter assumes the numerical component bounds.

[crosscheck.py](crosscheck.py) verified the transposed gates on 4,096 patterns across 2,048 addresses, including empty masks, a short last chunk and unused rows. On a four-word plane a shared matrix gives zero hits in 42 of 64 cases, versus $`(7/8)^6`$ with fresh matrices. For $`w=3\cdot2^{k-1}+17`$ the following exact integer comparisons test rounding between powers of two. The ratios are rounded. The small failure concerns this upper estimate only.

| $k$ | $c$ | Upper cost divided by $s$ |
|---:|---:|---:|
| 32 | 2 | 2.2779850 |
| 512 | 1 | 0.9416087 |
| 4096 | 2 | 0.9796439 |
| 65536 | 3 | 0.9988974 |

I also reproduced the pinned `row_check.py` table identity on 4,096 patterns across 512 addresses and all four ratios in `replay.md`. Neither toy table is claimed hard. Replay from the checkout root.

```sh
set -eo pipefail
rev=6834c6d366f40fe5f3cc71faa2977f30c83aca84
root=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets
python3 -B -Werror "$root/mag-check-error/crosscheck.py"
git show "$rev:$root/mag-fiber/row_check.py" | python3 -B -
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
file="$PWD/$root/mag-check-error/SeedMoments.lean"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file")
git show "$rev:$root/mag-fiber/RowBudget.lean" |
  (cd lean && ~/.elan/bin/lean --stdin --trust=0 -t0 -DwarningAsError=true)
```

[Golovnev et al., ICALP 2019, Theorems 2.1–2.2 and proof of Theorem 4.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol132-icalp2019/LIPIcs.ICALP.2019.66/LIPIcs.ICALP.2019.66.pdf#page=5) use Lupanov bounds and biased tables for a coin distinction at a selected threshold. Here the witness must also pay for the pair mask at a prescribed threshold. The program and academic searches were partial (S2AG 2026-11-10, Crossref 2026-07, arXiv metadata through 2026-12-25, no local references resolved for the proceedings DOI). Priority remains open.
