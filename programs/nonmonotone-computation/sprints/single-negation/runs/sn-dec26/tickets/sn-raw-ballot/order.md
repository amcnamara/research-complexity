# Ordering rejecting inputs

Keep the [raw model and notation of (1)](extraction.md#removing-the-controls-without-losing-the-budget). Here is a condition giving polynomial cost at **exactly the allowed budget** $`q=\lceil\log_2(r+1)\rceil`$ for every pattern, including the patterns with hard mark ranks. A converse on five positions identifies the price of demanding this condition universally.

## A positive comparison suffices

Use a positive circuit of size $u$ for a cover $`C\ge f`$. We may take $`C\le B`$ by intersecting with $B$ at one more gate when the upper cofactor is available. Include any such cost in $u$. Let

```math
Z=\{x:C(x)=1,\ f(x)=0\}.
```

Every member has $G=1$. Suppose a positive circuit of size $v$ on **two raw seed words** defines a strict partial order $`\prec`$ on $Z$ with

```math
x\prec y\ \text{or}\ y\prec x\quad\Longleftrightarrow\quad
f(x\lor y)=1\qquad (x,y\in Z).                                    \qquad (5)
```

There is no correctness requirement on other pairs. This condition implies

```math
S_q(T_0)\le t(2l+2b_0+u+2)+t^2(l+b_0+v+1)
       +2t^3(t+1)+2t(M+1)+6(M+1)+q.                              \qquad (6)
```

Together with (1), this has one exponent independent of the pattern if $u,v$ are polynomial in the supplied seed parameters.

**Proof.** Write $`p_i=w_i^\wedge`$ for the meet at edge $i$ and $`U=\bigvee_i A(w_i^\vee)`$. Compute the flags $`C_i=C(p_i)`$ and $`D_i=C_i\land G(p_i)`$. Return one if $U=1$. In the remaining discussion assume $U=0$. The active edges $`D_i=1`$ carry exactly the words in $Z$ among the meets. Any comparable two have to be apart. Otherwise a crossed join would dominate both meets, making $A=1$ there since their join has $f=G=1$. In particular every chain has length at most $r$, regardless of repetitions.

Let $R$ be the length of a longest chain on the active edges, zero for an empty set. For each candidate $i$ compute the height $`R_i`$ on the sublist of active $j$ satisfying $`A(p_i\lor p_j)=1`$. Then

```math
T_0=U\lor\bigvee_i\left(C_i\land [R_i\ge R]\right).               \qquad (7)
```

* If $`f(p_i)=1`$, its join with each active meet has $f=G=1$, so the sublist is the entire active list.
* If $`C_i=1`$ but $`f(p_i)=0`$, this sublist consists exactly of active elements comparable with $`p_i`$. Each chain in the sublist extends by inserting $`p_i`$. Every element below it precedes every element above it. Thus $`R_i+1\le R`$, including when the sublist is empty.

This proves (7). On $U=1$ the auxiliary tests can take arbitrary values.

**Gate count.** The first term of (6) pays for meets, joins, both frozen runs, covers, active flags and $U$. The next pays for all ordered pair comparisons, pair joins, lower cofactors and restricted flags. For each of $t+1$ lists with flags $`F_j`$, start $`P_{1,j}=F_j`$. For $`k=1,\ldots,t-1`$ use

```math
P_{k+1,j}=F_j\land\bigvee_i(P_{k,i}\land[p_i\prec p_j]).
```

The OR over ending positions gives the height cut. No directed path can repeat an active word. Each update costs at most $2t$ binary gates per ending position and the height tests need at most $t(t-1)$ more per list, within $`2t^3`$ per list. Use constants for cut zero and cuts beyond $t$. For each $`k=0,\ldots,M`$ form the OR of $`C_i\land [R_i\ge k]`$ using at most $2t$ gates. The [shared binary selection](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/ballots.md#both-lists-and-their-cost) reads the positive cuts of $R$. One NOT per level chooses the next branch, paying at most four binary gates per internal node and two per leaf including accumulation with $U$. No other NOTs are used.

## When is such an order possible?

For $`x\in Z`$, let $`I(x)`$ consist of maximal rejecting words above $x$. They all belong to $Z$ by monotonicity of $C$. Two such sets intersect exactly when the corresponding join rejects. Ignoring circuit price, (5) is possible precisely when the maximal members of $Z$ admit a linear order in which **all** $`I(x)`$ are intervals.

Indeed distinct maximal members have accepting join, so (5) puts them in a total order. If the first and third of three ordered maxima extend $x$, but the middle one does not, it must be comparable with $x$. Either direction would force $x$ comparable with an extending maximum, by transitivity. Conversely orient disjoint intervals from left to right. For the asserted existence of a positive circuit with unrestricted price, a true comparison remains true under increasing either argument within $Z$, since the two intervals can only shrink. OR the positive terms for all true pairs. This last construction need not be efficient.

Here are two ways of meeting the **paid** hypothesis.

* If every $`I(x)`$ is a singleton and all maxima involved have a common weight $w$, then $`A(x\lor e_i)`$ gives the complement of bit $i$ of that unique maximum on $Z$. Here $`e_i`$ is a unit word and $G(x)=1$. Obtain the other sign by testing for at least $`l-w`$ ones among the other complement bits. Use constant answers for thresholds outside the feasible range. Prefix counting for every omitted position costs at most $`l^2(l+1)`$ gates per word besides $`lb_0`$ for the probes. Lexicographic comparison on the two pairs of signed lists needs at most $`6l`$ further gates by processing low significance first. The singleton condition is exactly that $C$ rejects the meet of any two **distinct** maximal rejects.
* A nontrivial interval example has $`l\ge3`$, $`A=\bigwedge_i x_i`$, $`B=G=C=\bigvee_{i=1}^{l-1}\bigwedge_{j\notin\{i,i+1\}}x_j`$ and $f=A$. Use $`H=A\lor(B\land u')`$ with NOT output $`u'`$. The missing positions of a surviving rejection are a singleton or an adjacent pair. Orient $x$ before $y$ if some split has $x$ all ones to the right and $y$ all ones to the left. This is a positive comparison of cost at most $4l$ by shared prefixes and suffixes. The cover costs at most $`l^2`$. Compatibility need not be transitive, since the adjacent pair overlaps each of its two singleton subsets. This is a correctness control with an easy seed. The [summary obstruction](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/ballots.md#every-circuit-on-the-summaries) still applies after extension on the hard patterns, by setting the old seed inputs and switches to zero.

## The limit of demanding exact comparisons

The obstruction below allows **arbitrary positive flags on the entire raw input**, one per position. In (7) these are the $C_i$. They need not come from a local $C$. Keep the positive join override for the supplied seed. Require only the following on the original pairing problem $`T_0`$, or on its raw extension restricted to the old seed slice.

1. When the override vanishes and just one edge has an accepting meet, that position must be flagged.
2. On a rejecting input, the graph on flagged positions with adjacency given by acceptance of the join of the two meets admits a transitive orientation.

The orientation may be chosen for free after seeing the whole input. No particular chain computation or comparison wiring is required. If the joint positive flag cost is $P$, then for **any** increasing nonconstant one-NOT seed $f$ and **any** pattern with five apart edges there is a seed $`f'`$ with only five more input bits and ten more binary gates for which these requirements imply

```math
S_0(f)\le P+b_0+5.                                               \qquad (8)
```

Take a new vector $y$ of five bits indexed cyclically and let

```math
h(y)=\bigvee_{i=0}^4 (y_i\land y_{i+1\bmod 5}),\qquad
f'(x,y)=f(x)\lor h(y).
```

The guard is unchanged and the lower cofactor is $`A'=A\lor h`$. Use five ANDs, four ORs and one final OR. Select five apart edges and put $`(x,e_i)`$ at both endpoints of selected edge $i$. Put zero elsewhere, fixing the external control coordinates to the old seed slice. Call the resulting positive projection $`X(x)`$. On it the override is $A(x)$ and the answer is $f(x)$. No edge joins two different selected pairs.

If $`f(x)=1`$ and $A(x)=0$, keep only one of the five pairs at a time. All other meets reject since $f(0)=0$. The unique selected pair must be flagged. By monotonicity all five are therefore flagged on $`X(x)`$. If $`f(x)=0`$, all five flags cannot hold together. Their induced graph would be the chordless five-cycle, since joining two singleton tags tests cyclic adjacency. A transitive orientation on a triangle-free graph permits no directed path of two edges. Sources and sinks cannot alternate around an odd cycle. This argument still works if other positions are flagged too.

Consequently $A(x)$ OR the conjunction of the five projected flags computes $f$. The flags are shared. One lower run, four ANDs and one OR prove (8). In the other direction, if last-NOT deletion is polynomial, flag each actual accepting meet by a positive circuit. On rejecting inputs the graph is empty. Thus the universal polynomial version of these **two requirements** is equivalent to polynomial last-NOT deletion, already on a fixed pattern of five isolated pairs. The reduction also applies on any chosen pattern from the parent with five apart edges.

**Price under unrestricted redesign.** These requirements are optional. On any pattern the pairing problem for $`f'`$ is exactly the OR of the old pairing problem and $`\bigvee_i h(y_i^\vee)`$ over the edges, since $h$ is increasing. Setting all five tags to zero recovers the old problem. The extra answer costs at most $15t$ positive gates, counting five joins, nine gates for $h$ and one place in the OR per edge. This bypass works at every NOT budget before applying (1).

For five isolated pairs, $q=3$. Counting marked edges in [the two-list calculation](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/ballots.md#both-lists-and-their-cost) gives $`S_3(T)=O(l+b_0+1)`$ even for the extended tagged seed. In particular, subject to the [reviewed sparse matching input](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md), take $`l=N`$, $`b_0\le N^a`$ and $`S_0(f)\ge N^{2a-o(1)}`$ along infinitely many lengths for fixed $a\gt1$. Then $`P\ge N^{2a-o(1)}`$ while unrestricted cost at $q$ is $`O(N^a)`$. This rules out a nearly linear transfer into such flags. The numerical example has bounded exponent and gives no superpolynomial separation.
