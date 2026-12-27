# First-time correction, padding and the comparison with earlier work

CLOCK · [clock and endpoint](../../../../../../OBLIGATIONS.md) · 27 December 2026 UTC

## Ordinary endpoint

[Chen and Flum, A Parameterized Halting Problem, pp. 5 and 8–9](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=8) take absence of a short accepting history as the positive polarity. Their Proposition 6 turns a multiplicative approximation into precise inspection by increasing the unary argument and searching for the first hit when eventual acceptance is assured. [Their Theorem 34](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31) gives the equivalence with p-optimality for tautologies. [Chen and Flum, Definition 6 and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) give the bounded-order connection. See also [their slicewise monotone problems, Lemma 18](https://ddd.uab.cat/pub/prepub/2011/hdl_2072_169261/Pr998.pdf#page=12) for a transfer using the global implication and a bound on the first proof. These published comparisons are used with deterministic inspection and an arbitrary polynomial for each fixed description. Mere proof-length optimality has a different role.

Use the [program's endpoint conventions](../../../../../../STATE.md) and [the first-hour comparison](../../reports/2026-12-27-064540-hour-01.md). A bound per machine yields one per code length by finite maxima without an algorithm for those maxima. Negate the deterministic answer for absence. Minor differences in blank-machine syntax, such as representing a finite product of tapes or distinguishing duplicate choices by states, do not require assuming equal transition counts across models **for these inspector consequences**. Both ways one can simulate through $n$ source steps in a polynomial unary horizon for the fixed source. For instance interleave tracks with head flags and sweep the visited intervals per step. This preserves global existence. The same first-hit correction applies if the enlarged horizon returns yes. Time zero can be checked directly. All claims about the actual compiled cutoff use the precise joint-transition convention in [the ticket](inspection.md).

[Chen, Müller and Yokoyama, section 3.2 and equation (2)](https://arxiv.org/pdf/2211.06121v1#page=11) place binary computations at exact blank times with padding. This comparison is for exact input times. A procedure correcting only the first answer cannot recover all later times.

## Oracle and timing precedents

* [Baker, Gill and Solovay, Theorem 3](https://cse.ucdenver.edu/~cscialtman/complexity/Relativizations%20of%20the%20P%3DNP%20Question%20%28Original%29.pdf#page=6) use a fresh unqueried word. [Egidy, v1, Observation 19](https://arxiv.org/pdf/2602.02294v1#page=13) insulates a coded computation by address length. Here a short summary is intentionally accessible to computations it describes. The two-sided parity argument is needed to preserve those tests. Neither result is a hypothesis of the construction.
* [Fortnow and Santhanam, Definition 1](https://arxiv.org/pdf/1012.2034#page=5) give the robust-interval terminology. In our criterion, if the running maximum is at least a constant fraction of its argument, one can reach sufficient precision by multiplying a binary length by a constant. When it fails, any prescribed constant factor permits an arbitrarily large low-precision interval. This follows directly by rounding down as in [the stage choice](diagonal.md#stages-and-programs).
* [ORACLE, window criterion](../logic-oracle-slack/criterion.md), `4b22188d4d39e6a11edc7f00179c44e3c0af4bb4`, compares clocks with a computable exponent outside a window and everywhere. [SYNTH, sparse large budgets](../logic-synth-spikes/result.md), `190aeff2d317b28e81e3bc3c2c902959a2fce7c7`, also uses a running maximum, there for an update allowance. The present criterion concerns the first **translated** positive threshold. There is no assumed effective time exponent for the inspector or even for the unary map. The caller must output a bound before seeing a truthful reply.
* [ORACLE, charged blank machines](../logic-oracle-space/separation.md), `4e7190926f5841639eacff992f2045ea54719a8f`, uses disjoint columns of potential raw words. We instead reserve opportunities at widely separated sizes, leave a column empty on repeated timeouts and require collisions between many possible activation times. All the short certificate rows must remain valid also after choosing the activation.

## Direct inputs and differences

[SYNTH's positive search](../logic-synth-minority/grid.md#from-a-logarithmic-detector-to-full-bounded-inspection) at `b8d2de8a7880f92fca1fda41fb673d8995b85342` justifies the inspector argument. The [earlier oracle granting inclusive recoding](../logic-clock-recoding/first.md) at `12dd9ae980e52c73252746e6fb130cfc373ff185` has a deterministic long table. That lets the caller decide whether the first hit has occurred. The new oracle has no such table. Its even array becomes odd at one hidden key when the designated source first accepts in the block. Guessing the key can be part of a **word** certificate. Finding it is costly for the deterministic caller. The new calculation uses [the same charged access and tape checks](../logic-clock-recoding/oracle.md#interface), with observations before and after a change as in the earlier coupling.

The [literal clock and tail](../logic-clock-count/census.md) at `843fa70730832fd2cb083357f68532803c49bb9a` and the [residue timer](../logic-clock-sparse/return.md) at `b6bd08867afb3cbeffed825704259571133157b7` supply the timing inputs. The [count review](../logic-check-count/review.md) covers the underlying correspondences and excludes those literal refinements. The charged implementation and the present proofs need their own review.

## Search record

I searched the program index lexically and semantically for first acceptance, overshoot, through-bound correction, oracle thresholds, delay and sparse windows. The offline academic graph reported S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv 316 through 25 December and July 2026 Crossref to arXiv links. I searched titles and checked citation and reference directions under the following identifiers, sampling longer lists.

| Comparison | Identifiers |
|---|---|
| Halting, monotone problems and the JACM comparison | `10.1007/978-3-642-30891-8_17`, `10.1007/978-3-642-15205-4_18`, `10.1145/2339123.2339124` |
| Exact time | `2211.06121` and `10.1017/jsl.2024.44` |
| Relativization | `10.1137/0204037` and `2602.02294` |
| Robust intervals | `1012.2034` and `10.1016/j.ic.2017.07.002` |

The halting and monotone title records had no usable S2AG reference lists. The two versions for exact time had different citation coverage. The theorem locators refer to the linked texts. Public searches and paper searches also covered approximate halting, monotone reductions, proof-system oracles, parity and short queries. Several results used unrelated notions of monotonicity or approximation. Editions and later citations were not exhaustively reconciled. **Priority remains open.** The new comparisons to audit are the compiler implications, the precision threshold and the hidden labels with repeated unclocked trials.
