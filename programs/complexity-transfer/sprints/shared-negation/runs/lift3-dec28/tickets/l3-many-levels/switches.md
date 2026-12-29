# Charging all the rank intervals to two positive chains

**SPREAD · candidate for reuse.** Keep the [fixed comparison](paths.md#fixed-comparison). Use one monotone scalar $B$ of positive chain height $H$. Its thresholds are produced jointly by a polynomial-size positive circuit. Allow any monotone $A$ determined by $`(B,R)`$, and the arbitrary decoder in that comparison. There is no requirement that $B$ or $A$ decide anything alone.

Suppose the event that **deleting one switch changes the scalar** has polynomial-size fixed-depth Boolean circuits with unbounded fan-in AND and OR and arbitrary negations, on the parameter restrictions specified below. Under the supplied induced packing and the [routed switch construction](../l3-observation-height/installation.md) the following bound holds.

```math
 F_0-F(A)=O(H+\ell^K),\qquad \ell=\log_2 P . \qquad (11)
```

Here $K$ depends only on the size exponent and depth in the event hypothesis. In particular at $`H=\Theta(P/\ell)`$ this costs **only a constant per change** and rules out a fractional loss.

For example take any polynomial number of monotone Boolean tests, each on $O(\ell)$ vertices, of arbitrary overlap. Count them, with any fixed strictly positive integer weights of polynomial total. On comparable words the count changes exactly when at least one test changes. One may tabulate each test, compare it on both words and OR. This gives the event hypothesis even when the count thresholds themselves have no shallow description. All count thresholds cost polynomial size together by unary additions. There is **no support sum condition**. This extends to shallow flags after fixing rank data, with the same change equivalence. The proof also works for a monotone vector $B$ with the event defined by vector inequality. [The path bound](paths.md) gives stronger conclusions in its own range without these premises.

For unrestricted producers we obtain a quantitative necessary condition for a fractional loss at sublinear height. On $`\Omega(P^2)`$ different physical port and exact rank pairs the change event needs **linear approximate degree** at a fixed positive accuracy parameter, even on paired promised words. See the last section. Neither this nor (11) asserts a restriction on the depth of the supplied physical circuit.

## Tests in disjoint rank groups

Use the [fixed skeleton packing and cycle replacement](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. The [installation](../l3-observation-height/installation.md) and [original moving coset test](../l3-observation-height/changes.md) are used at `8c2d4153be33dd8b698a969d387994443207328f` as candidate inputs. We need the following version on a piece of scale $t$, with $`\lceil\ell\rceil\le t\le\gamma P`$. The constant $`\gamma\gt0`$ will be sufficiently small.

* The piece occupies $O(t)$ complete old rank groups and has $`m=\Theta(t)`$ switches. Its words $`X(y,S)`$ use constants, parameter literals and one port for each switch, enabled for $`i\in S\subseteq[m]`$. Everything connects to the exterior at zero on the chosen rows. For a binary linear space $U$ and unit vectors $e_i$ independent modulo $U$, the positive condition is $`y\in U+\langle e_i:i\in S\rangle`$. Failure forces a negative even with arbitrary exterior. Uniformity on any coset gives $`\lfloor ct\rfloor`$-wise independent parameter bits for some fixed $c\gt0$.
* On these tests, at fixed $S$, raw weight and each old group's affine dimension are independent of $y$. We can translate both ends of any internal edges of the piece by the same bits. This permutes ports and preserves signs and dimensions. Every positive in the construction has a coherent row with exterior incidences zero.
* Pieces whose orders sum to at most $`4\gamma P`$ can be chosen on mutually disjoint old rank groups for the scales used below.

Here are details of the localization. At scale $t$ there are disjoint sets of $t$ owners covering a fixed positive fraction of the skeleton, itself of order $`\Theta(P)`$. Their induced socket graphs, including cycles, have bounded degree and uniform edge expansion by cycle rounding. The realization keeps the ambient tuple labels. Only internal links and the two cycle neighbors are needed. A used cell tree includes its leaves, with zero at unused leaves on that incidence. All other incidences of the system are set to zero when unused. Extra vertices of occupied groups can be given singleton zero lists. Thus every nontrivial equation uses only internal edges of the chosen groups. If inconsistent, adding selected local binary equations gives an odd contradiction with agreeing slopes internally and zero slopes outside. The [offset argument](sampling.md#the-joint-promise-and-independent-padding) extends this to the fixed singleton charge, accepting every exterior tuple in the column.

To avoid earlier groups, mark sockets of any tuple already occupied and both endpoints of any cell tree with an occupied interior or leaf, including the neighboring sockets for private uses. There are at most a constant times the earlier number of occupied vertices. Unit and completion trees are unnecessary. Some member of the packing has at most $O(\gamma t)$ such sockets by averaging, since groups have bounded order and each earlier piece used $O(t')$ groups at its scale $t'$. Apply the [bounded congestion construction](../l3-observation-height/installation.md#obtaining-uniform-local-capacity-without-changing-the-host) there. Its number $r$ of clusters is at least a fixed multiple of $t$. Before exclusions there are at least $15r$ edges across every balanced cut after the first deletions. At most $`2^{40}+1`$ routes visit any socket. By taking $\gamma$ small the new deletions cost at most $r$ edges, exactly within the margin of that argument. Marked isolated representatives are removed by pruning. The binary local spaces and physical wiring then work unchanged on the survivors. This uses only the packing **at one scale at a time**. Earlier and later packings need not be disjoint initially.

For the independence of rank data, any old group meets boundedly many local systems, transmission channels and private trees. The translation by a solution for a change of right sides on this bounded neighborhood, with switches closed, works by the [local solvability argument](../l3-observation-height/installation.md#on-the-actual-tuple-vertices). No nonzero variation is needed outside the active system. The same argument applies to the current test on any group of at most $c't$ vertices for sufficiently small fixed $c'$, with all other words fixed. The translation is zero on the exterior incidences of the system.

## Timing and laws

Take geometric scales starting at $`b\ge\lceil\ell\rceil`$, doubling to the largest such scale at most $\gamma P$, then halving back to $b$. We use $b=o(P)$. Use a separate piece at every visit. Their total scale is at most $`4\gamma P`$. Write $m_j$ for the switch count of piece $j$, $d$ for a constant bound on one old group's crossing incidences and $T$ for the total crossing count in unoccupied groups. Choose $\gamma$ so $T$ is still linear and larger than twice the number of occupied groups plus one. In the unoccupied groups use the [unit rank padding](paths.md#one-common-rank-interval) at times $`q=0,\ldots,T`$.

Independently on each piece choose a uniform permutation of its switches and a uniform step from one through $m_j$. Let $S$ be the prefix set through that step and $i$ its last switch. Choose $y$ uniformly on the **moving** coset

```math
 U+\sum_{h\in S} e_h .
```

The word $X(y,S)$ is positive. Removing switch $i$ makes it negative, by the independence modulo $U$. Independently translate all edges internal to the piece by uniform bits. Call this translated setting active. For its starting setting take just one coherent row chosen before translation and translated with it. Its ending setting is all ports. The starting row is uniform over all internal edge assignments with zero exterior, since translation adds independent uniform bits to a fixed assignment. This holds for **any** preselected row, including one from a different coset experiment.

Start with piece one active, all later pieces at their starting rows. Between times $q$ and $q+1$ always release one unoccupied incidence. Make at most one further change of a complete rank group.

1. While $j$ is active, grow piece $j+1$ from its starting row to active, one group per step.
2. With $j+1$ active, release $j$ to its ending setting one group per step.
3. Repeat in order, spending the spare padding steps with the peak piece active.

Fix this schedule before drawing any words. Assign each $`q\lt T`$ to the piece held active during the step. Write $Q_j$ for these times. Since adjacent sizes are within a factor of two and the peak has linear size, $`|Q_j|\le C m_j`$ for one constant $C$. At times assigned to $j$, any piece at least two earlier is at top and any at least two later is at its row. The resulting words $W_q$ are nested positives. Each retains the union of the translated rows and the exterior zero assignment. The ranks $r_q$ satisfy

```math
 r_0=O(b),\qquad D-r_T=O(b),\qquad
 1\le r_{q+1}-r_q\le d+1 .
```

The end losses come only from the first and last active pieces. The group changes can occur even when their ranks do not move.

## Filling a jump without assuming an ordered postprocessing rule

Let $E_q$ be the event that deleting the selected switch in the assigned piece changes $B$ at $W_q$. Set $a=2d+1$. Call a time good if $`q+a\le T`$, $E_q$ fails and $`B(W_q)=B(W_{q+a})`$. Apart from $E_q$, at most $aH$ times are lost by the end and the $H-1$ possible changes on this nested chain.

At a good time write $`p'=r_{q+1}-r_q`$. Begin with the unchanged background at time $q$. To get rank $`r_q+t`$ for $`0\le t\lt p'`$, take the positive with $t$ extra padding releases. Deleting the switch in the original word costs some $`0\le e\le d`$ in rank, since just one group is affected. Use that negative with $t+e$ extra releases. The rank agrees. All these words lie between the original switch deletion and $W_{q+a}$, so their $B$ values coincide. Thus they also agree on $A$ at each equal rank.

The positive words built this way within the jump are nested. At the end make one more positive on the same background with $p'$ extra releases. It agrees in $B$ and rank with $W_{q+1}$, hence has its $A$ value. Consequently the side values obtained through the jump are between $`A(W_q)`$ and $`A(W_{q+1})`$, in order. This last copy is needed because the constructed positives in neighboring jumps need not be nested. Monotonicity on actual words suffices.

Choosing one paired cell per selector value reached now gives

```math
 D+1-7F(A)\le O(b+H)+(d+1)\sum_{q\lt T}\Pr[E_q] . \qquad (12)
```

Indeed each bad time loses at most $d+1$ ranks and the other losses were bounded above for each draw. Average the resulting inequality for the same fixed grid.

## Two chains pay for all scales

For $`q\in Q_j`$ define $f_q$ as the change probability at this step when replacing the moving coset of the active piece alone by uniform $y$ on the **fixed** coset $U$. Keep the random translation and all other distributions. The background at $q$ is independent of this piece's choices. Now every switch set gives a positive and the same coherent row can be chosen from the empty switch set. We claim

```math
 \sum_{q\lt T}f_q\le 2C(H-1) . \qquad (13)
```

Choose one parity of the piece indices. Independently on each piece of this parity having $Q_j$ nonempty, draw a uniform time in $Q_j$ and use the fixed coset, uniform translation and a uniform permutation. Keep all opposite-parity pieces on the moving law as before. Use the empty-set row for the start of each fixed piece. At its chosen time sweep **all** switches in permutation order, holding the background fixed at this time. Let $L_j$ count the changes of $B$ during this sweep.

These sweeps concatenate in index order into one nested positive chain. Indeed fixed pieces yet to be swept are at their empty-set rows. Earlier fixed pieces are at top. Between two sweeps each moving piece only grows along its prescribed path and the exterior only grows. A fixed piece enters its sweep above its starting row and ends below top. Thus the sum of the $L_j$ for this parity is at most $H-1$ in each draw.

At a chosen time in $Q_j$ each adjacent piece has its moving distribution. More distant earlier pieces are at top. A more distant later fixed piece contributes just its translated starting row, with exactly the same distribution as under the moving law, independently across pieces. This is why charging two parities works even if the scalar reads **all** pieces jointly. At a uniform step of the sweep the change probability is the average of $f_q$ over $Q_j$. Consequently

```math
 \sum_{q\in Q_j} f_q=\frac{|Q_j|}{m_j}\,\mathbb E L_j .
```

Sum using $`|Q_j|\le C m_j`$, then take the other parity. This proves (13). Charging a separate full budget at every scale would give a logarithmic factor.

## The change event and the necessary discrepancy

Condition on the other pieces, active translation, permutation, chosen switch step and time. For the active piece compare the same Boolean event as a function of the parameter $y$ on the moving coset and on $U$. Write $\Delta_q$ for the **positive part** of the first probability minus the second, averaged over the conditioning data. Equations (12) and (13) give, without any assumption on the computation of the event,

```math
 F_0-F(A)\le O(b+H)+(d+1)\sum_{q\lt T}\Delta_q . \qquad (14)
```

It suffices for (11) that the individual events on $y$ have the stated fixed-depth descriptions, with common depth and polynomial exponent over all the restrictions. These descriptions may use the fixed data of each test, including the two exact ranks, group dimensions and weights. By [Harsha and Srinivasan v2, Corollary 14](https://arxiv.org/pdf/1604.08121v2#page=8) polylogarithmic independence suffices for error $1/P$ relative to uniform, padding the description size to at least $P$ if needed. Choose $`b=\lceil\ell^K\rceil`$ with sufficiently large fixed $K$. Each coset then suffices, so $`\Delta_q\le 2/P`$. This proves (11). The event may be a disjunction of changes of shallow monotone flags even if their aggregation and the final decoder have unbounded depth. A thresholded or rounded count can hide some flag changes, so that disjunction alone need no longer describe its change.

**Necessary consequence with unrestricted gates.** Suppose $H=o(P)$ and $`F_0-F(A)\ge\epsilon P`$ for fixed $\epsilon\gt0$. Take $`b=\lceil\ell^2\rceil`$. Equation (14) forces the sum of discrepancies to be linear. Times assigned to scales below $\eta P$ number only $O(\eta P)$ by geometric growth and the bound on $`|Q_j|`$. Take $\eta$ sufficiently small. Only constantly many pieces remain at scales at least $\eta P$, so for one of them the sum of discrepancies is linear. In particular it has $`m_j=\Theta(P)`$.

Fix all other pieces, its translation and permutation to retain a linear sum over times of the **average** positive discrepancy over its $m_j$ steps. This is possible by expectation. Thus for some fixed $\alpha\gt0$ there are $`\Omega(P^2)`$ time and step pairs with discrepancy at least $\alpha$. Each step uses a different physical port $i$. For a fixed step the upper rank $s$ is independent of $y$ and strictly increases with time in $Q_j$, because the background grows and releases one unoccupied incidence per time. Thus all these pairs give distinct $`(i,s)`$.

For a given such pair, approximate the indicator $`[B(x)\ne B(x-e_i)]`$ on all upper words of rank $s$ with port $i$ high and **both** words promised, allowing the signs to agree. Error at most $\alpha/3$ pointwise by a real polynomial of degree at most $`\lfloor ct\rfloor`$ would be impossible. The literal restriction in $y$ preserves the degree bound. The two cosets have identical means for this polynomial by independence, yet the event differs in mean by at least $\alpha$ on those paired words. This proves the claimed linear degree cost. All statements here refer to the event for the whole scalar. They give no sum of separate gate lower bounds.

[The physical change test](../l3-observation-height/price.md) at `6535239333ef088f5f158410c0c9fda51bf43bb7` already uses approximate degree on port and weight pairs for sufficient observations. Its [joint escape](../l3-observation-height/escape.md) at `3a60baa0cb214d27c2014763f1ae555378cd8f70` gives a small circuit evading the unpadded independent switch tests. No implication to the present moving-law bound for general gates is assumed. The new step is the two-chain charge with rank coverage, for a scalar which may be insufficient even on one padded test. A high approximate degree for many changes is compatible with polynomial size. Eliminating this obstruction remains open.

These are witness distributions for a deterministic zero-error problem. There is no random input to a circuit, no transfer of a description into free physical gates, and no asserted full redesign here. [Bridge.lean](Bridge.lean) checks compensation, the order bridge, uniform translation by a fixed element and the rational charging inequality given the chain bound. [The replay](bridge.py) tests the coupled laws and rank interpolation in finite models. The graph localization, conditional sampling, concatenation and asymptotic conclusions are hand arguments.

The model uses five blocks of endpoint comparisons. An active left port encodes a bit and the right side allows a baseline plus the selected switches. The test compares all 3,512 time and word-pair masses exactly, checks 71,680 sweeps and retains 41,472 paired ranks from 35,840 good times. It encounters 1,024 consecutive retained positives that are incomparable before using the order bridge. The model uses the trivial subspace, which does not give the bounded independence hypothesis. A first control with the score divided by eleven instead of forty-one had no such incomparable retained pair and failed the coverage assertion.
