# Four coordinates with a third read

**Candidate for the local obligation.** In the [forced endpoint model](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`, let $F,G$ be the two printed proposals on $M$ bits, each output having arity at most two. Charge all input names jointly. Assume no coordinate has more than three uses and at most four have three uses. Let $L$ be the number of mutual edges from the valid zero source.

If $`L\ge (100(M+1))^{16}`$, each direction has exactly two active rows depending on two varying inputs on the stabilized face. Of the two in $G$, **one must be XOR and the other nonaffine**. In particular two nonaffine active rows per direction cannot give superpolynomial length. A sufficient condition for the polynomial bound is that the printed predecessor contain no XOR row. The bound is deliberately loose.

This leaves the unrestricted four-coordinate case open. The smallest fixed number of third reads permitting superpolynomial length remains in $`[4,17]`$ by the [parent bounds](../bit-excess-uses/bounds.md) and [tape](../bit-excess-uses/tape.md) at `6d22ad506f4e84757f9cda9848aff9ffefbdb404`. The present proof narrows what would be necessary at four. It establishes no separator lower bound.

## Proof record

1. [Phase and read count](phase.md), `20eedd7ec57dee0f9c058cdb8c94529a49179b4a`. Periodic forcing of one output suffices for an affine description with a clock. Checking both full maps by quadratic features excludes all uneven splits of the four reads on a long segment. This does not require controlling the joint period of disconnected unary cycles.
2. [Two signals](tracks.md) and [interlacing](interlace.md), `d7616f4ed1dbed74346f374552f12523394ef0d6`. Saturation forces a shift of two signals, with multiplicities charged separately. First occurrences modulo a delay exclude the negative self input. Counting starts and ends of runs yields a linear recurrence for the negative input from the other signal.
3. [Positive OR and AND](positive.md), `2b81c170d164c71ac6f2f34ff807b9c5f77ad6b1`. Three sums with bounded boundary terms restrict the changes at a fixed lag. Each allowed type propagates by two possible steps. Their order can be exchanged, forcing a repeated block.
4. [Remaining XOR rules](xor.md). Once the first ones are aligned, one signal is the change in the other at a fixed delay. At least one forward row must start the path. There are 24 surviving sign combinations before the delay tests. Any forward affine binary row must repeat the same XOR relation. A logarithmic bound on the starting and XOR delays after division by their common divisor would suffice. No such general bound is known here.

The arguments preserve the original graph. All other paths, loops, isolated vertices and cycles retain their original incidences and colours. The bound uses neither the promise nor a bound on cycles of the mutual graph. The tests are exact, with the entire description visible, no randomness and no cost discount for ignored names. See [the printed cost](phase.md#cost-and-scope). The cyclic controls only test scalar identities.

I authored the parent and [earlier two-read argument](../bit-occurrence/two.md) at `35be748c1f539418f2a954ecfce889e1b1f267cc`. Before comparisons I predicted a polynomial bound from the shared reads and ordered shifts, with a reversible scan as the competing explanation. The first reduction did force two shift sequences. The positive case needed extra tests for ties. Allowing a binary row to be affine leaves a separate obstruction to proving that prediction in full.

## Reproduction and coverage

From the repository root, with Python 3.10 or later and the pinned Lean 4.19.0 toolchain, run

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-four-excess
python3 -B "$ticket/positive.py"
python3 -B "$ticket/signs.py"
python3 -B "$ticket/startup.py"
node graph/github_math.cjs "$ticket"/*.md
(
  cd lean || exit 1
  export PATH="$HOME/.elan/bin:$PATH"
  for source in "../$ticket"/*.lean; do lean "$source" || exit 1; done
)
```

* [Positive controls](positive.py) check 4,088 cyclic sums and three examples with two, two and four changes. In particular the eight-bit word `10001001` has changes at shift twelve.
* [Sign enumeration](signs.py) checks the six entries of the sign table by closing implications on four literals. [Prefix checks](startup.py) examine the exact rule through normalized time 40 at 45,600 ordered starts. None of 1,299,600 backward lead comparisons passes for the specified reduced range. Large reduced delays remain untested.
* [Residues.lean](Residues.lean) proves the finite first-occurrence bound with `propext`, `Classical.choice` and `Quot.sound`. [Interlace.lean](Interlace.lean) checks the bit identities and two counting tests without axioms.
* [Stripes.lean](Stripes.lean) checks the local scores and [Corners.lean](Corners.lean) checks the neighbor, orientation and forcing cases without axioms. [Diamonds.lean](Diamonds.lean) proves the finite product step from propagation and the square implication, with `propext` and `Quot.sound`.

The remaining paper arguments include the linear representation, reduction from the physical maps, assembly and shifts of the local identities, interval estimates, elimination of auxiliary quantities and XOR classification. No independent review is claimed.

## Primary comparisons

[Duchêne, Heinrich, Nowakowski and Parreau, Partizan Subtraction Games, 2021, Theorem 1](https://math.colgate.edu/~integers/vb8/vb8.pdf#page=3) quote ultimate periodicity for finite move sets. [Section 5, Theorems 21 and 26](https://math.colgate.edu/~integers/vb8/vb8.pdf#page=14) treats dominance in parts of the two-move regime. In the interior, whether Left wins when moving first is the OR of the two smaller outcomes with Right to move. With Right to move, both smaller outcomes with Left to move must be wins for Left. Reversing the time index gives precisely the positive pair here. The change argument yields a polynomial bound on a repeated block for arbitrary initialization, measured in the largest delay. In fact once all four move choices are available, apply [the positive calculation](positive.md) on a segment of length $`(100(M+1))^{16}`$ with each move at most $M$. The two equal blocks are longer than the memory of both recurrences, and deterministic continuation propagates equality thereafter. This says nothing about which player dominates or about polynomial dependence on the binary length of a move.

[Goles and Olivos, 1980, abstract, pp. 187–189](https://doi.org/10.1016/0012-365X(80)90121-1) give the fixed-point or two-cycle conclusion for symmetric threshold networks. The four-input rule here splits ties according to the row placement of its ones. The first sum only confines changes to these ties. The products of three bits and the exchange argument treat the remaining changes. For the earlier comparison with single Boolean circuits and two feedback delays see [the parent record](../bit-excess-uses/verify.md#comparisons). No external theorem is assumed.

Shared semantic searches included joint reads, two nonaffine active rows and delayed Boolean networks. The offline academic graph was searched for coupled loops, canalizing networks, partizan subtraction and symmetric thresholds. Reference and citation checks included [the subtraction preprint](https://arxiv.org/abs/2101.01595), its arXiv DOI and the 1980 DOI. The journal text of the subtraction paper was compared directly. I did not resolve a separate journal DOI for that paper or a separate preprint for the 1980 article, whose publisher abstract was available. The November 10, 2026 S2AG CS subset omits pre-2020 citing years and pre-2018 abstracts. The local arXiv release 316 includes changes through December 25, 2026. Crossref to arXiv matches use July 2026 data. There is incomplete coverage of older papers and of work outside CS. Priority remains open.

A next test is the simultaneous system consisting of the XOR link, one backward AND and the starting row, with large reduced delays. Any construction would still need the second forward row, exact physical names and a genuine final failure.
