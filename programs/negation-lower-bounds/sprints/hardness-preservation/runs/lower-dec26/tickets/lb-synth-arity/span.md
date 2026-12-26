# Positive real weights at the same span

**Transfer for COPY.** An increasing multislice on $r$ distinct Boolean signals with arbitrary real weights at least one and real span $D$ can be replaced by at most $2r+1$ ordinary threshold gates with finite repetitions and **one** ordinary multislice of span at most $`\lfloor D\rfloor`$. There is no charge for the length of a repeated list. Alternatively all added threshold gates can be replaced by polynomially many binary AND and OR gates, even when the coefficients have no given bit bound. The latter version has polynomially many wires as well. The outer multislice still has a free table.

This is a gate conversion on the entire cube. It is independent of [the proposed descent](https://github.com/amcnamara/research-complexity/blob/3c3dc553a562e7bea56c832a0ad5c6872886b613/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-arity/descent.md) and of any matching premise. The conversion allows arbitrary depth and shared subcircuits. It does not assert that a single new list of the original wires suffices without computing auxiliary signals.

## Definitions and a sharper parameter

Merge repetitions of an incoming signal by adding their weights. Deduct constant-one contributions from the two endpoints and drop constants. Let $x$ be the $r$ remaining formal inputs, $`w_i\ge0`$ their weights and $`W(x)=\sum_i w_ix_i`$. Even if only some patterns occur in the original circuit, restoring repetitions defines a bit $F$ on the full formal cube. Require $F$ increasing and

```math
F(x)=1\ \Longrightarrow\ W(x)\ge a,\qquad
F(x)=0\ \Longrightarrow\ W(x)\le a+D. \qquad (1)
```

The base $a$ is real and $`D\ge0`$. Both endpoints are free. The interval contains at most $`d+1`$ integer counts when its span is $d$. An ordinary multislice uses unit weight per input **position**, with repeat positions permitted. Each gate costs one, descriptions, wires, constants and fan-out are free. The following stronger choice of output span also handles zero weights if all formal inputs are counted.

```math
t=\max\left\{|S|:\sum_{i\in S}w_i\le D\right\}. \qquad (2)
```

For strictly positive weights one may divide the weights, base and span together by the smallest weight. After normalization to minimum one, $`t\le\lfloor D\rfloor`$. When $t=r$, just use $F$ as the entire table on the $r$ inputs with span $r$ and base zero. Constants include the empty case.

Otherwise take $S$ to consist of the $t$ cheapest signals, breaking ties arbitrarily. Let $b$ be the next weight. Then $`b\gt0`$ and $`D\lt b+\sum_{i\in S}w_i`$. Raise all smaller weights to $b$ and divide by $b$. With $`E=\sum_{i\in S}(b-w_i)`$, the new weights $`v_i=\max(w_i,b)/b`$ are at least one and the same $F$ obeys (1) with

```math
A=a/b,\qquad D'=(D+E)/b\lt t+1 .
```

Indeed the score before division increases by between zero and $E$. This step charges every small coordinate, including a zero coefficient that can still affect the rule inside the interval.

## Keep one position per signal

It suffices to have $`v_i\ge1`$, lower endpoint $A$ and upper endpoint strictly below $`A+t+1`$. Define $`R(x)=\sum_i(v_i-1)x_i`$ and the following $r+t+2$ increasing bits.

```math
z_j(x)=[R(x)\ge A+j-r],\qquad j=0,\ldots,r+t+1 .
```

For **arbitrary** pairs of vectors $x,z$ use a final gate with total count $`M=|x|+|z|`$ and rule

```math
G(x,z)=[M\gt r+1+t]\ \lor\ \big([M\ge r+1]\land F(x)\big).
\qquad (3)
```

This defines a single increasing table, with base $r+1$ and span $t$, even if the extra bits are inconsistent. The occurrence of $F$ in its definition specifies table entries. It is not another gate or oracle in the circuit.

* If $F(x)=1$ then $`R(x)\ge A-|x|`$. All indices through $`r-|x|`$ pass, so $`M\ge r+1`$.
* If $F(x)=0$ then $`R(x)\lt A+t+1-|x|`$. Only indices strictly below $`r+t+1-|x|`$ can pass, so $`M\le r+1+t`$.

Thus $`G(x,z(x))=F(x)`$. This uses the lower endpoint inclusively and strict overflow above the upper one. Negative or oversized cutoffs cause no change. The extra bit count is at most $2r+1$ since $`t\lt r`$. The last list has at most $3r+1$ positions. In particular its width counts only the difference of thresholds, even if the original weights are irrational.

## Two ways to pay for the auxiliary bits

**Free finite lists.** For a threshold $`[\sum u_i x_i\ge y]`$ with $`u_i\ge0`$ choose a positive integer $M_0$ large enough that every strict miss has scaled shortfall greater than $r$. This exists on a finite cube. Use integer multiplicities $`\lceil M_0 u_i\rceil`$ and integer threshold $`\lceil M_0 y\rceil`$. A hit survives, including a tie. A miss gains at most $r$ from rounding. Omit zero coefficients and handle extreme thresholds by constants. A threshold is a span-zero slice. Only the individual threshold bits are rounded. Rounding the original multislice at this scale could enlarge its span.

**Polynomially many positions.** [Beimel and Weinreb, Theorem 2.5](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=5) gives polynomial-size positive circuits for monotone weighted thresholds. Their Claim 2.2 and preceding discussion cover the finite representation issue. See also the [journal record](https://doi.org/10.1016/j.ipl.2005.09.008). Here is a size argument for the precise nonuniform setting.

For one nonconstant test choose nonnegative coefficients and a nonnegative threshold with value at least threshold on all true words and at most threshold minus one on false words. Positive rescaling of the given test suffices. The feasible polyhedron has a vertex, since it is nonempty and contains no line. Equivalently minimize the sum of the nonnegative unknowns and take a vertex of the compact minimizer face. At a vertex use $r+1$ independent tight rows. The entries and right-hand sides are in $`\{-1,0,1\}`$. Cramer's rule, clearing the common determinant, gives nonnegative integer parameters of at most $`O((r+1)\log(r+2))`$ bits by the determinant bound. This is an existence and description estimate only.

Write the integer threshold as $T$, choose $B$ bits with $`2^B\gt T`$ and all coefficients below $`2^B`$. Add the nonnegative constant $`2^B-T`$. At each binary column count the active coefficient bits, the constant bit and the unary incoming carry. The outgoing unary carry at index $j$ is the threshold at $2j$ on this count. Carries stay at most $r+1$ by induction. Starting with zero carry, the final first carry bit is exactly the answer. All count thresholds at each column cost $`O((r+1)^2)`$ binary positive gates by unary addition. Thus $`O((r+1)^3\log(r+2))`$ gates suffice per threshold. The original auxiliary lists need never be written. This argument makes no algorithmic assumption about access to arbitrary reals.

## Replacing a whole circuit

For size $s$ on $m$ bits, every distinct-input count is at most $m+s$. Substitute once per gate in topological order and share the output. With free repetitions the cost is at most $`s(2(m+s)+2)`$ gates. With binary auxiliary gates it is $`O(s(m+s+1)^4\log(m+s+2))`$, with at most $`3(m+s)+1`$ positions on each final multislice. Equal output wires can be buffered by unary identities when distinct nodes are wanted. The bounds are uniform in the tables and weights. A subexponential size remains subexponential for $`m=O(h)`$ at exponent scale $h$. A fixed ambient polynomial remains a fixed polynomial, possibly with a higher degree.

The parameter (2) is sharp for a **single fixed monotone encoding** required to serve all rules at a common base and common final endpoints. Take base zero, vary the rule, and inspect a chain from the empty set up to the $t$ cheapest positions. At each of these $t+1$ words both answers are possible across rules. So the encoded counts must be in the final flexible band. Two distinct chain words must be distinguished by the encoding, since some compatible rule separates them (use an increasing principal upset OR the mandatory overflow). Monotonicity therefore increases the integer count at each step. The final span is at least $t$. This sharpness statement imposes common encoding and endpoints across rules. Ordinary redesign of a circuit for one fixed output is more permissive.

## Verification

[Span.lean](Span.lean) proves `repeatThreshold` for arbitrary nonnegative real coefficients, `compileGate` for real span strictly below $t+1$ after normalization, and `cheapest` for a supplied set of the $t$ cheapest positions and a positive next weight satisfying strict overflow. The last gate is monotone and clipped on **every** formal input pair. The finite sorting choice, case $t=r$, counting gates in a shared DAG, polynomial bit-size implementation and common-encoding sharpness are hand arguments. Each declaration passed with only `propext`, `Classical.choice` and `Quot.sound`.

[span.py](span.py) tested 10,951 parameter choices, including 5,028 with a zero weight and 2,106 where the sharper span beats division by the minimum positive weight on a strictly positive vector. Of the 10,951 cases, 3,040 use the direct full table. On the rest the test checks 62,404 input words, including 7,670 endpoint ties, and 40,111 admissible increasing rules. By grouping auxiliary patterns by weight, the checks cover 56,287,520 formal inputs of final tables. The cases include huge coefficients and negative lower endpoints. Finite testing is separate from the general proof.

### Replay from the repository root

Use elan on PATH with the [pinned setup](https://github.com/amcnamara/research-complexity/blob/ffae9cd401d69024dd71ee27d32d163ac8db9d04/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py) for CSLib Frontier `377e003c2f0a2316cacab66131eab604dc40ad76`, Lean 4.38.0-rc2. Only its Mathlib dependencies are imported. I reused the built packages from the [previous replay](https://github.com/amcnamara/research-complexity/blob/d780ea26554ac68537ce405ca4f6ac5433af9634/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/verification.md#replay-from-the-repository-root).

```sh
set -e
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-arity"
python3 -B "$ticket/span.py"
scratch=$(mktemp -d)
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py "$scratch"
(
  export ELAN_HOME="$scratch/elan" LAKE_CACHE_DIR="$scratch/lakecache"
  export MATHLIB_CACHE_DIR="$scratch/mathcache" LEAN_NUM_THREADS=3
  cd "$scratch/frontier"
  lake build $(awk '/^import / {print $2}' "$ticket/Span.lean")
  lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Span.lean"
)
```
