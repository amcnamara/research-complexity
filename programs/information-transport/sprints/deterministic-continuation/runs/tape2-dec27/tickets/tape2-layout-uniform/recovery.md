# Preserving the observed prefix across failures

**LAYOUT · candidate for [reuse](../../../../../../OBLIGATIONS.md).** There is a small lossless record even on the nearby negative inputs in [the tradeoff](https://github.com/amcnamara/research-complexity/blob/527111a8c28c08518b68944a2e1e7aeed3f5824b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/trade.md). It gives the underlying planted word and every changed position. It gives a sufficient positive test on full agreement. Disagreement leaves the actual decision open.

## A family of possible descriptions

Use binary logs and the [paired source](https://github.com/amcnamara/research-complexity/blob/527111a8c28c08518b68944a2e1e7aeed3f5824b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#source-and-sizes), writing $D$ for its $Z$. For fixed rational $`0\lt\mu\lt1/8`$ put

```math
\begin{aligned}
N&=2^n,\quad B=N/2,\quad F=0^B,\quad S=\lfloor N^\mu\rfloor,\quad L=\lceil\log S\rceil,\quad D=SL,\\[0pt]
j&=\lfloor(\log D)/2\rfloor-8,\quad Q=2^j,\quad m=n-1-j,\quad T=Q^2,\quad d=\lceil4/\mu\rceil.
\end{aligned}
```

All estimates are for sufficiently large $n$. Thus $`D/2^{18}\lt T\le D/2^{16}`$, $`n=O_\mu(j)`$ and $T$ divides $B$. A chunk consists of the $Q$ suffix positions $`(u,x)`$ with one common high word $`u\in\{0,1\}^m`$ and successive low words $`x\in\{0,1\}^j`$. A batch contains $Q$ consecutive chunks, aligned from the start of the suffix.

A model $a$ specifies a map $`f_a(u,x)=(x,L_{a,x}(u))`$ to $T$ seed cells. The second component is binary affine with $j$ outputs, locally computable together with its matrix in $`\mathrm{poly}_\mu(n)`$ steps. A word has bits $`s(f_a(u,x))`$ for an arbitrary binary seed $s$. Use a uniform list of $`O_\mu(Q\,\mathrm{poly}(n))`$ possible models. The paired source is included as follows.

* At fixed $x$, polynomial evaluation in the padded coefficients is binary linear. A fixed prefix bit or fixed padding can add an offset. Even if the choice of polynomial basis is unspecified, enumerate the $Q$ monic degree-$j$ binary moduli. One can allow reducible moduli too. Evaluation in the quotient ring still uses binary convolution and linear reduction. Only the actual field law will be used for a lower bound.
* Include consecutive $j$-bit coefficient groups with a padded end group, either end, either bit orientation and every coefficient order. Even allowing padding split across the two ends and both choices of including the fixed high address bit costs only $`\mathrm{poly}_\mu(n)`$ possibilities per modulus. The number of groups is bounded in terms of $`\mu`$ alone. Enumerate using short counters. This covers the [original polynomial basis convention](https://github.com/amcnamara/research-complexity/blob/433714846563795d56a6ec797a863a6516b18706/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-crossings.md#building-the-words) without requiring the varying low group to be the constant coefficient.
* Every word in the enlarged list, preceded by $F$, is YES. In fact even arbitrary fixed affine maps per slot cost $`O(Qnj+Qj)=o(S)`$ gates by computing their rows with XOR, then selecting by $x$. Use binary AND and OR, unary NOT, free inputs, sharing and output. To look up $s$, take $l$ the largest power of two at most $L/2$. Decode low and high index fields into $l$ and $T/l$ indicators by prefix sharing, precompute every subset OR of the low indicators with at most one gate per nonempty subset, and use one of these per high indicator. Mask and OR. The [reviewed cost](https://github.com/amcnamara/research-complexity/blob/5715da9d1367e615b5f11b021493d141dd735091/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-joint/review.md#source-and-parameters) is at most $`4T/l+2l+2^l+O(L)\le S/4096+o(S)`$. One more gate masks by the first address bit. Either free constants or two paid constants fit.

## One record, even after changing the model

Partition the suffix into units, either whole chunks or individual letters. At prefix boundaries between batches maintain the following record for a current model.

1. A list of at most $2k$ excluded units, with all their literal bits and indices.
2. At each seed cell, the set of letters required by the other positions so far. Each set is empty or a singleton. Keep the observed length and model description.

To recover any previous bit read its literal if excluded and otherwise read the unique demanded bit. An arbitrary default at unused cells completes a prediction. No prediction has been assumed true of the unread data.

Process a new batch by adding its demands, preserving both the old record and the raw batch until success. If still consistent, commit. In case of a conflict, look at the graph on units of the observed prefix for this model. Two units conflict if they have observations demanding opposite bits at the same cell. A single unit never does this internally because the cell includes $x$.

* Choose a conflicting pair outside the exclusions, and exclude both. Recompute the demands of the remaining observations. Repeat until consistent or until choosing pair $`k+1`$. Exclusions persist across batches while using that model. A conflict between a fresh position and an old one can require dropping **old** observations. Just retaining all old demands could lose a good model.
* On pair $`k+1`$ discard this model, advance to the next and start with no exclusions on the **entire** observed prefix. For the recomputations keep the pre-batch record and raw batch immutable. They can supply the bits of every newly excluded unit and of every old unit now reintroduced. Commit the new clean record only when it covers everything seen. Exhaustion leaves the same immutable input representation available.
* There are at most $`k+1`$ pair selections per model, including its final failed one. Indeed the selected edges form a matching. Any seed explaining the data outside $k$ units covers each such edge with one of those units. Thus no model with that guarantee can be discarded, even if tried only after earlier failures. This is the [usual matching bound for vertex cover](https://marcuetz.personalweb.utwente.nl/do/DO_Lecture11.pdf#page=4). The graph need never be materialized.

Try the following choices in order. On exhaustion of the first pass through the model list, use the retained input description to start the second list at the **current** batch, with the whole observed prefix included. No input head moves backward.

| Units | $k$ | Storage for the record and raw batch |
|---|---|---|
| Whole chunks | $`\lceil 33D/Q\rceil`$ | $`O(T+k(Q+n))=O(D)`$ cells |
| Individual positions | $33D$ | $`O(T+kn)=O(nD)`$ cells |

The first list always suffices for the specified pairs. The [selected intervals](https://github.com/amcnamara/research-complexity/blob/527111a8c28c08518b68944a2e1e7aeed3f5824b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/trade.md#joint-patterns-and-the-same-negatives) are aligned unions of chunks of total length at most $33D$. The [exceptional choice](https://github.com/amcnamara/research-complexity/blob/527111a8c28c08518b68944a2e1e7aeed3f5824b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#combine-enough-changes-to-force-genuine-no) varies the first $33D$ suffix positions. If only a Hamming bound of $33D$ is known, the two lists suffice together. These conclusions include all planted positives with no changed units.

## Uniqueness at full length

Two **different words** from the union disagree on at least

```math
\Delta=2^{m-2j}=B/Q^3
```

different chunks. Fix one differing position. Holding $x$ fixed and preserving both cell indices imposes at most $2j$ binary affine equations on $u$, with a known solution. Every solution preserves the discrepancy. This also lower bounds bit distance. Since $`\Delta/D\to\infty`$, even the $`2\lceil 33D/Q\rceil Q`$ potential errors in a first-list record plus $33D$ true changes cannot mask a different word. The second list gives the same conclusion with $66D$ in place of the first term.

So on the prescribed pairs the prediction recovered after the last batch is exactly the original planted word, regardless of the order of trials and matches. Only the word is identified. A seed or basis need not be unique. Comparing that prediction against the retained exceptions identifies **all** changed positions, with a compact representation as an XOR mask per excluded unit. On arbitrary input, equality to the prediction plus a verified length suffices for a positive verdict. Even one flip can leave a YES by an address comparator and a single XOR in the available slack. An unequal word requires another decision rule.

[Cover.lean](Cover.lean) checks the matching bound, the equivalence of consistency and a completing seed, record reconstruction and uniqueness given a separation hypothesis. Use the naturals to name positions, units and cells, extending the word functions identically off the finite domain for the full-word statement. The axioms in Lean 4.19.0 are `propext` and `Quot.sound` for `recover`, with `Classical.choice` also for `matching_bound`, `completion` and `unique_word`. The rank estimate, source conventions, enumeration, time and circuit estimates are hand arguments. The [physical accounting](machine.md) handles the record changes on a single local tape.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-uniform
here="$PWD/$d"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true "$here/Cover.lean")
node graph/github_math.cjs "$d/recovery.md"
```
