# How many labels survive joint reading of every prefix?

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · [Full-array bound](bands.md) · [Opposite parity](Orders.lean) · [Finite tests](orders.py)

**Two restrictions.** The first concerns actual CLOCK answers with a specified direct use of the measurements. The second allows arbitrary joint encoding and decoding but requires robustness for independently chosen labels. They answer different questions. Neither is a lower bound on the time for deciding a given predicate.

Use [the pointwise premise and notation](windows.md#premise-and-coordinates) with $`q_\ell=\lfloor b\lfloor\log_2\ell\rfloor^\alpha\rfloor`$, $`0\lt\alpha\lt1`$, $`b\gt0`$ rational as there. For a dyadic $N$ let $`N\le r\lt 2N`$ and $`m=\lceil\log_2(r+1)\rceil`$. One common total bound $`2^{O(r+1)}`$ for using explicit batches permits only $`X\le2^{C N}`$ for a fixed $C$, since even writing their unary arguments costs $X$. Thus **all** calls of all these users see only bands through $`O_C(N)`$, by $`S(i)\ge i^p`$. This holds for different descriptions, any shared data lengths and arbitrary shifts to other affordable horizons.

## Direct votes on the complete instance

Consider the version with zero wide readings in [the normal form](bands.md#grouping-and-quantizing-what-remains). Make a direct observation by subtracting the short part and taking an upper-minus-lower difference (4) at any visible offset, or the mean on any nonempty collection of them. All these observations at a fixed $`(e,\ell)`$ are identical, including across horizons. Indeed at narrow widths all fitted jumps are placed at valid positions with both windows empty. At wide widths every residual observation is zero.

There are at most

```math
 N\,2^{\gamma q_N-\Omega(\sqrt{q_N})},\qquad
 \gamma=\mu/(3-\mu)
 \qquad (13)
```

distinct **slots** $`(e,\ell)`$ giving nonzero observations over this entire menu. This follows from (10) by summing the number of narrow bins. For $`\ell\le C' N`$, $`q_\ell\le q_N+O_C(1)`$ and $`\gamma q-c\sqrt q`$ increases eventually. Small bands add a bounded number. The same bound counts records in **bits** using (9), for either version, without restricting the observation to (4).

For a direct vote allow any selection or repetition of slots, even using shifted subtractions and adaptive reads. Require the following two properties on the joint transcript of the shell.

* A source label given only zero residual observations must receive zero. This includes ordinary direct copy votes and normalized differences with this property.
* A nonzero slot is read on behalf of at most $`2^{O(q_N)}`$ distinct source labels. This counts ultimate recipients, including through shared reads. A shared horizon or data length alone has no such cap. There is no restriction on the number of reads per recipient.

Then at most $`N2^{O(q_N)}`$ labels can receive one. This statement concerns the **one** transformed polynomial procedure at (2). It defeats a guarantee for every batch with that accuracy.

Suppose the eligible width $`w(m)`$ satisfies $`w(m)=\omega(m^\alpha)`$, with gap deadline exponent $`m+u(m)`$ and $`u(m)\ge0`$. Put $`d=\lfloor\min(w(m),m)\rfloor`$. For each $r$ the [waiting spellings](windows.md#counting-full-and-partial-spellings) alone supply $`2^{\mu d-O(\sqrt d)}`$ valid labels of width $d$, all promised one since $`2^m\ge r+1`$. Their count exceeds the bound above by an unbounded factor after summing over $r$. In fact a fraction tending to one of these labels is missed.

Even if duplicate behavior is collapsed, there are $`2^{\Omega(d)}`$ distinct easy **fractions** above the gap at each $r$. For $`h'=\lfloor d/2\rfloor`$ use the [known-first-symbol loader](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/capacity.md#charging-the-controller-and-the-continuation) to supply $`h'`$ bits on an input beginning with zero. Accept immediately on first bit one. After loading, reject exactly when the next $`h'+1`$ bits as an integer are less than $z$, one plus the stored integer. The fraction is $`1-z/2^{h'+2}\ge3/4`$. The literal cost $`h'/\lambda+o(h')`$ with $`\lambda\gt8/9`$ includes the fixed continuation and the initial test. The active computation is polynomial in $`d+1`$ on every branch, eventually below $`2^m`$. The successful load is unique and a failed proposal never accepts. These are different word predicates with the same promised bit. All are readily handled by a rule that recognizes the family.

For the time coordinate alone, if $`u(m)=\omega(m^\alpha)`$ any presentation requiring physical exponent at least $`m+u(m)-O(1)`$ is in (8) throughout the affordable bands for large $N$. Its deadline exceeds $`\ell`$, so there is no short contribution. All of those positions have zero predicted increments in the first normal form. The [fixed delayed waiter](bands.md#a-late-answer-at-a-fixed-small-table) shows how even whole mixed bins and their shifts can then reveal no positive residual, regardless of how many times the same label is repeated. A presentation lowering the physical time substantially or using some other predicate needs a separate analysis.

It is essential to distinguish the number of copies from the number of answers one may infer from a single copy. One certified answer could serve arbitrarily many known equal labels. An algorithm can also return one on the waiting family without any observation. No direct-vote restriction is inferred from a running time bound.

## A test with independent labels

Here is a stronger **observation** test for schemes allowing unrestricted sharing of information. Fix short positions and their actual answers, the index geometry, and any other public data independently of a binary message. Each message may assign **any** subset of the residual word positions to be positive, respecting the syntax and counting each position once. A position can depend on the entire message. A decoder sees prefix arrays with the error in (2) relative to these populations. It must recover the message for every assignment used by the encoding and every allowed error. Unknown truth is supplied only through those arrays. This is a finite worst-case test on possible populations, without a machine for evaluating the message bits. The actual complete sentence determines a single population. Its labels are not free parameters in this sense.

Give the decoder even all arrays for $`X\le 2^{CN}`$ at once. Fix the positive error constant and onset independently of the message, allowing the estimates perfect accuracy in any fixed initial segment. The maximum number of independent **bits** transmissible under this test, for fixed $`C\gt0`$, is

```math
 N\,2^{\gamma q_N-\Theta(\sqrt{q_N})}.
 \qquad (14)
```

The upper bound allows arbitrary joint dependence and unlimited decoding. The lower bound uses direct copies placed in several orders with joint decoding. All positions of the lower example are genuine positive word positions of arithmetic waiters before masking. The choice to show a selected subpopulation is the extra freedom in this test.

**Upper bound.** For every message choose the comparison records from [the fit construction](bands.md#grouping-and-quantizing-what-remains), using the version on valid indices. This is an existence argument using the specified population, so no procedure for (2) is needed. The proof of their error used only the capacity of syntactically allowed populations, displacement and rounding. Use $`q_\ell+\lceil\log_2(q_\ell+1)\rceil`$ in the construction if necessary. The extra logarithm is absorbed by the negative square-root term in (9). The geometric summation gains a factor tending to zero relative to (2), so these arrays meet any prescribed fixed positive coefficient eventually, uniformly in the message. For smaller horizons one can reveal the exact finite initial segment with constant additional bits. Use exact records of increments on the finitely many initial bands if consistency is desired.

All horizon outputs are now functions of the same records and public data. The field lengths are predetermined. Summing the bits as for (13) bounds the binary logarithm of the number of possible transcripts by (13), even if calls are adaptive. Two messages with the same records cannot both be recovered. Distinct horizon choices, re-reading the same arrays for different lengths and nonlinear postprocessing do not increase this count. This proof gives one compatible **whole sequence** per message, without treating estimates on separate windows as independent.


## Repeating labels in different orders

For $`M\ge2`$ binary labels use an even number $`B=2\lceil\log_2 M\rceil+4`$ of blocks, each a permutation of all $M$ labels. Observe cumulative counts before the first label and after each label, with an arbitrary common starting offset in each block. For two different inputs let $S$ be their nonempty disagreement set of size $s$. The difference of cumulative **label counts** starts at zero and changes by $`+1`$ or $`-1`$ at each of the $s$ marked positions. Its parity toggles there independent of the signs.

**Permutation lemma.** Orders exist such that for every nonempty $S$, at least $`B/2`$ blocks have at least $`M/4096`$ observation gaps of each parity among their $`M+1`$ gaps. Call such a block good for $S$.

In a uniformly chosen permutation the marked positions $`i_1\lt\cdots\lt i_s`$ are a uniform $s$-subset. The run lengths of the two alternating parities are

```math
 i_1,\quad i_2-i_1,\quad \ldots,\quad i_s-i_{s-1},\quad M+1-i_s .
```

They are a uniform positive composition of $`M+1`$ into $`s+1`$ parts by the inverse partial-sums map. Each parity takes $`h\ge s/2`$ of these parts, with $`h\le s`$. By exchangeability its total has the distribution of $`i_h`$. To be less than $`\eta M`$ for $`\eta=2^{-12}`$, some $h$ of the $s$ draws without replacement must all fall in the initial segment of length at most $`\eta M`$. For any specified draws this probability is at most $`\eta^h`$. Thus the chance a block fails for either parity is at most

```math
 2\cdot 2^s\eta^{s/2}=2^{1-5s}\le2^{-4s}.
```

With independent permutations the chance of at least $`B/2`$ failures is at most $`2^B 2^{-2sB}\le2^{-sB}`$. Summing over nonempty sets gives at most $`\sum_{s\ge1}(M2^{-B})^s\lt1`$. This proves the lemma. Enumerate lists of permutations and check every support to obtain a deterministic choice. No random data are used in recovery.

Suppose each positive copy adds the same amount $`A\gt0`$ to a prefix, with zero added by a negative copy. At each gap read $Q$ positions with that same current prefix after removing the public part. In a good block pair gaps of opposite parity injectively from the smaller class into the larger one. The two discrepancies at any such pair differ by an odd multiple of $A$, even allowing an arbitrary starting offset difference. Their absolute sum is at least $A$. Therefore the distance in total absolute error on these positions alone is at least

```math
 \frac{\eta}{2}\, B M Q A .
 \qquad (15)
```

[Orders.lean](Orders.lean) verifies parity of a signed sum, the one-pair bound and summation for disjoint partners. The change of order is useful. If two adjacent labels always stay together, exchanging a single one between them can change only one gap per block.

**Necessity at constant relative distance.** In fact order $`\log M`$ repetitions per label in the worst case are needed for constant distance divided by the total weight and by $A$ in this direct model. Consider any fixed ordered list of nonoverlapping direct copies with at most $L$ occurrences per label, no joint encoding, and any probability weights on cumulative observations. Require distance at least $`\delta A`$ for all distinct inputs, with $`0\lt\delta\le1`$ fixed. A copy may add its amount gradually through its own interval with a fixed nondecreasing profile from zero to one. By convexity each intermediate absolute discrepancy is bounded above by the corresponding interpolation of its two endpoint discrepancies. Redistribute its weight in these proportions to the endpoints. Thus it suffices to prove necessity for weighted gaps. This includes atoms and very unequal physical spacings. For blocks allowed arbitrary additive offsets one may in particular choose the offsets of the ordinary concatenated prefixes.

For a slot let its coordinate be the total weight of the gaps strictly before its increment. Moving an increment of size $A$ between coordinates $`x,y`$ costs $`A|x-y|`$ in the weighted absolute discrepancy. For $`L\ge1`$ put the coordinates into $`D=\lceil 2L/\delta\rceil`$ equal intervals, including the right endpoint in the last. Record the multiset of intervals occupied by the copies of each label. Two equal records let us pair the two singleton messages within intervals. By the triangle inequality their distance is at most $`AL/D\le\delta A/2`$. Hence all records must differ and

```math
 M\le {D+L\choose L}\le2^{D+L}.
```

For $`L=0`$ separation is impossible. The result is a maximum-copy bound, not a restriction on schemes with joint encodings. The distance normalization here is over the observed gaps. For the CLOCK application we must still compare their total measure and height to the error on the entire horizon.

## Realizing the lower bound of (14)

At a large band $`\ell`$ choose

```math
 k=\left\lfloor \frac{q_\ell}{3-\mu}-D_0\sqrt{q_\ell}\right\rfloor+O(1)
```

with a sufficiently large fixed $`D_0`$. Use the computable approximations of [the cutoff calculation](windows.md#sharp-cost-and-horizons). List the waiting spellings of width $k$ there, in index order. Their number is $`P=2^{\mu k-\Theta(\sqrt k)}`$. Take the largest $M$ with $`BM\le P`$ for the even $B$ above, using the first $BM$ distinct spellings. Then $`BM=\Theta(P)`$ and $`\log_2 M=\gamma q_\ell-\Theta(\sqrt{q_\ell})`$.

At all these bins use the **same** exponent $`a=\lceil\log_2\ell\rceil`$ or one more for parity, and the same length $`n'=(\ell-2k-a-2)/2`$. In each used slot include all $`A=2^{n'}`$ words at this term if the assigned label is one, and none otherwise. No other residual contributions are needed in this band. The selected positions are true waiting successes, outside the short part. The masks use one copy per permutation and label. In each block take the left windows of its $M$ bins and the right window of its final bin. These are $`M+1`$ disjoint windows of common length $Q$ from (4), disjoint also across blocks. After removing the public part, the inputs in (15) are exactly the observable constant values there. Earlier bands and blocks contribute at most one unknown additive offset per block.

At $`h=p\ell+h_0`$ the **entire** allowed absolute error is $`O(J^p W_\ell 2^{-q_\ell})`$. On dividing (15) by $`J^p W_\ell`$, the minimum separation is at least

```math
 \Omega(BM2^{-3k})\ \ge\ 2^{-(3-\mu)k-O(\sqrt k)} .
 \qquad (16)
```

The constants of the waiting count are independent of $`D_0`$. For sufficiently large $`D_0`$ the separation divided by $`2^{-q_\ell}`$ tends to infinity. Even if the entire budget falls on the chosen windows, the closest predicted message in total absolute discrepancy is eventually unique and correct. For each message minimize separately over the integer starting offset of each block from zero through $2J$, which covers the true earlier population. A wrong message cannot fit as well by (15) and the triangle inequality. This tolerates all starting counts without charging for unrelated observations.

For a fixed $`C\gt0`$ choose a positive interval of $`\Theta_C(N)`$ different bands $`\ell=\Theta_C(N)`$ with $`p\ell+h_0\le CN`$. They have $`q_\ell=q_N+O_C(1)`$ and may use independent messages. Earlier bands only affect the fitted offsets. This gives the lower bound in (14). The enumeration of permutation lists uses at most $`(M!)^B`$ lists, with at most $`2^M`$ support checks per list. Since $`M=2^{O(q_\ell)}=\ell^{o(1)}`$, their combined cost is $`2^{o(\ell)}`$ with straightforward polynomial work per support. The syntax listing, all message trials, offset scans, unary inputs, full reads of the batches and arithmetic on the outputs of a polynomial-time procedure cost $`2^{O(\ell+1)}`$ per band and $`2^{O(N)}`$ over the interval. This is a deterministic **representation** test. An encoder here is given the message to place. A compiler for a gap question has no such input.

## Scale conclusion

Over $N$ lengths, even a menu of $`2^{\Omega(\min(w(m),m))}`$ independently variable labels per length exceeds (14) when $`w(m)=\omega(m^\alpha)`$. This remains true with many-to-one codes, global comparisons and overlapping queries. Conversely the test has room for $`2^{\Theta(m^\alpha)}`$ labels per length and [the earlier actual implication](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/residue.md) already supplies a common gap bit at width and extra deadline bits $`\lfloor(b/5)m^\alpha\rfloor`$ under the exact premise. Thus the order of growth is matched for these tests.

The mask model measures information in the positions and their error allowance. Its lower example does not turn unreachable differences of a table into distinct answers of the original complete sentence. Likewise, its upper bound cannot forbid an unrestricted algorithm exploiting relations among the answers, changing the physical deadline, or computing the answers directly.

[orders.py](orders.py) checks 131,054 positive compositions, 516 tail bounds, 2,186 signed differences in twelve permutations on 84 actual bins, and 711 unequal-weight collisions. It uses seven labels for the signed checks and verifies the stronger finite threshold of two gaps of each parity in at least half the blocks. The least summed discrepancy after optimizing all offsets was 20 in units $AQ$. The permutation lemma, counting, decoder and asymptotic order are hand proofs.
