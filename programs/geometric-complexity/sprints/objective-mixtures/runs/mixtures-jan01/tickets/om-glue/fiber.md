# A polynomial payment on every old vertex can create an exponential cell

**GLUE · [slack](../../../../../../OBLIGATIONS.md) · adverse case and projection bound.** There are two physical bodies $`Q_0,Q_1`$ of total lift size $`O(n)`$ in the [fixed-winner model](../../../../MODEL.md) with the following behavior.

* $`Q_0`$ changes optimizer on **every edge** of the price domain. Its closed cells already have exponentially many new vertices.
* For $`Q=Q_0+Q_1`$, one dictionary of width $`O(D)`$ pays the **actual** joint table on the vertices of **all** the original $`Q_0`$ cells. It pays every column of $Q$, including all strict losers.
* At a single closed cell of $Q$ the vertices **added after this change** require width at least $`(3/2)^r-O(D)`$. This lower bound already holds at one fixed maximizing negative vertex, with any new choice of factors.

Thus paying at the original vertices and adding the lift cost of a supplement leaves a genuine interpolation obstruction. We prove a more general bound explaining why it occurs.

## Common projected moments

Use $`k=3r`$, $`r=\lfloor n/12\rfloor`$, $`D=n(n+1)/2`$. Let $a$ be the binary mask vector and $`M=\mathbb E_\lambda aa^\top`$. For any fixed real matrix $W$ with $k$ rows and $p$ columns use the observations

```math
                 \mathcal O(\lambda)=(\mathbb E_\lambda a, MW).
```

Suppose a nonempty polytope $Q$ has the same list of maximizing vertices for any two mixtures with the same observations. It suffices that all differences of its price readings factor through these observations. There is no bound on the lift size, number of cells, coefficient magnitudes or affine dimension of $Q$. If integers $d,p$ satisfy

```math
              2\le d\le r,\qquad 2d+3+2(p+1)\le 3r,                    \qquad (1)
```

then **one cell**, even restricted to the columns at its defining vertex, needs nonnegative width at least $`(3/2)^d`$. For $`p\le(r-5)/2`$ take $`d=r`$. The conclusion is exponential whenever $`p\le(3/2-\delta)r`$ for fixed $`\delta\gt0`$ and large $r$.

The point is to find a whole hard table on a single fiber of $`\mathcal O`$. In the proof we use signed affine relations only to certify equality of observations. Every price actually tested is a probability mixture of masks of size $r.

## Two disjoint affine bases

Choose label sets $`B_1,B_2`$ successively. The rows of $W$ on the first form an affine basis of all its rows. On the second they form an affine basis of the rows **outside the first**. Both have size at most $`p+1`$ and their affine dimensions may differ. By (1), outside both sets reserve $d$ free labels, $d$ dummy labels and three pins. The selected words have special bits $`(0,1)`$, all pins one and arbitrary free bits. All other labels are zero on every selected word, including all members of both bases.

Call a mask tight if it hits every selected word once or twice. For a mask vector $a$ put

```math
          \Phi(a)=(1,a,aa^\top W),\qquad
          V=\mathrm{span}\{\Phi(a):a\text{ tight}\}.
```

Consider the second difference obtained by exchanging two pairs of distinct labels, the four labels all different. Write $`x=e_i-e_j`$ and $`y=e_l-e_h`$ for the two change vectors. With the other $`r-2`$ labels held fixed, the reading at both changes minus the two readings with one change plus the initial reading is

```math
               B(x,y)=(0,0,(xy^\top+yx^\top)W).                        \qquad (2)
```

It is independent of the fixed labels. If one pair lies within one of the zero bases and the other is disjoint from it, (2) belongs to $V$. Use a pin outside the four labels and $`r-3`$ other zero labels avoiding them. There are at least $`3r-d-3`$ zero labels before these exclusions, sufficient for large $r$. All four masks are then tight.

Now let all four labels be outside both bases. Choose $`x'`$ supported on $`B_1`$ and $`y'`$ on $`B_2`$, both of coordinate sum zero, with

```math
             (x')^\top W=x^\top W,\qquad (y')^\top W=y^\top W .
```

Such vectors exist by subtracting the affine representations of the two endpoints for each change. Then

```math
                 B(x,y)=B(x',y)+B(x,y')-B(x',y')\in V .                 \qquad (3)
```

Indeed the error is $`B(x-x',y-y')=0`$. Each primed vector is a linear combination of exchanges inside its own zero basis. The bases are disjoint, so all three terms on the right use legitimate four-label differences. This is why the two successive bases work even when a few exceptional rows carry independent directions.

## Putting a cube on one fiber

Take a base mask $`A_0`$ of all $d$ dummies and another $`r-d`$ zero labels. The fixed padding may use members of either basis. Replace dummy $i$ by free label $i$ for each $`i\in J`$, obtaining $`A_J`$. All $`\Phi(A_J)`$ belong to $V$.

1. Replace two different dummies separately by two different pins. The three nonempty replacements are tight. Their second difference with the original mask lies in $V$ by (3). This gives $`\Phi(A_0)\in V`$.
2. For one free replacement, use a different dummy and a pin as the other exchange. Both masks containing that pin are tight, so (3) gives the single free replacement as well.
3. Every pair difference of free replacements is in $V$ by (3). The readings are quadratic in the replacement bits and so are determined by the empty, single and pair differences. This proves the assertion.

For each $J$, express $`\Phi(A_J)`$ as a signed combination of tight readings with coefficients $`\beta_J`$. They sum to one by the initial coordinate. Choose a positive distribution $`\mu`$ on all tight masks. For one sufficiently small $`\epsilon\gt0`$ all

