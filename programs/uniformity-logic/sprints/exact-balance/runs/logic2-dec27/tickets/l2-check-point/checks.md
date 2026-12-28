# Independent checks of the error budgets

For the [pinned CLOCK comparison](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/point.md), I tested the cost of every literal spelling, a whole minority in one repetition block, arbitrary votes between the promise thresholds, a partially visible last bin and a single position carrying all the prefix error. The freeze disclosed prior work on related CLOCK comparisons in this session.

## An explicit upper bound for the first moment

Here is a direct first moment calculation for [equation (5)](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/batch.md#charging-every-literal-spelling). It needs no estimate on the number of different predicates. Use the [literal grammar](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). Put $`z=64/125`$, $`a=z/(1-z)`$, $`P=z a^2`$, $`G=P(1+z+z^2)`$, and let a dot denote $`z\,d/dz`$. Then

```math
 P=\frac{262144}{465125},\qquad
 G=\frac{7266893824}{7267578125}\lt1,\qquad
 \dot P=P(3+2a),\qquad
 \dot G=\dot P(1+z+z^2)+P(z+2z^2).
```

Drop the range checks. With $d$ tapes fixed, the header without the unary ones of the row count has mass $`H_d=z^{d+4}/(1-z)^2`$. This allows both state and alphabet counts from zero. Each ordered row pays one bit of that count, two unary state fields and $d$ complete triples. Its mass is $`Y_d=P G^d`$, allowing every write on a stay. Thus $`Y_d\le P`$ and $`\dot Y_d\le\dot P+Pd\dot G`$ including $`d=0`$.

With nonnegative coefficients, weight each spelling of length $k$ by $`(1+k)z^k`$. The factor $k$ marks a bit either in the header or in one of the rows. Summing over the number of rows first gives

```math
 \frac{H_d+\dot H_d}{1-Y_d}+\frac{H_d\dot Y_d}{(1-Y_d)^2}.
```

Summing even over $`d=0`$ gives $`\sum_d H_d=z a^3`$ and $`\sum_d d H_d=a z a^3`$. Since $`\dot H_d=(4+d+2a)H_d`$, for the number $`n(k)`$ of valid literal tables one gets

```math
 \sum_k (1+k)n(k)z^k
 \le z a^3\left(
 \frac{5+3a}{1-P}+\frac{\dot P+P a\dot G}{(1-P)^2}
 \right)\lt31 .
```

This argument counts reordered and repeated rows, including tables with the same accepted words. It gives a uniform bound of $`31(2z)^{-T}`$ on the sum of the adaptive prices $`(1+k)2^{-\max(k,T)}`$ by multiplying each price by $`(2z)^T`$ before summing. The strict comparison $`(2z)^{30}\gt2`$ holds in rational arithmetic.

## Two adverse tests on the same prefix array

Moving unit jumps at positions $s$ to a common location $`D\ge s`$, then adding a signed integer error $`\delta`$ there, gives absolute error summed over $`0\le t\lt X`$ exactly

```math
 \sum_s\big(\min(D,X)-\min(s,X)\big)+|\delta|\max(0,X-D).
```

Before $D$ all displacements have one sign. From $D$ on only the mass error survives. Summing this identity over bins gives an upper bound for their superposition, even with cancellation. It covers $`X=D`$ and the case where the cut passes through the bin.

For extraction from windows of width $Q$, take the vector $c$ which is minus one on the left window, plus one on the right and zero elsewhere. For an arbitrary signed error vector $e$,

```math
 \left|\sum_i c_i e_i\right|\le \sum_i |e_i|.
```

A spike anywhere in either window attains equality. The bound applies individually to every pair using the **same** right side. Neither averaging the errors over the labels nor assuming that different labels use disjoint windows is justified by this test.

## Formal and finite scope

[Margins.lean](Margins.lean) proves five lemmas. The first checks the last positive vote for arbitrary intervening bits after clearing denominators. Two check the signed sum and a saturating spike. The fourth bounds the squared reverse exponent with the padded width, and the fifth bounds the diameter of an admissible interval. These are finite statements. They assume the stated inputs, including the inequalities on the clock slack and the width.

[adverse.py](adverse.py) checks the rational constants and the following finite instances without interpreting a machine.

| Test | Coverage |
| --- | --- |
| Shell endpoints and residue reconstruction | 698,027 slots, including the case $`Q=N`$ for position arithmetic only |
| Overlapping windows | 10,880 seeds, 6,304 with repeated outputs, every pair among six windows at word lengths one through four |
| Thresholds | 3,512 permitted patterns including 732 nonmonotone, denominator 256, largest strict minority among eight replies |
| Synthetic last pair of bins | 2,304 cuts with signed mass errors and 2,304 spikes including just outside the windows, degrees two, four and six |
| Reverse exponent | 17,568 cases including powers of two and their neighbours, rounding and smaller budgets |

I also reran the [parent's two Python checks and two Lean files](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/audit.md#reproduction) from the pinned bytes. The reported finite counts reproduced, including 80,611,093,802,451 spellings counted by coefficients through 64 bits, 3,030 cuts inside a displacement, 72,000 mixed totals and 23,490 failures of the short shift. Both sets of Lean checks report only the standard axioms of propositional extensionality, classical choice and quotient soundness in total. No finite test proves an asymptotic estimate or implements the hypothesized procedures.

From the checkout root, with the repository Lean toolchain and local Mathlib build, use

```sh
set -eo pipefail
run=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27
src=$run/tickets/l2-clock-point
here=$run/tickets/l2-check-point
rev=cd05a48079fd381b8d155aea9722578d464a61a5
python3 -B "$here/adverse.py"
for f in tail residue
do
  git show "$rev:$src/$f.py" | python3 -B -
done
cd lean
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
check_lean() { "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin; }
check_lean < "../$here/Margins.lean"
for f in Filter Tail
do
  git show "$rev:$src/$f.lean" | check_lean
done
```
