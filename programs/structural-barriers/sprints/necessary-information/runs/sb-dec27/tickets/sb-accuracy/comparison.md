# Fixed copies and a growing reader message

**Decision for redesign, 27 December 2026 UTC.** Retain the four-address example for pointwise error $1/3$. At that error a two-address example cannot separate these costs. The [cost law](accuracy.md) resolves the fixed-hint transition at all positive biases for fixed $k$. The [request analysis](requests.md) shows how to erase the gap with just one earlier bit at four addresses. The proofs are candidates. Independent review and literature priority remain open.

## What the two elimination lemmas give

Take the reader as Alice, with $m$ addresses. Bob has a table, an index into the tuple and copies of the preceding addresses. For base function $`f(i,V)=V_i`$ the task is membership at the selected address. Compare public coins, worst-case input error and Alice speaking first. If both parties must learn the output, Alice can append the answer in one final bit. This does not improve either loss below.

* Miltersen, Nisan, Safra and Wigderson, [JCSS 57 (1998), 37–49](https://doi.org/10.1006/jcss.1998.1577), [journal manuscript, Section 4.1, Lemma 13](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/MILTERSEN/JOURNAL/final.pdf#page=13). For target error $0\lt\epsilon\lt1/2$ the displayed sufficient conditions are input error $`\eta\le\epsilon^2/(100\ln(8/\epsilon))`$ and $`m\ge20(a\ln2+\ln5)/\epsilon`$. Here $a$ caps each Alice message. Their conclusion on the base function starts Bob, drops one message and keeps both per-message caps. Even with tiny input error the copy condition fails at $m=k$ fixed and $`a=n=\log_2 h`$ growing.
* Sen and Venkatesh, [JCSS 74 (2008), 364–385](https://doi.org/10.1016/j.jcss.2007.06.016), [Section 4.1, Lemma 4, p. 378](https://webhome.cs.uvic.ca/~srinivas/papers/sen.pdf#page=15), also [the 2003 preprint, Lemma 4](https://arxiv.org/pdf/cs/0309033#page=17). The classical lemma turns error strictly below $\eta$ into error strictly below $`\eta+\frac12\sqrt{2a\ln2/m}`$, removing the opening message of length $a$ and preserving the remaining lengths. The additive term alone exceeds $1/2$ eventually at $a=n,m=k$. Thus neither statement directly forces the cost near an accuracy threshold here.

In the assigned instance the index is a function of the table and Bob receives no address prefix. There is a simple embedding in the direction needed to apply those lemmas. For $h\gt\ell$ reserve one position in each parity group. Encode an arbitrary $h-\ell$ bit table on the remaining positions and have Bob fill the reserved bits to realize his arbitrary index. Alice relabels each address by its unreserved position. Bob can ignore the supplied prefix. Every input to this smaller indexed problem maps to a legal input before the coins. The message caps and pointwise error are unchanged, so the parameter losses above persist even after the embedding.

## The same cost with the prefix supplied

In fact (1) holds for the full indexed membership task just described on $h$ positions, with a free prefix for Bob, the same $k,n,\rho$ and Alice outputting. It also holds if Bob sees this prefix in the parity version. The upper bound ignores it. For the lower bound, use independent uniform addresses and table, with an independent uniform selector in the full indexed task. In the parity version retain the original selector. In both cases fix an average-good seed.

For a fixed hint $m$, selector $c$ and prefix $p$ before $c$, define $g(m,c,p,i)$ as the best bias for bit $V_i$ under the corresponding table law. The entropy calculation (3) holds separately for every prefix. In the full indexed task it even gives $E=2(\ln2)q$ because the table is uniform given the index. Use defaults for unavailable hint and prefix combinations. The reader knows the whole tuple, so the same argument as (2) bounds its average bias by these scores.

Sum over all hints before averaging the product of squares, as in (5). At fixed hint, take the largest $c$ of the selected positions $T$. Conditional on all addresses before $c$, all earlier factors are fixed, and $Z_c$ is still uniform. Its factor averages to at most $E/h$. Remove that factor and repeat in reverse order. In particular

```math
\mathbb E_Z\prod_{c\in T}g(m,c,Z_{\lt c},Z_c)^2\le(E/h)^{|T|}.
\qquad (11)
```

There are at most $h$ hints. This proves the same upper bound on the second moment in (5), so (4) and (6) finish the converse. It would be invalid to perform these successive uniform averages **inside** the chosen hint cell. This comparison establishes a special case with membership as base function. It supplies no general round elimination lemma.

[Prefix.lean](Prefix.lean) checks the replacement for (5), including the sum over arbitrary joint hints. In `TableThreshold.jointPrefix` the score at a position is unchanged by changing any later address. The cost premise bounds the sum of its squares under replacements of its own address. The proof swaps one coordinate with an extra uniform address and inducts on the greatest position. The reported axioms are `propext`, `Classical.choice` and `Quot.sound`. Run the [Lean replay](accuracy.md#formal-boundary) with `Prefix.lean` in place of `Threshold.lean`. Connecting the information bound with these finite inequalities and applying them to the protocols remains a hand argument.

## Overlap and search scope

* [The exact order calculation](https://github.com/amcnamara/research-complexity/blob/4d3c05be3b3055a801534dd30cd2d3073de72649/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-order/order.md) gives the parity choice and exact two-address optimum with further variants. [The earlier table converse](https://github.com/amcnamara/research-complexity/blob/eae10f8adb525e4a6c5db91cc6b6092ec32c4153/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-chain/tradeoff.md) already concentrates service on selected rows and charges squared biases. It uses an external row, a supplier message and a reader knowing one selected symbol. Here the entire reader tuple enters the hint. Products of biases across distinct positions detect the finite number of copies even when the total bias barely exceeds an integer.
* [Ambainis, Leung, Mančinska and Ozols, v3, Lemma 1 and Theorem 2](https://arxiv.org/pdf/0810.2937v3#page=8) give input randomization and classical one-bit majority optimality under the uniform law. The upper bound uses masked majority in small groups. [Laplante, Lerays and Roland, v2, Theorem 3](https://arxiv.org/pdf/1203.4155v2#page=8) recall the earlier transcript-guessing bound with aborts. In (10) the reader still sends its bits, a mismatch costs a flag and a fair guess, and the final observer bit need never be guessed.
* The shared program index, history and public sources were searched for round elimination, asymmetric communication, random access codes, membership and predecessor search. The all-source semantic pass had stale vectors on the local and DOI shards. In the local S2AG CS snapshot of 10 November 2026, the two journal DOI searches missed. The conference record `10.1145/225058.225093` returned 69 citing records, `cs/0309033` returned 23 and `0810.2937` returned 67. These are discovery counts, restricted to CS citations from 2020 onward. The arXiv metadata updates ran through 25 December. Direct checks used the linked sources above. This limited search cannot establish novelty.

## Exact replay

From the repository root run

```sh
python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-accuracy/replay.py
```

[The script](replay.py) enumerates the legal tuples, tables, orders, weak-block masks and fair guesses in nine small fixed-hint settings. It decodes from the packed messages. At $h=4$ the following are ranges over **all** inputs for the specified protocols, including repeats. These are achieved costs.

| Positions $k$ | Target $k\rho$ | Observer bits | Minimum success | Maximum success |
|---|---|---|---|---|
| $2$ | $1$ | $1$ | $3/4$ | $3/4$ |
| $4$ | $1$ | $1$ | $5/8$ | $5/8$ |
| $4$ | $2$ | $4$ | $3/4$ | $3/4$ |
| $4$ | $4/3$ | $4$ | $11/16$ | $3/4$ |
| $4$ | $9/4$ | $4$ | $51/64$ | $51/64$ |

The other four checks cover exact recovery at $h=4$ and singleton parity groups at $h=1,2$. The separate early-request replay at $k=h=4$ checks all $4096$ inputs. Success is $3/4$ directly and $5/8$ after the guessed request in (10). The integer layout test chooses the largest $a$ with $ja\le n$ and $`\delta^2 2^{(j+1)a}\le h`$, equivalent to the floor in (7). It checks 1,929 choices through $n=256$, including powers on both sides of the crossover.

For a converse test at $h=8,k=4$, fix each reply to the majority of three table bits at offsets $0,1,4$ from $m+3c$ modulo eight. Enumerate each selector fiber and optimize a prediction separately for every address and reply. For every tuple, choose the hint maximizing the sum of these biases, breaking ties by smallest hint. Each of the eight resulting cells is strictly smaller than the product of its projections. The maximum sum of squared biases per hint and label is $3/4$. The mean total selected score is $93/64$. The test verifies (5) for every nonempty subset and (6) at each degree by integer arithmetic. The granted selector makes these scores an upper bound on decoding performance. This check tests one correlated encoding. The general claim rests on the proof.

**Remaining decision.** Keep the bounded-error example for fixed order. A distinct test would allow a charged supplier message before the request. Then the observer may know information about the tuple when it designs its request, and a fixed reader hint can combine with that information. Any transfer needs an explicit bound at the same supplier budget. This work gives no such bound, no table-probe lower bound and no class consequence.
