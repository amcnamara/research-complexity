# A stack attains the ring exponent on delayed parity

ONLINE · [One final bit](../../../../../../OBLIGATIONS.md) · Candidate, awaiting independent review

**Yes.** The same fixed sparse reply family as for the [ring](../tape-online-ring/result.md) at `7fde29964d8c7adadf17590e1f3d3e6dab48b5ed` admits a deterministic stack machine with worst-case time $`O(n^{5/4}\,\mathrm{polylog}(n))`$. Thus $`\epsilon=1/8`$ works in the question. The sharp exponent is $`5/4`$ up to logarithms.

Use [the precise stack model](reverse.md#target-and-devices) and $`H=\lceil\sqrt n\rceil`$. A pausable one-way input gives a binary length header and $n$ independent fair pairs. One initially blank work tape, a write-only stack and one late verdict suffice. Push, append and query with pop are separate paid operations. Neither stack height nor word lengths are observable. At each length $m$ one of the two answers has at most $`2^{C\sqrt m\log_2(m+2)}`$ words. The lower bound permits sound private guesses during any visit, with all branches halting and stack-safe.

## The order test

[The batch proof](reverse.md#a-batch-with-one-common-turn) at `39d4c7620eab7014c578f7978b7f078270a79344` puts one lag in a batch. Push successive blocks of $x$ while moving forward. At the common time cut there are up to $H$ incomplete words. Visit translated $z$ blocks in **decreasing block order**, reading each block forward to complete its top word. Two block widths of leftward motion between consecutive reads suffice. The total distance within the padded layout is at most five times the padded input length per batch, including the return. All counter upkeep, tape moves, pushes, padding and submissions are charged. The stack empties exactly at batch boundaries.

Keeping the ring's ascending second pass gives a wrong answer already at $`n=4`$. The repair uses the tape copy and costs linear distance per batch. With payload width of order $`\sqrt{n/H}`$ and submitted length of order $`n/H`$, the scan time and writing time match up to logs. The verdict combines replies only by XOR.

**Half-lag control.** For $`n=2k`$ with just lag $k$, two consecutive halves can be paired even without any queries. Save the first $k$ data bits in order, pause the input, rewind the work tape and read it synchronously with the last $k$ request bits. Counters as in [the physical implementation](reverse.md#prices-on-the-physical-tape) suffice in $`O(n\,\mathrm{polylog}(n))`$ time. A temporal cut of large rank alone therefore cannot give the full lower bound. The proof for the dyadic sum needs the rank property on spatial splits too.

## What a fast path must carry

[The stack converse](frontier.md#time-versus-productive-depth) at `2a0dcc6368294749aab6d84ac6b025cc29a43f48` gives the following comparison for any cap $`1\le H\le\lceil\sqrt n\rceil`$ computable from $n$ in polylogarithmic time. All exponents refer to this delayed task on one work tape.

| Stack cap | Sharp time power up to logs |
| --- | --- |
| A positive constant | $`3/2`$ |
| $`\lceil n^\beta\rceil`$, fixed rational $`0\le\beta\le1/2`$ | $`3/2-\beta/2`$ |
| $`\lceil\sqrt n\rceil`$ | $`5/4`$ |

Outside mass $`2^{-\Omega(n/\sqrt{\log n})}`$ every accepting path needs at least order $`n\sqrt{n/H}/(\log n)^{3/2}`$ time. This holds also under conditioning on positives. The indexed-access lower bound already suffices for the assigned exponent. A stronger [stack record](frontier.md#a-record-without-dormant-words) uses visit minimum heights to distinguish a rebuilt word from a continuation and to discard levels that never pop. It varies the input stop to control the cost of the temporal handoff. On typical inputs, accepting paths within polylogarithmic factors of the assigned optimum require at least $`n^{7/4}`$ incidences up to logs of work moves with nonempty frames later submitted. The count sums such frames after each move.

## Choice permissions and precedents

* [Wilson, JCSS 36, 1988, pp. 305–306](https://www.sciencedirect.com/science/article/pii/0022000088900311/pdf#page=3) introduced a stack of write-only queries with erasing pops and a space account for pending queries. The present cost measures steps under a height cap.
* [Aehlig, Cook and Nguyen, Section 2.2, Definition 4](https://arxiv.org/pdf/1204.5508#page=5) modify Wilson's model. The stack has constant height, work space is logarithmic and time polynomial. Their nondeterministic convention permits choices with an empty stack and requires deterministic push states. Starting the next word writes its first symbol. Here we pay a separate empty push. All words in the example are nonempty. Combining a push with its fixed first symbol or splitting those two actions costs at most a constant factor.
* **Holding work space, height and input access fixed at the ticket conventions**, imposing their choice restriction leaves the power unchanged. The upper bound is deterministic. The lower bound already tolerates more choices. Imposing constant height as well gives the first row of the table under the ticket's tape convention. The construction stores a linear tape copy, so it gives no inclusion for their logarithmic-space classes.
* For a direct comparison with the earlier [copy control](../tape-online-ring/batches.md#schedule), tag `00` can replace the partial parity tag under the ticket's broader permissions. At each translated bit guess a copy of the corresponding data bit, append the guess and accumulate its product with the translated bit. Record failure permanently on a negative equality reply. All paths finish the fixed layout, without guessing any metadata. Only the exact copies can avoid failure. This is unambiguous but uses choices while the stack is occupied. Tag `10` avoids all such choices.

The [streaming kernel](https://theoryofcomputing.org/articles/v015a002/v015a002.pdf#page=15) comes from Clifford, Jalsenius and Sach, Section 4.2. Here the output schedule has been removed. The [rank proof](../tape-online-mask/rank.md#two-ways-to-get-rank) at `1bf3bfb56edb6797f34d62b24c02155bc8231bd6` adapts the induction of [Cam, Gavoille, Le Borgne and Martiel, v2, Theorem 3](https://arxiv.org/pdf/2606.07110v2#page=9). The [single-word replay](../tape-online-sparse/replay.md#sound-pasting) at `6549f53351c246de754a2a2cc4263d57e279dc9e` supplies the donor convention.

The assignment suggested the common cut and reverse returns. I searched the shared index for write-only oracle tapes, push and pop, slots and erased queries. The program shard had vectors and the older local vectors were stale. Offline title, identifier and citation checks included Wilson and Aehlig, Cook and Nguyen. S2AG CS v2 of 10 November 2026 restricts citing years to 2020 onward. There were no indexed citations or references for Wilson and three citing records for the latter paper. The primary text directly credits Wilson. The search is incomplete and priority remains open.

## Evidence and limits

[Batch.lean](Batch.lean) proves the height, exact matching sum and layout distance lemmas. [The replay instructions](reverse.md#verification-boundary) include versions and axioms. Run `python3 -B sweeps.py` and `python3 -B frontier.py` here for the [batch audit](sweeps.py) and [stack record tests](frontier.md#finite-replay-test). The one-head implementation and the lower-bound argument remain hand proofs.

**Independent test.** Check a narrow stop with an intervening pop and rebuild at the same depth, a permanently buried frame and two different local visit durations. The matching upper example uses a synthetic sparse predicate. This result leaves the time for genuine circuit membership and the general work-tape update obligation open.
