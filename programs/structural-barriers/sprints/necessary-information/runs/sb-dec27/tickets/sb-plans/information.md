# How much information is needed to reproduce the choices?

[Model and sign convention](replay.md) · [Forecast](prediction.md)

Here is a second obstruction for **all interleavings**. It concerns decisions as functions of the physical word, with the randomness fixed. An analyst may see almost the entire word for free, choose the remaining indices in any adaptive order, and use **all three bits of the current group** to predict its plan. A saving requires a linear amount of additional information per set of remaining groups, down to sets of order $`\eta n`$. This differs from charging the time for which a plan remains open.

## A sequential prediction experiment

Use all algorithmic tapes and a preselected independent array of correctness signs per position as a single random variable $W_0$. With a finite read cap the array can be finite. This fixes the plan vector and report as functions of the uniform physical word. The tapes may include the reader coins for all hypothetical questions. Under the backward comparison in (5) the same divergence bound applies with $W_0$ in place of $W$. One can draw $`W_0,B`$ jointly from their actual marginal in the reference, then generate the physical word from the reconstructed answers by the backward channel. The entropy term for $B$ given $W_0$ is still at most the cap plus one bit.

Choose a random set $S$ of groups using $W_0$ and independent coins only. Suppose each index belongs with probability $r$ conditional on $W_0$, where $`0\lt r\le1`$. No independence between inclusions is required. Give the analyst initial data $H$ consisting of $W_0$, the selection data, any independent prediction coins and all original triples outside $S$. Optionally provide a discrete advice variable $U$ about the entire experiment. Then repeat until $S$ is exhausted.

1. Select any still hidden $i$ and specify a function $`f_i:\{0,1\}^3\to\{-1,1\}`$ from all information available so far.
2. Reveal the true triple $`X_i`$. Use $`f_i(X_i)`$ as the prediction of the original plan $`F_i`$. Retain the triple for subsequent decisions.

A resulting prediction can thus use the whole current triple. Step 2 gives no correctness feedback about the prediction. No other truths are revealed in this step. The analyst may use a different order from the observer and unbounded computation. This is an analytical experiment. Neither the truths nor the advice are supplied to the actual reader.

Write $`a=\mathcal H(U\mid H)/(nr)`$ for advice entropy in nats per expected hidden group. Define $e$ as expected prediction errors divided by $`nr`$. It suffices to count only errors on groups where $`R_i\ne0`$. With $`A=\mathbb E FR`$ and $`\gamma=(3\eta+1/n)\ln 2`$ as in the replay,

```math
\boxed{|A|\ \le\ 2e+5\sqrt{2(\gamma/r+a)}+4\sqrt{2a}.}
\qquad (6)
```

There is no pilot parameter in (6). Only (2), the conversion of a saving to a positive $A$, requires agreement on hits. In particular one can also test the final actual first-hit labels of unrestricted protocols this way.

## Consequences at every scale

Suppose the saving is at least $`\epsilon-o(1)`$ for a fixed $`\epsilon\gt0`$. Take any $r$ satisfying

```math
600(\ln2)\eta/\epsilon^2\le r\le1 .
```

For this range $`5\sqrt{2\gamma/r}\le\epsilon/2+o(1)`$. By (2) and (6),

```math
2e+9\sqrt{2a}\ \ge\ \tfrac52\epsilon-o(1).
\qquad (7)
```

Three cases illustrate the strength of this bound.

* Without advice, even this analyst makes at least $`5\epsilon/4-o(1)`$ errors per expected hidden group on relevant positions.
* For exact reproduction, advice must have conditional entropy at least $`25\epsilon^2/648-o(1)`$ nats per expected hidden group. The same holds with $`o(nr)`$ expected mistakes. This includes any common summary that allows the choices to be recovered in some order using the triples as above. For example, $`o(nr)`$ shared bits cannot explain a saving even if one bit affects the plans in every group.
* Taking $`U=F_S`$ gives an entropy lower bound even given every unhidden input and all randomness. The operational statement is stronger. Plans determined by each group's own input alone can have large conditional entropy given $H$ but require no advice in this experiment.

These are necessary properties of schedules. Advice entropy is not a compulsory part of the actual report.

