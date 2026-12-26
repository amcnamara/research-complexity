# Constant density fails even if each class chooses its own active axes

Consider one fixed host. At each requested size it may realize a new disjoint collection of expanding graphs. The model below permits arbitrary noncommuting controller permutations and arbitrary dependence on frozen values. Two restrictions matter. Each copy lives on the **full reachability class** of some active mask, and each route uses **permitted steps**. No bound is needed on unused classes. Copies may be chosen anew at each size and may overlap arbitrarily across sizes.

**Result.** Write $`D_u`$ for the fraction of host vertices in the chosen classes at size $`2^u`$. For all large $n$,

```math
\min_{\lceil\log_2\log_2 n\rceil\le u\le \lfloor\log_2(n/C)\rfloor} D_u
= O\!\left(\frac{1}{\log_2\log_2\log_2 n}\right).
```

Even for any fixed target density $`\rho\gt0`$, a fixed power $`P_0`$ suffices to find a failure with $`u\le(\log_2\log_2 n)^{P_0}`$. The result holds for routed expanding copies and also for exponentially hard monotone PM or EVEN copies with no expansion assumed. This rules out constant density at all dyadic scales in the proposed nonabelian extension of [the earlier abelian model](https://github.com/amcnamara/research-complexity/blob/5c9a04ba3d3905f4db751036f4db1b940d21b918/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-scales/twists.md#model-and-claim). It does not bound the circuit size of an arbitrary restriction.

## Model

The data at a vertex consist of $x$ in a finite set, controllers $s,t$ in two products of finite alphabets of size at least two, and a tag in a fixed nonempty finite set. Take the whole product. At each controller pair let $`y=\pi_{s,t}(x)`$ for an arbitrary fixed permutation of the data set. This includes $`y=x\tau(s,t)`$ in any finite group. A mask $A$ specifies the active axes of both controllers.

* One step can replace any active coordinates of $s$ at fixed $x,t$, or of $t$ at fixed $y,s$. The tag may change freely.
* Let $F(v,A)$ be the class of $v$ under **all** these steps. For a fixed mask this is a partition. The physical host is a simple undirected graph of maximum degree $`\Delta\ge1`$. Only its actual edges can route demands.
* At exponent $u$, select pairwise disjoint classes $F=F(v,A)$ of orders $q$ in $`[2^u,C2^u]`$. The mask can differ from class to class. In each put a logical graph on $`m\ge\beta q`$ distinct terminals of the class. Route each logical edge on a path of permitted physical steps, at edge congestion at most $`\gamma\ge1`$. In the original problem all vertices are terminals, and vertex congestion implies this edge bound.
* Each logical graph either has edge expansion at least $`h\gt0`$ or has degree bounded by $d$ and exact monotone circuit size at least $`2^{cm}`$ for PM or EVEN on its selected edges, $`c\gt0`$. EVEN requires all components to have even order. A logical edge is labelled by a bit or a constant, allowing repetitions. Use binary AND and OR, constants, unrestricted sharing, and no negations in this seed cost. All parameters above are common constants.

Two consequences of the definition are useful. On a uniform vertex in $F$ the active axes are independent uniform. Changing one value gives a bijection of fibers in the class, since the reverse replacement undoes the change, and all tuples occur. In particular $`a=|A|\le\log_2 q`$. Also, a permitted step that changes only coordinates in $`B\subseteq A`$ is permitted at mask $B$. Thus shrinking the mask along a path to the union of the changes preserves the path. This second property is why we charge the primitive steps of a routed word.

## Find a large expanding part

Let $H$ be the graph on $F$ of physical edges used on the routes. For some fixed $`0\lt\sigma\lt1/2`$, every partition into parts of order at most $`\sigma q`$ cuts at least $`\sigma q`$ edges of $H$.

Indeed the logical graph has the corresponding property with a fixed $`\eta\gt0`$ in place of $`\sigma`$. For an expander use $`\eta\le\min(1/2,h/2)`$ by summing boundaries. For a hard graph use the [seed cut argument](https://github.com/amcnamara/research-complexity/blob/5c9a04ba3d3905f4db751036f4db1b940d21b918/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-scales/cuts.md#the-cost-of-a-cut-in-one-seed). In brief, witness PM by degree one everywhere, and EVEN by odd degree everywhere. A witness of odd degree everywhere forces every component to have even order by summing degrees. Conversely, pair vertices in each even component and take the symmetric difference of paths joining the pairs. For $b$ cut edges and largest piece order $z$, OR over proposed witness subsets of the cut, test their selected bits, and AND the separate piece tests. Each piece test is an OR over internal witness subsets completing the degrees. This costs at most $`2^{b+dz}`$ times a polynomial in $m$. Choosing $`\eta`$ with $`(1+d)\eta\lt c`$ proves the property for large $m$. The same argument handles constants and repeated labels. Take $`\sigma`$ positive and less than $`\eta\beta/\gamma`$. Restrict a physical partition to the terminals. Every crossing logical edge costs a physical crossing, and one crossing serves at most $`\gamma`$ demands.

Consequently some induced subgraph $H[U]$ has $`s_*=|U|\gt\sigma q`$ and edge expansion at least $`g\gt0`$ depending only on $`\sigma`$. To see this, split each part larger than $`\sigma q`$ along a cut costing less than $g$ times its smaller side whenever possible. A vertex is on the smaller side at most $`1+\lceil\log_2(1/\sigma)\rceil`$ times by halving. Take $g$ so this bound times $g$ is less than $`\sigma`$. Finishing with only small parts would contradict the cut property. If the logical graphs expand and use every vertex, one can just take $U=F$ and $`g=h/\gamma`$.

## A walk determines the size up to a constant

Take an integer $r$ with $`2^{-r}\lt\sigma/2`$ and $`0\lt\delta\lt\min(1/(4r),g/(8r\Delta))`$. Call a coordinate in $A$ weak if some value occurs on more than $`(1-\delta)s_*`$ vertices of $U$. There are fewer than $r$ weak coordinates. Otherwise fixing $r$ such values would keep at least $`(1-r\delta)s_*`$ vertices, while uniformity in $F$ allows at most $`2^{-r}q`$.

Keep the modal value in every weak coordinate. This deletes at most $`r\delta s_*`$ vertices of $U$ and leaves a component $P$ of order greater than $`s_*/2`$. Otherwise expanding each remaining component in $H[U]$ would require at least $`g(1-r\delta)s_*`$ edges to the deleted set, which can receive at most $`\Delta r\delta s_*`$. Every path inside $P$ changes only strong coordinates, meaning members of $A$ that are not weak.

Suppose $`a\le L`$ for an integer $`L\ge1`$. Run a uniform-start walk on $H[U]$ with transition matrix $`M=I-\mathcal L/(2\Delta)`$ for the combinatorial Laplacian $`\mathcal L`$. This matrix is symmetric and positive semidefinite since the Laplacian quadratic form is at most $`2\Delta`$ times squared norm. Each step stays put or takes a single physical edge. We use the standard restricted-walk estimate (compare [Alon, Feige, Wigderson and Zuckerman, Lemma 1](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/FEIGE/PRODUCT/paper.pdf#page=7)). Here is a direct proof for the degrees we need.

In a value cell $Z$ of a strong axis, every subset $R$ has boundary in $H[U]$ at least $`g\delta |R|`$, since $`|Z|\le(1-\delta)s_*`$. For any real function $f$ supported on $Z$, integrate that inequality over positive level sets of $`f^2`$. By Cauchy–Schwarz, summing over undirected edges of $H[U]$,

```math
g\delta\sum_v f(v)^2
\le \sum_{vw}|f(v)^2-f(w)^2|
\le \left(2\Delta\sum_v f(v)^2\right)^{1/2}
    \left(\sum_{vw}(f(v)-f(w))^2\right)^{1/2}.
```

The principal submatrix of $M$ on $Z$ therefore has norm at most $`1-\xi`$ for $`\xi=(g\delta/(2\Delta))^2`$. The probability that the entire walk of $`\ell`$ steps stays in $Z$ is at most $`(|Z|/s_*)(1-\xi)^\ell`$, by applying the submatrix power to the all-ones vector. Sum over the cells and then over all strong axes. At

```math
\ell=\left\lceil \xi^{-1}\ln(4L)\right\rceil
```

the probability that any strong coordinate fails to change is at most $1/4$. At least $`s_*/4`$ distinct starting vertices in $P$ thus admit a walk recording every strong coordinate.

For any such walk starting at $v$, let $B$ be the union of the coordinates changed along it. This is read directly from the physical vertex sequence. Then $`B\subseteq A`$ contains all strong coordinates. By the step rule, $`P\subseteq F(v,B)\subseteq F`$, even if the walk itself leaves $P$. In particular

```math
(\sigma/2)2^u\le |F(v,B)|\le C2^u .
```

That is the decoding step. No comparison of subgroup orders is needed. The walk is used only to prove existence. The host, routes and masks can all be deterministic.

For fixed $L$, count over **all** exponents. There are at most $`n(\Delta+1)^\ell`$ physical walks of this length. Each certifies at most $`1+\lceil\log_2(2C/\sigma)\rceil`$ exponents by the displayed inequalities, and at most one selected class per exponent by disjointness at its start. Each class with $`a\le L`$ supplies at least $`\sigma q/4`$ certificates. For fixed constants $K,D$ this gives

```math
\sum_u\ \sum_{F\ \mathrm{selected\ at}\ u,\ a\le L}|F|\le K n L^D .
\qquad (1)
```

## Many active axes cost many large changes

Give a physical edge $e$ the fixed weight $w(e)$ equal to the number of controller coordinates it changes. If $`a\ge2r`$, there are at least $a/2$ strong axes. For each, summing boundaries over its value cells in $H[U]$ gives at least $`g\delta s_*/2`$ edges changing the axis, accounting for double counting. Thus

```math
\sum_{e\in E(H[U])} w(e)\ge g\delta s_*a/4 .
```

Every weight there is at most $a$. Set $`\kappa=g\delta/(4\Delta)`$. Edges of weight below $`\kappa a`$ contribute at most $`\Delta s_*\kappa a/2`$. So at least $`g\delta s_*/8`$ distinct physical edges have

```math
\kappa a\le w(e)\le a .
\qquad (2)
```

These edges are available to only one of the selected classes at the exponent in question.

## Sum over windows

Let $`b_0=\lceil\log_2\log_2 n\rceil`$, $`c_0=\lceil\log_2 C\rceil`$ and $`b_{j+1}=b_j^p`$ for an integer $`p\gt D+2`$. In window $`b_j\lt u\le b_{j+1}`$ take $`L_j=\lceil(b_j+c_0)/\kappa\rceil`$, at least $2r$ for large $n$. By (1), the average density of classes with $`a\le L_j`$ is at most

```math
K L_j^D/(b_{j+1}-b_j)=O(1/b_j).
```

For the others, $`a\le u+c_0`$ and (2) charges at least $`g\delta\sigma q/8`$ edges per class to the band

```math
E_j=\{e:b_j+c_0\lt w(e)\le b_{j+1}+c_0\}.
```

Consequently the **sum of the window means** is bounded, since in each window

```math
\frac{\sum_{u=b_j+1}^{b_{j+1}}D_u}{b_{j+1}-b_j}
\le O(1/b_j)+\frac{8 |E_j|}{g\delta\sigma n}
```

and the disjoint bands have total size at most $`\Delta n/2`$. There are $`\Theta(\log_2\log_2\log_2 n)`$ complete windows before $`\lfloor\log_2(n/C)\rfloor`$, by $`b_j=b_0^{p^j}`$. This proves the result. A fixed positive lower bound on every $`D_u`$ would already fail after a fixed number of windows. The ceiling in $`b_0`$ can be absorbed by increasing the final power in the statement. Keeping only exponents in any one fixed residue class modulo a fixed stride gives the same conclusion, since each window retains a constant fraction of its exponents.

The proof also permits a collection of fixed product descriptions on vertex subsets with total size $O(n)$. Count walks, vertices and edges together with the description used, taking paths within that description. Both global counts increase by at most the constant volume factor.

## Scope and checks

The hard-seed route uses the cheap-cut implication from [the earlier comparison](https://github.com/amcnamara/research-complexity/blob/5c9a04ba3d3905f4db751036f4db1b940d21b918/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-scales/cuts.md). The new use of the walk is to recover a **comparable class for a smaller mask** from one vertex and the steps. The earlier additive proof uses a common mask per size, bounds for unused contexts, and a polynomial bound on sums of small subgroups. None enters (1) or (2). The [one-mask count](masks.md) independently permits excursions preserving all inactive coordinates. Here a shrink of the mask must preserve each step with the smaller support. An arbitrary path breaking this rule could make the decoded class too small.

[Bands.lean](Bands.lean) checks three finite inequalities over a linearly ordered field. `ScaleBands.capacity` bounds the total weight by certificate multiplicity, as used for (1) and for the disjoint edge charges. `ScaleBands.heavy` gives (2) from the incidence bound with threshold $`\kappa a`$ and target $`g\delta s_*/8`$. `ScaleBands.windows` bounds a common density floor times the number of windows from their individual inequalities and the disjoint bands. Replay as for [the counting lemma](masks.md#formal-coverage), using `Bands.lean`. All three declarations passed with only `propext`, `Classical.choice` and `Quot.sound`. The graph arguments, walk estimates, substitutions into those inequalities and asymptotics are hand proofs.
