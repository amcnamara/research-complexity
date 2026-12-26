# A linear one-NOT source can force polynomial separator depth

**Candidate for [reuse](../../../../../../OBLIGATIONS.md).** Bounded additional depth fails even when the designer sees the entire circuit. Unrestricted positive redesign is linear on the same examples.

For every sufficiently large $`N=4^j`$ take a single nonuniform binary circuit of size $`O(N)`$ with one shared NOT on the complete alternating guard $G$, two decisive consumers and one increasing output on all $N$ independent, essential input bits. Freezing the negation gives $`A\le B`$. The separator must output one on $`B=1,G=0`$ and zero on $`A=0,G=1`$. It may use an arbitrary positive DAG. Allow every raw bit, every guard gate and every gate in either frozen circuit. Each selected signal may independently use the positive dual and replace any arguments by constants or raw coordinates, even repeatedly.

Write $`p=\Theta(N^{1/7560})`$. At depth $d$ above these signals, count $S$ new AND/OR gates plus distinct selected inputs. Even granting free signal evaluation,

```math
(d+1)\log(2+S)=\Omega(p\log N).
```

Thus **every fixed depth** costs $`N^{\Omega(p)}`$ with either root. At polynomial size the optimum extra depth is $`\Theta(p)`$ for unbounded fan-in and $`\Theta(p\log N)`$ for binary gates. Linear total size suffices at those depths, charging all precomputation. The bounds survive fixed pointwise advantage.

## Argument and controls

1. [The source](source.md) hides a positive computation in two copies with different input masks. Every separator agrees with the hidden function on ordered intervals. [Interpolation](transfer.md) makes each pinned gate cheap on a common interval family. [The pyramid depth theorem](depth.md) then gives the bounds, with a larger exponent for pins alone.
2. [A shallow control](controls.md) checks that the lookup gates are usable. Three projections undo the direct masks. [Encoding the addresses](addresses.md) prevents that repair. The [projection proof](projections.md) works even when the new address depends on the data.
3. [Separate copies](edits.md) tolerate $`o(p\log N)`$ physical edits per selected gate by polynomial-size positive formulas. [BAND's mixed rules](receiver.md) need height $`\Omega(p/\log N)`$ with polynomial references and logarithmic affine ranks.

**Boundary.** Feeding computed mask bits into one further evaluation repairs this family. Merging identical checks also permits a single internal pin. Test composition using such intermediate inputs before extending this obstruction. The general size cost of eliminating one NOT remains open.

[Four Lean checks and finite replays](checks.md) cover specified lemmas and circuits. The asymptotic transfer is a hand proof awaiting independent review. [Dependencies and priority](prior.md) are recorded separately.
