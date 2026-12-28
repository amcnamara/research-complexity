# Counting transcripts on one side

I worked out the guard, positive ordering and scale test before opening the parent proof. I had seen the [earlier uniform construction](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md) and, after freezing, the [sparse restriction argument](https://github.com/amcnamara/research-complexity/blob/53e7db1fea5edd5fec5b746cde5c08e577ae34df/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-193342-restrictions.md). Here I specialize the count to the projected product in the assigned proof. The earlier uniform argument uses NOT outputs and the opposite order.

## A guard for all later branches

Let $p$ be the word of $k$ actual NOT **inputs** in topological order, read as a binary integer with the first bit most significant. It is weakly increasing in the ports. At the first unequal bit all previous NOT outputs agree and that bit is computed by positive gates with those previous outputs fixed.

Guess an input word $a$ and substitute its complements for **all** uses of the corresponding NOT outputs. Start with the output of the cut circuit. Walk backwards through the NOTs. At a guessed zero OR the current tail with the cut producer. At a guessed one AND it with the cut producer. On a matching bit with all predecessors matched, the guard passes the tail. At the first discrepancy the actual input is still computed correctly and forces the comparison result regardless of every later reading. Thus the guard returns one above $a$, zero below, and the actual output at equality. It costs at most $`(s-k)+k=s`$ binary gates including the cut computation. A producer used directly or several times is still shared. The final output may itself be a complemented wire.

## A descending sequence

Suppose one positive wire substitution realizes a conjunction of $m$ independent copies of a function $f$, mapping every yes into the upper closure and every no into the lower closure. For each copy use positive words $R$ including the maximum word and negative words $D$. Assume there is no monotone binary separator of $R$ from $D$ of size at most $s$. Write $`a_0`$ for the transcript at all ones. Vary one fresh block at a time, keeping earlier choices in $R$ and all future blocks at ones. At step $i$ write $`a_i`$ for the minimum transcript on $R$ and $`b_i`$ for the maximum on $D$ with this exterior. Save a minimizing positive for the next step. On each step

```math
 a_i \lt b_i \le a_{i-1}.
```

The first inequality follows because otherwise the guard at $`a_i`$ separates, even if a negative leaves the guessed prefix early. The second follows by monotonicity because the current block was at its maximum. This also gives $`b_l\le a_i`$ whenever $`l\gt i`$. The conjunction on the entire product lets us keep using exactly the same positive substitution and saved exterior, without guessing consistent negative prefixes.

If the $`m+1`$ positive transcripts including $`a_0`$ use at most $B$ prefixes of length $j$, then

```math
 (m+1)2^j\le B2^k .
```

Indeed the prefix and the remainder modulo $`2^{k-j}`$ determine the entire integer. [Slices.lean](Slices.lean) checks this counting implication as `capacity`. Instantiate it with $`m+1`$ indices and a dummy $`b_0=a_0+1`$, since only later upper bounds are used. The theorem `guarded` checks the comparison allowing arbitrary readings after the first discrepancy. Deriving its consistency premise from the DAG, sizing, monotonicity and attainment are by hand.

One common positive prefix on $`m\ge cP/\ell^H`$ such steps suffices, since $`j=\lceil H\log_2\ell\rceil`$ gives $`2^j\ge\ell^H`$. Losing another factor of $`\ell`$ at this scale would cost $`\log_2\ell`$ in the estimate. The existence of a large product with this prefix is a separate question.

## Controls from the frozen test

[exercise.py](exercise.py) uses OR, AND, tribes and balanced addressing, with a second NOT reusing both polarities from the first producer. All 8,192 guessed comparisons agree, including 4,136 where some cut producer is unreliable. The monotonicity test uses every cube edge. At 45 nonempty dyadic scales it checks the ceiling and floor losses with integer arithmetic.

I also tried holding an exterior fixed in the original two-address problem. On the complete graph of order five, the program checks all 512 pairs of internal addresses and tables for a triangle, with fixed crossing addresses and **common** crossing tables. It finds exactly the active violations. Clearing all ports at a discarded vertex destroys every positive, as checked on all 1,024 edge assignments. A single neutral row and the saturated word can agree on a port where a different coherent row disagrees. Even vanishing sensitivity to each single change can miss a joint change, as three-bit majority demonstrates. These controls explain why I required a genuine simultaneous promise map. The projected-product argument above needs no general exterior clamp theorem.
