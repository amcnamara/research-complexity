# How much of the input must the retained history reveal?

**TABLE · candidate for independent checking.** Let $`n=\binom v2`$ and $`k=\lceil v/2\rceil`$. Native HALF-CLIQUE is the increasing bit $F$ asking for a clique of size at least $k$ on $v$ labelled vertices. Identify an input $x$ with its present edges. Use zero at other lengths and handle finitely many exceptions separately.

Assume an exact ordinary source of eventual size $`n^A`$ with one fixed exponent. Count binary AND and OR and every unary NOT, including on inputs. Constants, wires and fan-out are free. Everything below is deterministic and nonuniform with no depth bound. We study a specified prefix of that source. We obtain a characterization **conditional on small projected history lists**. No such prefix with the desired savings follows here from ordinary size alone.

## The interface

Follow [the signed suffix construction, (5) and (6)](https://github.com/amcnamara/research-complexity/blob/80b2d1a3c5118b72ecb3f28e8094ff398ea0ec2d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-sharing/boundaries.md). Retain the first $q$ NOTs in a topological order. Their outputs $`u_i(x)=\neg g_i(x,u_{\lt i}(x))`$ use positive $`g_i`$ on raw and preceding formal inputs. Form one physical conjunction

```math
G(x,u)=\bigwedge_{i=1}^{q}(g_i(x,u_{\lt i})\lor u_i).
```

Its sibling at the final AND is the signed answer $H$. This is a De Morgan DAG on raw and formal literals from computing both polarities of binary gates and swapping at each remaining NOT. It satisfies $`H(x,u(x))=F(x)`$ with genuine signs. Write $N$ for all raw labels appearing negatively in $H$, $h$ for the number of their incident vertices, and $D$ for the formal indices appearing negatively. Label counts refer to the specified syntax after removing branches with no proofs.

A proof selects one tagged child of an OR and both slots of an AND, terminating at literals and true constants. A proof of $G$ enabled at $`x,u(x)`$ uses only true leaves. Write $s$ for its raw support. Its formal support is exactly the set of ones of $`u(x)`$. Each such one is forced by its own factor. For every enabled proof,

```math
s\subseteq y\subseteq x\quad\Longrightarrow\quad u(y)=u(x). \qquad (1)
```

Indeed, induct on the retained gates. For equal preceding outputs, a zero of $`g_i`$ at $x$ persists downwards. A one has an enabled proof from its factor since $`u_i(x)=0`$. Its raw leaves persist in $y$, and its formal leaves persist by induction.

Count just the occurrence of $G$ at the final AND. There is **one request** there. The signature consists of $`s\cap N`$ and the formal support intersected with $D$. Intersecting the request with the available labels of $G$ changes nothing in this formula. Allow any set of retained enabled proofs covering every true input, even one selected proof per true input with no computational charge for selection. This includes discarding proofs never used by a successful table on true inputs. For any raw test set $U$ put

```math
\mathcal A_U=\{s\cap U:\text{retained proofs at true inputs}\},
\qquad W_U=|\mathcal A_U|,\qquad W=W_N .
```

For the count of retained signatures the bounds are $W$ and $`2^q W`$. The unpruned syntax can require more. A **positive continuation** is a positive circuit $P$ with $`P(x,u(x))=F(x)`$ on all inputs. Every exact table compilation using only these retained NOTs supplies one by cutting their outputs. We also allow other positive continuations. We do not require behavior on unrealizable formal inputs.

**Claim.** For any such source and any prefix, if $W$ is polynomial, a polynomial positive continuation exists **if and only if** $`h=O(\log n)`$, using the external sparse matching lower bound below for necessity. With a central weight jump as defined next, polynomial $W$ already implies the stronger $`|N|=O(\log n)`$ and suffices unconditionally given the source. In either sufficient case the budget is $q$ NOTs. A growing saving requires $`\lceil\log_2 n\rceil-q\to\infty`$ with all size exponents fixed. This also makes $`2^q`$ polynomial.

## A jump on a central weight

Suppose the transcript depends only on weight and changes from $`w-1`$ to $w$, with $`n/3\le w\le 2n/3`$. More generally suppose every size-$w$ input differs in transcript from all its immediate predecessors. By (1), **every** enabled history proof at that weight has $`s=x`$. Otherwise one could drop an edge outside $s$.

Fix the edge set $K$ of a particular $k$-clique. Set $`d=\binom k2`$, $`M=n-d`$, $`a=w-d`$ and $`b=|N\setminus K|`$. All extensions of $K$ by $a$ edges are true. Even after thinning, the exact number of different raw projections on this slice is

```math
\sum_{j=\max(0,a-M+b)}^{\min(a,b)}\binom bj
\ \ge\ 2^{\min(\lfloor b/2\rfloor,a,M-a)} . \qquad (2)
```

The projected edges of $K$ are fixed. A choice of $j$ marked optional edges can be filled out exactly in the indicated range. For the inequality take as many disjoint marked pairs as the exponent and choose one edge of each pair independently. Fill with a common set outside the pairs. Even the **enablement functions** for different realized raw keys are different on the slice. On the witnessing input its key is present and every other key is absent. This last statement merges formal tags by OR within each raw key.

Some $K$ gives $`b\ge(1-d/n)|N|`$ by averaging over its vertex set. Since $`d/n\to1/4`$, both $a$ and $`M-a`$ are linear in $n$. It follows that $`\log_2 W\ge c|N|-1`$ for some absolute $`c\gt0`$ at all large jump lengths. Conversely $`W\le2^{|N|}`$ everywhere. Thus polynomially many raw keys at these lengths are equivalent to logarithmically many negative raw labels. The argument applies to refinements that preserve the jump.

## A small continuation from the list

Let $R$ be the set of $h$ endpoints. For each $`S\in\mathcal A_N`$ and $`J\subseteq R`$ form the fixed word $`Y=S\cup(N\cap\binom J2)`$. In this branch use $`y=(x\setminus N)\cup Y`$. Take the OR of

```math
\left(\bigwedge_{e\in Y} x_e\right)
\land G(y,u(x))\land H(y,u(x)). \qquad (3)
```

All raw negative literals are now constants. Every negative formal literal reads the actual retained input $`g_i(x,u_{\lt i}(x))`$, a positive wire on the cut inputs, shared across all branches. For the guard $`G(y,u(x))`$ use fresh evaluations at $y$.

If a term holds, $`y\subseteq x`$ and $`u(y)=u(x)`$ by (1) applied to an enabled guard proof at $y$ with the supplied formal values, also enabled at $x$. Hence $`F(y)=1`$ and $`F(x)=1`$. Conversely, at a true input take $S$ from any covering proof and $J$ from the vertices in $R$ of an actual $k$-clique. The resulting $y$ contains $s$ and the clique. Thus (1) gives the right transcript and all three tests pass. No online search for a proof or a clique is part of (3).

For $B$ binary source gates and $`B_{\rm pre}`$ in the retained prefix the whole cost is at most

```math
B_{\rm pre}+q+W\,2^h(2B+2q+|N|+3). \qquad (4)
```

Both polarities cover the positive guard inputs as well as the answer. The remaining charge covers factors, the raw conjunction, combining each term and the final OR. Alternatively enumerate all $`Y\subseteq N`$ directly for $`2^{|N|}`$ branches, using $`Y=x\cap N`$ for completeness. This works for every prefix, in particular at the central jump. The endpoint enumeration in (4) adds a history support to [NATIVE's clique intersection](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/support.md). Its labels are the negative ones remaining **in the signed answer**, whereas NATIVE counts the negations omitted by a whole signed circuit.

This is a redesign of the continuation with the same prefix. It does not bound the cost of computing every original table entry. In particular the number of reached pairs of physical gates and requests and the maximum number of signatures over **all** such pairs in (6) of the earlier construction remain separate charges.

## The lower bound for an arbitrary retained prefix

Here $U$ can be **any** edge set, even unrelated to $H$. Write $`h_U`$ for its number of endpoints. If a positive continuation of size $p$ exists, put

```math
r=\min\{\lfloor h_U/48\rfloor,\lfloor \sqrt v/100\rfloor\}.
```

For all sufficiently large $r$, with the absolute $`\kappa\gt0`$ below, we claim

```math
W_U\ \ge\ 2^{r+1}\qquad\text{or}\qquad
p+3r+2\ \ge\ 2^{\kappa r}. \qquad (5)
```

This result does not assume a weight transcript, a bound on $q$, or an efficient way to produce the list. It uses no ordinary size hypothesis. For polynomial $p$ and $`W_U`$, (5) forces $`r=O(\log n)`$. Since $`\sqrt v/100`$ eventually exceeds every fixed multiple of $`\log n`$, it forces $`h_U=O(\log n)`$. Take $`U=N`$ for the claim above.

**External premise.** The pinned public Lean statement [degreeThree_lower_bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107) and [its circuit model](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Definitions.lean#L42-L89) supply one sequence of bipartite hosts on two copies of $`[r]`$ of degree at most three. At every large $r$ any monotone circuit for perfect matching on all subgraphs of that host has at least $`2^{\kappa r}`$ nodes including inputs. Write $`e_1,\ldots,e_m`$ for the host edges. The host itself must have a perfect matching, since otherwise constant zero suffices. Hence $`r\le m\le3r`$. We use just this nonuniform theorem. See the [earlier build receipt](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md).

### A projection that tolerates high pins

Use $`2m`$ positions with a control $`c_i`$ and datum $`d_i`$ each. The predicate asks whether one can skip exactly $m$ positions, all with high control, so that the remaining data **in order** describe a subgraph with a perfect matching. A high control permits skipping and does not require it. The all-high input is true.

If at most $m$ of the $`4m`$ inputs are pinned high, take an $m$-set of positions containing all indices touched by those pins. Set controls to its indicator and data there high. The only allowed skip set is now that set. Wiring the remaining data in order to the $m$ edge variables gives the full promised matching problem. This works even for pins on both kinds of bits.

### Realize the projection on prescribed labels

As in [the forest argument for omitted negations](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/support.md), take a spanning forest of $U$ on its incident vertices. One bipartition side has at least $`h_U/2\ge 8m`$ vertices. Select $`8m`$ distinct such vertices as leaves, each linked to one chosen forest neighbor on the other side, called its center. Centers can coincide. Pair these $`8m`$ designated links into $`4m`$ pairs. Choose one live link per pair, one pair for each control or datum. For each of the $`2^{4m}`$ choices make the following restriction. Constants outside the links may depend on the choice.

Build a graph of $k$ parts, without edges within a part. Each center is a singleton core part. Isolate every unused leaf and all spares outside the parts. Except for isolated vertices, a $k$-clique must be a transversal. Give edges between different parts the value one unless excluded by the rules below or reserved for a live link.

* For each live input use one two-vertex part with alternatives zero and one. Its one vertex is its selected leaf. The edge to its own center reads that bit. The zero alternative is always available.
* For each position $i$ use one part of records $`(j,a)`$, where $`0\le j\le m`$ counts earlier kept positions. The action $a$ skips, keeps without marking, or keeps and marks. Let $`\delta(a)`$ be zero for a skip and one otherwise. Require $`j+\delta(a)\le m`$, initially $`j=0`$ and finally $`j+\delta(a)=m`$. Enforce these unary restrictions by deleting records and the update $`j'=j+\delta(a)`$ on successive parts by pairwise compatibility. A skip requires the one alternative of its control. Marking requires the one alternative of its datum.
* For each of the $r$ left vertices use a part naming one of its incident host edges. Enforce distinct right endpoints across these parts. When a part names $`e_t`$, require of every position record that **if** it keeps with $`j+1=t`$, it marks. This is a pairwise test. Each $t$ occurs at exactly one keep by the counter rule.

Complete the number of singleton core parts to $`k-6m-r`$. This fits all centers since $`k-6m-r\ge8m`$. The vertices needed beyond one per part are bounded, including unused leaves, by

```math
4m + 2m\cdot3(m+1) + 3r + 4m
\ \le\ 54r^2+45r\ \le\ \lfloor v/2\rfloor .
```

The live links have distinct leaves and never carry a compatibility test. All unselected designated links are zero. The other edges of $U$ can be constants of either value. Thus this is a restriction with each live bit appearing just once. A transversal certifies exactly the desired skips and a matching on high retained data. Conversely take such skips and matching, mark their matching positions, use the actual bit values in the input parts and fill the records and core. This gives a clique. These parts implement a local witness as in [the single-port construction for HC](https://github.com/amcnamara/research-complexity/blob/8ae934dd6fc30795cd5a9b55945c6c917d483e9e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md), here arranged so that later pins can all be skipped.

### Force many different projections

For each choice take its top $x$ with all live links high. It is true. Assume $`p+3r+2\lt 2^{\kappa r}`$. If **any** enabled history proof at this top touched at most $r$ live links, keep those links high. All its other raw leaves are already fixed high. The matching projection after these pins has the same transcript by (1). Fix the formal inputs of $P$ to this one word. This leaves a monotone circuit correct on every host subgraph with at most $`p+m+2`$ nodes, allowing one input node per edge and two constants. This contradicts the premise.

Consequently every retained proof at each top uses at least $`r+1`$ live links. The projection to $U$ specifies those choices of pairs, since all unselected links are zero. One projected key can therefore serve at most $`2^{4m-r-1}`$ of the tops. Coverage of $`2^{4m}`$ choices proves (5). This is a counting argument over fixed restrictions, with zero error and no distributional assumption.

## Consequences and boundaries

* A small positive continuation alone forces exponentially many projected keys on every sufficiently spread set in the range of (5). Conversely $`W=1`$ alone says very little. With the empty prefix $G$ is true and the only history key is empty for any ordinary source. A small positive continuation then contradicts (5) with $U$ all edges.
* With a weight-only transcript and a polynomial continuation, a central jump is necessary at every sufficiently large native length. Otherwise fix a matching restriction in the central third as detailed below. This excludes evasion by choosing only very early or late jumps.
* For other prefixes (5) concerns endpoint spread. On $`O(\log n)`$ endpoints there can still be $`\Theta(\log^2 n)`$ labels. The sufficient construction (4) really assumes a polynomial list. Neither direction is a lower bound on arbitrary implementations with a different history. A positive answer may already have $`N=\varnothing`$.

For the central restriction in the second item take $`r'=\lfloor v/100\rfloor`$ and its sparse host. Make a complete core of size $`k-r'`$, one leaf per host edge, and spares. Join leaves just when their host edges have distinct left and right endpoints. Each leaf sees the entire core with one link variable for that edge. The spare vertices are independent and have no leaf neighbors. Even joining a spare to the whole core cannot give a $k$-clique through it for large $`r'`$. Thus matching is equivalent to a $k$-clique. Before spare links, the weight at the all-high top is at most $`\binom{k+2r'}2\lt n/3`$ for large $v$. The number of available spare-to-core links is at least $`(v-k-2r')(k-r')\gt n/3`$. Add fixed such links to put the all-low input at $`\lceil n/3\rceil`$. All weights now lie in the central third, since there are at most $`3r'`$ variables. If the weight transcript were constant there, fixing the formal inputs of $P$ would contradict the same premise. See also [the more general interval test](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md).
