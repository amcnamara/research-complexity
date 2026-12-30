# A bound that survives identification at one price

**Author claim.** Let $`A\subseteq\{0,1\}^n`$ be nonempty and let $p(x)$ consist of all singles and unordered pair products. Put $`P(A)=\mathrm{conv}\{p(x):x\in A\}`$. Fix one exact signed affine and binary maximum circuit for $`h_{P(A)}`$ on all real prices, allowing arbitrary sharing, depth and coefficients. Choose any price after fixing the circuit. If $L$ vertices win and $k$ **physical** maxima have equal slots there, then, uniformly in $n$ and $A$, as $`\ell=\log_2 L`$ grows,

```math
k=\Omega\!\left(\frac{\ell^2\log\ell}{(\log\log\ell)^2}\right).
```

The estimate applies in particular to **every single face** of the full correlation polytope. At the whole cube the prior prefix count is stronger. The point is that the estimate also applies when only the number of remaining words is known and the ambient dimension can be arbitrarily large. It gives no license to add charges from different prices.

## Which gates actually remain

At price $w$, let $W$ be the winning words. Every word gives a vertex by the single coordinates. The one-sided directional derivative of the output in direction $u$ equals $`h_{P(W)}(u)`$. Indeed the finite list of losing scores has positive gaps at $w$, so for each fixed $u$ a sufficiently small positive perturbation retains only winners. If all words win no gap is needed.

Take the directional derivative at **each original gate once**. An affine gate keeps its linear part, a strict maximum selects the strictly winning slot, and a tied maximum compares the derivatives of both slots. A single derivative circuit now works for all $u$ with at most $k$ maxima. This argument also works when the original circuit has fixed bounded absolute error on all real prices **after** passing to the exact recession circuit by positive scaling and dropping biases. In that case count ties in the recession circuit. No conclusion is implied about ties in the unscaled approximant or on a finite grid.

In any scalar graph with at most $k$ unfrozen maxima the gradients on open affine pieces lie in an affine subspace of dimension at most $k$. To see this, write a maximum of $a,b$ as $`a+\max(0,b-a)`$ and collect affine wires. For some fixed row vectors $`c_i`$, constants $`d_i`$ and real coefficients one gets

```math
H_i=\max\!\left(0,c_i u+d_i+\sum_{j\lt i}\lambda_{ij}H_j\right),
\qquad f=c_0u+d_0+\sum_i\mu_iH_i .
```

On every open branch the gradient belongs to $`c_0+\mathrm{span}\{c_i:i\ge1\}`$, by substitution. Identically equal slots on an open piece give the same gradient. Every vertex of a finite polytope wins on an open set containing an open branch. Consequently $`\dim P(W)\le k`$.

The same dimension argument applies to the union of attainable vertex gradients across prices whenever all comparisons **outside one set of** $k$ gates can be frozen to the same slots on the relevant open branches. The rank estimate below then applies to their union. Computing the entire support of that union with $k$ maxima would require a further implication. We have that implication for a single tied face from the directional derivative.

**Failure test.** At zero, choosing the first slot independently in both maxima of $`\max(t,0)-\max(0,t)`$ gives a formal slope one. The scalar is zero everywhere. Such a choice is infeasible on any open interval. The argument uses jointly attainable gradients, even when all the gates tie.

## What dimension alone gives

With $`k=r(r+1)/2+t`$ and $`0\le t\le r`$, dimension at most $k$ implies

```math
|W|\le 2^r+f(t),\qquad f(0)=0,\qquad f(t)=2^{t-1}\quad(t\ge1).
```