## Proof by one-group inversion

For a fixed decision table $f$ define

```math
J_f(x)=\frac18\sum_{z\in\{0,1\}^3} f(z) J_z(x)
```

using the eight functions from [the replay contrast](replay.md#a-contrast-for-each-local-truth). For fixed $x$ only four terms are nonzero. Two have magnitude $64/9$, two have magnitude $80/9$. Thus $`|J_f|\le4`$. The inverse identity, by linearity, gives

```math
\mathbb E_{\rm uniform} J_f(X)=0,\qquad
\mathbb E_{K(\cdot\mid Y)}[f(X)\tau(s(X,Y))-J_f(X)]=0.
\qquad (8)
```

Use two reference experiments. First take the actual marginal of $`H,U,B`$, then give the marked truths their product backward law determined by $`W_0,B`$. The expected conditional divergence of the true marked triples from this product is at most

```math
n\gamma+I(X_S;U\mid H,B)\le n\gamma+\mathcal H(U\mid H).
```

Indeed, without $U$, conditioning on the outside inputs costs at most the original divergence by the chain rule since the reference is product given $`W_0,B`$. Adding $U$ increases the expected conditional divergence by exactly that mutual information.

At each step of the adaptive reveal process the reference has the single-group law in (8), even given all previous reveals. The next index and table are fixed before this reveal. The actual sum of conditional divergences in this order is bounded by the same budget, since the order and tables are deterministic from the initial information and the successive triples. Use the second centered test in (8), bounded in magnitude by five. Pinsker and Cauchy–Schwarz over the expected $`nr`$ steps bound its normalized mean in absolute value by $`5\sqrt{2(\gamma/r+a)}`$.

For the second comparison take the actual marginal of $`H,U`$ without the report and use independent uniform marked triples. The expected conditional divergence is exactly $`I(X_S;U\mid H)\le nra`$ since under the actual law the hidden triples are uniform given $H$. Applying the first test in (8) in the same adaptive order bounds the normalized actual mean of $`J_{f_i}(X_i)`$ by $`4\sqrt{2a}`$. The tests add to the predicted sign times $`R_i`$. Changing to the true sign costs at most $`2e`$. Its normalized expectation is $A$ by the inclusion probabilities conditional on $W_0$ and the independent set selection. This proves (6).

## A structural consequence for cycles

For fixed $W_0$ put a directed edge $`j\to i`$ for distinct groups if varying only triple $j$ can change the plan in $i$. Any graph containing these edges also works. A set inducing no directed cycle can be used as $S$ with zero prediction errors and no advice. Choose a topological ordering of that set. All outside triples and earlier predecessors are known. The current plan is a function of these and the group's own triple, since changing other inputs one at a time cannot affect it. The analyst can compute its table.

Suppose for every fixed tape there is a fractional cover of the vertices by acyclic induced sets with total weight at most $q$. This is the usual fractional dichromatic number bound. Draw a set with probability proportional to its weight with denominator $q$, giving any leftover probability to the empty set. Trim the chosen set by independent thinning per vertex to give inclusion exactly $`1/q`$ to each. This is possible since the initial probabilities are at least $`1/q`$. Thinning preserves acyclicity. Now (6) gives

```math
|A|\le5\sqrt{2q\gamma},\qquad
\rho\ge46/27-\tfrac53\sqrt{2q\gamma}-o(1).
\qquad (9)
```

So a uniform bound $`q=o(1/\eta)`$ precludes every fixed saving. In particular, if each plan depends directly on at most $D$ other triples, one may take $`q=D+1`$. In a uniform random permutation retain each vertex that comes before all its in-neighbors. Its chance of retention is at least $`1/(D+1)`$ and each retained edge goes backwards in permutation order. The same construction uses out-neighbors for a bound on how many plans one triple affects. A single acyclic network may have arbitrarily many dependencies per vertex and arbitrarily long delays. More generally, even graphs with large cyclic parts admit the advice test if conditioning on a small common summary allows such sequential recovery.

In (9) the edges are **functional** dependencies after fixing randomness. A short list of physical predecessors in a computation may conceal dependence through their internal states on many original triples. Counting only wires feeding the last operation would not justify the bound.
