# Can many expensive genuine NO words occur in one ring history?

ONLINE receiving test for SYNTH · Candidate conditional on the cited static estimate · [Finite checks](support.py)

## Prior prediction and disposition

On 27 December 2026 at 11:05:14 UTC I recorded the prediction **after publication but before first reading** `tape-synth-cover`. True leading cofactor margins alone should allow an expensive NO diagonal. I knew my [literal prefix switches](../tape-online-price/tiles.md#precisely-which-circuit-information-is-preserved) at `3fc7cee8ebf2699d30c5900f57aa85710a4cfa03` and the [common reply control](../tape-online-sparse/controls.md#can-the-common-answer-do-all-the-work) at `6549f53351c246de754a2a2cc4263d57e279dc9e`.

Here is the test behind the prediction. In the switches, at length $`M=2^m`$ let $`D=1+2^{\lfloor\nu m\rfloor-2\lceil\log m\rceil}`$. Program the $D$-bit prefix square with YES exactly off the diagonal. This retains each row's counts by opposite minimum cost and each column's analogous counts. A safe NO rectangle meets at most one of the $`2^D`$ designated diagonal pairs. Its average hit probability there is at most $`2^{-D}`$, even with randomization. This establishes a log price of at least $D$ for a modified predicate compatible with those margins. The original square in that construction was entirely YES.

At 11:08:21 UTC, after reading [SYNTH's genuine table proof](../tape-synth-cover/reject.md) at `8627476030210bc9314291cc072af6abc8212dc9`, I accepted its **stronger** obstruction for the price analysis. It uses actual joint membership and even allows imposing one common exact minimum cost on both halves. See the [receiving log](../tape-synth-cover/transfer.md#receiving-record) at `ba2039d9b22c826c0284fdd24bea57625263695a`. This is uptake of a candidate, without independent certification. At 11:19:07 UTC I recorded the further test of packing a linear number of free bits into one ring transcript. I had then seen the static obstruction and the factorization result. The following uses only the former.

## Imported bound and literal placement

Use YES for an increasing-order $M$-bit truth table with a circuit of at most $`s=\lfloor M^\nu\rfloor`$ gates. Binary AND, binary OR and unary NOT each cost one. Inputs, constants, wires, fan-out and the output choice are free. Reject nonpower lengths and use a fixed reply on the empty word. The circuit count in SYNTH (3) puts this family under the catalogue bound in [the model](links.md#machine-and-costs).

Rename the dictionary block width $P$, the row count $r$ and the saving parameter $`J_*`$ in [SYNTH (6)](../tape-synth-cover/reject.md#paying-for-the-dictionary-and-all-remaining-bits). Use

```math
\begin{aligned}
h&=\lfloor\log s\rfloor,\quad l=\lceil\log(h+1)\rceil,\quad J_*=6\lceil\sqrt{hl}\rceil,\quad
P=2\lceil(h+J_*)/2\rceil,\\[0pt]
r&=2^{h-3l},\qquad G=\left\lceil s(h+l)/(rP)\right\rceil,\qquad
U=rGP,\qquad w=U/2.
\end{aligned}
```

Work at sufficiently large lengths. Thus $`U=s(h+l)+O(s/h^2)\sim s\log s=o(M)`$. Use the first $w$ positions of each half and zeros elsewhere. This implements the [leading partition](../tape-synth-cover/reject.md#physical-partitions) exactly. Give row $i$ the low $`\log r`$ address bits. Give column $`c\lt GP/2`$ the next $`\lceil\log(GP/2)\rceil`$ bits. Use the leading address bit for the side and set all other bits to zero on the support. Each side's locations have offsets $`rc+i`$ from the start of its half. Group consecutive $`P/2`$ column names from each side into the same block. Unused codes stay zero. These choices just name the equality tests in the circuit proof. They require no reordering of the input table, dictionary on the work tape or computation of the true cost. Compare [addressing by intervals](../tape-synth-cover/orders.md#address-accounting-for-intervals) at `815732df5743ea0abb34ef45313b8a4144c504c7`.

For a uniform pair of these independent $w$-bit payloads the imported [count and rectangle bounds](../tape-synth-cover/reject.md#counting-the-no-words) give

```math
\Pr(\mathrm{YES})\le 2^{-sl+O(s)},\qquad
\Pr(\mathcal R\mid\mathrm{NO})\le 2^{-w+O(sJ_*)}
\quad\text{for every all-NO rectangle }\mathcal R .
\qquad (13)
```

The second bound also holds after requiring the same exact cost on each half as in [SYNTH (2)](../tape-synth-cover/reject.md#the-same-exact-cost-on-both-sides). The polynomial loss in $s$ is absorbed by the error term. The machine below never tests this extra condition.

## One accepting record

Fix the original $n$ and $`B=\lceil n^\alpha\rceil`$. Take

```math
m=\lfloor\log(n/B)\rfloor,\qquad M=2^m,\qquad
b=\left\lfloor\frac{n}{64Bw}\right\rfloor,\qquad Q=bB .
```

Then $`b\to\infty`$ and $`Qw=n/64-o(n)`$ since $`Bw=o(n)`$. Make $b$ batches of $B$ calls. The left payloads are the consecutive $w$-bit blocks in the $x$ track starting at position two. The right payloads start at $`\lfloor n/2\rfloor`$. Each region has length $`Qw`$. All other bits are outside the payload.

1. Copy pairs to the tape as in [the batch schedule](batches.md#schedule), advancing over pair $i$ from cell $i$. Keep a flag for $`x_0=z_1=1`$ and every other $z$ bit zero. This condition forces parity one by lag one.
2. Return to the left. In a batch, write one left payload followed by zeros through the entire first half of its word. Turn once. Repeat in slot order, including the last turn back to zero. Cross to the right with all $B$ halves live. In slot order append each corresponding right payload and its trailing zeros, submit and turn once. Keep the conjunction that the answers are NO. Finish all $Q$ calls regardless of flags. Return left between batches. There are exactly $`2Q`$ paid turns. All padding is written near the respective source block using local counters.
3. If both flags hold, accept. Otherwise compute (1) of [the model](links.md#machine-and-costs) directly on the saved pairs, for example by a full scan and return per lag edge using a carried data bit. Give that single verdict. Handle small lengths directly. This is a sound deterministic machine halting everywhere.

Use the same [moving scratch tracks](batches.md#physical-prices) and fixed rational arithmetic. For example $s$ is found by integer power comparisons. Data copy and append take the same steps for either bit, clearing any temporary bit locally. The layout and motions up to the end of the batches are independent of the payload values. No work head crosses the middle gap with a payload bit in control or in carried scratch. In particular, the machine may read and preserve a data symbol on a scratch move without branching on it. The time through the batches is

```math
O\!\left((n+bn+QM)\,\mathrm{polylog}(n)\right)
=O\!\left(n^{1+(1-\alpha)(1-\nu)}\,\mathrm{polylog}(n)\right).
\qquad (14)
```

Here $`QM=\Theta(bn)`$ and $`b=O((n/B)^{1-\nu}/\log n)`$. The other branch may take quadratic time up to logs.

Fix all nonpayload data to zero except $`x_0=z_1=1`$. Allow **every** tuple of $Q$ true NO pairs on the payload. Every resulting path accepts at (14). In [the wide case](links.md#one-input-split) the two order statistics from copying are $`t-1`$ and $`k-t`$. Use a tie rule preferring the interval of $`\lfloor n/(256g)\rfloor`$ boundaries starting at $`\lfloor n/8\rfloor`$, with $g$ the work symbol width. This interval lies between the order statistics and far from both payload regions. It contains a cheap boundary by averaging. The entire movement pattern, so also the choice of boundary, is common. During input copy the held bits there are fixed. Later the input is at its marker. All ordinary crossing fields, slot encounters, lengths, flags and answers agree. There is no strip snapshot. Each submission has its first half written on the left, its second on the right. Hence **one specific record** with $Q$ spanning names contains all these paths. The construction needs only one admissible cut rule.

## Joint cost of honoring all replies

Consider products on the two owners' input bits that preserve all $Q$ NO answers. Each owner can correlate all its calls. Restrict to the fixed outside bits above. The projection of any such product to the two payloads of a single call is a product contained in that call's genuine NO set. Take independent uniform NO pairs of payloads across the $Q$ calls. A joint product is contained in the product of its projections. By (13) its mass is at most

```math
2^{-Qw+O(QsJ_*)}=2^{-n/64+o(n)} .
\qquad (15)
```

Averaging over any distribution on safe products gives some tuple with hit probability at most (15). Conversely fix all $`Qw`$ payload bits on the left and allow every compatible right side. These $`2^{Qw}`$ rectangles cover the restricted family. Thus the log fractional cover weight is $`n/64+o(n)`$, even allowing arbitrary joint safe rectangles. The estimate persists on imposing SYNTH's single common exact cofactor cost at every call. No determination of that cost is required. The lower bound on this subfamily also applies to any cover of the full record that must preserve the answers.

For independent fair pairs, the probability of any YES during the batches is at most $`Q2^{-sl+O(s)}=o(1)`$. Fix the outside bits. Conditional on all replies NO, the payload law is precisely the independent law above. The wide record **through the batches** is fixed given those outside bits and replies. For any distribution on safe products chosen from this prefix record, the fraction with hit probability above $`2^{-Qw+O(QsJ_*)+v}`$ is at most $`2^{-v}`$ by Markov, for $`v\ge0`$ and a fixed error bound. This conclusion only concerns the prefix. A later computation can refine its record or change the selected cut.

**Limit of the test.** The full fast paths shown here impose a particular $z$ string of probability $`2^{-n}`$. The entire cylinder fixing the outside bits in that test already has parity one, even after forgetting all replies. Preserving the answer to the parity problem alone can therefore be free on it. The construction answers the simultaneous reachability question in [SYNTH's transfer](../tape-synth-cover/transfer.md#consequence-conditional-on-the-receiving-path-theorem). Efficient use of genuine replies for typical **complete** decisions remains open.

Run `python3 -B support.py` here. The [finite tests](support.py) check 2,420 address layouts with 1,080,288 occupied positions, 245 exact power schedules and 50,625 products over pairs of nonempty binary relations. Of these products 3,409 are safe, and the maximum safe area factors in every case. The script does not test circuit membership, the imported asymptotic estimate or a full tape implementation.
