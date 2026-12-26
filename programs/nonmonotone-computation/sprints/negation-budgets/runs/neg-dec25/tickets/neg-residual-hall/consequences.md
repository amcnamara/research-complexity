# What changes when every permutation must pass?

All decisions in this note concern nonuniform binary monotone Boolean DAGs. The main input is the [candidate separator bound](separator.md), which uses no external matching lower bound. The classification for arbitrary visible weights below also invokes a selected-host theorem on its sparse side. No classification of unrestricted circuits follows.

## Two different promises

| Required yes inputs | Required no inputs | Polynomial range for the deficit $w$ |
|---|---|---|
| Boards with a perfect matching and at most $w$ missing cells | Boards without a perfect matching and with at most $w$ missing cells | $`w=O(n\log n)`$ by the [dense interval comparison](https://github.com/amcnamara/research-complexity/blob/e88fa28ab5b55ae32027882a0e62939eab948256/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-045058-alignment.md#dense-inputs) and its selected-host converse |
| Every permutation | Boards without a perfect matching and with at most $w$ missing cells | $`w=O(n)`$ by the argument below |

The first construction isolates low-degree rows by colors and guards each same-color pair by requiring one high-degree row. A permutation at $`n\ge3`$ has **all** rows below $`\lceil n/2\rceil`$. With fewer than $n$ colors some pair necessarily fails the guard. With all permutations required, monotonicity forces acceptance on **all** positives even if the circuit can choose its answers on intermediate negative weights.

Let $`S(n,w)`$ be minimum size for the second promise. On a negative, [Hall's theorem](https://doi.org/10.1112/jlms/s1-10.37.26) gives an empty rectangle with sides adding to $n+1$. Fill all cells outside it. This remains negative, contains the original board and has $`j(n+1-j)`$ missing cells, where $j$ is the smaller side. Such a board is maximal negative, since adding one edge inside leaves exactly enough columns on either side to match all remaining rows. Thus the second promise is equivalent to requiring just the permutation positives and the maximal negatives of both orientations with

```math
1\le j\le\lfloor(n+1)/2\rfloor,\qquad j(n+1-j)\le w .
```

For $`w\lt n`$, constant one suffices. Otherwise let $d$ be the largest such $j$. Testing Hall inequalities through $d$ on both shores gives size $`n^{O(d)}`$ as in [family 040](https://github.com/amcnamara/research-complexity/blob/894672ab87f60cce13e9f095bff15c6f40f9cb3b/branches/monotone-matching-between-two-edge-count-layers.md#a-polynomial-upper-near-the-exact-count). Apply the separator theorem with $`k=\min(d,\lfloor n^{1/16}\rfloor)`$. This shape is required since the area increases up to the midpoint. For all sufficiently large $n$,

```math
 n^{k/200}\lt S(n,w)\le n^{O(d)},\qquad
 \min(\lfloor w/n\rfloor,\lfloor(n+1)/2\rfloor)\le d\le 2w/n.
```

In particular the cost for $`w=\Theta(n\log n)`$ is $`n^{\Theta(\log n)}`$ despite the polynomial circuit in the first row of the table. A sequence with unbounded $`w/n`$ has no single polynomial bound. A ratio tending to infinity gives eventual superpolynomial cost.

## The first NOT on an overlapping matching panel

On a retained board put $`g=[|E|\ge b]`$ with $`b\gt n`$, $`b\le n^2`$. A monotone correction $M$ must agree with perfect matching at every disagreement of $g$ and the target. Every permutation is below the threshold, so it must pass. High negatives must fail. Conversely those two conditions suffice by upward closure of the permutation positives. Thus the cost is $`S(n,n^2-b)`$.

This is exactly the predicate priced in [the parent interface](https://github.com/amcnamara/research-complexity/blob/c7e1df0a6e5811f577d19a1c820d9f5830bd03eb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-repair/interface.md). Supply the one shared $M$ to every former NOT consumer, keep $g$ and return the majority of $`g,M`$ and the continuation's reply. It uses at most $`\mathrm{size}(M)+4`$ extra binary gates and one fewer NOT. Conversely a legal continuation that returns its query on disagreement makes even repeated adaptive calls on the **same** board simulable by wires there. Its lower bound counts all binary gates outside the calls, including accessible monotone prefixes. This does not rule out opening the continuation or changing the data.

For the OR of two side-$`m`$ panels sharing a rectangular set of $r$ edge bits, take $`N=2m^2-r`$, $`h=\lfloor N/2\rfloor`$ and first signal $`[|E_{\rm original}|\gt h]`$. For a retained literal square of side $n$ with $`n^2\gt h`$, [equation (3) of the parent](https://github.com/amcnamara/research-complexity/blob/c7e1df0a6e5811f577d19a1c820d9f5830bd03eb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-repair/matching.md#the-median-reduces-exactly-to-dense-negative-tests) identifies the minimum over every valid exterior completion as

```math
S(n,w),\qquad w=n^2+m-n-h-1 .
```

The parent forces at least $`m-n`$ exterior ones and low weight on every permutation. A dummy diagonal attains these requirements. Since $`n=\Theta(m)`$ in this range, $`w=O(n)`$ holds **exactly** for $`n-\sqrt h=O(1)`$. Thus no growing additive side excess above the weight bound admits polynomial repair for every continuation in this model. At full side $n=m$ the deficit is $`\lceil r/2\rceil-1`$, so the exact polynomial regime is $`r=O(m)`$. Zero overlap is immediate by disabling the other panel. The earlier gain at $3m$ shared bits stands.

## An exact criterion for visible weights containing the permutation layer

Let $`W_n\subseteq\{0,\ldots,n^2\}`$ contain $n$. Give one monotone circuit all $`n^2`$ edge bits, requiring correct matching decisions at every weight in $`W_n`$. The circuit may depend on $`W_n`$. Subject to the selected-host input below, polynomial size with one fixed exponent across lengths is equivalent to

```math
\max_{b\in W_n,\ b\ge n}
\min\left(\frac{b-n}{\log_2 n},\frac{n^2-b}{n}\right)=O(1). \qquad (4)
```

This includes disconnected weight sets. The constants in the size bound can depend on the bound in (4).

**Upper bound.** Every required weight lies either at most $`n+O(\log n)`$ or at least $`n^2-O(n)`$. AND the two lists of Hall tests. For the dense end use the second row of the table. For the sparse end use [the supervisor's sparse argument](https://github.com/amcnamara/research-complexity/blob/e88fa28ab5b55ae32027882a0e62939eab948256/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-045058-alignment.md#sparse-inputs). Both lists accept every perfect matching at every weight.

In detail, reject isolated vertices by positive incidence tests. With at most $n+z$ edges and no isolates, at most $z$ rows have degree at least two and at most $2z$ rows meet a column of degree at least two, by counting excess degrees. All remaining rows belong to isolated pairs. Hardwire $`O((n+1)2^{3z})`$ row sets realizing all membership patterns on every set of at most $3z$ exceptional rows. Uniform independent subsets miss a specified pattern with probability at most $`1-2^{-3z}`$ per draw and there are at most $`3^n`$ patterns. A deficient set agrees with one tested set off the isolated pairs, which make equal contributions on both sides. So the sparse tests catch every failure there, including weights below $n$ by isolation. No weight selector is needed.

**Common padding argument.** Embed a side-$`a`$ matrix $X$ by adjoining a dummy diagonal of side $`n-a`$ and zeros elsewhere. If $X$ has a perfect matching, the padded input contains a permutation. A negative $X$ has an empty rectangle with $j$ rows and $`a+1-j`$ columns. Add all dummy columns to that empty rectangle. This misses the dummy diagonal, and filling outside the rectangle gives a negative supergraph of weight $`n^2-j(n+1-j)`$. Every integer weight between the embedded weight and this final weight is attainable by adding edges, keeping the obstruction. Thus a required negative at **one** weight in that range forces rejection of the embedded point. Rejection at a lower weight alone would not force rejection of a larger board.

**Dense comparison weight.** For $`b\in W_n`$ with $`b\ge n^2/2`$, put $`a=\lfloor n/2\rfloor`$ and

```math
k=\min\left(\left\lfloor\frac{n^2-b}{n}\right\rfloor,\lfloor a^{1/16}\rfloor\right).
```

When $`k\ge1`$, use the one-orientation separator on side $a$. Every initial weight is at most $`a^2+n-a\le b`$ for large $n$. For a deleted rectangle on $k$ rows the final weight is at least $`n^2-kn\ge b`$. Hence the original circuit restricted to this square is a separator, forcing more than $`a^{k/200}`$ binary gates. Uniform polynomial size forces $`(n^2-b)/n=O(1)`$ here. This step uses no selected host.

**Sparse comparison weight.** For $`n\le b\lt n^2/2`$, take $`a=\min(\lfloor(b-n)/2\rfloor,\lfloor n/2\rfloor)`$ and vary only edges of a fixed hard degree-three host on side $a$. Every embedded weight is at most $`3a+n-a\le b`$. Every negative has some $`j\le a`$, so its final weight is at least $`n^2-an\ge b`$. The restricted circuit therefore decides perfect matching on all subgraphs of that host. By the input below, a polynomial bound forces $`a=O(\log n)`$, hence $`b-n=O(\log n)`$. Together these prove (4), since the same gate bound applies to every $b$.

**External input for this last step only.** [Cslib Frontier at 377e003c, `degreeThree_lower_bound`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L82-L94) gives one sequence of hosts of maximum degree three such that every monotone gate graph correct on their subgraphs has at least $`2^{\kappa a}`$ nodes for some $`\kappa\gt0`$ at all large $a$. The [definition](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Definitions.lean#L42-L81) counts all nodes. Add at most $`a^2+2`$ input and constant nodes to the binary gate count, after restriction. The [HOST build receipt](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md) records the external Lean build. No uniform host generator or external transfer for negations is used.

## Public edge-count residue

For each length let $`M\ge1`$ be an integer modulus and supply a separate monotone circuit per residue, measured by maximum size. This is the model of [family 040](https://github.com/amcnamara/research-complexity/blob/894672ab87f60cce13e9f095bff15c6f40f9cb3b/branches/monotone-matching-between-two-edge-count-layers.md). The exact polynomial regime is

```math
\max(0,n^2-M)=O(n).
```

For the lower bound just use the residue of $n$. If $`M\gt n^2/4`$ and $`n^2-M`$ is superlinear along a subsequence, $b=n+M$ is visible there and has superlinear deficit. If $`M\le n^2/4`$, take the least positive multiple $`jM\ge n^2/4`$, so $b=n+jM$ has both $`b-n`$ and $`n^2-b`$ of quadratic order. In both cases (4) precludes a single polynomial bound. In fact for the second case, and whenever $`b\ge n^2/4`$ in these examples, the dense padding argument alone works with $`a=\lfloor n/3\rfloor`$ for large $n$. Thus the residue consequence is independent of the selected-host theorem.

For the upper bound use the original family 040 construction. There are at most two weights per residue for large $n$. At one known weight $a$, each complemented bit equals the threshold for $a$ ones among the other inputs. Computing both polarities through a polynomial-size ordinary matching circuit gives a monotone test $`P_a`$ correct on that layer. For two weights $`a\lt b=a+M`$, the larger has deficit $`O(n)`$. Take the AND of the small-side Hall tests for that deficit with $`P_a\lor[|E|\ge b]`$. This is correct on both layers. The smaller weight here need not be near $n$.

**Error model.** Polynomial feasibility for each of these monotone promises is unchanged by allowing a finite input-independent distribution of circuits with pointwise success at least two thirds and a common size bound. Take $`O(n^2)`$ independent samples, apply a monotone majority, and fix the samples by an exponential tail bound and a union bound over at most $`2^{n^2}`$ inputs. This argument is for a single promised predicate at a time. It does not assert a randomized lower bound on adaptive access to a continuation with internal NOTs.
