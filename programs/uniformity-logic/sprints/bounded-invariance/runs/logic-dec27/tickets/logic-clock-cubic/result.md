# Exact half at a prescribed connected cubic size

CLOCK · [clock and symmetry](../../../../../../OBLIGATIONS.md) · candidate for independent review

**A prescribed-size inspector exists if and only if $`\mathrm E=\mathrm{NE}`$.** One fixed sentence already suffices for the hard implication. For the inclusive question the criterion remains full bounded order inspection, equivalently [p-optimality for tautologies](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5). These are equivalences of existence. Neither open criterion nor a strict separation is decided.

The prescribed input is an explicit ordinary first-order sentence with two reusable names, equality, adjacency and a singleton for the first vertex, together with a unary size. A witness is one labelled connected simple undirected graph with degree exactly three everywhere. Exactly half its first vertices must give true on this same graph. No order, labels or other relations are visible. Zero is rejected. The algorithm is deterministic and uniform across descriptions, with a polynomial bound per fixed description and no supplied exponent. All setup, description rewriting, queries and unary writing count.

## Resolution of the boundary problem

[The connected construction](../logic-clock-connected/squares.md) uses missing edges. [The cubic decoder](../logic-symmetry-regular/diamonds.md) uses total permutations. Simply retaining modular returns lets two separate computations be connected across ignored cuts. Requiring the physical permutations to commute is also too strong. A connected commuting action gives equal distinct-neighbor counts at all cells, which a square of side at least three cannot have.

[Two offset partitions](blocks.md) resolve both problems. In each partition cycle around full two-by-two blocks, transpose the two cells of a clipped pair and fix a clipped singleton. The two old boundary bits now give coordinate parities. Every distinct physical neighbor must account for a genuine grid step. This is a bounded local check and preserves connected components exactly. Only the **decoded** perpendicular moves with stays must commute. One physical cell per logical cell suffices, with unchanged cost and vote allowance.

For a blank machine $M$, with $q$ letters in the resulting rule, the [exact spectrum](spectrum.md) consists precisely of the sizes

```math
 C_M(t+1)^2,\qquad C_M=64(q+9)+128,
```

where $t$ is an exact accepting transition count of $M$, including zero if permitted. At exact half every vertex belongs to a checked cell. Connectedness forces a single accepting square. Writing the size takes quadratic time per fixed machine.

[The two inspection arguments](inspection.md) show membership of the binary-size language in $`\mathrm{NE}`$ and completeness for one fixed sentence under polynomial-time reductions of linear output length. They separately check the [previous inclusive comparison](../logic-symmetry-regular/result.md#consequences-and-limits). Existence of some accepting summand within a bound is sufficient there. For the exact map we additionally rule out a connected witness assembled from several computations, even when the sum happens to equal another square cost.

## Verification and decision

[Blocks.lean](Blocks.lean) verifies the change of directions. [Assembly.lean](Assembly.lean) proves a positive square count from the local cell hypotheses, using the pinned coordinate and closed-row results. [Finite checks](checks.md) include a singleton, unequal sides and a size shared by a side-three square and two side-two squares plus a singleton. The [source comparison](sources.md) leaves priority open.

This supplies evidence for the clock and symmetry obligations and uses the published inclusive endpoint. The next decision is independent review of the composition, particularly whether the cubic checks force the stated permutation system on every malformed balanced input, and whether the history test introduces any additional accepting times. The earlier graph decoder and the inspector implications remain hand arguments. A distinct further test is whether the same prescribed criterion can survive removal of triangles from cubic inputs. Every diamond in the current reader uses triangles to keep the middle pair locally recognizable.
