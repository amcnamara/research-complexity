# Spread families under polynomial evaluations

Use the parameters and field points of the [explicit construction](explicit.md). Give a uniformly random polynomial of degree less than $d$ independent uniform coefficients, including zero. Its values on **any** list of at most $d$ distinct points are independent and uniform, by interpolation and equal fiber sizes. We never need independence on larger lists.

A record consists of vertices from distinct classes and marker labels $`(i,v)`$ from distinct positions. Its size is the total number of these atoms. Its points are the vertices and the marker positions, omitting marker values. Say the record hits on a negative test if its vertices have pairwise distinct colors and all its specified marker values agree with the polynomial there. In this estimate and the separator proof, $s,t$ are local weights, independent of the source gate count. Define

```math
 s=q^{1/8},\qquad t=q^{9/8},\qquad
 w(T)=s^{a(T)}t^{b(T)}
```

for a record $T$ of $`a(T)`$ vertices and $`b(T)`$ marker labels.

**Lemma.** Fix a core $C$ of size at most $r$ and fix evaluations on its points making it hit. Let $`\mu`$ be a probability law on nonempty extensions $T$ disjoint from the core points, with $`C\cup T`$ legal of size at most $r$. Suppose

```math
 \Pr_{T\sim\mu}[E\subseteq T]\le 1/w(E)
 \quad\text{for every record } E. \qquad (1)
```

Conditionally on those fixed evaluations, the probability that **none** of the extensions in the support hits jointly with the core is at most $`q^{-12r}`$.

## Centering and overlaps

For a fixed $T$ let $`p_T`$ be the conditional chance of a joint hit. Every color has mass at most $`2/(k-1)`$ under one fresh evaluation. At most $r$ vertices are involved. The union bound for collisions involving a fresh vertex therefore gives, for large $q$,

```math
 p_T\ge (1-2r^2/(k-1))q^{-b(T)}\ge q^{-b(T)}/2.
```

Let $`W_T`$ be the indicator of joint hit divided by $`p_T`$, and $`X=\sum_T\mu(T)W_T`$. On the event of interest $X=0$. Expand $`\mathbb E(X-1)^{2h}`$ by taking $2h$ independent records from $`\mu`$ and then taking the conditional expectation of their product of centered variables $`W_T-1`$. Throughout one tuple, the core and all records use at most $`(2h+1)r=d`$ points.

Join two record indices if they use a common **point**. If any index is isolated, its centered factor is independent of the others and has mean zero. For any remaining tuple put $D$ equal to the total number of marker labels in it with multiplicity minus the number of distinct **labels**, including values. Then

```math
 \left|\mathbb E\prod_{j=1}^{2h}(W_{T_j}-1)\right|
 \le 3^{2h}q^D. \qquad (2)
```

Indeed, for any subset of indices the expectation of the product of the corresponding $W$ factors vanishes if marker values conflict. Otherwise the probability all their marker specifications hold is $q$ to the negative of the distinct label count for that subset. Dropping all color requirements and using the bound on $`p_T`$ leaves a factor two per index and a factor $q$ per duplicate. Deleting indices cannot increase the duplicate count. Sum over subsets to get (2). In particular a different value at a previously used position can create dependence but does not by itself earn a power of $q$.

## Weighted cost of touching earlier points

Read a tuple in any fixed order. The duplicate weight $`q^D`$ factors into $`q^{j(T)}`$ at each step, where $`j(T)`$ counts exact marker labels seen earlier in that order. For any fixed history write $H$ for its set of points and $`m=|H|`$ with $`m\le 2hr`$. At a previous vertex point, weight selecting that vertex by one. At a previous marker point weight selecting an old value by $q$ and any other value by one. Denote these weights by $`\lambda_e`$ for atoms $e$ on old points.

For a new draw $T$ meeting $H$, the product of its chosen weights on those points is $`q^{j(T)}`$. It is bounded by the sum over **nonempty** subsets of its atoms on old points of the corresponding products, since the whole subset is included. If $T$ misses $H$, the sum is zero. Taking expectation and applying (1) to each subset gives

```math
\begin{aligned}
 \mathbb E_\mu[{\bf1}_{T\text{ touches } H}q^{j(T)}]
 &\le \prod_{x\in H}
  \left(1+\sum_{e\text{ at }x}\frac{\lambda_e}{w(\{e\})}\right)-1\\[0pt]
 &\le (1+(2h+1)q^{-1/8})^{2hr}-1
 \le q^{-1/10}.
\end{aligned} \qquad (3)
```

The first product can include illegal records, adding nonnegative quantities. Each old marker point has at most $2h$ previously used values and at most $q$ other possible values. This explains the $`2h+1`$ in (3). The last inequality follows from $`2hr(2h+1)=O(q^{3/1000})`$. Without a touch requirement the bound is at most $`1+q^{-1/10}\le2`$.

## The even moment

A graph of $2h$ indices without isolates has at most $h$ components. List each component along a rooted spanning tree, parents first. At least $h$ steps must touch earlier points in this order. Sum over all $`(2h)!`$ possible orders and all choices of $h$ required steps, ignoring all other constraints. For each fixed schedule the records remain independent draws before imposing the touches, and $D$ is order independent. Apply (3) conditionally at each step, or integrate backwards from the last step. Equations (2) and (3) give

```math
 \Pr[X=0]\le \mathbb E(X-1)^{2h}
 \le 3^{2h}(2h)!\,2^{2h}\,2^h q^{-h/10}
 \le q^{-h/12}\le q^{-12r}.
```

Indeed the combined prefactor is at most $`(72(2h)^2)^h`$, eventually at most $`q^{h/60}`$. This proves the lemma. The proof is uniform in the fixed core values. It also applies conditioned only on the core hitting, by averaging.
