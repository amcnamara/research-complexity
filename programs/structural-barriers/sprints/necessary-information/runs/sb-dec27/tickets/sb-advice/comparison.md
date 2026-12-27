# Which restrictions account for the advice threshold?

**Decision for redesign, 27 December 2026 UTC.** The [joint-advice bound](advice.md) gives a growing advantage for asking early at every fixed $`\lambda\lt1/3`$. At and above $1/3$ the fixed-hint cost stays bounded. Requiring the same number of private prefix bits in each row would instead predict a threshold of one. The difference comes from how much information the observer can use on a particular row. Both the main argument and the comparisons below allow arbitrary computation.

## Equal budgets per row

For this benchmark suppose the observer can use the supplier message on row $u$ only through a string of $`r=\lfloor p/t\rfloor`$ bits. The string may depend arbitrarily on the supplier message, row and coins, and is chosen without the table or the hint. This includes packing a fixed $r$-bit description for each row. There is no restriction on how the hint depends on its input row. Then the minimum reply length is

```math
\Theta\!\left(\max\{1,\sqrt h\,2^{-r/2}\}\right).
\qquad (8)
```

For sufficiency use the marked-row code in [the construction](advice.md#construction-without-disclosing-advice-to-the-reader) on **every** row, with $`\min\{n,r\}`$ private bits per row. The supplier sends at most $p$ bits before padding. Success is $3/4$.

For necessity, fix an average-good seed as in (3). Abbreviate the four scores at the actual private string and hint as $`y_0,\ldots,y_3`$. At fixed $u$ there are at most $`2^r h`$ choices of this pair. For distinct positions $c,d$, sum the nonnegative squared products over the possible pairs before using uniform independent addresses in that row. By (4),

```math
\mathbb E_X(y_c y_d)^2\le 2^r h(B/h)^2 .
\qquad (9)
```

This is uniform in $u$ and the private string need not be a function of just this row. For four numbers in $[0,1]$ their sum is at most one plus the sum of their six pair products. Indeed the count $N$ in independent Bernoulli trials of those means satisfies $`N\le1+\binom N2`$. Take expectations. Now (3), (9) and Cauchy–Schwarz give $`1/3\le6B\sqrt{2^r/h}`$. Since $B=6q$, this gives $`q\ge\sqrt h\,2^{-r/2}/108`$. At $`p=\lfloor\lambda nt\rfloor`$ the exponent in (8) is $`(1-\lambda)/2`$ on $[0,1]$. Charging only an *average* advice length per row would not justify the count in (9).

## What each party can know

**More reader information.** The lower bound (1) survives giving the reader the whole array and the advice, including when choosing the hint. For each fixed advice, row and tuple choose an $n$-bit hint maximizing the score sum over the four positions. At a fixed full input except for the table the protocol uses a single hint. Its sum of optimal prediction biases cannot exceed this maximum, since all other rows are fixed when evaluating that decoder over the uniform selector fiber. Replacing its hint by this maximizing row function preserves (3) as an inequality. The remaining proof is unchanged. This is only an envelope for the converse. The actual upper bound uses neither privilege.

**More supplier information.** Giving the supplier the table before sending advice means the table need no longer be uniform in its selector fiber at fixed advice. The scores in (4) under that uniform law need no longer bound the actual mean in (3). In fact $`p=\lceil t/9\rceil`$ and $q=1$ now suffice without seeing the row. Mark $p$ rows by a uniform public cyclic shift. Supply the correct answer bit for every marked row. On every row the reader sends the address of one uniform public position. The observer echoes the supplied answer on a marked row and serves just that one position with fair fallback elsewhere. The served probability is $`1/4+3p/(4t)\ge1/3`$. This gives pointwise success at least $2/3$. At the same $p$ the original task still costs order $\sqrt h$. No optimality claim is needed for the modified task.

## Primary comparisons

* [Chattopadhyay, Edmonds, Ellen and Pitassi, SODA 2012, Section 5.2, Theorem 5.3](https://www.cs.toronto.edu/~toni/Papers/advice.pdf#page=8) and the [SIAM J. Comput. 2016 paper](https://doi.org/10.1137/15M1031862), [authors’ journal manuscript, Section 4.2, Theorems 13 and 14](https://www.cs.toronto.edu/~toni/Papers/advice-journal.pdf#page=12), study private advice and selection. In their restricted protocol the adviser has both the array and the other input. The recipient sends a message independent of the selected row before the array holder responds. The recipient outputs. The journal bounds concern disjointness and inner product and include randomized regimes. Here a table-blind adviser sends to the table holder, the reader sends the row-dependent hint first and the reader outputs. Even changing the adviser alone gives the cheap construction above.
* [Ko and Weinstein, FOCS 2020, Section 1.1 and Theorem 1.3](https://ieee-focs.org/FOCS-2020-Papers/pdfs/FOCS2020-SFPLmbQgSLgOwZlanGgzq/962100a752/962100a752.pdf#page=3), [arXiv v1, Theorem 3.10](https://arxiv.org/pdf/1910.13543v1#page=10), permit an opening message from the array and row, and private advice from a party with both the array and the other input. Their disjointness lower bound concerns total subsequent communication for superlinear copy count in universe size and sublinear advice in copy count. Our row count equals the table length, the critical advice here is order $t\log t$, and the directional caps matter. [Ko, v3, Protocol 1](https://arxiv.org/pdf/2610.10904v3#page=9) also uses an adviser seeing both inputs. In that disjointness game the table-side message precedes the query, which is then revealed to the other side only. Bob may return failure. These hypotheses do not give (1).
* The [previous four-copy comparison](https://github.com/amcnamara/research-complexity/blob/1ff0ac4327f1eb83042dcfba4f56650a7e9b5282/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-accuracy/comparison.md) concerns a single tuple. Here a different reduction tests elimination of the supplier message across **rows**. Use base function $`f(z,V)=V_{z_{c(V)}}`$. Alice knows all $t$ rows and sends the $p$ advice bits. Bob ignores the allowed prefix of earlier rows, sends the $n$-bit row number, receives the $n$-bit hint and sends the reply. Alice can produce the output and append it if both parties need it. This realizes the indexed lift with the same public-coin error.
* In that reduction, [Miltersen et al., JCSS 1998, journal manuscript Lemma 13](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/MILTERSEN/JOURNAL/final.pdf#page=13) require $`t\ge20(a\ln2+\ln5)/\epsilon`$ at target error $\epsilon$, where $a\ge p$ caps Alice’s messages, as well as starting error at most $`\epsilon^2/(100\ln(8/\epsilon))`$. [Sen and Venkatesh, JCSS 2008, Lemma 4](https://webhome.cs.uvic.ca/~srinivas/papers/sen.pdf#page=15) add $`\frac12\sqrt{2p\ln2/t}`$ to a strict upper bound on starting error. Neither gives meaningful elimination for fixed positive $\lambda$ as $n$ grows. Moreover the stated conclusions allow Bob to start the base problem with a message conveying the selector. The original row-number message conveyed no such information.
* [Braverman and Ko, APPROX/RANDOM 2018, Theorem 10](https://drops.dagstuhl.de/storage/00lipics/lipics-vol116-approx-random2018/LIPIcs.APPROX-RANDOM.2018.6/LIPIcs.APPROX-RANDOM.2018.6.pdf#page=6) analyze an OR over many instances sharing one input. A requested row and one joint description supplied before that request are different operations. [The exact two-address result](https://github.com/amcnamara/research-complexity/blob/f54a0b4c57a232bb18f836f266e592ab3b928c1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-order/order.md) prices a supplier and later turns on a deterministic grid. Its largest-cell argument requires exactness. The [public-coin row result](https://github.com/amcnamara/research-complexity/blob/eae10f8adb525e4a6c5db91cc6b6092ec32c4153/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-chain/tradeoff.md) already gives the coefficient three on a different task with a single address and no hint. Combining these costs here needs the joint moment argument.

**Search coverage.** The shared program index, history and public searches used random access codes, round elimination, asymmetric communication, membership, private advice and the multiphase problem. The all-source semantic pass had stale local and DOI vectors. A broad membership search was incomplete and the title-only retry found no exact title match. In the local S2AG CS snapshot of 10 November 2026 the two advice papers returned eight and three citing records, Ko–Weinstein seven and the two Ko preprints two and zero. Their arXiv identifiers are `2603.25914` and `2610.10904`. The two journal DOI lookups for round elimination missed, while `10.1145/225058.225093` and `cs/0309033` returned 69 and 23 citing records. Those counts cover CS citations from 2020 onward. The arXiv metadata updates ran through 25 December. I used primary statements for the comparisons. Search, independent verification and priority remain separate. No novelty or class consequence is claimed.

## Reproduction

From the repository root run [the standard-library replay](replay.py) with assertions enabled.

```sh
python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-advice/replay.py
```

At $h=t=4$ the script tests all $16{,}384$ choices of row number, selected tuple and table, for each of nine budgets and both allocations, including all 32 combinations of shifts and fallback. The other rows affect only advice slots ignored by the reply function. A separate packing test exhausts all $`4^4`$ possible columns of second addresses at each shift. The reader functions have no advice argument.

| Supplier bits $p$ | Selected rows, reply bits | Equal allocation, reply bits |
|---|---|---|
| $0,1$ | $3$ | $3$ |
| $2,3$ | $2$ | $3$ |
| $4,5,6,7$ | $1$ | $2$ |
| $8$ | $1$ | $1$ |

The achieved success is $11/16$ for selected rows and $3/4$ for equal allocation on every input in that test. These are protocol costs. The replay also checks 744 larger cases at $h=8,16,32,128$, including repeated addresses and all selector values, and 4,547 integer layouts through $n=256$ around changes of prefix length and the threshold.

### A joint message that couples rows

To test (7) use $h=t=8$ and one advice bit $a$. The hint is the first address $`z_0`$. For selector zero return its bit. For each other selector return the bit at $`z_0+a`$ modulo eight. The reader echoes the bit. In every selector fiber any two distinct table bits are independent fair bits, which the script verifies by enumeration. Thus at fixed $a$ the row excess in (3) counts the last three entries that equal $`z_0+a`$ modulo eight.

Let $`T_0,T_1`$ be the total excesses across rows. Send the bit with greater total, breaking ties toward zero. Put $P=(0,0,0,0)$, $Q=(0,1,1,1)$ and $R=(0,2,2,2)$. With six trailing $R$ rows, both $(P,Q)$ and $(Q,P)$ choose zero while $(Q,Q)$ chooses one. The zero cell therefore fails to factor. The uniform-array counts follow by convolving the two-score histogram of a single row eight times, covering $`2^{96}`$ arrays exactly. With $L=8$ the measured ratio is

```math
\frac{\mathbb E\,8^{\max(T_0,T_1)}}{(15/8)^{24}}\approx1.99946049\lt 2.
\qquad (10)
```

The denominator is the moment of either fixed choice since it counts matches in 24 independent trials of probability $1/8$. The numerator checks the sum over advice in (7) against the true fixed-choice moments. This example has uniform mean success about $0.68690$. It fails pointwise on all $R$ rows with only table bit two set. The selector is two and the reply is zero. This is a stress test of the converse alone.

**Boundary for a further decision.** The agreed timing is essential. Revealing just the selector to the supplier would allow a different advice message for each label in (3). A sharp cost for that intermediate model would distinguish ignorance of the selector from ignorance of the other table bits. No such cost is assumed here. The [formal check](advice.md#formal-coverage-and-dependencies) covers the finite score bound in the main proof. The benchmark and model changes in this note are hand proofs. These statements have no independent review and give no bound for unrestricted implementations.
