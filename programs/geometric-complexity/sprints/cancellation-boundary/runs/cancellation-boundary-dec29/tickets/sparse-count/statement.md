# A question about affine objectives on a fixed polyhedron

Let $t,m\ge2$ be integers. Write $K=tm$, $L=6(K+1)$ and $r=3(K+1)$. For a real array $`z\in\mathbb R^{t\times m}`$ define

```math
 f(z)=\max_{\substack{i\in[t]\\ S\subseteq[m]}}
       \left(L|S|^2-\sum_{j\in S}z_{ij}\right).
```

For every list of bijections $`a_i\colon[m]\to[m]`$, one per row, take the closed box in the maximum norm of radius $r$ about the center with entries $`c_{ij}=L(2a_i(j)-1)`$.

Let $V$ be one fixed nonempty real polyhedron of any finite dimension given by $b$ weak linear inequalities and any number of linear equations. Let $\alpha$ and $\beta$ be fixed affine maps with scalar and array values, respectively. Assume

```math
 H(z)=\max_{y\in V}\big(\alpha(y)+\langle z,\beta(y)\rangle\big)
```

is finite on all the boxes. For each box $D$ separately, suppose there exists a finite convex function $`g_D`$ on an open convex neighborhood of $D$ such that

```math
 \big|H(z)-g_D(z)-f(z)\big|\le 1
 \qquad\text{for every } z\in\{c\}\cup\partial D .
```

Must the inequality below hold, with $\varphi=(1+\sqrt5)/2$ and the convention $\binom bK=0$ for $`b\lt K`$?

```math
 (m!)^t\le 2\varphi^{b+1}\binom bK .
```
