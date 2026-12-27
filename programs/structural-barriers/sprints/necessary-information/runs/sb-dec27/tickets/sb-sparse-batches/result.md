# A linear number of sparse requests still forces the maximal gap

**REUSE · candidate theorem.** Yes. For every integer-valued $`s(h)\to\infty`$, on every sufficiently large number $h$ of rows, one can keep all singletons and use at most $h$ nonsingleton requests, each of size at most $s(h)$, with each row in at most $s(h)$ nonsingletons. The [proof](proof.md) gives optimal report costs

```math
Q_B=h-o(h),\qquad Q_P=h/2+o(h).
```

Here $`Q_B`$ allows the given requests. For $`Q_P`$ take every co-occurring pair and all singletons. The codes can be optimized separately. The difference $`h/2-o(h)`$ is asymptotically maximal because the whole table always suffices and the singletons alone require at least half the table.

The supplier privately sends $h$ bits about a word in $`[h]^h`$ before demand. The observer has this message, the request and one arbitrary binary table of length $h$. The reader receives the requested rows, their word entries and one report. It may then select any requested row and must recover its table bit. Both messages have fixed lengths. Exact deterministic public maps and local computation are free. One reader must work across all private supplier messages.

## Why sampling survives a later choice of code

The [earlier size bound](https://github.com/amcnamara/research-complexity/blob/2cf8e7afed11907534737dc813e78786ed2c3e37/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-cap/proof.md) permits every choice of representatives in each cube ball. The supervisor suggested sampling $h$ requests and deleting high-incidence rows. A bound for one fixed supplier could fail when the supplier sees the sampled family first.

Use the largest positive integer $m$ with $`n=2^{m^3}\le h`$ and $`n^2\le s(h)`$. Balance the rows over the $n$ vertices. Pick a uniform center, then one independent uniform row from each vertex of its radius $`m^2`$ ball. For any row set $A$ of density $`f(A)=|A|/h`$, this misses $A$ with probability at most $`1/(\gamma f(A))`$ when $A$ is nonempty, where $`\gamma=e^{m-1}`$.

For $h$ independent samples let $M(A)$ count missed slots. The [sampling lemma](proof.md#a-sampling-lemma) fixes **one tuple** with

```math
\sum_{A\subseteq[h]}(1+\gamma f(A))^{M(A)}\le4^h .
```

Each term has expectation at most $`2^h`$ by independence across slots. Remove rows $Z$ of degree above $s(h)$ from the sampled slots only. There are at most $hn$ incidences, so $`\gamma f(Z)\le1`$. A trimmed slot misses $A$ exactly when its original misses $`A\setminus Z`$. Applying the bound there pays for deletion because $`1+\gamma f(A\setminus Z)\ge\gamma f(A)`$. Keep just the distinct nonsingletons and all original singletons. No new pair appears.

For any supplier choose one cell containing at least $`h!/2^h`$ permutation words. Let $`A_i`$ be the rows where index $i$ occurs somewhere in the cell. Counting inverse permutations bounds $`\sum_i\ln(1/f(A_i))`$ by $`h(1+\ln2)`$. One report must distinguish all assignments on the indices hit by a request. Average over the trimmed slots, counting even empty slots with zero hits. This proves the first bound below. The second uses the pair code for the original cube, restricted to surviving pairs, with $`k=\lceil\log_2m\rceil`$.

```math
\frac{Q_B}{h}\ge1-\frac{1+\ln8}{m-1},\qquad
\frac{Q_P}{h}\le\frac12+\frac{2k+2}{m}
+O\left(\sqrt{\frac{\ln h}{h}}\right).
```

Both conclusions hold on the original $h$ rows with the full $h$ supplier bits. The construction uses randomness only for existence.

## What the graph literature supplies

A **bi-hole** of order $t$ in the bipartite incidence graph consists of $t$ rows and $t$ slots with no incidence between them. Axenovich, Sereni, Snyder and Weber, [Theorem 1.2 in the authors' revised manuscript](https://wwwalt.math.kit.edu/iag6/~axenovich/seite/publications/media/max-deg_resubmit_final.pdf#page=2), give an upper bound on the guaranteed bi-hole size for balanced bipartite graphs. In particular for sufficiently large $`\Delta`$ and $`h\ge\Delta`$, their symmetric bound yields examples with maximum degree $`\Delta`$ or less on both sides and largest bi-hole of order $`O(h\log\Delta/\Delta)`$. The [journal article](https://doi.org/10.1137/20M1321760) appeared on 1 June 2021. The [25 February 2020 preprint, v1](https://arxiv.org/pdf/2002.10930v1#page=2) states a different one-sided bound in Theorem 1.2. The revised version also states the symmetric conclusion explicitly. Ehard, Mohr and Rautenbach [v2, 10 April 2020, Proposition 1](https://arxiv.org/pdf/2004.03245v2#page=2) give a complementary lower bound for graphs of bounded average degree.

Here is the implication for communication. If the largest bi-hole has order at most $`\delta h`$ for $`0\lt\delta\lt1`$, every support larger than $`\delta h`$ misses at most $`\delta h`$ slots. By (6) of the [proof](proof.md#charge-the-supplier-once-on-all-rows), at most $`h(1+\ln2)/\ln(1/\delta)`$ indices have smaller or equal supports. Hence

```math
Q_B/h\ge1-\delta-\frac{1+\ln2}{\ln(1/\delta)} .
```

Thus the graph theorem already gives the batch lower bound by this deduction when $`\Delta=\min\{s(h),h\}\to\infty`$. Its conclusion places no small-block projection requirement on **every co-occurring pair**. The simultaneous separation needs a family where the incidence condition and a cheap pair code hold together. The sampled cube supplies both. The graph results are comparisons only.

The established concentration input is [McDiarmid's bounded differences inequality](https://doi.org/10.1017/CBO9781107359949.008) (1989), as stated by [Warnke, v1, 23 December 2012, Theorem 1](https://arxiv.org/pdf/1212.5796v1#page=2). For independent coordinates with changes bounded by $`c_j`$, each tail at deviation $t$ has probability at most $`\exp(-2t^2/\sum_j c_j^2)`$ for $`t\ge0`$ and positive denominator. It is used with unit changes for distance and for column counts.

The search on 27 December 2026 covered published programs, historical records, semantic paper matches, the full-text index, scholarly metadata and primary statements. Terms included sparse batches, simultaneous requests, bounded-degree bipartite holes, dispersers, cube expansion and common reports. The shared queue indexed both bi-hole preprints. Reference and citation checks used preprint and publication identifiers for both, for Warnke, and the McDiarmid chapter DOI. The snapshot included arXiv through 25 December and S2AG CS v2 of 10 November with CS endpoints and citing years from 2020. Reference lists were incomplete and historical vectors stale. The graph comparison uses the authors' revised theorem statement. Priority remains open.

## Verification and decision

[The Lean proof](Sparse.lean) passed Lean 4.19.0 with `--trust=0 -DwarningAsError=true`. The ten `#print axioms` checks list only `propext`, `Classical.choice` and `Quot.sound`. The theorem `sparse_report` takes a finite uniform single-request law with repetitions allowed, the size bound, $`s\ge\gamma n`$ and (2). It selects the tuple and subrequests with bounded degree **before** quantifying over all support systems and reports satisfying the consequences of (5) and (6). It proves (7) with $`\ln\gamma`$ in the denominator. The actual cube law, the derivation of (5) and (6) from protocols, the pair code and the limits are proved in prose.

Replay from this directory with the pinned sibling mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
file="$PWD/Sparse.lean"
root="$(git rev-parse --show-toplevel)"
packages="$root/../math/.lake/packages"
(cd "$root/lean" && LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file")
```

Run `python3 -B check.py` in this directory. The [exact replay](check.py) separates the following tests.

* On the two-dimensional cube with radius one and $`h=4,5,6`$, it enumerates all multisets of $h$ draws and weights each by its exact ordered multiplicity. It verifies the moment identity per support. The largest admissible values of $`\gamma`$ are $16$, $8$ and $8$, with $31$, $455$ and $12232$ admitted multisets respectively. In $12546$ of those admitted multisets, replacing the probability in (2) by the empirical miss rate fails for some support. Inequality (4) suffices. On four rows the replay also checks all $276$ minimum qualifying permutation cells on each admitted tuple.
* A second pass at $`\gamma=4/3`$ with five and six rows enforces cap four. There are $10428$ multisets requiring deletion. Empty slots, singleton slots and duplicates all occur. The cube cases together give $1604752$ checks of (4). Separately a star plus one leaf pair on fourteen rows meets (3) for the uniform pair law at $`\gamma=6`$. Trimming the center at cap twelve increases misses on $8191$ supports. All $`2^{14}`$ supports satisfy the power bound. These examples test the sampling lemma independently of the asymptotic parameters.
* At $m=128$, $`s=n^2`$ and $`h\ge n=2^{128^3}`$, rational estimates give $`Q_B/h\gt0.9755`$ and $`Q_P/h\lt0.6251`$. This is a gap above $0.3504h$. The [pinned parent replay](https://github.com/amcnamara/research-complexity/blob/2cf8e7afed11907534737dc813e78786ed2c3e37/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-cap/check.py) also passed, including the representative dependence and forced pair list tests.

**Decision.** Retain the separation as candidate evidence for the reuse obligation. Independent review should check the order of choosing supports, the effect of deleted rows on the full permutation cell and the common pair decoder. A distinct further test would require exactly $h$ distinct nonsingletons, with every batch size and every nonsingleton incidence equal to the same growing degree below the cap. The present argument allows irregular degrees, repetitions before deduplication and rows occurring only as singletons. No efficient construction or unrestricted computational lower bound follows.
