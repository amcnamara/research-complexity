# A single coarse scalar estimate suffices on a branching tree

TIMING · `rep-dec25/cr-free-range` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate sufficient condition

**Theorem.** Let $P$ be a nonnegative tree contraction on $`n\ge2`$ Boolean leaves, of bond at most $r$ on a rooted full binary tree. Its entries are arbitrary nonnegative reals, including zeros. On the same tree suppose $Q$ is a nonnegative weighted tree of bond at most $w$ with at most one positive hidden assignment on each input. For some integer $`B\ge0`$ suppose

```math
2^{-B}Q(x)\le P(x)\le 2^B Q(x)
\quad\text{for all }x . \qquad (1)
```

Then there is a single vector of compatible signed real amplitudes of squared length $P$ with total expanded edge cost

```math
w^{O(1)}[nr(1+B)]^{O(r^2)} . \qquad (2)
```

All exponents have absolute implied constants. The target tree may change. The bound includes compiling every square, even separately, and their sum. This is a structural bound with no time or precision guarantee. Existence of $Q$ is an additional premise.

Only the output of $P$ has to be estimated. No partial table has to be estimated by $Q$. Even the positive entries of $Q$ can have arbitrary ratios. Unambiguity refers to **one complete accepting assignment**. Inside a subtree, many different outgoing states may be possible on the same local input.

In particular, if the **positive output values** have ratio at most $`2^B`$, their minimum times the support indicator suffices. Propagate the subset of possible source edge states deterministically from below, accepting when the root has a supported choice. This costs at most $`2^r`$ states on each edge. Thus for fixed bond and polynomial output log range all restrictions on internal range can be dropped. The zero table takes one zero amplitude.

## Divide by partial scales and push constants to the boundary

