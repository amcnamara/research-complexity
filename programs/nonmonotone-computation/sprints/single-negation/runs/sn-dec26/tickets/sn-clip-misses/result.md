# Paying for the missed positives still allows a power loss

**Refuted.** No fixed polynomial in the input count $n$ bounds $`S_0(f)/(s+C+1)`$ on the threshold splits in this ticket. The decision lower bound permits unrestricted positive redesign. The price upper bound pays for **both** the actual one-NOT source and a witness admissible for the joint minimum over producers and support-only rules. This is a hand proof awaiting independent review.

## The comparison

Take a total increasing Boolean function $f$, $`H=[|x|\ge p]`$, $`L=f\lor H`$ and $`U=f\land H`$. The source price $s$ includes the positive circuits for these three bits and the decision $`U\lor(L\land\neg H)`$. For a positive producer of $L$ let $b$ count its binary gates and $R$ sum the minimum numbers of accepting rectangles over **all physical one-hole matrices**, including leaves. An enabled proof has support contained in the input. The support rule $K$ must give $`U\lor J_K=f`$, where $`J_K`$ tests existence of an enabled accepted proof. Minimize $`b+R`$ to obtain $C$. Count binary AND, binary OR and unary NOT gates once, with free wires, constants, inputs, fan-out and depth.

[The first proof](transfer.md) gives unbounded lengths, with a scale $k$ growing faster than any power of $n$, for which

```math
 s+C+1\le k^{1+o(1)},\qquad S_0(f)\ge k^{2^{1/5}-o(1)} .
```

The key is to have an inexpensive witness for **every** possible split before selecting a large jump. Start from a hard increasing bit that requires at least $d$ labels and rules out containment in any of a family of excluded sets. Two distinct excluded sets intersect in fewer than $d$ labels. Clip the function on a binary hierarchy of weight intervals beginning at $d$.

At any split, take a minimum positive circuit for the lower child $L$ and connect its output to **both** inputs of one more AND. Accept precisely the proofs whose distinct labels do not fit any excluded set. This covers all low positives and is sound even above the threshold. At every hole in the old circuit the exterior contains the other complete proof, hence at least $d$ distinct labels. It can fit at most one excluded set. All rows work against exteriors with no fit. Otherwise one label of the row outside the unique fit certifies acceptance. This gives $`n+1`$ rectangles per old node and one at the new root, even with different proof choices at repeated uses. In particular

```math
 C\le (2n+4)(S_0(L)+1).
```

The [polynomial graphs and level comparison](transfer.md#a-concrete-unconditional-family) now force a parent much more expensive than both children and these covers together. The proof imports a distributional estimate from [the earlier separator](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/separator.md). Only its two tests are used. The hard decision here is a different function.

## How far the comparison transfers

| Test | Conclusion |
|---|---|
| [Stronger family](spread.md) | Using [Sheshadri v2, Theorem 1](https://arxiv.org/pdf/2608.07611v2#page=5) improves the exponent on $k$ to $`\sqrt2-o(1)`$. A possibly different split has ratio at least $`2^{n^{1/3-o(1)}}`$. |
| [Prescribed budget](length.md) | For each fixed $`A\gt1`$ one can make all $N$ inputs essential, keep the threshold on all of them, and have $`s+C+1\le N^A`$ and $`S_0=N^{A\alpha+o(1)}`$ along unbounded lengths. Use any fixed $`1\lt\alpha\le\sqrt2`$ with the stronger family, or up to $`2^{1/5}`$ with the first. |
| [Agreement at guard zero](consequence.md) | Using [the earlier transfer, (12)–(13)](https://github.com/amcnamara/research-complexity/blob/c01cf9ae50b63048da90229dfb929cb9d47038e7/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-domain/prices.md#the-second-price-recovers-a-decision), there are new sources with combined price $`O(N\log^4(N+2))`$. Requiring the new accepted answer to be the entire target forces $`2^{\Omega(N)}`$ rectangles at one node for producer size at most $`N^{\alpha-\epsilon}`$, for fixed $`\epsilon\gt0`$. At $`O(N^\alpha)`$ gates one rectangle per node suffices. The lifted guard can change. |

The earlier [nearly quadratic calibration](https://github.com/amcnamara/research-complexity/blob/c01cf9ae50b63048da90229dfb929cb9d47038e7/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-domain/prices.md#a-separate-conditional-calibration) used the sparse degree-three matching premise and did not charge a known small miss witness. Here a fixed power survives that charge on **new instances**. Exponent two with the charge and small miss price for those particular matching children remain open.

## What the covers measure

[The controls](controls.md) give two complementary facts. In the original hard family every small producer, including any price optimizer, has a minimal missed input on which **every** proof has an occurrence sharing many distinct labels with its exterior. Yet on a suitable doubled producer one support rule has small covers. On the enlarged example, the default rule testing support size below $p$ needs a superpolynomial identity table on that same wiring. The count of leaf occurrences would even reject its diagonal. This does not lower-bound the default rule after arbitrary changes to the producer.

The first unresolved step for polynomial elimination is to force unbounded powers of the starting price or to control the cost of combining such covers by a fixed power. The examples rule out a linear dependence up to input-count factors. They allow polynomial elimination of the last NOT. A useful separate test is whether imposing **no high acceptances** while allowing full producer redesign changes the price on these instances.

See [provenance, controls and replay](checks.md) for the comparisons, [finite checks](replay.py), [support lemmas](Clip.lean) and [budget lemmas](Budget.lean). No claim of priority is made.
