# Why the sum of the two bounds matters

Write $`d=m-1-a-b\ge0`$ for the **deficit** in the [two-circuit criterion](statement.md). A fixed deficit costs only a polynomial by [(6)](criterion.md#paying-for-raw-majority-and-all-original-inputs). The following controls concern changes to this condition. They distinguish its role from the number of labels or the availability of two positive test banks.

## A linear deficit is easy

Take any increasing bit $f$ on $`n\ge1`$ inputs computed by a circuit of size $s$, even with an unrestricted number of NOTs. There is a system of cost $`O(n+s)`$ with

```math
m=3n,\quad a=b=n,\quad d=n-1 .
\qquad (10)
```

Use a shared label $e_i$ for each input and two private labels $p_i,q_i$. The left tests give $`(x_i,1,0)`$ and the right tests on complementary inputs give $`(1-x_i,0,1)`$. These are exact duals. On the left require $`e_i\lor p_i`$ for each $i$, and on the right require $`e_i\lor q_i`$. Thus every short accepting set on each side uses exactly one label from each of its pairs and nothing else.

In the left circuit additionally check $`f(e)=1`$ using $p$ for the complements of $e$. On the right check $`f(q)=0`$ using $e$ for the complements of $q$. Both checks are positive. Compute the value and complement of each original gate, interchanging AND and OR on the second output and swapping the two wires at a NOT. The two wires have their indicated meanings on every short support with all required pairs hit. Each bank uses at most twice the original number of binary gates plus $`2n`$ gates for the requirements and their conjunction with the output.

Coverage follows by using the actual assignment. For **any** two short accepting supports, the left describes a true word $x$ and the right a false word $y$. Then $`x\not\le y`$ since $f$ is increasing. A coordinate $`x_i=1,y_i=0`$ places $e_i$ in both supports. This proves intersection on the full label cube. For a one-NOT source this leaves the problem of reducing the absolute deficit while preserving intersection.

## A calibration using two matching instances

Let $h$ ask whether the present edges of a fixed bipartite host on $n$ vertices per shore contain a perfect matching. Write $e$ for the number of possible edges of the host. Use only these $e$ independent bits per instance. Put $`g(x,y)=h(x)\lor h(y)`$ on two disjoint boards. There is an elementary system of cost $`O(e+n^2)`$ with

```math
m=4e+4n,\quad a=n,\quad b=2(e+n-1),\quad d=2e+n+1 .
\qquad (11)
```

Here are the labels for one board.

* One shared label per edge tests presence on the left and absence on the right.
* One further label per edge and one per vertex have constant left test zero and constant right test one.

On the left require the selected shared edges to touch every vertex. This needs at least $n$ labels, with equality precisely at a perfect matching. On the right require at least $`n-1`$ vertex labels, and for each edge require either its shared label or its further label together with a selected endpoint. The right test requires at least $`e+n-1`$ labels. At equality the selected vertices miss some edge of **every** perfect matching, since its edges are disjoint. That missed edge needs its shared label. The left and right supports therefore intersect even for selections unrelated to the supplied test values.

For right coverage a false board admits a vertex cover of size at most $`n-1`$. Indeed take a matching of maximum cardinality. From the unmatched left vertices follow unmatched edges to the right and matched edges back to the left. No unmatched right vertex is reached, since the path to it could be flipped to increase cardinality. The unreached left and reached right vertices cover all edges. Every matched pair has both endpoints reached or both unreached, so this cover has size exactly the matching cardinality. Pad to $`n-1`$ vertices and use one label per edge, its further label if covered and its shared absence label otherwise.

OR the two left tests and AND the right ones. The lower bounds on required labels force a short left support to be a single matching in one board and a short right support to attain equality in **both** boards. Thus coverage and intersection hold for $g$. The count of selected vertices costs $`O(n^2)`$ binary gates by a prefix table, and all other tests together cost $`O(e+n)`$.

## A lower bound against every redesign

Suppose $g$ has **any** system of price polynomial in $n$, including all positive tests and $m$ labels. Put $`p=\lceil d/2\rceil`$. Then

```math
S_0(h)\le S_1(g)\le
n^{O(1)}\sum_{j=0}^{p}\binom mj .
\qquad (12)
```

For the first inequality assume $h$ nonconstant. This is the two-copy case of [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/download/) and the [OR rank test](https://github.com/amcnamara/research-complexity/blob/2e4fc47244c31a63beb00f4dede938c26308bf22/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/budgets.md#a-rank-test-for-or). To see it directly, let $G$ be the positive input to the NOT and freeze its output to zero or one to obtain positive circuits $`A\le B`$. Use a dummy zero guard if necessary. If $`G(x,0)=1`$ at some false $x$ of $h$, then $`G(x,y)=1`$ for all $y$, so $`A(x,y)`$ on this restriction computes $h(y)$. Otherwise $`B(x,0)`$ computes $h(x)$, since it is correct on every false input and dominates the true output everywhere. No gates are added. For the second inequality split the deficit evenly in (6) and compose with the encoder.

* On the complete board the [reviewed single Hall size](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md) gives $`S_0(h)\gt n^{\lfloor n^{1/16}\rfloor/200}`$ for $`n\ge2^{200}`$. Each rejected board there has too few neighbors for the specified rows. Since the sum in (12) is at most $`(m+1)^p`$ by padding sorted lists with a special symbol, this gives $`d=\Omega(n^{1/16})`$. Using [Cavalar et al., v1, Theorem 1](https://arxiv.org/pdf/2507.16105v1#page=1) gives $`d\ge n^{1/3-o(1)}`$.
* With the [selected degree-three host bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107) and [its earlier build record](https://github.com/amcnamara/research-complexity/blob/ffae9cd401d69024dd71ee27d32d163ac8db9d04/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md), $`S_0(h)\ge2^{\Omega(n)}`$. A circuit on the edge variables alone works on the all-pairs promise by reading only those coordinates. Charging every extra input still adds only $`O(n^2)`$. Therefore $`d=\Omega(n/\log n)`$ for arbitrary polynomial label counts. If $`m=O(n)`$ one needs **$`d=\Omega(n)`$**, matching (11) in order. Indeed for $`p\ge1`$, apply the binomial theorem with $`x=p/m\le1`$ to bound the sum by $`x^{-p}(1+x)^m\le(\mathrm e m/p)^p`$. This is $`2^{o(n)}`$ if $`p=o(n)`$, also true for $`p=0`$. A subsequence with $`d/n\to0`$ would contradict (12).

A small **relative** deficit can be arranged just by adding arbitrarily many polynomially bounded fresh labels enabled only on the left, requiring all of them on the left and increasing $a$ by their number. Their presence on the right cannot create a new disjoint short pair since removing them leaves the right circuit unchanged. This preserves $d$ while making $`d/m`$ smaller than any prescribed inverse power of the board side with a suitable polynomial. Thus an absolute bound has content even when a relative one looks strong.

These examples separate the fixed and growing deficit conditions on increasing bits in general. By the first inequality of (12), the hard two-board examples also **lack** small one-NOT sources. They cannot decide the universal implication for the assigned class. [Finite checks](gap.py) test both constructions.