This is a **prior implication** of the finite-grid Hilbert minimum in [Golovnev, Guo, Hatami, Nagargoje and Yan, Theorem 4.5](https://arxiv.org/pdf/2405.10277v1#page=22) and its Boolean special case. Over the reals, rank of the degree-at-most-two evaluation table is $`1+\dim P(W)`$. In the lexicographically initial segment the first $`2^r`$ words cost $`1+r+\binom r2`$ such monomials. In the next block count the new leading bit and its products with the low bits. The first $`2^{t-1}`$ words there cost exactly $t$ more when $t$ is positive, and one more word increases the rank. Cap by $`2^n`$ if needed.

Here is a direct argument that also supplies the structure used below. Order the squarefree monomials by degree and then lexicographically on their incidence vectors. Greedily retain independent evaluation columns on $W$. The retained supports form a family $`\mathcal B`$ of size $L$ because the point indicators are polynomials on the cube. This family is downward closed. If a column is a combination of earlier ones, multiply by a missing variable and reduce squares. Each resulting monomial still precedes the enlarged support, either by degree or by the same lexicographic comparison. Iterate to exclude all supersets.

Use the retained singles and pairs as vertices and edges of a graph, with counts $v,e$. Then $`v+e=\dim P(W)\le k`$ and every retained support is a clique, including the empty set. For completeness, any graph of vertex-plus-edge cost at most $k$ has at most $`F(k)=2^r+f(t)`$ cliques. Induct on the budget. At most $r$ vertices suffice for the easy case, including $k=0$. Otherwise a minimum degree $a$ is at most $r-1$, since minimum degree $r$ on at least $r+1$ vertices would cost at least $`(r+1)(r+2)/2`$. Removing that vertex loses at most $`2^a`$ cliques and saves $a+1$.

* If $`t\ge a+1`$, then $`f(t)-f(t-a-1)\ge 2^a`$.
* If $`t\le a`$, the smaller budget is $`(r-1)r/2+t'`$ with $`t'=r+t-a-1\le r-1`$. For $a=r-1$ the difference is $`2^{r-1}`$ because $t'=t$. For $`a\le r-2`$ it is at least $`2^{r-1}-2^{r-2}\ge 2^a`$.

This proves the dimension estimate without an external premise. It is sharp at the level of rank. Take all cliques of a complete graph on $r$ vertices, adjoining for $`t\gt 0`$ one more vertex with $t-1$ neighbors. Use their incidence words. The monomials indexed by cliques have triangular evaluation with unit diagonal under inclusion and all nonclique columns vanish. This example concerns rank only.

## Extra cost from short projections

Let $s$ be the largest size of a retained support. All submonomials on such a support are independent on $W$. The projected words must therefore include **all** $`2^s`$ patterns. Projecting the corresponding singles and pairs gives $`C_s`$. Substitute zero prices elsewhere into the derivative circuit. This yields a scalar circuit with at most $k$ physical maxima, including at ties, for all directions on $`C_s`$.

For clarity we use only the ternary count from the [ordered-prefix argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`. Write $`a=\lfloor s/2\rfloor`$ selectors $y$ and $m=s-a$ payload bits $x$. Give selector $i$ a permutation with positions $`b_i(j)`$. Up to an additive constant the following is a score on $`C_s`$.

```math
\left(\sum_j x_j\right)^2-\sum_{i,j}(2b_i(j)-1)y_i x_j
-(m^2+1)\left(\sum_i y_i-1\right)^2 .
```

For $`a\gt 0`$ the winners have one selector and precisely a prefix of its order. Other selector counts give strictly negative scores, and the least sum of $h$ distinct positive odd integers is $`h^2`$. The face recovers all orders. Two prices with the same ternary record cannot expose different faces. Along the segment and slightly past both endpoints the record is unchanged, since after fixing branches all tests are affine with common strict signs or equality at both ends. The support is affine there. Each vertex deficit is nonnegative affine and vanishing at one interior point forces it to vanish throughout. Hence

```math
3^k\ge (m!)^a,\qquad s=O\!\left(\sqrt{k/\log k}\right)
```

for growing $k$, using the last half of the factorial and splitting at $`s=k^{1/4}`$ if necessary. No fine binary record estimate is needed.

Now order the retained graph by repeatedly removing a vertex of minimum degree. Every remaining graph has a vertex of degree at most $`d=\lfloor\sqrt{2e}\rfloor`$, since minimum degree $h$ would require at least $h(h+1)/2$ edges. Each nonempty retained support has a first vertex followed by at most $s-1$ of its later neighbors. Thus

```math
L\le 1+v\sum_{j=0}^{s-1}\binom dj .
```

Use an empty sum for $s=0$. Enlarge $d$ to $`\lfloor\sqrt{2k}\rfloor`$ and the upper summation limit to $`S=\lceil C\sqrt{k/\log k}\rceil`$ with a sufficiently large absolute $C$. Eventually $S$ is below half this enlarged degree. The sum is at most $`(S+1)(\mathrm e\sqrt{2k}/S)^S`$. Since $`v\le k`$, this gives

```math
\ell=\log_2 L=O\!\left(\sqrt{k/\log k}\,\log\log k\right).
```

For inversion, $`k\ge\ell`$ by the binary piece bound, and $`k\ge\ell^3`$ already suffices. Otherwise $`\log k=\Theta(\log\ell)`$, giving the claim.

## A sharper bound when the winners contain a downset

Suppose a projection of the winning words onto some labels, possibly followed by fixed bit complements, **contains** a nonempty downward-closed family $`\mathcal H`$ of $H$ words. Then

```math
\log H=O\!\left(\sqrt{k/\log k}\right).
```

In particular one recovers $`k=\Omega(\ell^2\log\ell)`$ if $`H\ge L^c`$ for any fixed $`c\gt0`$. These coordinate changes preserve the test because singles and pairs after bit complements are affine combinations of the old coordinates. Pulling back a score only needs an extra linear output term for the translation. The family may contain other words. We do not need to compute support on $`\mathcal H`$ alone.

Identify words with subsets. Let $N_i$ be the number of $i$-sets in $`\mathcal H`$. For such a set $S$, use as selectors the labels $j$ outside $S$ with $`S\cup\{j\}\in\mathcal H`$. Let $b_i$ be the maximum number of selectors, or zero for an empty layer. Since all singleton words on its active labels occur together with the empty word, the number of active labels is at most $k$ by dimension. Hence $`b_i\le k`$ and $N_i=0$ for $`i\gt k`$.

For a maximizing $S$ use its $i$ labels as payload. **All** one-selector prefix winners for **every** choice of orders now occur. For each selector take its union with any subset of $S$, using downward closure. Other words have no larger score, by the same prefix inequality on the whole cube. The projected winners still determine the orders even with extra completions. The single derivative circuit must pass this test for any chosen $i$. Double counting extensions gives the second inequality below.

```math
(i!)^{b_i}\le 3^k,\qquad (i+1)N_{i+1}\le b_i N_i .
```

We are multiplying bounds on the growth of the family, **never adding costs of different tests**. For $`i\ge I=\lceil k^{1/4}\rceil`$ and large $k$, the last half of the factorial gives $`\log(i!)\ge c_0 i\log k`$ for an absolute $`c_0\gt0`$. Thus $`N_{i+1}\le(R/i)^2 N_i`$ with $`R=C\sqrt{k/\log k}`$ for an absolute $C$. The early layers cost at most $`k^I`$ each by the elementary extension bound. Beyond them, the product of the factors greater than one is bounded by

```math
\prod_{i=1}^{\lfloor R\rfloor}(R/i)^2
=\left(\frac{R^{\lfloor R\rfloor}}{\lfloor R\rfloor!}\right)^2\le \exp(2R).
```

So $`H\le (k+1)k^I\exp(2R)`$, as required.

**Why the earlier greedy basis is insufficient.** On seven bits take the 64 words of even parity. Their degree-ordered basis contains every set of size at most three. Indeed the sign characters of these sets are orthogonal on even parity, because a nonempty symmetric difference has size at most six and flipping one bit in it and one outside reverses its sign. Expanding the characters in monomials preserves their span by triangularity. For two payload bits the basis therefore allows all five other labels as extensions. Yet at a fixed assignment to the five selectors the parity of the payload is fixed. No complete prefix row is present on that split, even after bit flips. These words themselves occur as a projection of a tied face on nine labels by maximizing $`-(\sum_{i=1}^7 x_i-2z_1-4z_2)^2`$. This refutes the proposed use of that basis on that split. Deleting one original bit does give a full six-bit projection.

## What is still missing

The extra factor over a quadratic bound in $`\log L`$ uses both the number of degree-two columns and the cost of **one** shattered projection, without adding costs across projections. The [earlier shattering test](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/count.md#proof) at `31e6f84c55f6f7cfd5fabf987014f16ff606865a` used a rectangle budget and an ambient binomial sum. Here the number of later neighbors replaces the ambient number of labels. The ordered prefixes and the rank minimum are earlier work. The combination for the number of distinct tied gates is an author deduction with priority open.

For a stress test, all words of weight at most $s$ on $d$ bits have a full degree-two graph for $`s\ge2`$ and $`\sum_{j\le s}\binom dj`$ words. Their downward basis consists exactly of the subsets of size at most $s$. Thus the logarithmic loss in counting short cliques cannot simply be deleted from the binomial estimate. These words themselves form a downset, so the sharper proof uses their extensions. It also need not be a face of the full correlation hull. A useful stronger argument would charge several projections of a single family, with an explicit bound on shared work.

[Capacity.lean](Capacity.lean) proves the binomial estimate assuming the later-neighbor bound, clique property and width. [basis.py](basis.py) checks small evaluation families. The derivative, rank, shattering, prefix applications, downset improvement and asymptotic estimates are hand proofs.
