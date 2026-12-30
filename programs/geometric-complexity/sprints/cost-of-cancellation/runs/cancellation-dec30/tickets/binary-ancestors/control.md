# Binary vertices allow shared comparison ancestors at minimum size

**Answer to the one-cell question.** For every sufficiently large $d$ there is a split graph whose stable-set hull in its original $d$ incidence coordinates has the following properties.

* Its support on all real prices needs exactly $d$ physical binary maxima with free signed affine maps and arbitrary reuse.
* In a minimum graph, $`r=\lfloor d/17\rfloor`$ strict comparisons on **one** open cell tie at **one** nonzero closure price. Their gap slopes are independent. Every nonzero real linear combination needs more than $`m/8`$ raw rows, where $`m=d-r`$.
* Each of these comparisons has more than $`m/8`$ earlier unselected labels with nonzero path sum both before and after stopping paths at other selected labels. All selected comparisons are active and can change the scalar winner. There are quadratically many ordered pairs at linear cost.

This answers the binary variant of the [Cauchy control and equation (6)](https://github.com/amcnamara/research-complexity/blob/4912abeb9d7a7895ca7728534c7d49556113ffff/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/execution.md). The target here is tractable. Charging a physical maximum separately for each destination of these paths would fail even for binary vertices. The proof concerns the signed scalar obstruction. It supplies no new correlation lower bound or lift.

## Rows, coordinates and minimum cost

Write every graph in topological order by subtracting the second argument of each maximum and absorbing that affine term into later affine maps. Put $`[s]_+=\max(0,s)`$. With price $w$, the equations are

```math
 z_i=\left[\beta_i+a_i\cdot w+\sum_{h\lt i} b_{ih}z_h\right]_+,
 \qquad H=\beta+\ell\cdot w+\sum_i c_i z_i .
```

The raw rows are the $`a_i`$. For any slope, count the smallest number of **labels** whose raw rows span it. This allows all real coefficients, including redistributions when rows are dependent. On an open cell, let $`\sigma_i`$ be one for positive gap and zero otherwise. The slope **of the gap** is $`g_i=a_i+\sum_{h\lt i} b_{ih}\sigma_h g_h`$. A gap identically zero on the cell contributes no derivative.

For any full-dimensional support the rows span dimension $d$. Indeed, in a common annihilating direction all $`z_i`$ are constant through translation, so the output is affine on the entire line. Its slopes at the two ends give width zero. This proves the lower bound under arbitrary redesign, even with biases. A finite absolute error bound on the entire real price space gives the same count by dividing the output on rays by scale and passing to the limit, which deletes all biases. Ties in this note are for exact supports, including that homogeneous limit.

One common nonsingular change of coordinates on vertices transforms **all** rows and slopes together by substitution on prices. A translation adds only a free linear output. The minimum support count in the corresponding raw dictionary is unchanged. There is a direct problem with trying this on the earlier Cauchy example. For any fixed input axis $i$ its exposed vertices include both $`e_{z_j}`$ and $`e_{z_j}+(i+j)^{-1}e_{x_i}`$ for every $j$. Make just summand $j$ positive and take either no positive $x$ price or only price $i$ positive. For two distinct $j$ the two differences are unequal positive multiples on one line. Parallel nonzero differences of binary vectors can differ only by sign, by looking at a nonzero coordinate. Thus any affine map sending all those vertices to binary vectors kills the $x$ axes. This argument only tests vertexwise conversion. A projection that hides some images in the interior is a different operation.

## A binary matrix over the reals

Choose an $`r\times m`$ zero-one matrix $A$ and append the convention $`A_0=0`$ for its initial row. We need

```math
 \begin{aligned}
 &\#\{i:(A^\top v)_i\ne0\}\gt m/8 &&(0\ne v\in\mathbb R^r),\\[0pt]
 &\#\{i:A_{ji}=1,\ A_{j-1,i}=0\}\gt m/8 &&(1\le j\le r).
 \end{aligned} \qquad (1)
```

We can also impose Hamming distance at most $`3m/4`$ between any two rows including row zero. Here and below the choice of matrix is existential and fixed once for the entire price space.

Take independent fair entries. Put $`t=\lfloor m/8\rfloor`$. Failure of the first property leaves a submatrix on $`m-t`$ columns with dependent rows over the reals. For fixed columns, after $j$ rows the span contains at most $`2^j`$ binary points by projection onto pivot coordinates. Summing the dependence probabilities over rows gives less than $`2^{r-(m-t)}`$. The number of choices of columns satisfies

```math
 \binom mt \le (em/t)^t\le(8e)^{m/8}\lt 2^{5m/8}.
```

Here $`t\ge1`$ and $`s\log(em/s)`$ increases up to $m$. Since $`r\le m/16`$, the combined failure probability is less than $`2^{-3m/16}`$. The first row already has the required transitions. For each later row the transition count $X$ is binomial with parameters $m$ and $`1/4`$. Its lower tail is bounded by $`2^{m/8}\mathbb E 2^{-X}=(2^{1/8}7/8)^m`$. Each pairwise distance $Y$ is binomial with success probability $`1/2`$, so $`\Pr(Y\gt 3m/4)\le (3/2)^m 2^{-3m/4}`$. Both bounds decay exponentially, enough to union over all pairs.

## Support and exact tie behavior

Take $m$ independent vertices priced by $x$ and a clique of $r$ vertices priced by $y$. Join clique vertex $j$ to independent vertex $i$ exactly for $`A_{ji}=1`$. The hull of stable-set indicators contains the origin and all units. Every vertex is binary in these very coordinates. For all prices form

```math
 t_i=[x_i]_+,\qquad B_0=\sum_i t_i,\qquad
 B_j=y_j+\sum_i (1-A_{ji})t_i.
```

A stable set uses no clique vertex or exactly one. In each case it can include precisely the available independent vertices of positive price, plus any available ones of zero price. Thus the support is $`\max_{0\le j\le r} B_j`$. All maximizing cases contribute, with all those zero-price choices. Their convex hull is the entire exposed face. This is the elementary split-graph specialization of chordal stable-set optimization. The [Frank rule in the earlier comparison](https://github.com/amcnamara/research-complexity/blob/5d05c21279c8f12e482f4054f6b169ffebb8042c/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/prior.md) processes the independent vertices first.

Start with $`H_0=B_0`$ and put

```math
 q_j=[H_{j-1}-B_j]_+,\qquad H_j=B_j+q_j .
```

Then $`H_j=\max(H_{j-1},B_j)`$. There are $`m+r=d`$ physical maxima, meeting the dimension lower bound. This fixed graph has at most $`r+1`$ successive maximum layers, $`O(mr)`$ affine incidences and coefficients in $`\{0,1,-1\}`$ in the gap recurrence and output. There is no random choice at evaluation. The matrix need not be uniform in $d$. For integer prices of absolute value at most $U$ the scores have magnitude at most $`(m+1)U`$ and gaps at most twice that. No bound on price precision is needed for the real identity.

Use the open cell

```math
 x_i\gt0,\qquad y_j\lt A_j x\quad\text{for every }i,j .
```

Here $`H_j=B_0`$ throughout, with all maxima strictly active. At the common closure price $`u=(\mathbf 1,A\mathbf 1)`$ the $r$ comparisons for $`q_j`$ all tie. On this cell their gap slopes are $`g_j=(A_j,-e_j)`$. They are independent by the clique coordinates. At a relative interior point of the wall $`y_j=A_jx`$ with all other inequalities strict, only option $j$ ties the baseline. Crossing changes the output gradient between their two distinct indicators. Such wall points exist arbitrarily near $u$.

Set $`y_0=q_0=0`$. The normalized gap of comparison $j$ is

```math
 y_{j-1}-y_j + (A_j-A_{j-1})t+q_{j-1}.                         \qquad (2)
```

Its raw row is purely on clique coordinates, while the first $m$ raw rows are the independent-coordinate units. Thus a combination with coefficients $`v\ne0`$ requires a separate unit for every nonzero entry of $`A^\top v`$. This proves the promised simultaneous bound by (1).

In the full active path sum from $`t_i`$ to gap $j$ the contributions through earlier comparisons telescope to $`A_{ji}`$. In the expansion stopped at earlier selected comparisons, only $`A_{ji}-A_{j-1,i}`$ remains. At the transitions in (1) **both sums equal one**. Also the coefficient from any $`q_j`$ to the output is one on this cell. The coefficient from $`t_i`$ to the output is $`(1-A_{ri})+A_{ri}=1`$. No count here comes from bare reachability. In particular some one physical independent-coordinate maximum serves more than $`r/8`$ selected destinations.

## Adverse cases and the first gap

* Equal consecutive neighborhoods make the difference of the corresponding slopes a single raw row. Large individual supports or many possible ties would miss this cancellation. Even with (1), a transition from one to zero gives a nonzero stopped coefficient and a **zero** full one. This is why we counted the same positive transitions twice as a test, then charged each pair once.
* Reversing the comparison to $`[B_j-H_{j-1}]_+`$ and adding it to $`H_{j-1}`$ instead preserves the cost and every scalar tie. Those chosen gaps are then negative on this cell. Activity of the destinations is a property of the displayed realization.
* The [stronger list question](https://github.com/amcnamara/research-complexity/blob/4912abeb9d7a7895ca7728534c7d49556113ffff/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/execution.md) survives. In the displayed graph, any strict gap on any cell is either an independent-coordinate unit or a comparison between two cases. Its support lies in their neighborhood symmetric difference and at most two clique coordinates. A fixed list of $`m+\binom{r+1}{2}`$ coordinate spaces of dimension at most $`3m/4+2`$ therefore covers **every individual** gap direction. For example, allowing spaces of dimension $`\lfloor 4d/5\rfloor`$ defeats any avoidance claim of this kind for this graph at large $d$. Binary coordinates alone leave shared ancestors cheap. A use of the correlation geometry that excludes this control needs an additional hypothesis.
