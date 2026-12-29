# Two zero mixed sums, and the price of matching supports

**WINDOW · circuit · candidate.** On the [fixed whole installation](installation.md) there is also a hard packed product with **both** physical and logical mixed sums zero before pruning. On a failed product the exact, positive, affine support iteration can turn the latter sum linear. This does not contradict [the bound after support](sockets.md). A small cost hypothesis before propagation need not remain true afterward.

## A product inside both zero levels

Use the supplied packing at $`T=\lceil C\ell\rceil`$ owners. Retain $`p=\Theta(P/\ell)`$ disjoint induced expanding sets with their union at most half the owners. Keep a sufficiently small fixed fraction of the guaranteed number, so the union still has linear size. Use **all** the socket cycles within each set. The source graphs keep all their internal skeleton links, so they have minimum degree two. Crossing link incidences are still present at every socket of the actual host. Set every exterior socket to the singleton all-zero tuple.

On each piece independently allow the following source configurations, lifted to actual permissions.

* A coherent row is lifted to just its tuple at each socket, with any crossing link label set to zero.
* Top uses all tuples at each socket including all crossing labels.
* A column has full parity lists from surjective tables on internal edges and odd total logical charge on that piece. At an outgoing edge allow **every** crossing label whenever the internal tuple is allowed. There is no pin on the inside of the cut in this case.

Thus top is above both types. An all-positive choice succeeds by the zero extension across every crossing. One column precludes a common odd solution by projecting to its internal edges and adding the odd equations. The installation puts **every** choice in the actual residual. There are no extra rank flags.

