# Upper endpoints, simultaneous bad contacts and repair

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. Starting revision `cd1698b97881f45ce5db02f86eb3fceabcc8156f`. The fixed input is [condition (3)](../tp-cut-ever/ever.md#same-size-geometric-criterion) and the first test is [the guarded zonotope](../tp-cut-ever/hull.md#an-arbitrary-preexisting-body), both at the requested revision `0c6b20b2948260dc454261616e110d5b131a9c1d` (source commits `126bb52e37d2748e6324bfd6c7f5eda8439398a2` and `c886368ac340aaaa403fbbc04b8fa62933dd536a`).

## Fixed-cone requirement

In [direct pair coefficients](../../../../TRANSFER.md#1-the-actual-table), $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2=\Theta(D)`$. Let $X$ be the pair readings of all mask laws and $W$ the cone defined by $`y^\top a_x\ge0`$ for all direct word losses. Write $E(P)$ for all vertices of $P$ maximizing at any price in $X$, including every boundary tie. The homogeneous polyhedral cone $C$ contains the graph of $`h_P`$ on $X$ and lies in its epigraph everywhere. If $`(y,h_P(y))\in C`$ with $`y\notin W`$, then the entire maximizing face $`F_P(y)`$ misses $E(P)$. Call these contacts bad. Costs $a,b$ count lift inequalities for $P,C$ respectively, with free equations and arbitrary real coefficients.

A repair is any $`R\subseteq P`$ with unchanged support on $X$ missing the full face at every bad contact. No choice of new cone is allowed in the test. Let $U(P)$ be the vertices winning uniquely somewhere on $X$. They are forced by support equality. Conversely they supply the support everywhere by taking limits from generic prices in the relative interior of $X$. Indeed the pure pair arrays span the space by [pair exchange](../tp-cut-visible/cone.md#a-price-exposing-at-most-one-edge) at `eb0da87baa87f1834d36e2746b42002511834e83` and there are only finitely many distinct vertex comparisons. Thus $U(P)$ can replace $E(P)$ on the **required list** in [the shifted matrix (12)](../tp-cut-ever/half.md#the-remaining-charge-on-an-arbitrary-witness) at `0c6b20b2948260dc454261616e110d5b131a9c1d`. The input condition still uses all $E(P)$.

For any repair, $`t\ge h_P(y)\ge h_R(y)`$ on $C$, and equality with $`h_R`$ forces $`y\in W`$. At every generator of $C$ and vertex $v$ of $R$ a zero gap $`t-y^\top v`$ thus gives the right sign on every word. On the remaining finite list of positive gaps take one common $`L\ge1`$ large enough that $`y^\top a_x+L(t-y^\top v)\ge0`$ for every word $x$. Include both lineality signs among generators. These forms are now nonnegative on $C$, hence nonnegative combinations of the $b$ homogeneous lift slacks modulo equations. At **every** actual law choose one preimage of the unchanged graph point. Its slacks pay every paired column, ties and distant losers included, on $LR$ at width at most $b$ using the original cone. The lift of $R$ is paid separately. If the starting body is given in physical coordinates, intersect its original lift with the preimage of $R$ under the reading projection, at extra cost at most $a$. All required readings are still attained. The same argument works at each resulting physical vertex, including duplicate and nonvertex images.

## All upper vertices of the guarded example

Use the notation of the linked construction. In particular $m$ is mass, $`p=y_{12}`$, $u$ the uniform law, $h=m-p/p(u)$, $c$ a relative interior point of $`X\cap\{p=0\}`$, and $`t_i`$ independent tangential forms vanishing at $c,u$. As there, their common scale can be made sufficiently large. Write $Z$ for the **guarded** sum, denoted there by $`Z'`$. Let $Z=[0,e]+K$ where $`e=e_{12}`$ and $K$ sums the intervals from zero to

```math
      t_i\ (1\le i\le\ell),\qquad
      -h-t_i-t_j\ (ij\in A),\qquad
      4h\pm t_i-5e\ (1\le i\le d-2).
```

Here $A$ is the edge set on $`\ell\le d-2`$ nodes. Throughout, a linear form also denotes its coefficient vector.

**Claim.** After a sufficiently large common tangential scaling, every vertex of $Z$ having its $e$ endpoint selected wins strictly at a genuine price. Consequently $e+K$ repairs $Z$ for **every** cone satisfying (3), at just the interval cost. This remains true when the selector for the lower endpoints in the earlier proof gives an exponentially costly hull.

For each realizable strict sign pattern on the displayed list and $`p\gt0`$, take one representing array in coordinates $`(p,h,(t_i))`$. The set of patterns is finite and independent of the scaling, since these forms give coordinates. Any vertex in the claim has such a pattern by strict exposure of the sum. If $`h\ge0`$, the base point
$`h c+(p/p(u))u`$ with the specified $p,h$ and zero tangential readings is interior to the cone of genuine prices because $`p\gt0`$. So any fixed finite list of tangential readings at these $p,h$ can be inserted with a sufficiently large common scale, then the mass can be normalized.

If $`h\lt0`$, normalize to $h=-1$. Set $`s_i=t_i-1/2`$ in reading coordinates and $T=4+5p$. Node, edge and guard readings are respectively

```math
          s_i+1/2,\qquad -s_i-s_j,\qquad -T\pm(s_i+1/2).
```

Increase $p$ to a finite $`p'`$ large enough that $`-c+(p'/p(u))u`$ is interior to the genuine cone. Use the same odd strictly increasing piecewise linear map on every $`s_i`$, carrying the ordered positive thresholds
$`1/2,T-1/2,T+1/2`$ to $`1/2,T'-1/2,T'+1/2`$ for $`T'=4+5p'`$. Interpolate from zero and extend with slope one. Both guard signs and the node sign persist. So do all edge signs by comparison with the negative of the other coordinate. We may now insert these new tangential readings by large scaling just as above. This proves the claim about vertices.

At any direction with $`p\ge0`$, the maximizing face contains one such vertex by a limit from generic directions with $`p\gt0`$. This argument includes the entire wall $p=0$. Hence bad contacts must have $`p\lt0`$, and $e+K$ misses their entire faces. It preserves support because every actual price has $`p\ge0`$. This proof does not require that every vertex of $e+K$ be a vertex of $Z$.

## What a prior body changes

Suppose $`(Q,C_0)`$ already satisfies (3), and $`Q_1`$ is any repair of cost $`u_0`$ for it. For any added polytope $B$ take $P=Q+B$ and the cone

```math
 C_{\rm sum}=\{(y,t_0+t_1):(y,t_0)\in C_0,\quad t_1\ge h_B(y)\}.
```

Its cost is at most $`\mathrm{xc}(C_0)+\mathrm{xc}(B)+1`$ by lift duality, and $`Q_1+B`$ repairs it at cost $`u_0+\mathrm{xc}(B)`$. At contact both summands must attain equality. If a maximizing vertex of $P$ also wins somewhere legally, its fixed component in $Q$ maximizes at both prices. This proves (3) for the sum. Avoidance follows by the same component argument for any point of $`Q_1+B`$. This is the cone underlying the ordinary added-deficit transfer.

One cannot assume that an arbitrary given cone for the same sum is $`C_{\rm sum}`$. The following example adds exponentially many simultaneous bad faces to that test while adding only linearly many lift inequalities. It also shows why just retaining upper endpoints can fail.


### Simultaneous conflicting endpoints

Use $`\ell=\Theta(d)`$ and $`|A|=O(d)`$. In the guarded sum take as prior body $`Q+\sum_{i=1}^{\ell}[0,f_i]`$, where $`f_i=t_i+5m`$. Put

```math
 B=\sum_i[0,f_i]+\lambda Z,\qquad P=Q+B,\quad \lambda\gt0 .
```

These extra prior segments do not spoil the box construction. On $p=0$ in the legal box $`|t_i|\le4`$ every $`f_i`$ scores at least one. Choose $c$ and the tangential scale as before for $Q$, then take $`\lambda`$ above the oscillation required in the [old proof](../tp-cut-ever/hull.md#an-arbitrary-preexisting-body) for the enlarged prior body if the expensive hull is desired. All arguments here work for every positive $`\lambda`$.

Let $Y$ be the cone described by

```math
 m=-p,\qquad p\ge0,\qquad
 -p\le t_i\le p\ (1\le i\le\ell),\qquad
 \sum_{i=1}^{\ell} t_i\ge p,\qquad t_i=0\ (i\gt\ell).
```

Set $`C_1=\{(y,t):y\in Y,\ t\ge h_P(y)\}`$ and give the designer the **single** cone $`C=C_{\rm sum}+C_1`$. Its lift size is at most $`\mathrm{xc}(C_0)+\mathrm{xc}(Q)+O(d)`$ by two epigraph lifts and the extra box. It is contained in the epigraph of $P$ by subadditivity and contains all genuine graph points.

Every nonzero $`y\in Y`$ has $`p\gt0`$ by the coordinate basis. Its mass is negative, so some pair word is negative. All $`f_i`$ score strictly negatively but some node $`t_i`$ scores strictly positively. No legal maximizing point can make these choices simultaneously, since on $X$ the same node selection requires $`t_i\ge0`$, forcing $`f_i\ge5`$. This excludes even a common **point** of the two maximizing faces. Indeed any fixed sum decomposition of such a point would have to maximize componentwise at both prices.

At contact on the cone sum any maximizing point at the combined price must attain equality against both summands. This follows by adding two nonnegative gaps with sum zero. If the second price is nonzero this excludes every ever winner. If zero, its height must be zero too and (3) for $`C_{\rm sum}`$ applies. This proves (3) simultaneously, including arbitrary conic mixtures of the new contacts.

At $p=1$ take the nodes to be $+1$ on a strict majority and $-1$ otherwise. All these arrays are in $Y$. Their maximizing faces are pairwise disjoint by the differing forced node bits. Thus $`2^{\Omega(d)}`$ distinct bad faces occur at once. They all meet the upper-side restriction that only fixes the $e$ interval, since $`p\gt0`$. With $Q$ a point and $`C_0`$ the epigraph over the genuine price cone, these contacts were all absent from $`C_{\rm sum}`$. For general $`C_0`$ earlier bad directions may recur. The small bound is **relative** to the prior lift costs.

### Repairing that whole cone

Use $`Q_1`$ for $Q$, the upper endpoint of $[0,e]$, and the original intervals with the following additional inequalities on the fractional coefficients:

```math
       \alpha_i\le\beta_i,\qquad
       \alpha_i\text{ on }\lambda t_i,\quad \beta_i\text{ on } f_i .
```

At each legal law, support on $Q$ is preserved. The interval choices preserve support as well because any positive node choice forces the corresponding $`f_i`$ to score strictly positively. At a nonzero second price a forced pair $`(\alpha_i,\beta_i)=(1,0)`$ is impossible, even if other intervals tie. With zero second price the old repair handles bad contacts. Hence this is a repair for $C$ at cost $`u_0+O(d)`$, including all conic combinations. One common scale pays the full table as above. This gives the linear increment on the requested adversary and its enlargement. It does not yet address a general cone on a general sum.


## Verification

[Guards.lean](Guards.lean) verifies the edge sign equivalence under an odd increasing remapping, equality in both component gaps, feasibility of the ordering cut on legal winners, and incompatibility at a forced conflict. The trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound`. The price realization, polytope and cone constructions and accounting are hand proofs. I searched the program index for strict subtraction, contacts and repair, and the semantic indexes for inner polytopes preserving winners. The historical shard warned of staleness. The closest construction is the pinned earlier CUT example. Its lower bound concerns retaining a whole hull. The calculations here need no external lower bound. No priority or independent check claimed.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-repair
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Guards.lean")
```
