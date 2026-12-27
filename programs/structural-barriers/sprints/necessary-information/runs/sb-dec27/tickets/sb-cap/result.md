# Even an arbitrarily slow size cap permits the largest possible gap

**REUSE · candidate theorem.** Yes. For every integer cap $`s(h)\to\infty`$, the [construction and proof](proof.md) give a public family on **every sufficiently large** number $h$ of rows. It includes all singletons, every request has size at most $s(h)$, and the two optimal report costs satisfy

```math
Q_B=h-o(h),\qquad Q_P=h/2+o(h).
```

Here $`Q_B`$ allows the original batches and $`Q_P`$ allows their co-occurring pairs and all singletons. The difference is $`h/2-o(h)`$ bits, asymptotically maximal since the whole table always suffices and singletons cost at least half the table. In particular $`Q_B\ge(1/2+1/4)h`$ eventually.

The supplier privately sends $h$ bits about an arbitrary word in $`[h]^h`$ before the request. The observer sees this message, the request and one arbitrary binary table. The reader sees the requested rows and their supplier entries. It chooses any requested row after the report and must recover its table bit. Each optimum allows its own deterministic exact fixed-length code with free public descriptions, free local computation and a common decoder across supplier messages.

## Why the full budget survives replication

The supervisor proposed replicating the cube in [sb-balls](https://github.com/amcnamara/research-complexity/blob/5d08a0253e7e2f355b3fb19efe2abe6574af1c5a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-balls/proof.md). Let $m$ be the largest positive integer with $`n=2^{m^3}\le\min\{h,s(h)\}`$. Each vertex of the binary cube of dimension $`m^3`$ gets either $`\lfloor h/n\rfloor`$ or $`\lceil h/n\rceil`$ rows. Every choice of one representative per vertex in a ball of radius $`m^2`$ is a request. The radius is large compared with the standard deviation of a random vertex's weight and small compared with dimension. The [two bounds](proof.md#almost-the-entire-table-is-necessary), for $`k=\lceil\log_2 m\rceil`$, are

```math
\frac{Q_B}{h}\ge1-\frac{2+\ln2}{m},\qquad
\frac{Q_P}{h}\le\frac12+\frac{2k+2}{m}+O\left(\sqrt{\frac{\ln h}{h}}\right).
```

**Batches.** A restriction to just $n$ representatives leaves the supplier with the full $h$ bits. Instead fix one cell containing at least $`h!/2^h`$ permutation words on all rows. Each index has a support of rows on which it is possible in that cell. The product of the support sizes bounds the permutation count. For each index, select representatives independently and uniformly within groups. Let $X$ be the fraction of vertices whose representative is in its support. Let $Y$ be the fraction of centers whose ball misses those vertices. Distance concentration gives $`XY\le e^{-m}`$. The [dependence estimate](proof.md#two-estimates-for-random-representatives) gives

```math
(\mathbb E X)(\mathbb E Y)\le\mathbb E[XY]+1/n .
```

For a fixed center, removing a vertex from its ball makes the resulting miss event independent of that vertex's selection. Only a unique hit can be lost by such a removal. This pays the stated correction once per center. Combining with the permutation count bounds the average number of missed indices by $`(2+\ln2)h/m`$. At least one permitted request therefore needs almost the entire table.

**Pairs.** Two different rows occur together exactly when they are in distinct groups at Hamming distance at most $`2m^2`$. Group by a random projection onto $k$ coordinates. A block has at most $2h/m$ rows and each permitted pair splits with probability at most $2k/m$. The [code](proof.md#one-common-report-code-for-the-pairs) draws projections separately per table index, counts repeated requirements of the same block only once and fixes a public list of reports valid across all boxes.

The earlier [bounded-size argument](https://github.com/amcnamara/research-complexity/blob/3220c18a65d2f4ee33a5ea690d46bc106a4537a6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batches/result.md#the-gap-between-a-pair-and-a-batch) uses a union bound from one anchor to the other rows, conditional on the earlier pair criterion. The present separation has a direct proof. It uses neither the necessity of that criterion nor the general label equivalence. The number of allowed representative choices may be large. Only batch size is capped.

## Verification

Run `python3 -B check.py` in this directory. The [replay](check.py) uses exact counts and rational inequalities.

* For $`(d,r,h)=(2,1,7),(2,1,8),(3,1,10),(3,2,11)`$ it constructs all representative choices, checks the pair family and tests all $3456$ support cases. It checks (4) using the rational upper bound $`(1-r^2/(64d))^{-64}`$ on $`e^{r^2/d}`$. In $760$ cases the product of the averages exceeds the average product. Among $26112$ individual center tests there are $1432$ such strict failures. The unique-hit identity and correction pass throughout. These small parameters test the estimates separately.
* For nine rows over eight vertices, radius one, one projected coordinate and fair marks, it tests every possible set of rows requiring one column. It checks domination of each forced mark pattern by the original covering mass times the allowed factor. All $21147$ equality patterns represent $`9^9`$ words. The $39$ pair and singleton demands give $824733$ checks of the mean bound. These tests concern the forced law before the final tail and covering bounds.
* As a finite arithmetic test take $m=128$ by setting $`s=n=2^{128^3}`$ and any $`h\ge n`$. Then $`Q_B/h\gt0.9789`$ and $`Q_P/h\lt0.6251`$, a gap above $0.3538h$. The script bounds $`\ln2`$ between $1/2$ and $0.7$. In (7) it uses $k=7$, $`\ln h\le\sqrt h`$, $`1/\sqrt h\le2^{-32}`$ and at most $`2\sqrt h+3`$ bits for the common decoder overhead. The inequalities can be checked without enumerating the cube.

[Cap.lean](Cap.lean) proves the finite dependence and counting step. The lemma `one_hit` gives the pointwise upper bound after removing one vertex. The lemmas `correction` and `centers` average over representative choices and centers. The theorem `report` gives (6), with $`L=n^2e^{-m}`$, $h$ indices and $n$ vertices. Its inputs are a finite probability law, independence of membership from the miss after removal, balanced support expectations, the unnormalized estimate (4), the scalar bound $`2(L+n)\le n^2 e^{1-m}`$, the log bound (3) and the per-request cap expressed as a lower bound on misses.

The protocol interpretation, product law, geometric concentration, permutation count, parameter estimates, pair code and limits remain hand arguments. All six `#print axioms` reports list only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Replay from this directory with the pinned sibling packages.

```sh
file="$PWD/Cap.lean"
root="$(git rev-parse --show-toplevel)"
packages="$root/../math/.lake/packages"
(cd "$root/lean" && LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file")
```

## Prior work and decision

* [McDiarmid, 1989](https://doi.org/10.1017/CBO9781107359949.008), as stated in [Warnke, v1, 23 December 2012, Theorem 1](https://arxiv.org/pdf/1212.5796v1#page=2), gives the bounded differences inequality. This established result controls the two tails of distance for each realized support. The extra step here controls the product of expectations under random representatives. The argument in (5) works for an arbitrary family of subsets of the base vertices.
* [Panigrahy, Talwar and Wieder, v1, 3 May 2010, pp. 3–4, Definitions 1.1 and 1.3 and Theorem 1.4](https://arxiv.org/pdf/1005.0418v1#page=3) use metric expansion for deterministic cell-probe bounds on graphical neighbor search under strong independence. Their query needs an answer for a unique stored neighbor. Here every representative in the batch remains selectable after one report. Table indices can repeat arbitrarily across the entire input.

The 27 December 2026 search included the published program index, historical records, semantic paper search, local full texts, academic graph and primary papers. Terms included Hamming neighborhoods, small batches, vertex expansion, product concentration, bounded differences and simultaneous queries. The shared queue indexed Warnke's paper. Citation and reference checks included the McDiarmid chapter and both preprint and publication identifiers for Warnke and for graphical neighbor search. The snapshot included arXiv changes through 25 December and S2AG CS v2 of 10 November with CS endpoints and citing years from 2020. Several reference lists were empty and historical vectors were stale. The comparisons use the linked editions. Priority and independent review remain open.

**Decision.** Retain the maximal separation for review. Test the unique-hit correction and full supplier budget first. A distinct question would impose a bound on the number of batches as well as their size. No efficient construction or consequence for unrestricted computation follows from the free public code model.
