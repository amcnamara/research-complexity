# Which mixtures give one invariant choice?

Fix [the signed answer, low graphs and upper promise](threshold.md). In particular one may first pay for a common redesign. Let $`\pi_Y`$ be any probability law on the allowed proofs of $Y$, and write $`q_{Y,e}=\Pr_{T\sim\pi_Y}[e\in T]`$. This is a marginal of **distinct requests**, counting a repeated label once. The laws are witnesses. No circuit gate learns the proof index.

## The order that works

For one common diffuse law $`\mu`$, allowing $`\sum_e\mu_e q_{Y,e}\le\varepsilon`$ for every $Y$ is exactly as strong as asking for one cheap proof per $Y$. The left side equals the expected price, so some actual proof costs no more. Point masses give the converse. This argument also works for a common uniform set. Correlations across different graphs' choices have no effect here.

There is a useful dual formulation. For a nonnegative vector $b$, let $`A_m(b)`$ be the average of its $m$ **smallest** entries. Let $`\nu`$ range over laws on low true inputs. Then

```math
D_m(H)=\min_{(\pi_Y)}\max_\nu
 A_m\left(\mathbb E_{Y\sim\nu} q_Y\right).
\qquad (8)
```

The same value holds restricting the outer choices to pure proofs. To see this, the capped edge laws are precisely mixtures of the uniform laws on sets of size $m$. Scale by $m$. Any fractional vector in the unit cube of integral sum $m$ has at least two fractional coordinates. Vary that pair oppositely to the two boundaries and express the original as a convex combination. Induct on the fractional count. Thus minimizing a fixed linear cost gives $`A_m`$. For a **fixed** proof policy, apply finite minimax to the matrix of costs of sets versus low graphs. This exchanges the capped law and the graph law in the linear game. Now minimize over the policy. The two minima, over policies and capped laws, commute, and the expectation observation gives (8). This uses [finite minimax as stated in Lipton–Young, Theorem 1](https://arxiv.org/pdf/cs/0205035#page=3).

In particular a single selection of proofs that works on average for **every** graph law, with the best set allowed to depend on that law, suffices. Requiring small individual edge marginals everywhere would be stronger. For a single fixed $Y$, minimizing the average of the $m$ **largest** marginals over proof laws is the opposite game $`\max_{\mu:\,\|\mu\|_\infty\le1/m}\min_{T\in\mathcal T_Y}\mu(T)`$, again by minimax. It demands protection against every admissible law.

## The order that can fail

Move the minimization over proofs inside the graph-law maximum in (8). The resulting value is

```math
\begin{aligned}
W_m&=\max_\nu\min_{|E|=m}\ \mathbb E_{Y\sim\nu}
       \min_{T\in\mathcal T_Y}|T\cap E|/m\\[0pt]
   &=\min_\Lambda\max_Y\ \mathbb E_{E\sim\Lambda}
       \min_{T\in\mathcal T_Y}|T\cap E|/m
   \le D_m(H).
\end{aligned}
\qquad (9)
```

Here $`\Lambda`$ is a law on sets of size $m$. For the first line minimize jointly over the set and the proof policy. For the second use minimax on the matrix **after** optimizing the proofs in each cell. The proof now sees the realized set. A common mixture over sets does not imply that their barycenter gives the same guarantee.

There is a polynomial native example under the same ordinary premise as [the two-layer example](sharp.md#a-polynomial-circuit-can-enforce-them). Set $`w=\lceil N/3\rceil`$, $`l=\lfloor\sqrt N\rfloor`$, $`m=\lfloor N/l\rfloor`$. Use $l$ disjoint sets $`E_j`$ of $m$ edges, leaving any remainder outside. Take a vertex half $U$ of size $`\lfloor V/2\rfloor`$. The number of high edges internal to $U$, modulo $l$, specifies a forbidden index $`b(Y)\in\{0,\ldots,l-1\}`$. As in the earlier decoder, form positive indicators $`Q_j=[b(Y)\ne j]`$ on weight $w$ with $`O(N^3)`$ gates, using threshold tables and their adjacent comparisons on the simulated rails. With the positive two-layer answer $F$ put

```math
H=F(x)\land\left(
 \bigvee_{j=0}^{l-1}\left(Q_j(x)\land
 \bigwedge_{e\notin E_j}(x_e\lor z_e)\right)
 \ \lor\ \bigwedge_e(x_e\lor z_e)\right).
```

The extra gates beyond the indicators and $F$ cost $`O(lN)`$, including the NOTs. On genuine signs the answer is unchanged. At a low yes a proof can omit all requests in **one** allowed set, and it must request every absent edge outside its chosen exemption. The fallback omits none.

* For $`\Lambda`$ uniform on the displayed sets, each $Y$ has price zero on every draw except possibly $`E_{b(Y)}`$. Thus $`W_m\le1/l`$.
* Given any edge law, even without a cap, choose $b$ with largest $`\mu(E_b)`$. Each other set has mass at most $`1/2`$. Some low yes with forbidden index $b$ has absent mass at least $`2/3-o(1)`$. At this graph every proof costs at least $`1/6-o(1)`$. In particular $`D_m(H)\ge1/6-o(1)`$.

For the existence assertion, divide the edges into those internal to $U$, internal to its complement and crossing. Each class has order $`\Theta(N)`$. Fix a clique on $K$ vertices split as evenly as possible between the halves. It occupies a fraction $`1/4+o(1)`$ of each class. Fill the first class to within $l$ of a third of its size with count congruent to $b$. Fill the second within one of a third, and the third to the remaining count at $w$. All counts are feasible since $`l=o(N)`$. Random permutations within the two halves make each position high with probability $`1/3+o(1)`$ while preserving the index and clique. Average against the fixed law. The error is uniform over all laws.

Thus (9) can lose a power even for one paid circuit with genuine rejection at the next weight. Deleting the extra gates gives $F$ back. This tests the quantifier change on a representation. It supplies no lower bound against arbitrary redesign.

## When few different marginals remove the loss

Suppose one common $`\mu`$ and policies of price at most $`\varepsilon\gt0`$ use at most $R$ different vectors $`q_Y`$. A uniform set of **exactly** $m$ edges works with price at most $`d\gt\varepsilon`$ whenever

```math
\log R\lt m\big(d\log(d/\varepsilon)-d+\varepsilon\big),
\qquad (10)
```

using natural logs. This applies even to fractional marginals. Here is the [pipage rounding argument of Harvey–Olver, Section 3.2](https://arxiv.org/pdf/1307.2274#page=6) in these variables. Start with $`x=m\mu`$. For $`t=\log(d/\varepsilon)`$ sum over the distinct vectors the quantities

```math
e^{-tmd}\prod_i\left(1+x_i(e^{t q_i}-1)\right).
```

Each is at most $`\exp(-tmd+m\varepsilon(e^t-1))`$ by convexity of the exponential on the unit interval in $`q_i`$. The sum starts below one. In any opposite change of two fractional entries of $x$, the product is concave because its quadratic coefficient is nonpositive. Pick an endpoint with sum no larger, and continue to an integral vector. At the selected set each summand is below one, so each policy has price less than $d$. Choose a pure proof per graph as before. There is no cost to evaluate this potential inside the circuit.

In particular, loss beyond a factor two forces at least $`\exp((2\log 2-1)m\varepsilon)`$ distinct marginal vectors in **every** such choice. A bound on DAG size alone does not bound the number of proof patterns polynomially. The [marker example](sharp.md) with fixed positive $d$ permits at least $`2^{dN/36}`$ different request sets. Apply its encoding to every subset of the chosen block among the last $`q_N`$ positions.