Every physical site has dimension zero, one or three. On the logical side a row site has dimension zero and a top site has full dimension. A column at any socket has codimension exactly one by the [fiber calculation](escape.md#remove-leaves-at-the-level-of-affine-points), including with a free extra coordinate block. Both mixed sums are identically zero.

For each fixed polynomial degree take $C$ sufficiently large. A monotone separator on a single piece pulls back to a rectangle DAG as in [the earlier argument](relay.md#one-failure-works-against-every-choice). Here a physical permission position projects to the internal tuple obtained by dropping any crossing coordinate. A row differing from a column at this position witnesses a violated internal equation, since all crossing values were allowed on the column side. Apply the [crossed-column hand deduction](https://github.com/amcnamara/research-complexity/blob/09a90ce00ebd9c3eb3afab5e1eef6829705369d2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-large-piece/crossed.md#the-restricted-statement) at the original alphabet with the original packing and degree inputs. The [strict transcript decrease](escape.md#if-the-pruning-uses-signed-signals) now yields $`2^k\ge p+1`$ on this **two-zero** domain and hence
```math
                         k\ge\ell-L-O(1).
```
Only top, singleton rows and columns are needed in that argument. The minimum is taken over rows and top. It suffices that they and the columns are below top. No other monotonicity of this encoding is assumed.

## Support matching changes the parameter on hard sockets

Take a column on every active piece. Initially every internal edge block projects to the full space at both ends. Indeed a specified label on one edge extends using surjectivity on another, and their reduced encodings affinely span the whole block. The same holds for a free outgoing label. For every link to the exterior the opposite singleton forces the projection of this block to the reference zero. Intersecting with that equation does not affect the internal projections since the crossing block was a free factor. Links between active pieces remain full. No further change occurs. This calculation also applies to a mixture of columns and top on the active pieces.

By expansion of the whole skeleton at least a constant times the linear active set size in links go to the exterior. Each such link has a distinct socket at its active end. On a column the surviving dimension there is $`2(Q-1)-1`$ in $`3(Q-1)`$ coordinates. On top it is $`2(Q-1)`$. Thus the mixed cost in the fixed ambient space becomes linear even though the propagation is exact, all the lists remain nonempty and the entire physical mixed excess is still zero on the original word. These are actual column sockets, without a separately padded intermediate list. Changing to a smaller local basis is a different operation requiring a circuit implementation. The [relay obstruction](relay.md) handles all positive deletions on a different logical family, including separate reductions to projected spans.

## Unknown pieces with arbitrary intermediate lists

There is a direct shared escape on the logarithmic product that needs **no location of the pieces**, no chosen crossing labels and no table promise. More generally suppose some induced connected expanding set of at most $t$ owners already fails the odd marginal equations with all external labels forgotten. Form the [normalized permissions](sockets.md#decision-and-price) with just one OR per tuple. Test each member of the following fixed list of owner regions for feasibility of the odd marginal equations inside it with all crossing labels projected away. AND the answers. Use the core and conflict ORs as before. This accepts every physical positive and rejects the indicated whole failures. Any containing region suffices by further projection of its putative solution. In particular the test handles arbitrary intermediate dimensions inside such an obstruction, even at every site.

Here are explicit scales. Put
```math
 B=1+\log_2\max(1,t/\ell),\qquad
 w=\lfloor c\ell/B\rfloor,\qquad B=o(\ell)
```
with sufficiently small fixed $c$. On the bounded-degree skeleton of maximum degree $\Delta$ take a maximal set of centers **within a prospective piece** at mutual distance greater than $`2r`$, where $`r=\lceil C_0B\rceil`$. By expansion $h$ while a ball has at most half the vertices it grows by at least $`1+h/\Delta`$. The disjoint radius-$`r`$ balls therefore give at most $`1+t/(1+h/\Delta)^r`$ centers. The radius-$`2r`$ balls cover. Connecting the centers by paths of length at most $`4r+1`$ along adjacent nearest-center parts needs at most
```math
           1+(4r+1)t/(1+h/\Delta)^r\le\delta\ell
```
vertices for any fixed small positive $\delta$ by taking $`C_0`$ large. This is the [earlier connected-center argument](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/guest.md#growing-sets-of-centers) applied before the physical expansion into tree vertices.

List in the full skeleton the radius-$`2r`$ neighborhoods of **all** connected sets up to this bound. A double traversal of a spanning tree counts at most $`n\Delta^{2(j-1)}`$ sets of size $j$. Taking $\delta$ small gives at most $`P^{5/4}`$ neighborhoods eventually, each depending on at most $`a=\ell 2^{O(B)}=P^{o(1)}`$ raw ports, including every needed tuple permission. No search for centers is run on the input.

Each regional predicate $f$ is increasing in its ports $`x_I`$ and has signed size $`O((a+1)^3)`$ by ordinary binary elimination. Use the [positive clipping calculation](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/guest.md#price-of-the-physical-gates) on the unary table for $`|x_I|+wf(x_I)`$ at every cut, sharing by cleared set. At a cut $j$ this is nonconstant only in the local band $`[j-w,j-1]`$. The number of cleared sets is at most $`P^{1/2}`$ by $`w\log_2(ea_0/w)\le\ell/2`$ for $`a_0=\lceil\ell 2^{C_1 B}\rceil`$ a common upper bound, choosing $c$ small enough. Append the outside raw bits by unary insertion, so the cut at $`(i+1)w`$ gives the true $f$ in raw bin $i$. The complete positive cost is bounded by
```math
 O\!\left(P^{5/4}\left((a+w+1)(a+1)^3 P^{1/2}+(P+w)^2+1+P/w\right)\right)=O(P^{13/4}).
```
One selector for the refined fixed grid of the reviewed pair and this test, including any other [shared counts](cut.md#join-and-price) of total range $`O(P/w)`$, uses $`\ell-\log_2 w+O(1)`$ NOTs including the core guard. Independent copies would pay separate logarithms and per-bin copies would multiply the positive estimate by $`O(P/w)`$. The joint bound with all tables and the final output is $`O(P^{7/2})`$ gates. The logarithmic product attains the upper endpoint on this restriction. Blocks through $`2^{O(\sqrt{\ell})}`$ attain the midpoint or better, and every $`P^{o(1)}`$ size bound gives a growing saving. These are all-orders implications at one degree. For polynomially large hidden pieces the estimate supplies no growing width.
