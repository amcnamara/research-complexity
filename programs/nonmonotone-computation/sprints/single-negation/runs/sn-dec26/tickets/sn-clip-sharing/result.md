# A polynomial coupled lift for weight clips

**SEPARATION · [Extract](../../../../../../OBLIGATIONS.md) · candidate.** Yes. One positive recovery circuit per type suffices. It can recover from any sufficiently large set of occupied cells without choosing a subset to decode. The construction works for every finite simple graph, with one polynomial independent of its degree. **The lift itself has no matching assumption.**

## Bound and guarantees

Let $f$ be nonconstant increasing on $n$ inputs with supplied threshold $`H=[|x|\ge p]`$, positive clips $`L=f\lor H`$, $`U=f\land H`$ and one-NOT source of total size $s$. For a graph with $`m\ge1`$ vertices, edge set $E$ and $`d=\max(1,\Delta)`$, [theorem (7)](lift.md#theorem) gives one increasing bit $g$ on $N$ raw bits with split $`4ndp`$ and joint price $s'$ for the threshold, both positive clips and the one-NOT circuit, with

```math
N\le 4md n^2 (16n)^{256},\qquad
s'=O\left(m d^2 n^{260}+m^2+(m+|E|)(n+s)\right).
```

The exponent is large. The source dependence is linear for a fixed graph. All binary AND and OR and unary NOT gates count once, including all processing of raw letters. The circuit is exact, nonuniform and deterministic with free constants, wires, fan-out and unrestricted depth.

For **every** law on rejections of $f$, take independent samples $`X_i`$. There are projections $`\pi_i`$ with each $`\pi_i`$ independent of its sample and preserving $f$ for every original input. Only uncomplemented bits and constants are wired. The words $`Z_i=\pi_i(X_i)`$ reject under $g$, every adjacent join rejects under $g$, and the words on any independent set are mutually independent. The law does not change the circuit. See [the joint drawing](lift.md#full-projections-and-the-joint-drawing).

## How the exponential list disappears

[The previous validation](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/lift.md#the-two-positive-circuits) tested pairs of sets of cells by separate inverses. The competing concern was that arbitrary missing cells would force that enumeration whenever the alphabet is polynomial. The construction changes what a letter reports.

1. Put all incident messages in one binary codeword per type. [Equations (3)–(4)](recovery.md#a-small-family-of-parity-checks) give fixed short lists of code positions. Every $`k=4nd`$ occupied cells reveal enough positions that a parity check can fill at least one missing position at a time.
2. [Rule (5)](recovery.md#the-positive-circuit) propagates both possible signs by positive gates. All reports are retained. Consistent letters yield truthful signs. Contradictions can set both signs, and arbitrary letters still give at least one sign at every position after $k$ rounds. Testing an arbitrary choice of those signs gives a lower bound on what the positive validation actually accepts.
3. [Equations (8)–(10)](lift.md#full-cube-proof) prove correctness on the whole cube. A low acceptance carried above the split forces an immediate override or two adjacent types with enough cells. At such a pair, every choice of signs either fails containment or reports acceptance of a superset of the true word. On the prescribed joins, the two recovered ports instead identify exactly the two rejecting inputs. No absence test, uncharged negative literal or erasure promise is used.

## Consequences and remaining question

[Equations (13)–(14)](transfer.md) use the published complete matching lower bound and the parent's extraction to equate two universal polynomial bounds **within the weight-clipped model**. A polynomial price at the induced matching NOT budget for all raw ballots would yield polynomial positive deletion of the supplied clipped sources. The reverse direction computes the meets positively. This does not settle either universal bound or cover arbitrary guards.

[Equation (15)](transfer.md#retrospective-test-on-a-reviewed-power-gap) additionally uses the reviewed sparse matching premise. The two-child comparison transfers with loss $`2-o(1)`$ in the exponent. In particular, every fixed exponent below two on supplied size fails even with an arbitrary fixed polynomial coefficient in block length and edge count. That conclusion concerns the cost of the **raw ballot**, distinct from the cheap construction of its supplied lifted bit. Whether any fixed exponent at least two suffices remains open.

**Next decision.** For the restricted deletion question it suffices to test whether every pair of supplied weight clips gives a positive implementation of the bit at some fixed polynomial price. A sharper test would ask for price at most a polynomial in the block length times the square of the supplied size. The existing lower comparison reaches that exponent from below. A new obstruction would have to survive redesign of the positive circuit itself.

[Checks and sources](evidence.md) separate the Lean propagation proof, finite examples, earlier coding methods and imported results. The counting proofs and gate-level application remain subject to independent review. Priority is open.
