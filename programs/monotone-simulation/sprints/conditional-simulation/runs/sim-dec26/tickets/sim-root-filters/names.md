# How many named positions can one filter certificate use?

This tests [the two-law requirement](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/filters.md#what-failure-implies-for-the-same-laws) on the fixed [common laws](regions.md#fixed-distributions-in-one-restricted-context). All outputs, graphs and price bounds are fixed before drawing any input. We allow full knowledge of the laws in choosing them. The certificate can be chosen **after** seeing a positive row. The family below permits dependence on entire supplier responses. It limits how many terminal positions a piece can distinguish by name when deciding to retain some intermediate word.

## Test family

A menu ORs pieces, each an AND of filters. A filter on a joint observation $x$ offers a set $`\mathcal D(x)`$ of distinct words, a signed predicate $F$ on them and a count cutoff $M$. In [the original model](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/filters.md#which-count-is-charged), a layered graph reads columns in block order, requires certain actual bits to be one at each step and emits one bit per position. The obstruction uses only the resulting property

```math
 x\le y\quad\Longrightarrow\quad\mathcal D(x)\subseteq\mathcal D(y).
 \qquad (1)
```

It therefore also allows positive preprocessing. Cutoffs, graph sizes, signed gates and both list lengths are bounded by some fixed polynomial in $n$. Call a piece live on a row if **each** of its filters emits at least one word. Define the two events

* $A$ on a positive row means that some piece has an accepted word in every filter.
* $B$ on a negative row means that in each piece some filter has at most its cutoff of distinct words and every one is rejected.

Use the complete context, with the positive samples $`X=I\cup A_0`$ and the paired upper samples $`Y=J_i\cup A_0\cup\{e\}`$. Here $`A_0`$ denotes the filler called $A$ in [the construction](regions.md). Lower executions on $`W\cup A_0`$, $`W\subseteq J_i`$ of size $l$, are false **executions**, not members of the positive law. No property on a fabricated tuple is required.

Fix $`0\le t\le t_*`$ and $`0\le b\le\lfloor s/2\rfloor`$. On each positive row with a live piece require the existence of **one** live piece and a set $S$ of at most $t$ named coordinates with the following property.

For any simultaneous relabeling within blocks that fixes $S$, every filler position and the stable positions, consider the relabeled low data. Require the following only if they occur as a genuine supplier execution with the relabeled observations. Each filter in that same piece emits at least one word at Hamming distance at most $b$ from **some** word between the relabeled $V$ and $X$. The choices can differ across filters and executions. There is no relabeling rule for the signed answers, which can be arbitrary.

The observations in this hypothesis include the seven words, both paths, the common query, the separate endpoint used in the trace, the head at each child value and all their unary addresses. One may also require agreement after relabeling for **all** [terminal subword probes at all addresses](patch.md#all-downward-terminal-probes), and all root subwords at the common start. The uncomputed ideal child, the answer of $h$, internal gates of the supplier and an oracle for positive minimality are outside these observations. Even the full probe tables are allowed in the symmetry condition. A construction reading them would still have to pay for all gates.

For example, a piece may test the entire shape of those responses, use the exact labeled filler and inspect individual terminal positions along a path naming at most $t$ of them jointly. If it retains an intermediate word on every passing execution, the path on a positive row certifies this condition. The rule allows independently designed circuits and dependence on much more than the original column counts. It is a restriction on availability of at least one output on relabeled inputs, rather than on their wiring or on optimal circuits for $h$.

## Two laws and a sharp comparison

Write $`p_t=\binom{d_0-t}{D}/\binom{d_0}{D}`$ as in [regions (1)](regions.md#essential-positions-and-the-price-of-avoiding-names), where $`D=3r`$ and $`d_0=\lfloor\eta k/32\rfloor`$. For these **same** distributions every such menu satisfies

```math
 \Pr_-[B]+q_t\Pr_+[A]\le1,\qquad\space
 q_t=(1-1/m)(1-O_\eta(rt/m))p_t,\qquad q_0=1 .
 \qquad (2)
```

Use the middle expression for $`t\gt0`$ with the constant of the stock union bound. In fact (2) holds with $A$ enlarged to the event that some piece is live. Consequently at zero names no inverse-polynomial excess over one is possible. With names the maximum excess is between $`1-(1+1/m)p_t`$ and $`1-q_t`$ for positive $t$. Thus its complement is $`(1+o(1))p_t`$. In particular no such menu can have both guarantees everywhere on this context. This assertion includes $`t=t_*=\Theta_\eta(k)`$. For $`t=o(k)`$ the fraction $`p_t`$ is $`2^{-O_\eta(rt/k)}=n^{-o(1)}`$. For a single named coordinate a positive advantage of order $`r/k`$ is already possible. The distinction between exact coverage and weak separation matters here.

### Why most words cannot be discarded

Fix a filler with a live piece and take its certificate before selecting $i$. With probability at least $`q_t`$ the set $S$ misses $`B_i\cup E_i`$, simultaneously for all its filters, by [the common list](regions.md#essential-positions-and-the-price-of-avoiding-names). Use one such entry. Swap the $D$ elements of $`B_i`$ with any fixed $D$ elements of $`C_i`$ in block zero. In each regular block $`1\le j\lt s`$, omit one freely chosen member of $`P_j\cup\{z_{ij}\}`$ outside $S$. The original low terminal omitted $`z_{ij}`$, so these changes are implemented by permutations fixing $S$ in each block. Cyclic rotations of just the unnamed positions of each of these small sets suffice. This gives $l$-sets $`W\subseteq J_i`$ in number

```math
 K=\prod_{j=1}^{s-1}(a+1-|S\cap P_j|)\space
 \ \ge\ (a+1)^{s-1-t/a}.
 \qquad (3)
```

Use the chord between zero and $a$ of $`z\mapsto\log(a+1-z)`$. The simultaneous supplier proof gives the exact low execution for **every one** of these permutations, including the extra probe comparisons. Their observations are below those of the paired upper row. In particular both paths have equal addresses and each data word is a subset. For masked probes compare the same fixed masks and input addresses using positivity. The graphs need not decide if a proposed trace is attainable.

For each such execution and each filter in the piece take one promised output. By (1) every one reaches the upper. On the small sets in regular blocks the relabeled $V$ and $X$ coincide, so any intermediate word is forced to have exactly the selected pattern. For a fixed output at most $b$ regular blocks can contain any discrepancy. Thus it can witness at most

```math
 \sum_{j=0}^b \binom{s-1}{j}(a+1)^j\space
 \ \le\ 2^{s-1}(a+1)^b
```

of the choices. Every filter there emits at least

```math
 2^{-(s-1)}(a+1)^{s-1-t/a-b}
 \qquad (4)
```

distinct words. Since $`l\ge k/2`$, $`a=\lfloor\eta l/(16s)\rfloor`$ and $`t\le d_0/16`$, eventually $`t/a\le s/8`$. Also $`\log(a+1)=(3/2+o(1))\tau`$. Thus (4) is $`2^{\Omega(s\tau)}`$, greater than any fixed polynomial. The chosen piece prevents $B$ on that negative, regardless of the actual signed answers. At $`t=b=0`$ the leading logarithm of (3) is $`(3/2+o(1))s\tau`$. Count distinct projected words, with no charge for repeated paths to the same word.

Average over the shared filler **once**. The law on negative rows is the product with the uniform entry before mapping to the observation. The probability of failure of $B$ is at least $`q_t`$ times the probability of a live piece. This proves (2) without a loss for the number of filters, pieces or choices of $S$. It holds also after averaging over independently randomized menus satisfying the same bounds.

### A matching family and why names are shared

For the lower estimate on the attainable excess, require any fixed $t$ elements of $`B_*`$ to be present. Use one piece with one graph offering every $l$-subset of the terminal $V$ containing those names. A counter in block order with the take transition forced at each name costs $`O(m(l+1))`$ edges up to a constant for the seven column bits. It emits the full terminal on a positive, with the same property on any allowed relabeling fixing those names. Use the constant one target and cutoff one. Under the ordinary assumption one may instead use $h$. Every true sample passes. When the names avoid $`B_i`$, the negative has at least $`\binom{l+s-t}{s}`$ emissions, which is superpolynomial since $`l-t=\Theta(k)`$. Otherwise the filter is empty. The uniform accuracy in [regions (1)](regions.md#essential-positions-and-the-price-of-avoiding-names) gives the claimed comparison. At zero names equality in (2) can be attained. At positive $t$ the additive error compared with $`1-p_t`$ is bounded by $`O_\eta((1/m+rt/m)p_t)`$. For $`t=1`$ we have $`1-p_t=D/d_0`$.

If **each filter** may take a different single name with unrestricted union inside the piece, take one filter as above per position of $`B_*`$. The positive samples pass every one and every negative sample misses a position. This gives exact guarantees on these laws at polynomial cost, including the product of the number of graphs and all gates per graph. The conjunction of just the indicated raw bits also separates. This control concerns the two supports. It is not a full-context upper bound.

## Actual acceptance under one conflict rule

Ordinarily an upper input exceeding the cutoff just lacks a soundness guarantee. Here is a case where (2) also bounds the **compiled circuit**. Use [the two-level assembly](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/calls.md#two-levels-of-additive-labels) with polynomially many bins at each level, and require a signed source's positive output to be one if both signs of any one position are present. This holds for the explicit [conflict guard](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/calls.md#why-the-price-is-at-least-the-multiplicity) which leaves the value on exact words unchanged. Its cost is linear in the word length beside the signed DAG, with no depth restriction.

Let the numbers of bins be $`M_1,M_2`$. For a filter with more than $`M_1M_2`$ distinct emissions, **every** first map has a bin containing more than $`M_2`$ words. In this bin **every** refining map has a subbin with two different words. They disagree somewhere, both signs are supplied and the nonempty guard passes. The ordering AND of first maps, OR of bins, AND of refinements, OR of subbins therefore accepts. Each filter of the chosen piece on the negative samples above satisfies this bound by (4). On positive inputs the compiled menu can accept only if some piece is live, since each filter requires a nonempty subbin. Thus with compiled answer $C$,

```math
 \Pr_-[C=1]\ge q_t\Pr_+[C=1].
 \qquad (5)
```

This gives actual zero directed advantage or worse at zero names. The same tagged graphs attain the previous bounds with this guard. Equation (5) also holds for any other positive implementation which needs a live piece for acceptance and forces acceptance when one piece exceeds its polynomial output capacities throughout. For a signed source able to reject a conflict, only (2) has been shown in general.

## Scope and checks

The family is restricted by a **joint** availability certificate, even if all signed predicates are small on exact words. It does not include all possible tests that refer to the actual circuit. For instance checking whether the projected data extend to a **true** lower history with a fixed set of labels can violate the certificate. The examples also use a specially modified supplier. An optimal supplier for the family could avoid the example. These laws witness a failure for a family of filters at a feasible joint context, not the hard laws against unrestricted positive circuits that would follow from rank failure.

[Names.lean](Names.lean) checks the passage to an upper emission, the multiplicity inequality, the obstruction to a small filter in a piece, common-law averaging with integer counts and the separate-name control. Run [names.py](names.py) with [regions.py](regions.py) beside it. The finite example checks 546 one-name restrictions forcing conflicts, 258 choices of menus depending on the filler and 1,536 bounds on the number of projections close to a given approximate output. Equations (2)–(5) at the stated asymptotic parameters are hand proofs.
