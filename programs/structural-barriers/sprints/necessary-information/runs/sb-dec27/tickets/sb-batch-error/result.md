# Public randomness and a whole batch of late choices

**Candidate for reuse.** Yes. For every integer cap $`s(h)\to\infty`$ and every sufficiently large $h$, the [same family as in sb-linear-batches](https://github.com/amcnamara/research-complexity/blob/0d8d6c9b51ad2d2a7eb083e44a423a5013a25ebd/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md) requires $`h-o(h)`$ report bits with public randomness and simultaneous success probability at least $2/3$. Its co-occurring pairs and singletons still cost $`h/2+o(h)`$ bits with exact deterministic answers. Both optima allow a fresh choice of the entire code. The family includes every singleton and exactly $h$ distinct nonsingletons. Their common size and every row's nonsingleton degree are $`D\to\infty`$ with $`D\le s(h)`$, and each pair occurs at most once.

The [proof](proof.md) gives a stronger distributional statement. Draw a uniform permutation word, a uniform nonsingleton and a uniform binary table independently, before the public tape. For any fixed $`\eta\in(0,1)`$ every code of report length $`q\le(1-\eta)h`$ has average whole-batch success tending to zero. The supplier can use all $h$ private bits and the tape, with no access to the table or request. The observer knows that message, tape, table and batch. The reader has the report, tape, batch and addressed entries. One draw must serve **every** row selected after the report. The proof even allows the reader the whole word. The trivial upper bound sends the table.

## What survives errors

The deterministic proof uses the union of possible table positions over a supplier cell. A successful word at one table can fail at another. Even on a single tape, applying the old union argument directly would count irrelevant words.

For each message and slot, draw two tables by sampling twice within a common report class, weighting the class by its size. A square of the success probability survives. A Hamming ball bounds the loss from near pairs. Fix a best far pair with equal reports for each message and slot, allowing a null choice. Label each permutation by its message and the slots where it succeeds on both chosen tables. The labels have at most $`4^h`$ values. They appear only in the proof.

On a flagged slot the chosen tables must agree everywhere that slot can reach in the refined cell. Each differing index is missed. Counting inverse permutation supports and averaging the logarithms of cell sizes charges the message and the entire flag set once. If $M(A)$ counts the nonsingletons disjoint from a nonempty row set $A$ and $`M(A)/h\le u+v\ln(h/|A|)`$ with $`u,v\ge0`$, the [finite bound](proof.md#a-finite-bound-from-missed-requests) for average simultaneous success $`\alpha`$ is

```math
\alpha^2\le 2^{q-h}\sum_{r=0}^{L-1}\binom hr+
\frac{h}{L}\bigl(u+v(1+2\ln 2)\bigr),
\qquad 1\le L\le h .
```

This criterion uses only a bound on missed requests. Regularity and the pair code enter through the [specific construction](https://github.com/amcnamara/research-complexity/blob/0d8d6c9b51ad2d2a7eb083e44a423a5013a25ebd/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md#charge-the-full-supplier-budget). Its equation (7) holds for every support after the switches and completion. With $m$ maximal subject to $`n=2^{m^3}\le s(h)`$ and $`n^8\le h`$, the quantity in parentheses is $`O(1/m)`$. A fixed small ratio $L/h$ proves vanishing success. A ratio of order $1/m$ gives the [quantitative lower bound](proof.md#apply-the-regular-family) $`q\ge h-O(h\log m/m)`$ for success at least $2/3$.

For a single row fixed before the draw, [sampling table bits and guessing](proof.md#why-one-fixed-row-is-different) costs only $`\lceil h/3\rceil`$ bits on **any** family at this error. The [pointwise table tradeoff of sb-chain](https://github.com/amcnamara/research-complexity/blob/0d8d6c9b51ad2d2a7eb083e44a423a5013a25ebd/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-chain/tradeoff.md) also scores one specified answer. Its success guarantee leaves the joint event open. The distinction matters because the row witnessing a disagreement can depend on both the disputed index and the permutation.

## Comparison with random access codes

* Ben-Aroya, Regev and de Wolf, [v2, 14 August 2008, Definition 1](https://arxiv.org/pdf/0705.3806v2#page=10) ([FOCS](https://doi.org/10.1109/FOCS.2008.45)), encode a string before a uniformly sampled subset is requested. Success tests the entire selected substring. Wullschleger, [v2, 15 July 2011, Corollary 2](https://arxiv.org/pdf/1012.2291v2#page=3) ([published version](https://doi.org/10.1007/978-3-642-54429-3_11)), gives $`2^{-\Omega(k)}`$ success for a uniform $k$-subset at any fixed storage rate below one, even with quantum storage. [Section 6](https://arxiv.org/pdf/1012.2291v2#page=10) asks about other sampling strategies.
* Dupuis, Fawzi and Wehner, [v3, 15 June 2015, Theorem 6](https://arxiv.org/pdf/1305.1316v3#page=14) and [the random access application](https://arxiv.org/pdf/1305.1316v3#page=16) ([journal](https://doi.org/10.1109/TIT.2014.2371464)), bound collision probabilities for sampling a uniform subset. Collision estimates and the conversion to guessing bounds are established techniques.
* Suruga, [v1, 13 September 2026, Corollary 5.1](https://arxiv.org/pdf/2609.14658v1#page=23), gives exponential decay below the one-way threshold for parallel copies of a fixed finite total relation satisfying Condition (C.I), including classical public coins. Here there is one shared table and the supplier can describe the correlated request positions to the encoder through a private message. The inputs do not have the stated product form over copies.

The obstacle to directly using uniform sampling is conditional dependence. Before revealing the supplier message, a permutation sends a fixed batch to a uniform subset. The encoder can change its table code with **both** the message and slot. For instance, the supplier can flag membership in the lower half of the alphabet at every row. Conditional on all flags in the batch being low, the requested table positions all lie in that half. The finite bound above controls the average over these conditional laws for arbitrary supplier maps. It gives a classical criterion for this structured setting. General min-entropy sampling and exponential decay in $D$ remain outside the claim.

The 27 December 2026 comparison used the shared program and historical indexes, semantic and full-text paper search, scholarly metadata and primary texts. Search terms included whole-subset recovery, random access codes, min-entropy sampling, strong converses and one-way communication. The shared queue indexed the four preprints. Reference and citation searches covered preprint and available publication identifiers. The local snapshot included arXiv through 25 December and S2AG CS v2 of 10 November with CS endpoints and citing years from 2020. Reference coverage was incomplete and historical vectors were stale. Locators refer to the linked preprints. The correspondence to final editions was not checked throughout. Priority remains open.

## Verification and limits

[BatchError.lean](BatchError.lean) passed Lean 4.19.0 with sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The nine `#print axioms` reports list only `propext`, `Classical.choice` and `Quot.sound`. Replay from this directory.

```sh
file="$PWD/BatchError.lean"
root="$(git rev-parse --show-toplevel)"
packages="$root/../math/.lake/packages"
(cd "$root/lean" && LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file")
```

* `select_pairs` sums the per-class squared-success estimate with a common tangent at the global success probability. This proves (5) directly and permits unused report names.
* `label_bound` combines the inverse tuple count, the disjointness condition for each flagged slot and the mean logarithm bound, including the factorial estimate. It allows empty label classes.
* `converse` proves (3) at a fixed tape with the report-to-table cardinality ratio and a supplied ball bound. It assumes an injective inverse tuple representation of $`h!`$ words, a private alphabet of size $`2^h`$ after padding, the missed-slot hypothesis, uniform finite averaging and an answer function correct on every requested index of a successful input. The binary table instantiation, Hamming ball estimate, tape averaging, parent construction and asymptotics remain hand arguments. This is author verification. Independent review is pending.

Run `python3 -B check.py` for the [exact replay](check.py).

1. Enumerating binary report maps up to relabeling and arbitrary success masks for two words on four tables and one word on eight tables gives $102400$ distance tests. A report split into classes of seven always-successful tables and one failure shows why sampling report names uniformly would fail. It gives joint success $1/2$ below $`(7/8)^2`$.
2. Use the seven triples of the Fano plane. For each of two supplier maps, two tapes, all $5040$ permutations, seven slots and $128$ tables, the observer gives a three-bit projection. One map is constant and the other sends a group flag per entry. The reader can infer the projection from the requested entries. Average simultaneous success is $12/35$ and $13/28$ respectively. At $L=2$ the original supports fail on all $10080$ flagged word-slot pairs per tape for the constant map and $12096$ of $17136$ for the informative one. The refined supports pass at every tested distance. Each example tests the proof mechanism at small size.
3. Sampling three out of seven positions publicly succeeds with probability $5/7$ on one fixed index and $12/35$ on all three distinct indices. For an arithmetic check of the large-size separation take $m=8192$, $`s=n=2^{m^3}`$ and $`h\ge n^8`$. Rational bounds on (10) and on the parent pair cap yield $`Q_B^{\mathrm{pub}}/h\gt0.9609`$ and $`Q_P^{\mathrm{det}}/h\lt0.5033`$. The replay uses symbolic sizes for that calculation.

**Decision.** Retain the simultaneous-error extension for independent review. Check selection of a common pair for every message and slot, weighting of the refined cells and the parent miss estimate on arbitrary supports. A distinct next test would allow one wrong row in a successful batch of growing size. A different row could then hide a disputed index on each word, breaking the disjointness step in (6). The bound here concerns a prescribed information flow. It gives no lower bound for unrestricted computation.
