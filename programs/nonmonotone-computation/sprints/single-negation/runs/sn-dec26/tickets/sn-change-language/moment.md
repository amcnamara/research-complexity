# Hitting a spread family of partial words

Use the [construction parameters](construction.md#model-and-parameters). Write $`\lambda=q^{3/2}`$. A record is a set of labels from different groups. A random negative is $`Y_p`$ for independent uniform coefficients of a polynomial $p$ of degree less than $d$. Its evaluations on any $d$ distinct points are independent uniform values, by interpolation. In particular, a record of size $a$ at most $d$ is contained with probability $`q^{-a}`$.

**Conditional estimate.** Fix a record $C$ of size at most $r$ and condition on its containment in $`Y_p`$. Let $`\mu`$ be any law on nonempty records $T$ using groups outside $C$, of size at most $r$. Assume the spread bounds

```math
 \Pr_{T\sim\mu}[E\subseteq T]\le \lambda^{-|E|}
 \qquad\text{for every label set } E. \qquad (1)
```

Then the conditional probability that $`Y_p`$ contains no member of the support of $`\mu`$ is at most $`q^{-8r}`$. This estimate is used in [closing families of records](separator.md). Values at different points can be independent even though two different requested values **at the same point** are mutually exclusive.

## Exact duplicates and common points

Set $`W_T=q^{|T|}{\bf1}_{T\subseteq Y_p}`$ and $`X=\sum_T\mu(T)W_T`$. The miss event is $X=0$. Expand $`\mathbb E(X-1)^{2h}`$ using $2h$ independent draws of $T$ from $`\mu`$. For each fixed tuple, its evaluations and the core use at most $`(2h+1)r=d`$ points, so the conditional law on the fresh points is a product law. If a term uses no common point with any other term, its centered factor is independent of all the other factors and has mean zero.

For a tuple put

```math
 \Delta=\sum_j |T_j|-\left|\bigcup_j T_j\right|.
```

This counts duplicate **labels**, including their values. For any subset of indices the expectation of the product of the corresponding $W$ variables is zero if they conflict at a point. Otherwise it equals $q$ to the duplicate count in that subtuple, by independence at distinct points. Deleting indices cannot increase the duplicate count. Expanding the centered product therefore gives

```math
 \left|\mathbb E\prod_{j=1}^{2h}(W_{T_j}-1)\right|\le 2^{2h}q^\Delta. \qquad (2)
```

## One draw after a fixed history

In any order read the previous labels as a set $S$. Let $I$ be its underlying points, with $`m_i`$ distinct previous values at point $i$. Both $`|I|`$ and $`\sum_i m_i`$ are at most $2hr$. A new draw touches the past if it uses any point of $I$. Its contribution to the duplicate weight is $`q^{|T\cap S|}`$. For every label on $I$, assign weight $q$ if already in $S$ and one otherwise.

If $T$ touches the past, the product of the weights of its labels on $I$ is bounded by the sum of the corresponding products over **nonempty** subsets of those labels. If there is no touch that sum is zero. Apply (1) term by term. Since a record uses at most one label at a point, the result is bounded by

```math
\begin{aligned}
 \mathbb E_{\mu}\big[{\bf1}_{\mathrm{touch}}q^{|T\cap S|}\big]
 &\le \prod_{i\in I}\left(1+\frac{qm_i+q-m_i}{\lambda}\right)-1\\[0pt]
 &\le \exp(4hr/\sqrt q)-1
 \le 1600 q^{-1/10}=:\delta .
\end{aligned} \qquad (3)
```

The product may include choices from the same group, adding only nonnegative terms. The last step uses $`4hr/\sqrt q\le800q^{-1/10}\le1`$ and $`e^x-1\le2x`$ on the unit interval. Without the touch condition the bound is $`1+\delta\le2`$. Summing the actual numbers $`m_i`$ avoids paying the maximum number of old values at every point.

## Two orders suffice

For a tuple with no isolated index, each of the $2h$ indices touches a preceding term in the given order **or** in the reverse order. Thus at least $h$ indices touch the past in one of those two orders. This replaces a sum over all orderings in the [earlier joint estimate](https://github.com/amcnamara/research-complexity/blob/ced355db59f0d970b2753fd2e0915f477cdeb8a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/moment.md#the-even-moment). The duplicate exponent is order independent in (2). In either order its weight factors into the successive contributions in (3).

Sum over the two orders and at most $`2^{2h}`$ choices of $h$ required touches. For each fixed schedule integrate backwards from the last draw, using (3) on the scheduled steps and the bound two on the others. This does not condition on future touches. Together with (2) this yields

```math
 \Pr[X=0]\le \mathbb E(X-1)^{2h}
 \le 2^{2h}\cdot 2\cdot 2^{2h}\delta^h 2^h
 =2(32\delta)^h
 \le 2q^{-h/20}\le q^{-8r}.
```

Here $`32\cdot1600\le q^{1/20}`$ and $h=200r$. The proof needed bounded independence only for a single tuple and its core.
