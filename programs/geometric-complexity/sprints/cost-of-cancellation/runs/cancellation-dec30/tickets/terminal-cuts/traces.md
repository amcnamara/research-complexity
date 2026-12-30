# Which ties survive a single directed torso?

A cut value, the set of tied requests in an optimization over a table, the terminal labels of the optimal cuts, and the internal cuts themselves are four different observations. [The paired example](proof.md) prices the first two. Here is a transfer for the third. It uses **one** graph selected before any outside attachment, prices or request. The last observation has no analogous size bound in the same model.

## A quadratic bound for all optimal terminal choices

Use a finite directed graph $G$ with $k\ge1$ labeled terminals $Y$. Hidden vertices have unit deletion cost. A separation assigns each vertex to the left side, the right side or the deleted set, with no arc from left to right. For a request $A,B$, force every surviving source left and every surviving target right. Thus overlap forces deletion. This represents vertex cuts exactly by taking surviving vertices reachable from the remaining sources as the left side. We allow all valid side assignments, even when a vertex could be placed on either side.

Fix a real upper bound $C\ge0$ and additive tolerance $\delta\ge0$. Choose an integer $r\gt C+\delta$. **Conditional on [Capello, Theorem 1](https://hexagonmath.org/pdf/2612.09890v1#page=1)** there is a directed torso $H$ of $G$ on at most

```math
k+\max(0,rk(rk-2))
```

vertices with the following property. Attach *any* finite directed exterior meeting $G$ only in $Y$. All labels of $Y$ belong to the exterior, possibly as isolated vertices. Assign each interface deletion a cost in $[0,C]$, counted once, and any finite nonnegative deletion costs to the other exterior vertices. Make any request with both populations in the exterior, allowing either population to omit any terminals. Arbitrary interface predeletions are allowed. They can equivalently be forced by overlap, subtracting their fixed cost.

For each complete assignment of exterior sides and deletions, price its cheapest valid completion, using infinity if impossible. **The optimum is unchanged. Every exterior assignment within $\delta$ of optimum has exactly the same completion cost, in both directions.** This includes every tie, also after forgetting sides or projecting further. With $C=1$ and $0\le\delta\lt1$, use $r=2$ and at most $4k^2-3k$ vertices. This remains quadratic even with cycles. Capello's Theorem 12 already requires quadratic order for exact values alone.

### Proof

Replace each terminal by $r$ distinct copies. Lift each arc to all pairs of copies of its endpoints, treating each hidden vertex as a single copy. Ignore loops in the original. Use all $rk$ copies as both populations in Capello's unit theorem. Retain every original terminal and precisely the hidden vertices retained by the resulting torso. Use the directed torso on this set in $G$, replacing paths with unretained interiors by arcs. The vertex bound subtracts the $rk$ copied labels and puts back $k$. This is an existence argument. It makes no assumption of an efficient search for the retained set.

Take any valid exterior assignment within $\delta$ of the global optimum. Write $P,Q,D$ for its terminal labels left, right and deleted, respectively. Let $f$ be the minimum number of hidden deletions in a completion. This is exactly the minimum number needed to kill all paths from $P$ to $Q$ after deleting $D$, with no further terminal deletions allowed. For the converse use reachability from $P$ to supply the hidden sides.

In the copied graph request every copy of $P\cup D$ against every copy of $Q\cup D$. All copies of $D$ are forced. In a minimum deletion, every other label loses all or none of its copies. A partially deleted class could be restored by duplicating the side of a survivor, decreasing cost. The copied torso retains a minimum deletion in the copied **original** graph. Write $Z$ for the extra labels deleted in that optimum and $f'$ for its hidden cost. Copying a completion gives

```math
r\lvert D\rvert+r\lvert Z\rvert+f'\le r\lvert D\rvert+f .
```

Delete $Z$ additionally in the exterior, changing no other exterior state. No forbidden crossing can be created and no surviving request constraint is broken. The copied solution supplies a completion after identifying surviving copies. Indeed any surviving path between the remaining sides could be lifted using a copy at every visit. Hence the original global optimum is at most the previous assignment's cost plus

```math
C\lvert Z\rvert+f'-f\le -(r-C)\lvert Z\rvert .
```

A nonempty $Z$ would improve by more than $\delta$. Thus $Z$ is empty and $f'=f$ by minimality. There is an optimal completion for this exterior assignment with all its deletions retained. The same set works in $H$, since a surviving path in $H$ expands to a walk avoiding these deletions in $G$.

Conversely any completion in $H$ can be realized in $G$ at the same deletion cost. An obstructing path between surviving labels in $G$ would shortcut to one in $H$ through successive retained vertices. Reassign hidden sides by reachability if needed. Thus no exterior cost decreases. Applying the forward argument first to an optimum and then to every assignment within tolerance proves both directions. The proof works unchanged whenever additionally deleting $Z$ outside is feasible and raises the exterior charge by at most $C\lvert Z\rvert$. It gives no control on a glued system that requires protected surviving labels or imposes parity constraints.

### Sharp failure of the shortcut

Take $r$ parallel directed two-arc paths from $a$ to $b$ with distinct hidden vertices. Compare the torso on $a,b$ alone, just $a\to b$. Even **all** requests on their $r$ copies have equal unit values. First remove any overlap. A surviving request can only need paths from source copies of $a$ to target copies of $b$. There are at most $r$ of each, so cutting the smaller of these sets is optimal in both graphs, witnessed by that many disjoint paths. Yet the trace with both endpoints surviving on opposite sides costs $r$ inside the original and is impossible in the torso. Charging $C$ per terminal with $0\le C\le r$ puts this trace exactly $r-C$ above optimum. Thus the strict inequality is needed for a guarantee from the copied value table alone. This does not prove that every valid choice of a retained set fails at equality.

With one copy, even just $a\to x\to b$ loses a **tied** terminal trace at unit cost when shortened to $a\to b$. For every same-label request a minimum closest to the target is retained in this example. For $a$ to $b$ it is $`\{b\}`$. On a longer path each vertex alone is a minimum cut, as already observed on page 1 of Capello. Retaining every original internal identity cannot be bounded in $k$. If both endpoint costs can instead grow without bound, the example with $M$ relays has value $\min(z,M)$ at common cost $z$. Any graph matching all $z$ with unit interiors must omit a direct arc and have at least $M$ hidden vertices, since deleting all interiors would otherwise be cheaper. This obstruction concerns graphs. With the integer $M$ supplied, the displayed scalar needs only one maximum and affine operations.

## Pricing a secondary scalar on the tied cuts

Specialize to $G$ alone, unit prices, $A,B\subseteq Y$ and $\delta=0$. For every request we want the support of **all** its optimal terminal traces, with a real score $w$ on the three states of every terminal. The optimization over traces is secondary to minimum deletion cardinality. This differs from changing the original costs without a bound.

**One lift with request equations.** Select the doubled torso above once. Write $n$ for its vertices and $a$ for its arcs. Use two variables $l_i,h_i$ per vertex with

```math
0\le h_i\le l_i\le1,\qquad h_i\le l_j\quad(i\to j).
```

The three state indicators for left, right and deleted are $h_i,1-l_i,l_i-h_i$. A binary point is a separation. Thresholding every coordinate at the same level preserves all inequalities and has the fractional point as its mean over uniform levels. This proves convex hull equality. Impose $l_i=1$ on $A$, $h_i=0$ on $B$, then minimize $\sum_i(l_i-h_i)$. Its optimal face projects to exactly the desired trace hull. The constraints for the request are faces already. This costs $3n+a$ inequalities, $2n$ variables before output equations and $O(n+a)$ sparse entries. Using the face as a separate lift presumes the optimum value for its extra equation. Computing that value costs work.

**Paying for the choice of request.** Let

```math
M=1+2\lVert w\rVert_1,\qquad N=(k+1)M .
```

Maximize, over the one unrestricted order polytope above, the expression

```math
w\cdot\mathrm{trace}-M\sum_i(l_i-h_i)
-N\left(\sum_{i\in A}(1-l_i)+\sum_{i\in B}h_i\right).
\qquad (6)
```

An infeasible binary assignment loses at least $N$ in request penalties, whereas deleting all terminals satisfies the request for cost $kM$. The score swing is at most $2\lVert w\rVert_1\lt M$. This also rules out one extra deletion among feasible assignments. Because the objective is linear on the polytope, this identifies the entire maximizing face. Subtract the same evaluation with the score term removed, **keeping the same** $M,N$, to obtain precisely the secondary support. With $w=0$ the first evaluation alone returns minus the ordinary cut value.

Each evaluation is a standard maximum weight closure. Combine all coefficients on the variables, setting the constant aside. For each positive coefficient put that capacity from a new source to its variable, and for each negative one put its magnitude from the variable to a new sink. Include both arc slots, using positive parts. Orient implications from the smaller variable to the larger and price them above the sum of absolute coefficients, for example by adding one to that sum. A cut violating any implication loses to the empty choice. The maximum variable score is the sum of positive coefficients less the min-cut value. This uses one fixed topology with $O(n)$ nodes and $O(n+a)$ arcs. All capacities use signed affine gates and binary maxima.

Use [Hertrich and Sering, Theorem 2, Algorithms 2–3](https://arxiv.org/pdf/2102.06635v5) on each copy, completing missing reverse arcs by zero capacities. Taking net source flow is affine. This gives $O(n^2(n+a)^2)$ binary maxima and at most that order of depth and wires. In their straight-line construction there are $O(n(n+a))$ calls with $O(n(n+a))$ elementary operations each, counting a reduction over neighbors by its degree, writing only changed values and reusing previous ones. Sums, differences and binary extrema have constant arity. The coefficients from the reduction have $O(\log(2k))$ bits. Thus even with the simple digraph ceiling $a\le n(n-1)$ and $n=O(k^2)$ this is $O(k^{12})$ work and $O(k^{12}\log(2k))$ sparse description bits. This loose real arithmetic bound is conditional on the cited inputs. It charges two evaluations, gives no small-depth theorem and does not pay for finding the torso. For integer inputs, a conservative bound of input bit length plus $O(k^{12}\log(2k))$ bits suffices by bounding growth at each constant-arity operation. The graph and circuit may be fixed nonuniformly for each original graph.

**What the inputs must supply.** For one circuit across requests, (6) uses $N\mathbf1_A,N\mathbf1_B$ as scaled request inputs. Given a fixed pair, the scaling just routes $N$ to the indicated slots. With variable membership bits it takes at most $2k$ conditional copies of a real number, or $2k$ bit-times-real products *outside* the signed affine and maximum model. On a fixed box take a known uniform upper bound for $\lVert w\rVert_1$ in $M$ instead, so scaling becomes affine with the corresponding coefficient cost. At bit length $b$ for integer prices, a bound $3k2^b$ uses $O(b+\log(2k))$ bits.

No finite signed affine and maximum circuit on **raw** membership bits and unrestricted scores can give this secondary support on every request, even to uniformly bounded absolute error. It is globally Lipschitz, so changing only the bits changes its answer by at most a fixed constant. For the single arc $a\to b$, compare the empty request with $`A=\{a\},B=\{b\}`$ and pay $z\gt0$ only for deletion of $a$. The answers are zero and $z$. This is an input obstruction, independent of the number of gates. It does not apply to the different scalar [support of the table](proof.md), where real directions price requests directly.

## Reproduction

[traces.py](traces.py) enumerates separations on a cyclic three-terminal example and its torso. It compares all whole-group cloned requests used by the proof via the all-or-none rule. It then checks $64$ original requests at each of $27$ prices in $`\{0,1/2,1\}^3`$, retaining traces within $1/2$ and their costs. All $1{,}728$ comparisons agree. Separate tests with $1,2,3$ relays exhibit the boundary loss. These are finite tests. The general argument, the circuit reduction and the Lipschitz test are hand proofs.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/terminal-cuts
python3 -B "$d/traces.py"
node graph/github_math.cjs "$d/traces.md"
```