```math
                  \lambda_J=\mu+\epsilon(\delta_{A_J}-\beta_J)           \qquad (4)
```

are probability distributions, by finiteness. They have **identical observations**. Choose a single maximizing vertex $q$ on this fiber. On the columns at $q$ indexed by free-word subsets $Y$, the joint table is exactly

```math
                         \epsilon\,g(|J\cap Y|),
                  \qquad g(s)=(s-1)(s-2)/2 .
```

All tight contributions vanish and the common target winner is still the zero word. The [rectangle induction](blocks.md#one-fixed-vertex-suffices) gives the claimed width from $`3^d`$ disjoint pairs and at most $`2^d`$ per positive rectangle, as in [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Since the rows (4) lie in the closed cell of $q$, any factors on that cell's vertices extend to them by interpolation. This step uses the column at the same vertex throughout, even at ties. No restriction on signed multiplier changes has entered the proof.

## A supplement that fails on its own new vertices

For $`Q_0`$ take [the parabola body](cells.md#one-frequency-all-its-optimizer-cells) with $`2^k`$ consecutive indices and scores $`2jx-j^2`$, now using

```math
                    x=\sum_{i=1}^k2^{i-1}\Pr_\lambda(a_i=1).
```

The same embedding, with the indicated singleton weights, costs at most $`2k`$ inequalities. Every two pure prices have different integer scores $x$, hence different unique winners. Every edge is cut at a half-integer. In fact every pair of masks spans an edge. On binary inputs the product of their two Hamming distances is a quadratic, nonnegative with those exact two zeros, hence an exposing reading. Distinct edges have disjoint relative interiors. All switches in edge interiors are vertices of cells.

Each closed cell is cut out of the price polytope by an interval of one scalar coordinate. A vertex of this intersection can lie only at a pure price or on an edge. Indeed in the relative interior of a face of dimension at least two, keeping that coordinate fixed leaves a line segment through the point. The same statement holds in the probability simplex. Consequently every original cell vertex is represented by at most two masks.

Take $`Q_1`$ from [the rank control](patterns.md) with rank cap two. It uses $`O(k)`$ inequalities and a fixed list of constantly many projections. Its negative readings are linear in the corresponding $`MW`$, by the displayed lift there. For $`Q=Q_0+Q_1`$ choose fixed representing pairs of vertices, possible since the sum is the hull of pair sums. On every original cell vertex use the rank control's joint factors plus the negative deficits of $`Q_0`$. Those require at most $`2k`$ more factors by the explicit reflection or support duality. This proves the $`O(D)`$ bound with **all columns of the final body** at the old prices.

All negative comparisons of $Q$ still factor through the indicated observations. Thus (1) with $`d=r`$ gives a closed cell of $Q$ requiring $`(3/2)^r`$ width on its own vertices. Split them into those already present in the original vertex list and those absent. Width is subadditive across this row partition by extending the row coefficients by zero. The old part costs $`O(D)`$, so the absent part alone needs $`(3/2)^r-O(D)`$. They are vertices of the refined subdivision. Indeed on a sum-vertex cell each summand of the nonnegative deficit must vanish, so the cell is contained in the original cell of its chosen first summand. This argument pays the old rows exactly and pinpoints the new expense.

A variant allows any original body of polynomial lift size whose closed cells use at most $`l-1`$ scalar linear scores in total, each an affine combination of singleton means and the entries of $`MW_0`$. Here the individual cells must be inverse images of polyhedra in those scores, intersected with the price domain. A vertex then belongs to a face of dimension at most $`l-1`$ by the same line argument, so at most $l$ masks suffice by affine dependence elimination. Use the rank control with cap $l$. For instance take $`l=\lfloor\sqrt{\log_2 n}/2\rfloor`$ and allow $`W_0`$ at most $`r/4`$ columns, assuming the original winning lists also depend only on those observations. The rank control uses $`1+(l-1)(l+1)2^{l(l+2)}=o(n)`$ projections and polynomial total price. The concatenated observation list still satisfies (1) with $`d=r`$ eventually. The same old-vertex payment is polynomial and the new one exponential.

## Scope and evidence

The [previous singleton example](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md) at `5cb26f97436ee5a16be9c8e44627db583e8f5ff2` fixes the single frequencies on two supplied bodies. [OUTER](../om-outer/join.md#3-application-and-first-failure) at `c52b3fae19d48723ab035f634e3e54fc40efc0ea` gives strong failures with only singleton observations. [DENSE](../om-dense/slices.md) at `a4924be07c4d0befe6fe2b622407ff9c2311602f` tests the dimension of available quadratic differences. The present criterion allows arbitrary use of **all** pair statistics in the indicated projections. It gives an explicit cube with identical observations by disjoint affine bases, without a dimension selection premise. See [prior coverage](cells.md#verification-and-attribution). Priority and independent review are open.

[Lean](Fiber.lean) checks the mixed difference, projected cancellation, pin and empty-mask steps and the common perturbation identities. All six axiom reports use only standard axioms. [Exact checks](fiber.py) used ten rational fixtures with both general-position and exceptional rows, 1,680 exchanges, 531 tight masks across fixtures, 288 identical observation comparisons and 8,704 cube entries. The tests explicitly form the signed representations and nonnegative mixtures. The exposure, basis selection, asymptotics and lift composition are hand arguments.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue
python3 -B "$d/fiber.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Fiber.lean")
```

**Limit.** A redesigned body may use many unrelated pair readings. The projection hypothesis then need not hold. A general lower bound would have to force a hard cell or costly sharing without that hypothesis. An upper bound obtained by changing a body would need coverage of its final subdivision.
