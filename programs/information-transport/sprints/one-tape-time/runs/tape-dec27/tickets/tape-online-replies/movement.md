# A delayed verdict with adaptive oracle access

ONLINE · Candidate theorem · [Record proof](visits.md) · [Factor estimate](factors.md)

## Movement theorem

Use the [machine and accounting](visits.md#computation) from the blank start. The bit required at halt on **every** input of $n$ pairs is [the dyadic-lag parity](factors.md#input-and-cuts). Draw the $`2n`$ bits independently and uniformly. Let $`\mathcal Q`$ be the event that every submitted word on the run has length at most $Q$. For each length through $Q$, every assignment of the query bit positions to two sides, and both possible replies, assume the matrix indicating that reply has factorization norm at most $`G\ge1`$. A constant predicate causes no difficulty. The oracle can be arbitrary subject to these conditions.

For any fixed control and work alphabet and polynomial $Q,G$, through the single verdict,

```math
\Pr\!\left[\mathcal Q,\quad M\le a\,n^2/(\log_2 n)^{3/2}\right]
\le 2^{-\Omega(n/\sqrt{\log_2 n})}
\qquad (8)
```

for some fixed $`a\gt0`$, where $M$ counts unit work moves. No clock, reset, intermediate answer, bound on the number of local calls, or separate preparation budget is used. This is joint mass. Dividing by the probability of a rare cap event could destroy the estimate. With a global cap the same exponential exception holds conditioned on either verdict for large $n$, since the lag-one diagonal gives $`\mathrm{rank}(A)=n-1`$ and $`\Pr[F=1]=(1-2^{1-n})/2`$.

## Finite bound and price

Use the [records](visits.md#geometry-and-ordinary-fields), with $`T=wc`$, $`p=\lfloor\log_2 n\rfloor`$, $`r_*=n/(256\sqrt p)`$, $`H(d)=3(d+1)(20q)^d\binom{n+d}{d}`$ and $`B_Q=8(Q+1)^2`$. Write

```math
P=2(2T+2w+3)^4(T+1)^2 .
```

This covers up to four coordinates, verdict and move subtotals since every stored absolute position lies within $`T+w+1`$ of the starting head. For sufficiently large $n$ and all $`w\ge1,c\ge0`$ the probability of $`\mathcal Q`$ and $`M\le T`$ is bounded by

```math
P H(c)(B_Q G)^c\,2^{-r_*/2}
+ P(1+3wq)\,2^{3wg} H(2c)(B_Q G)^{2c+1}\,2^{-7n/64}.
\qquad (9)
```

**Proof.** A realized record is exactly the intersection in [(7)](visits.md#exact-form-of-a-class). Apply [(4)](factors.md#charging-true-answers) with the verdict as its constant prediction. Exactness makes the resulting absolute correlation equal to the mass of that whole record. The wide records have rank at least $`r_*`$ and at most $c$ handovers. Their number is at most $`P H(c) B_Q^c`$. Narrow records have rank at least $`7n/32`$, at most $`2c`$ crossings, the additional possible stop handover, and the indicated strip and head fields. There is at most one new named submission per handover. This proves (9) by summation. Different records can and do use different cuts.

**Variable prices.** On each record use the product of the actual reply indicator prices for the named submissions, each just once whatever the number of visits it spans. Predicates depending on one side alone have price at most one. More generally, if considering a collection of wide records with

```math
\sum_{i\ \mathrm{named}}\log_2\max(1,G_i)\le L_{\rm w},
```

one can replace the factor $`G^c`$ in the first term by $`2^{L_{\rm w}}`$. The analogous replacement for $`G^{2c+1}`$ uses $`2^{L_{\rm n}}`$ for narrow records. All these prices can use just the recorded lengths, partitions and polarities. It suffices to cover a subevent of interest by full records obeying these bounds, even if the subevent itself is not preserved under mixing.

## Choosing the thresholds

All remaining logarithms are binary. For explicit dependence put

```math
\mathcal L=\log(20e q B_Q G)+\log(p+2),\qquad
w=\left\lfloor\frac{n}{256g}\right\rfloor,\qquad
c=\left\lfloor\frac{2^{-13}n}{\sqrt p\,\mathcal L}\right\rfloor .
\qquad (10)
```

Suppose $`\mathcal L=o(n/\sqrt p)`$. Then $`c\to\infty`$ and $`n/c\le 2^{14}\sqrt p\,\mathcal L`$ eventually. Thus $`\log(1+n/c)\le 15+\frac12\log p+\log\mathcal L\le\mathcal L+\log(p+2)`$ eventually. The last inequality follows from $`\mathcal L\ge\log(p+2)`$ and $`\log\mathcal L=o(\mathcal L)`$. Using $`\binom{n+c}{c}\le(e(1+n/c))^c`$ gives

```math
\log H(c)+c\log(B_Q G)
\le O(\log n)+2c\mathcal L
\le O(\log n)+\frac{n}{4096\sqrt p}.
```

This leaves exponential decay against $`r_*/2=n/(512\sqrt p)`$. Also $`\log P=O(\log n)`$. The corresponding terms for $`2c`$ are $`o(n)`$, including the extra $`\log(B_QG)`$ at the prefix stop. The strip uses at most $`3n/256`$ bits against $`7n/64`$ of decay. This proves, outside a set of mass $`2^{-\Omega(n/\sqrt p)}`$, on capped runs,

```math
M\gt wc=\Omega_{q,g}\!\left(
\frac{n^2}{\sqrt p\,(\log(p+2)+\log(Q+1)+\log G)}
\right).
\qquad (11)
```

Polynomial bounds on length and price imply (8). For larger prices (9) still holds, but may be vacuous. The logarithmic dependence on the factorization norm comes from multiplying costs over submitted names. There is no term proportional to the number of calls finished within a visit.

## Signed prediction version

The same right side in (9) bounds

```math
\left|\mathbb E\,{\bf1}_{\mathcal Q}{\bf1}_{M\in J}(-1)^{F+Y}\right|
```

for any $`J\subseteq[0,T]`$ of integer counts and a deterministic prediction $Y$ with arbitrary error. A further restriction to one verdict is allowed. Indeed the canonical records are disjoint, the two subtotals determine membership in $J$, and each record carries one prediction. Sum (4) directly. This version gives no small upper bound on the **unsigned** mass of fast guesses.

It also holds in joint law for a fresh independent draw per step with almost sure halting. Use the [earlier coupling](../tape-online-mask/movement.md#fresh-coins-and-exact-fast-classes) at `1bf3bfb56edb6797f34d62b24c02155bc8231bd6`. Fix independent stacks of draws indexed by absolute departing work cell and phase, before or after consuming the first $k$ pairs. Include the advance reaching $k$ in the first phase. Each step uses the next draw in its stack, chosen before seeing that draw, hence each input has the intended law. For fixed stacks all finitely many inputs halt almost surely. In every record each stack is used by only one owner, including the strip after the stop. Thus both local uniqueness and pasting preserve the sequence of stack indices at every transition. Apply the disjoint signed bound and average over stacks. An externally indexed readable coin tape or hidden choices of certificates would require separate arguments.

For a global cap and success at least $`1-\epsilon`$, this implies $`\Pr[M\gt T]\ge1-2\epsilon-2^{-\Omega(n/\sqrt p)}`$ at (10), by bounding the contribution on the remaining paths by their mass. No error assumption is needed in the proof of the signed estimate.