Use the [balanced separator recursion](../cr-joins/construction.md#a-separator-that-keeps-two-indices) at `c81ba0cdc223e095732b1c2371513354502855a9` on both networks simultaneously. In a connected piece with zero or one exterior edge remove a vertex centroid. With two exterior edges use a weighted median on the path joining their endpoints inside the piece, counting each hanging branch at its attachment. The path children have at most half the vertices. A larger child can only be a hanging branch with one exterior edge, and will halve at the next split. Each child inherits at most one old edge and one new edge. With $`m=2n-1`$ vertices, depth $`D\le 2\lceil\log_2 m\rceil+1`$ suffices.

Each piece has at most three children and at most $`r^2`$ source coordinates. An estimate state is a tuple of exterior indices of $Q$ with at most $`w^2`$ possibilities. A transition consists of that state, the child states, and the local bit when the separator is an observed leaf. It requires agreement on all inherited indices. Its weight $a$ is the local entry of $Q$. Retain only transitions used in some positive complete run on some input. The root has an empty exterior index. For a fixed state the inside run on a given inside input is unique if it exists. Otherwise the same positive exterior could be spliced onto two runs, contrary to unambiguity. Splicing works also when there are two exterior edges, since the whole exterior assignment may be held fixed.

Fix a piece $v$, a retained state $s$ and a source coordinate $i$. For an inside run let $M_v$ be the product of its local estimate weights and let $`g_{vi}`$ be the exact partial source contraction on its bits. Put

```math
b_{vsi}=\max_{\text{inside runs at }s}g_{vi}/M_v,\qquad
x_{vi}=g_{vi}/(M_v b_{vsi})
```

with $`x_{vi}=0`$ if the maximum is zero. This convention always gives $`g_{vi}=M_v b_{vsi} x_{vi}`$ and $`0\le x_{vi}\le1`$. The maxima are over finite sets and just specify constants of the representation.

For a fixed transition, $`M_v=a\prod_j M_j`$, where $j$ ranges over child pieces. At coordinate $i$, a source summand selects one child coordinate $`i_j`$ for each $j$ and has local coefficient $T$. In the normalized recurrence replace $T$ by

```math
c=\frac{T\prod_j b_{j,s_j,i_j}}{a b_{vsi}} . \qquad (3)
```

Use zero if the denominator vanishes. For this particular summand choose a maximizing inside run independently in every child. They combine with the fixed transition, since all child states are fixed. The resulting parent value of $`g_{vi}/M_v`$ is at least the numerator of (3) divided by $a$. Thus $`0\le c\le1`$, including the zero case. Distinct summands may use different maximizers in this argument. Substitution shows that $`x_{vi}`$ is exactly the sum of these coefficients times the corresponding child products. There are at most $`r^3`$ terms per coordinate. At the root, on the accepted domain, $`M_v=Q`$ and

```math
2^{-2B}\le x_{\rm root}\le1 .
```

The lower bound uses (1) twice, including for the maximum. Internal positive $x$ values may still be arbitrarily close to zero.

## Keep endpoints, including an absolute floor

Set

```math
K=128r^3,\qquad \delta=2^{-2B-6}K^{-m},\qquad q=1+1/(16m).
```

Carry one pair of endpoints $`[f,h]`$ per coordinate. Given child endpoints, evaluate the normalized recurrence first on the lowers and then on the uppers to give $`s_0,t_0`$. Round $`s_0`$ down to $f$ and $`t_0`$ up to $h$. Use zero at zero. In $`(0,\delta)`$ use zero and $`\delta`$, respectively. In $`[2^j,2^{j+1})`$ above the floor use a mesh of $`2^j/(16m)`$ and keep exact grid points. For argument $y$, rounding down returns at least $`q^{-1}y-\delta`$ and rounding up returns at most $`qy+\delta`$.

For a piece of $p$ vertices the following bounds hold.

```math
q^{-p}x-\delta K^p\le f\le x\le h\le q^p x+\delta K^p . \qquad (4)
```

The inner bounds are monotonicity. For the outside bounds compare child uppers to $`q^{p_j}x_j`$ and lowers to $`q^{-p_j}x_j`$. Every entry in these comparisons is in $`[0,2]`$ by induction, since $`q^m\le e^{1/16}\lt11/10`$ and $`\delta K^m\le1/64`$. A product of up to three such factors has one-sided error at most $`12\delta K^{p-1}`$ by changing one factor at a time. Missing factors are ones. Coefficients are at most one. The ideal products acquire the common factor $`q^{\pm(p-1)}`$. After rounding, the additive cost is at most $`12q r^3\delta K^{p-1}+\delta\le\delta K^p`$, also covering a leaf with no child errors. This proves (4).

At the root the additive error is at most $`x/64`$. Therefore $`f\ge(9/10-1/64)x`$ and $`h\le(11/10+1/64)x`$, giving $`h-f\le f`$. At internal nodes no such inequality is required. The number of endpoint values per coordinate is $`H=O(m(1+B+m\log(2r)))`$ by counting meshes up to two. A label consisting of a state and all endpoint pairs has at most

```math
L=w^2 H^{2r^2}
```

possibilities per piece. These labels can be fixed in advance. The target does no real comparisons on an input.

## Exact recovery without multiplying the lists

Use the [first-power correction identities](../cr-joins/construction.md#lists-add-at-products) from the same pinned review. Here the two endpoints replace a relative estimate with a fixed proportional error. Write $`d=h-f`$ and $`x=f+d z`$, setting $`z=0`$ for a flat interval. Maintain a real list $`C_z`$ with squared norm $`1-z^2`$.

In a fixed transition and child label tuple, expand the normalized recurrence after substituting $`x_j=f_j+d_j z_j`$. For each summand choose a nonempty subset of its children to use the second term, and use the first term elsewhere. This gives

```math
x=s_0+\sum_i a_i Y_i,\qquad
t_0=s_0+\sum_i a_i,\qquad a_i\ge0 ,
```

where $`Y_i`$ is the product of the selected deviations. If $`d\gt0`$, use the following list of observations and weights.

| Observation | Weight |
|---|---|
| One | $`(s_0-f)/d`$ |
| $`Y_i`$ for each choice | $`a_i/d`$ |
| Zero | $`(h-t_0)/d`$ |

They are nonnegative, have total weight one and mean $z$. If $`d=0`$, just use zero of weight one. For constants zero and one take the lists $`(1)`$ and $`(0)`$, respectively. For products and weighted averages use concatenation as follows.

```math
C_{uv}=(C_u,\ u C_v),\qquad
C_z=\bigoplus_i\sqrt{p_i}\,(Y_i-z,\ C_{Y_i}),\qquad z=\sum_i p_i Y_i .
```

The last formula includes the two constant observations. Squaring the first gives $`1-u^2+u^2(1-v^2)`$. Squaring the second gives $`\sum_i p_i(1-2zY_i+z^2)=1-z^2`$. At a product only one child supplies a list entry. All other children supply a deviation or one. For each accepted input the final list is

```math
\sqrt{Q b_{\rm root}}\left(
\sqrt{f-d},\ \sqrt{d/2}(1+z),\ \sqrt{d/2}\,C_z\right). \qquad (5)
```

The endpoint comparison at the root makes these coefficients real. Its squared norm is $`Q b_{\rm root}(f+dz)=P`$. The empty sum of accepting runs on a rejected input gives the zero vector.

## Compiling the same witness on all inputs

At each piece keep gates per label for one, the deviations and all list entries, **each masked by that label and multiplied by** $`\sqrt{M_v}`$. To compute in a case, multiply one already scaled gate from each child, inserting its scaled one if unused. Include the local bit indicator if present, and multiply by $`\sqrt a`$. A linear combination of these products gives each gate with its scale exactly once. All square roots are constants in a case. At the root the scale already supplies $`\sqrt Q`$. Empty input scopes fold into coefficients.

Sum the case gates into the same slots for their outgoing label, padding with zeros. They do not interfere. For fixed inside input and outgoing state, two positive cases would give distinct extendible inside runs or two endpoint computations on one run. The former contradicts splicing and the latter contradicts deterministic rounding. Root labels are likewise disjoint. Use one fixed binary bracketing of child scopes at each separator, including the local observed bit if present. The choice is independent of every state and every summand. Suppressing empty and unary scopes gives one binary tree on all the bits.

If $U$ bounds the number of slots per coordinate in a child, $`(7r^3+2)(2+3U)`$ suffices in its parent. Starting from one, take $`U_*=(45r^3)^D`$ globally. The number of cases per piece is at most $`2L^4`$, counting outgoing and child labels. There are at most $`r^2`$ coordinates each with $`O(r^3)`$ observations. Reuse the case mean and child gates. Thus the shared amplitude DAG including its outputs has at most

```math
S=O\big(mL^4 r^5(U_*+1)\big)
```

edges and gates. At any edge the gates on that scope span the columns with exterior assignment and output coordinate as joint column index by expanding from above, hence the joint rank is at most $S$. There are at most $`U_*+2`$ real outputs. For one self-product, distribute through sums and pair the corresponding children at products, memoizing equal-scope pairs, with literal pointwise products at leaves. A pair of gates with fan-ins $a,b$ contributes at most $`(1+a)(1+b)`$ edges. Even rebuilding all caches separately and adding the final links costs $`O((U_*+2)(S^2+1))`$, proving (2). This uses [the explicit square convention](../cr-scope/scope.md#edges-and-sharing) at `53fe687748feab72029df70c98ab5ecc5ab58c3d`.

## Comparison and checks

[Hanneforth, Maletti and Quernheim, Definition 4.1 and Proposition 4.2](https://arxiv.org/pdf/1702.00304v3#page=9) give weight pushing and invariance for weighted tree automata. Formula (3) pushes constants on the paired state space after dividing by each accepting run of a different network. We take maxima of **summed source coordinates** and use an absolute floor even when a positive interior entry has arbitrarily large negative logarithm. [Colcombet and Lombardy, Theorem 2](https://arxiv.org/pdf/1910.02164#page=2) supply an unambiguous tropical separator between comparable max-plus and min-plus automata. That hypothesis includes a min-plus majorant. The theorem here converts a given small estimate into an exact square list under ordinary sum and product. It does not infer the estimate from the source alone.

[Lean](Gauge.lean) checks the coefficient inequality from the maximizing bound, the three-factor error estimate, endpoint comparison, three-child expansion and normalization of observation weights. Five axiom reports at trust zero list `propext`, `Classical.choice` and `Quot.sound`. [Python](gauge.py) checks 72 normalized tables and assignments with zero scales and extreme ratios. It evaluates both binary and ternary joins on a four-bit control with a global parity guess. Exactly 12 of 16 words are accepted. Rational pairs representing a weight and a signed scalar check all 1,117 aligned output slots on accepted words, with 16 uses of the absolute floor and eight flat intervals. The control supplies the correct tag to the arithmetic calculation by checking both guesses. It does not compile a general tree. The balancing, splicing, global induction and size accounting are hand arguments. Independent review and priority are open.

With `T` the ticket directory relative to the repository root, run

```sh
python3 -B "$T/gauge.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Gauge.lean")
node graph/github_math.cjs "$T/gauge.md"
```
