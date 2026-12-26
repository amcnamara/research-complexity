# What the rare output patterns must encode

**GLOBAL · candidate for [global](../../../../../../OBLIGATIONS.md).** Consider a single joint positive map from the [balanced Hall pair](https://github.com/amcnamara/research-complexity/blob/038ca8bd99a02aeace2cfa2a1eee0880dc72d097/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/native.md#a-balanced-pair-of-orbits-from-matching). Suppose no positive output word is contained in any negative output word. This is necessary for any increasing target, even if comparison with target orbits uses different representatives on every input. I show that choosing the cheaper of the two signs **separately for each coordinate** must still leave linear total entropy. This lets us use estimates for one small circuit at a time, with no bound on its number of minterms.

## Price and hardness throughout this ticket

Use $`r=2h-1`$ rows and columns, all plants $`R\times C`$ with $`|R|=|C|=h`$ and all complements of permutation matrices. Use the uniform law on each class. Inputs are indicators of present cells. Charge the $S$ gates of one shared binary AND and OR DAG with $N$ designated outputs, free constants, inputs, wires and fan-out. Allow nonuniformity, arbitrary depth, sharing and redesign. In the native application $`N=\binom v2`$.

Use the external [Cslib Frontier matching lower bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81) at the December 25, 2026 pin. Only the complete board consequence is needed. Take $`0\lt\gamma\lt1`$ small enough that at every sufficiently large side $l$, exact perfect matching costs strictly more than $`2^{\gamma l}`$ binary positive gates. The polynomial input and constant count fits by taking a strictly smaller exponent than in the external result. See [source audit](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) and [build coverage](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md). This is a named external public Lean input. I have not rebuilt it here.

The same strict cost applies to separation on the balanced pair of parameter $l$. Interchange gates and constants to dualize a separator. It accepts all permutations and rejects every board missing a whole $`l\times l`$ rectangle. Pad an arbitrary side-$l$ matching input with an isolated dummy diagonal of length $l-1$. A Hall obstruction gives an empty rectangle of dimensions $j$ and $l+1-j$. Split the added indices into $l-j$ rows and the other $j-1$ columns. No added diagonal hits the enlarged rectangle. A perfect matching extends directly. This is the pinned balanced reduction at identical gate cost.

For definiteness impose

```math
\eta=\gamma/1000,\qquad S+N+1\le 2^{\eta h},\qquad
\epsilon_h=2^{-4\eta h}. \qquad (1)
```

For $`h/4\le l\le h`$, every positive test of size at most $`2^{2\eta h}`$ on the smaller pair has plant acceptance minus negative acceptance **less** than $`\epsilon_h`$, eventually. Indeed the two classes are separately transitive under row and column permutations. A drop $`\delta\gt0`$ would give an exact separator by [orbit amplification](https://github.com/amcnamara/research-complexity/blob/038ca8bd99a02aeace2cfa2a1eee0880dc72d097/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/support.md#from-one-bad-pair-to-a-cut-of-the-relation). For a test of price $s$ use

```math
L=\left\lceil8(2r^2+1)/\delta^2\right\rceil,\qquad
Ls+2L^2\ \text{gates at most}. \qquad (2)
```

For each pair the sum of test differences on independent random relabellings is positive except with probability at most $`\exp(-L\delta^2/2)`$ by Hoeffding. Union bound over at most $`2^{2r^2}`$ pairs. Hardwire good relabellings and threshold the number of successes above the maximum on negatives by unary prefix counts. With $`\delta=\epsilon_h`$, (2) costs at most $`2^{(16\eta+o(1))h}\lt2^{\gamma l}`$. No random circuit or symmetry on gates is required.

## A two-sided table

For coordinate $i$ put

```math
a_i=\Pr_{\rm plant}[f_i=1],\qquad
b_i=\Pr_{\rm negative}[f_i=0],\qquad
m_i=\min(a_i,b_i),\qquad u_i=1-\max(a_i,b_i).
```

The mean gain at that position is $`u_i-m_i`$. For binary entropy $H$ in bits I claim that for all sufficiently large $h$ under (1),

```math
E=\sum_{i=1}^N H(m_i)\gt\gamma h/16. \qquad (3)
```

Let $I$ consist of the indices with $`a_i\le b_i`$ and $J$ the rest. On plants record the set $P$ of ones in $I$. On negatives record the set $Q$ of zeros in $J$. By entropy subadditivity the two table entropies $`E_P,E_Q`$ sum to at most $E$. For each side retain patterns of self-information at most four times its table entropy. Each retained family has mass at least $3/4$ by Markov and size at most $`2^{4E_P}`$ or $`2^{4E_Q}`$ respectively. A zero-entropy side retains its sole pattern.

For each retained $P$, list those retained $Q$ for which **some** negative word with this $Q$ has all bits of $P$. Call this list $`\mathcal B_P`$. On an output vector $z$ test

```math
\bigvee_{P\ \mathrm{retained}}
\left(\ \bigwedge_{i\in P}z_i\ \land\space
\bigwedge_{Q\in\mathcal B_P}\ \bigvee_{j\in Q}z_j\right). \qquad (4)
```

Take a retained positive and its own $P$. For each listed $Q$, the negative witness already contains all its ones in $I$, so noncontainment forces a positive one among $Q$. Conversely a retained negative containing $P$ fails the clause for its own $Q$. Empty clauses and empty conjunctions have their usual Boolean values. These are nonuniform tables, with no tests for equality or complements at evaluation.

Thus the composed test has drop at least $1/2$ at price at most

```math
S+4(N+1)2^{4E}.
```

Here all output gates are reused across (4). If (3) failed, (2) with constant gap at the original parameter would give exact separation for $`2^{(\eta+\gamma/4+o(1))h}`$ gates, a contradiction. The argument does not use independence between coordinates. Counting only a sparse part of the output on **one** chosen side would lose the freedom to take the minimum in (3).

## Checks

[Patterns.lean](Patterns.lean) proves acceptance and rejection in (4) for arbitrary families restricted to their retained members, with the two index sets as separate types. Run from the root with the pinned Lean 4.19.0 toolchain.

```sh
d=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../$d/Patterns.lean)
python3 -B "$d/patterns.py"
```

The printed assumptions are contained in `propext`, `Classical.choice` and `Quot.sound`. [patterns.py](patterns.py) checks all 11,272 nonempty ordered family pairs and coordinate splits satisfying noncontainment on three bits. The entropy, gate price, orbit amplification and application of matching are hand deductions.
