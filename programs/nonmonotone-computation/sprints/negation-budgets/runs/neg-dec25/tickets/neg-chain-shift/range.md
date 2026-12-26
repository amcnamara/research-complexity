# Moving the obstruction and measuring the information it costs

Use the [rank and parity interface](shift.md). On an ordinary bipartite graph of side $n$, EVEN requires every connected component to have even order. The lower bound applies even at the specific starting nullity $`\lfloor n^2/8\rfloor`$ for every diverging width that fits there. On the paired experiment the count of fixed filters is tight up to a logarithmic factor in the number of pairs. An additional layer of positive tests can overcome this example at polynomial cost. The last two upper bounds are for the experiment alone.

## Changing the starting rank

For the two bouquets let $`n_0=1+2m(L-1)-2w`$. Use the same assignment of names to the core vertices throughout, and reserve a disjoint fixed part of the graph on $2r$ additional vertices per shore, where $`r\ge1`$. In this part take a connected graph on $r$ vertices per shore of nullity $g$ and attach a private leaf to every one of its vertices. Start with a spanning tree of the complete bipartite graph and add $g$ more edges. This permits every $g$ from zero to $`(r-1)^2`$. Use isolated matching pairs for any remaining space.

This adds $g$ to both nullities while keeping the upper cycle data constant throughout the experiment. A site passing on $H$ must retain every private leaf edge, hence a site at the first drop retains them on $T$ as well. Extend the word used in the [support argument](shift.md#why-many-intact-petals-defeat-the-parity-tests) by setting these leaf edges and the isolated matching pairs to one and all other padding edges to zero. Every new vertex check now holds and no extra free position is needed. The argument for masks spanning multiple parts works unchanged. Thus both bounds in the previous note hold whenever the interval contains

```math
2m-2w+g,\quad 2m+g,
\qquad 0\le g\le (r-1)^2,\qquad n_0+2r\le n.
```

In particular fix $`0\lt\delta\le1`$, let $`k\le n^{1-\delta}`$ and choose even $L$ of order $`n^{\delta/2}`$. For $W$ levels starting at $`a=\lfloor n^2/8\rfloor`$ take

```math
w=\min(\lfloor(W-1)/2\rfloor,\lfloor\log_2 n\rfloor),
\quad m=\lfloor n/(16L)\rfloor,\quad r=\lfloor(n-n_0)/2\rfloor.
```

For large $n$, $`w\le m`$, $`n_0\le 1+n/8`$, $`r\ge 7n/16-O(1)`$ and $`0\le a-2m+2w\le (r-1)^2`$. Choose $`g=a-2m+2w`$. For diverging $W$ the lower bound is $`n^{\Omega(\delta w)}`$ sites for fixed rank filters. The same statement for the sum of mask counts permits feedback and pointwise error bounded away from one half. A polynomial number of possible upper masks at each site is still insufficient. These are deterministic size lower bounds for exact circuits and per-draw worst-case bounds for the indicated distributions, in the restricted interface.

The same lower bound permits all positive thresholds on **total edge count** alongside the cycle signals. The upper count is constant across trials. Each upper input has $`2w-1`$ more edges than its paired lower input, so the extra wires are ordered in the required direction. This observation does not allow independent edge counts on arbitrary subsets, which include the raw bits.

## Exact fraction on the paired experiment

Write $`A=L-2`$, $`B=\binom mw A^w`$ for the number of trials, and $`0\le k\le m`$. Define

```math
\rho=\frac{\sum_{h=0}^w\binom kh\binom{m-k}{w-h} A^h}{B}.
```

Binomial coefficients outside the range vanish. A fixed filter accounts for a drop on at most a fraction $`\rho`$. Indeed, in the copy with at most $k$ complete petals, enlarge that index set to size $k$ for an upper bound. If $h$ of the selected indices are inside, their designated positions have at most $`A^h`$ choices combined. Each remaining index has at most one choice. Thus $`1/\rho`$ can replace the coarser lower bound in the deterministic case. The first-drop argument also bounds the drop probability by $`\rho`$ times the sum of the numbers of distinct upper core masks under feedback.

Here is an attaining filter. Reserve a fixed set of $k$ indices. Keep their petals intact in both copies, subject to the raw edge inputs. Elsewhere choose a fixed internal position per petal index and omit it in both copies. Keep all other edges. Use $k$ singleton masks in one copy, one edge per reserved petal.

1. On $T$, that copy is disconnected from the other one. Fixing the $k$ chosen edges leaves a forest of possible remaining edges in the copy. No branch passes. A nonempty supported system after those fixings has no vertex with exactly one free incidence. A nonempty subforest would have a leaf, so every domain there is fixed. The guard would give an odd-degree assignment on an odd number of vertices, which is impossible.
2. On $H$, any disagreement with a designated position outside the reserved set loses a forced path edge. If all those positions agree, there is a genuine witness. Use the pendant and padding pairs, both paths on each opened petal and the hub bridge. All remaining edges are zero. Every schedule accepts the corresponding parities.

There are exactly $`\rho B`$ agreements. Choose the reserved set uniformly and the other positions independently and uniformly. By symmetry a fixed trial is covered with probability $`\rho`$. Hence the OR of at most $`\lceil(1+\ln B)/\rho\rceil`$ fixed filters suffices for all these trials by a union bound. Counting the $`2^k`$ words explicitly costs $`O((k+1)2^k n^4)`$ binary gates per site by the [initial construction](https://github.com/amcnamara/research-complexity/blob/a9042377fa3345a31092e041a0a60c1460a49680/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/bottom.md#positive-wires-for-possible-values). Every bound is on a DAG with free fan-out.

## A positive way past the example

Here $`k=0`$ at **every site**. The first group of sites observes the absence of leaves on the first bouquet through its answers. The second group consists of a single final site.

For every nonhub vertex of the first bouquet, delete all its possible pendant edges at one site, retaining everything else. Use the disjoint known range of leaf labels in this experiment. If a leaf was there, it is now isolated and the guard fails. Otherwise the graph is unchanged. The original $H$ passes by feasibility, and $T$ passes by the free cycles at each hub. The answer is therefore one exactly for an endpoint without a leaf.

AND these answers on the two ends of each internal core edge. There is exactly one marked position on each of the $w$ selected petals and none on the others. Order the $`P=mA`$ possible positions. The address of each mark can be sent in both signs, costing

```math
2w\lceil\log_2 P\rceil
```

Boolean signals in total. For mark $j$, AND the current mark with thresholds for at least $`j-1`$ earlier marks and at least $`w-j`$ later ones. Because the total is $w$, this selects precisely the required position. Prefix and suffix thresholds use $`O(Pw)`$ binary gates. For each digit and sign OR the selected positions with that bit value. Decode equality to an address by AND and inequality by OR of the opposite signs. These encodings and all membership and nonmembership tests together cost $`O(Pw(1+\log P))`$ gates.

The final filter omits the marked position on each selected petal in both copies. It omits the first internal position on every unselected petal. For the first position the keep bit is the OR of membership at the other positions of that petal, and every other keep bit is its nonmembership signal. This realizes the preceding successful filter with no reserved petals. On $H$ a witness survives, while on $T$ the two odd trees force rejection. The $`m(L-1)+1`$ sites and associated logic take $`O(n^5)`$ binary gates, using the full $`n^2`$ raw domain array per site.

In the fixed-start regime above, $`\log_2(1/\rho)=\Omega(\delta w\log n)`$. If each filter's core mask is controlled by at most $h$ binary signals beyond the fixed upper cycle data, and there are polynomially many sites, the first-drop bound forces $`h=\Omega(\delta w\log n)`$ for growing $w$. The construction achieves $`O(w\log n)`$ such signals by compressing the earlier answers. It can use many raw site answers **before** this compression. This comparison prices the number of bits reaching a filter beyond the upper cycle data. The receiving filter includes its decoding logic.

The experiment is therefore a barrier to a direct substitution of rank-conditioned subgraphs into the isolation circuit. It also gives a concrete reason to keep the feedback question separate. On arbitrary graphs a failed test after removing incident edges need not identify a missing leaf. This prevents the message construction here from resolving the full shifted-interval question.
