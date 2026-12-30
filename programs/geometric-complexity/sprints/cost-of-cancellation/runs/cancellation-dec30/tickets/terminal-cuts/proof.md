# Quadratic graph size and a linear lift for the same terminal cut values

**Candidate for the transfer test.** Take the common-terminal family of [Javier Capello, Theorem 12](https://hexagonmath.org/pdf/2612.09890v1#page=10) (Hexagon v1, 27 December 2026). With $k=2m$ terminals, every unweighted directed graph preserving every vertex cut value needs at least $m^2+m$ vertices. **The entire table of requests with their values, as a convex hull, has extension complexity $\Theta(k)$.** Its support on all real prices takes $O(k\log^2 k)$ physical binary maxima with signed affine gates. The graph lower bound and the graph itself are Capello's. Below are the table formula, the lift and the circuit.

For a digraph $G$ on terminals $Y$ and possibly other vertices, let $\lambda(A,B)$ be the minimum number of vertices to delete so no remaining member of $A$ reaches a remaining member of $B$. All vertices are deletable at unit cost. A surviving vertex reaches itself. Use the single polytope

```math
W=\mathop{\mathrm{conv}}\{(\mathbf 1_A,\mathbf 1_B,\lambda(A,B)):A,B\subseteq Y\}.
```

Thus one scalar objective may give **independent** signed prices to the two memberships of each label and either sign to the cut cost. This tests more than answering a supplied pair. Each request is a vertex, exposed for example by giving its desired bits price $1$ and its undesired bits price $-1$, with zero price for cost. Giving cost price $1$ and scaling the bit prices by $k+1$ recovers the entry after subtracting the known bit score. The claim includes all tied requests in every projected exposed face. A scalar value does not enumerate them or identify the deletion sets upstairs.

## Exactly when can a cut beat both endpoint sets?

Let $m\ge1$. Partition $Y$ into groups $U_i$ of two. For every ordered $i\ne j$ make one extra vertex $c_{ij}$, with both arcs from $U_i$ into it and arcs to both labels of $U_j$. There are no other arcs. Fix this graph for every request, including overlaps. Write $a=\lvert A\rvert$, $b=\lvert B\rvert$. Then

```math
\lambda(A,B)=\min(a,b)-\mathbf 1_{\mathcal E}(A,B).
\qquad (1)
```

The exceptions $\mathcal E$ have $A=Y\setminus Q$, $B=Y\setminus P$ for precisely two types of disjoint $P,Q$.

1. One label on each side from the same group, in either order.
2. Two different whole groups in either order.

In these cases the intersection $A\cap B$ must be deleted. In the first case that suffices. In the second, deleting also the single cell directed from $P$ to $Q$ suffices. Indeed, after losing all other labels, every crossing needs that cell.

**Necessity and exact cost.** Given any cut of cost $z$ strictly below $\min(a,b)$, put the surviving labels reachable from remaining sources in $P$ and all other surviving labels in $Q$. Let $s,t$ count these labels, $p,q$ the groups they meet respectively and $c$ the number of groups they both meet. Every off-diagonal cell from a group meeting $P$ to one meeting $Q$ is deleted, since otherwise a label in $Q$ would be reachable. There are $e=pq-c$ such cells. Each shared group has exactly one label on each side. Consequently

```math
\begin{aligned}
a+t&\le k, & b+s&\le k, & k+e&\le z+s+t,\\[0pt]
s+c&\le 2p, & t+c&\le 2q, & c&\le\min(p,q).
\end{aligned}
```

In particular $e\lt\min(s,t)$. If $p\ge3$, then $e\ge2q\ge t$, and symmetrically $q\ge3$ is impossible. Both group counts are positive. Even $p=2$ gives $e=2q-c\ge t$, and symmetrically for $q=2$. Hence $p=q=1$. When $c=1$, both sides are singletons. When $c=0$, $e=1$ forces both sides full. In either case $s=t=e+1$, so $k-s-1\le z\lt\min(a,b)\le\max(a,b)\le k-s$. Both population bounds are tight, forcing the claimed complements and cost. This also rules out a hidden extra unused label. [Deficit.lean](Deficit.lean) checks the numerical implication from these inequalities, including the equalities.

The graph lower bound uses the **same** table. For orientation, [Capello, (7.1) and Theorem 12](https://hexagonmath.org/pdf/2612.09890v1#page=9) predeletes unwanted labels by placing them on both sides. In any competitor, each ordered pair of different groups needs a singleton blocker of all direct paths between them, where direct paths have no terminal inside. The blocker cannot be a label because each choice of endpoints has such a path. Blocks of up to two source groups and two disjoint target groups need one distinct blocker per cell by their cut values. Identifying blockers across successive cells would give a direct path between distinct labels of the intermediate group by splicing, also forbidden by the table. This is prior work. It prices a graph whose paths must exist simultaneously.

## The middle layer

Use $2k$ coordinates split into low and high copies of $Y$. Write $X$ for the low copy of $A$ together with the high copy of $Y\setminus B$. Replace the last coordinate by $r=\lambda(A,B)+k-b$. This is an invertible affine recoding with linear cost. By (1),

```math
r(X)=\min(k,\lvert X\rvert)-\mathbf 1_{\mathcal H}(X).
\qquad (2)
```

Here $\mathcal H$ consists of $m(m+1)$ exceptional $k$-sets. Start with all low coordinates. Remove the low copy of $Q$ and insert the high copy of $P$ from the two types above. No two exceptions differ by one exchange. Within a type, changing just one singleton forces its partner to change, and changing a whole group moves at least two labels. Between types, adjacency would require that the two singleton labels be in the two distinct whole groups.

Let $H(w)$ be the maximum weight of an exception for real weights $w=(u,v)$ on the two copies. With $\bar a$ denoting the other label of the group of $a$, and $u(S)$ denoting a sum, we get

```math
H(w)=u(Y)+\max\left\{
\max_{a\in Y}(v_a-u_{\bar a}),\space
\max_{i\ne j}(v(U_i)-u(U_j))\right\}.
\qquad (3)
```

Omit the second option if $m=1$. Compute it in linear work by a balanced tree over the groups. Store the largest gain $v(U_i)$, the largest gain $-u(U_j)$ and the best sum at distinct indices, omitting absent options. At a merge the last maximum uses the two children's valid sums and both cross sums. Thus $H$ takes $O(k)$ binary maxima, wires and additions at depth $O(\log k)$. All uses of maxima **inside this calculation** have nonnegative downstream multipliers.

Write $s_1\ge\cdots\ge s_{2k}$ for the sorted weights, $U=\sum_{i=1}^k s_i$ and $d=s_k-s_{k+1}$. The convex hull $L$ of the nonexceptional $k$-sets has description and support

```math
\begin{aligned}
L&=\{x\in[0,1]^{2k}:\ \textstyle\sum_i x_i=k,\ H(x)\le k-1\},\\[0pt]
h_L(w)&=U-\max(0,H(w)+d-U).
\end{aligned}
\qquad (4)
```

Every allowed vertex passes the inequalities. The box slice has support $U$. If $d=0$, exchanging at the boundary yields two adjacent top choices, so one is allowed. If $d\gt0$ and the unique top set is allowed, every exception loses at least $d$. In the remaining case $H(w)=U$ and the inequality for that top set forces at least one unit of mass outside it. Each unit loses at least $d$, even fractionally. A cheapest single exchange is allowed and attains $U-d$. This proves the displayed support for both sets in the description, hence equality by separation. Bound each maximum in (3) from below by its two inputs and impose the final upper bound. Monotonicity and the option to use exact gate values make this an exact linear-size lift of $L$.

## A single lift and a single circuit for every signed price

Work in the recoded coordinates $(x,r)$. The request hull is the convex hull of four polytopes.

| Requests | Coordinates $x$ | Height $r$ |
|---|---|---|
| Small | $x\in[0,1]^{2k}$, $\sum_i x_i\le k-1$ | $\sum_i x_i$ |
| Large | $x\in[0,1]^{2k}$, $\sum_i x_i\ge k+1$ | $k$ |
| Middle, ordinary | $x\in L$ | $k$ |
| Middle, exceptional | Convex hull of the indicators in $\mathcal H$ | $k-1$ |

The first two box sections are integral. Two fractional entries can move oppositely, and one alone cannot be tight against an integer sum. The exceptional hull has a direct linear lift. Use a simplex for the singleton choices. For the ordered distinct groups use two distributions $\alpha,\beta$ on the groups, with $\alpha_i+\beta_i\le1$ for each group. These are exactly marginals of a distribution on ordered distinct pairs. The two rows form a fractional matching saturating the rows in a complete bipartite graph with group columns. Bipartite matching integrality gives the claim. Set the high coordinates in group $i$ to $\alpha_i$ and the low coordinates there to $1-\beta_i$. Omit the ordered group piece for $m=1$.

For the convex hull of these constantly many pieces use one nonnegative mixing variable per piece summing to one. Scale each lift's right sides by that variable, take separate variables for the pieces and add their outputs. When the scale vanishes the projected variables vanish by their box bounds and the height equation. For a positive scale divide through to recover the piece. This proves the claim including every tie. The lift uses $O(k)$ variables, equations, inequalities and sparse entries. Use one equation for the shared low sum in (3). Coefficients have $O(\log k)$ bits. There is no negative summand charge, since the zero summand suffices.

For any real $(w,\tau)$ price the four pieces in order by

```math
\begin{aligned}
&\sum_{i=1}^{k-1}\max(0,s_i+\tau),\\[0pt]
&\sum_{i=1}^{k+1}s_i+\sum_{i=k+2}^{2k}\max(0,s_i)+k\tau,\\[0pt]
&h_L(w)+k\tau,\\[0pt]
&H(w)+(k-1)\tau .
\end{aligned}
\qquad (5)
```

Take their maximum. The sorted prefixes are optimal at each cardinality. For original prices $(u,v,\tau)$ on $W$, use $w=(u,-v-\tau\mathbf 1)$ in (5) and add $v(Y)$. All operations implement one fixed acyclic circuit. There is no sign promise, randomization, advice, threshold oracle or unspecified flow call.

For an explicit count, pad to the next power of two and use Batcher's bitonic sorting network. Dummy lows can be eliminated statically since one knows which wires contain them. Each compare-exchange uses one maximum, with the low output obtained by subtraction from the sum. On $2^\ell$ wires there are $\ell(\ell+1)/2$ parallel comparison layers. A bitonic merge halves the problem after one antipodal comparison layer and sorting recursively merges oppositely sorted halves. Thus sorting dominates the $O(k)$ extra work of (3)–(5). With binary affine additions, total gates and wires are $O(k\log^2 k)$, depth $O(\log^2 k)$ and coefficient lengths $O(\log k)$. The same sorted wires and exception maximum feed every use, with no duplication per request. Both descriptions print uniformly in polynomial time from $m$. Sparse bit lengths are $O(k\log k)$ for the lift and $O(k\log^3 k)$ for the circuit including indices. For integer prices of at most $b$ bits all intermediate values need $O(b+\log k)$ bits, since comparisons return original weights and all sums and multiples have polynomial total magnitude relative to the largest input. The gate count is a real arithmetic bound.

**Scale and endpoint costs.** The $2^{2k}$ exposed requests require at least $2k$ inequalities in any lift, even after arbitrary common addition. In detail, a normal exposing one request exposes its translate of a nonempty face of the added summand. Two different request vertices cannot give the same resulting face. Any decomposition of a point of that face into the two summands must maximize both terms at both normals. Pulling back these faces along an affine projection gives distinct faces even in an unbounded lift. Each face is determined by its identically tight inequalities. A scalar circuit for this support needs at least $2k$ binary maxima as well. Resolving each physical comparison once gives at most $2^G$ affine expressions for $G$ gates, and each exposed vertex supplies a distinct slope on an open set. A finite collection of proper hyperplanes cannot cover such a set. Uniform bounded error on all real prices reduces to exact support by evaluating on rays, dividing by the scale and taking its limit, which removes biases gate by gate.

If only answering the original Boolean request, (2) even permits $O(k)$ work. On a binary indicator $x$ the exception flag is

```math
\max\left(0,1-\left\lvert\sum_i x_i-k\right\rvert-(k-H(x))\right).
```

Indeed $H(x)\le k$, and equality at size $k$ identifies exactly an exception. This last formula has a discrete input promise. The all-real scalar claim uses (5).

## Evidence and boundary

Run from the checkout root.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/terminal-cuts
python3 -B "$d/check.py"
(cd lean && "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$d/Deficit.lean")
node graph/github_math.cjs "$d/proof.md"
```

[The test](check.py) independently computes all $69{,}904$ entries for $m=1,2,3,4$ by standard unit flow on split vertices, including both copies of an overlapping terminal as endpoints of its own path. It found $2,6,12,20$ exceptions respectively. It checks isolation and compares (3)–(5) to enumeration on $192$ integer prices, $135$ with tied winning requests. It uses built-in sorting and does not certify a particular sorting network. The project Lean toolchain 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for `TerminalCuts.deficit`. The passage from the graph to the inequalities, the converse realizations, hull and circuit are hand proofs, without an independent verdict.

The graph comparison uses the external preprint above. Cutting isolated vertices off a hypersimplex is standard sparse paving geometry, see [Face enumeration for split matroid polytopes](https://doi.org/10.1017/S0963548325000021). Bipartite matching integrality, disjunctive lifts and sorting networks are established inputs. Priority for this specific combination remains open. In particular the lower bound in units of vertices cannot be transferred at constant loss to inequalities or physical maxima by insisting on the entire scalar table, even with all its ties. It leaves open the cost of retaining cut identities or using additional independent observations. No conclusion for general graphs or the correlation family follows from this example.
