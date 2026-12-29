# Three controlled products force a large polynomial span

**WIDTH · sharing · conditional on Euclidean tensor prices.** The issue in [the earlier correction-space test](https://github.com/amcnamara/research-complexity/blob/23493536070715d0beb0037c4f36c840e972812e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-permutation-library/feedback.md) was that a small rank correction could use completely different spaces at every permutation. Here we let it do that. We keep one permutation fixed across $k$ copies of a linear map. On distinct tuples the copies give multiplication in the symmetric group. Three multiplications exchange two group labels. This makes the cost of carrying the labels visible even when the correction spaces depend arbitrarily on the labels.

## External premise

I use **EXTERNAL-PREPRINT · Euclidean prices**, OpenAI, [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/blob/92b516ef8e2abf66c3db7aa31438d3010bc7956f/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf), 24 November 2026, Theorem 1.1, pages 1–2, including the planar mean width formula. The following is the part used here, with logarithms to base two.

Place the factors of a tensor over any field at finitely many points of the plane and group the factors at each point. On a set $S$ of sites of positive diameter there is a spectral point $`\Phi_S`$ with price

```math
 \mathcal P(T)=\delta(S)\log_2\Phi_S(T),
```

where $`\delta(S)`$ is half the convex hull perimeter, or the length for a segment. It is compatible under adjoining trivial factors at unused sites. The value $`\Phi_S`$ is multiplicative on tensor products, additive on direct sums and nonincreasing under local linear maps. A label shared among the sites of $S$ with $a$ possible values is the diagonal tensor $`\sum_{i=1}^a\bigotimes_{v\in S} e_i^{(v)}`$. It has price $`\delta(S)\log_2 a`$. A wire means such a tensor at two sites.

Thus we can add prices of independent wire supplies and then contract at any site for free, including where several factors meet. Price is unchanged under invertible local reindexing. The value of an ordinary sum of tensors at fixed sites is at most the sum of their values, since a direct sum restricts to that sum by locally folding the summands together. In particular a sum of at most $`2^k`$ tensors of price at most $B$ costs at most $`B+\delta(S)k`$. The zero tensor has value zero. The same rules in the planar case are stated in [The logarithmic exponent of finite Fourier transforms](https://github.com/openai/math/blob/92b516ef8e2abf66c3db7aa31438d3010bc7956f/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/paper.pdf), Theorem 2.1 and equation (2.2). We only need the first cited result. We use the binary field directly, with no limiting argument. I have not independently verified that external theorem.

## Statement for a family of matrices

Let $`L=\log_2 k`$ and $G$ be the symmetric group on $k$ letters. Use $`g h`$ for composition with $h$ applied first and $`P_g e_i=e_{g(i)}`$. Let $b$ be a positive integer, $`n=bk`$, and assume $`\log_2 n\le 2L`$. Matrices are indexed by a time in $`[b]`$ and a position in $`[k]`$. For each $`g\in G`$ suppose

```math
 T_g=N_g+F_g,\qquad
 T_g\ \text{block lower triangular with every diagonal block }P_g,
 \qquad \mathop{\mathrm{rank}} F_g\le r,\qquad 1\le r\le 2^{-1024}n.
 \qquad (1)
```

No relation between the strictly lower blocks is required. The column and row spaces of $`F_g`$ are completely unrestricted. Write $M$ for the dimension of the space of scalar functions of $g$ spanned by the constant one and all products of at most $k$ entries of $`N_g`$, with repetitions allowed. For all sufficiently large $k$, under the external premise,

```math
 \boxed{\ \log_2 M\ \ge\ k\sqrt L/12\ }.
 \qquad (2)
```

In particular the estimate can be used when $`N_g`$ has low polynomial degree in shared parameters. The proof uses the same $`N_g`$ and $`F_g`$ on every copy at $g$.

## Supplying a controlled map

Put $`z=8/\sqrt L`$, with $k$ large enough that $`z\le1`$. The control sites are $`A=(0,0)`$ and $`B=(1,0)`$, and the data sites are $`C=(0,z)`$ and $`D=(1,z)`$. Represent a matrix $Q$ by $`\sum_{i,j} Q_{ji}\,e_i^{C}\otimes e_j^{D}`$, so that the input label is at $C$. Consider the tensor

```math
 \mathcal T=\sum_{g\in G}e_g^A\otimes e_g^B\otimes
              (T_g^{\otimes k})^{C,D}.
```

Write $`a=\log_2(k!)`$. I claim that

```math
 \mathcal P(\mathcal T)
 \ \le\ a+k\log_2 n+z\log_2 M+(1+z)k .
 \qquad (3)
```

Expand the $k$ factors using (1), one summand per subset of correction positions. Fix such a subset of size $u$. The following supplies realize the whole summand, with the sum over permutations included.

1. Share $g$ once among $`A,B`$ and the two points $`U=(1/4,0)`$ and $`V=(3/4,0)`$. This costs $a$, since the four points lie on one segment. Keep the two end labels.
2. For the $`k-u`$ ordinary positions let $`f_1,\ldots,f_M`$ be a basis for the space in the statement. There exist fixed matrices $`Q_j`$ with $`N_g^{\otimes(k-u)}=\sum_j f_j(g)Q_j`$ by expanding every entry. Share a label $j$ from $A$ to $C$ at price $`z\log_2 M`$ and a label of dimension $`n^{k-u}`$ from $C$ to $D$ at price $`(k-u)\log_2 n`$. At $A$ retain $`e_g`$ and weight the term by $`f_j(g)`$. At $C$ turn the two incident labels $`j,v`$ into $`\sum_i (Q_j)_{vi}e_i`$, retaining $v$ at $D$. This supplies exactly those positions. The empty power is the scalar one.
3. For each correction position use an $n$-valued label between $`C,U`$, an $r$-valued one between $`U,V`$, and an $n$-valued one between $`V,D`$. Factor $`F_g=Y_g X_g`$ through $r$ dimensions, padding if needed. At $U$ apply the coefficient $`(X_g)_{h i}`$ to the local labels $`g,h,i`$, and at $V$ apply $`(Y_g)_{j h}`$ to $`g,j,h`$. Sum out $h$, retaining $`i,j`$ at $`C,D`$. For several positions at once a single local linear functional on basis labels uses the product of the corresponding coefficients. No separate copy of $g$ is needed.

The wires for one correction cost at most

```math
 \begin{aligned}
 2\sqrt{1/16+z^2}\,\log_2 n+\tfrac12\log_2 r
 &\le \log_2 n+4z^2\log_2 n-\tfrac12\log_2(n/r)\\[0pt]
 &\le \log_2 n+512-512=\log_2 n .
 \end{aligned}
```

Here $`\sqrt{1/16+z^2}\le1/4+2z^2`$. The bound is independent of $u$. After the local contractions only the rectangle corners remain, with $`\delta=1+z`$. Summing the $`2^k`$ terms in value gives (3). The same construction gives (3) in any translation or reflection of the rectangle.

## Restricting the tensor to multiplication

At $C$ and $D$, restrict the $k$ position labels to be pairwise distinct. Each resulting tuple is the list of values of a permutation $h$. Also keep only time tuples in a common largest class $`\mathcal B\subseteq[b]^k`$ of fixed coordinate sum. Its size $`B_0`$ obeys

```math
 B_0\ge b^k/(kb),\qquad \log_2 B_0\ge k\log_2 b-\log_2 n.
```

Indeed there are at most $`kb`$ sums. In a nonzero term no time decreases from input to output because $`T_g`$ is block lower triangular. Equality of the two sums forces equality in each coordinate. We retain every tuple in that class and use **only** the diagonal blocks. After regrouping labels, the restriction is the product of one independent wire of dimension $`B_0`$ from $C$ to $D$ with

```math
 \sum_{g,h\in G} e_g^A\otimes e_g^B\otimes e_h^C\otimes e_{g h}^D .
 \qquad (4)
```

In particular the wire can be left uncontracted while using the group factors at the same sites.

## Exchanging two group labels

Use three rectangles in sequence, with horizontal coordinates $`0,1,2,3`$ and heights $`0,z`$. Take the bottom track as control in the first and third rectangles, and the top track in the middle rectangle. At a common corner contract the group output of one with the group input of the next by equality. Retain the time wires of all three rectangles. By reindexing legs of (4) implement the following maps, writing the bottom track first.

```math
 (g,h)\ \longmapsto\ (g,gh)
 \longmapsto\ (g^{-1}(gh),gh)=(h,gh)
 \longmapsto\ (h,(gh)h^{-1})=(h,g).
```

For clarity, the middle rectangle uses control $v$ above and target $u$ below. Relabel the control by inversion at both ends and invert the target output. This sends $u$ to $`(v^{-1}u)^{-1}=u^{-1}v`$. The last rectangle inverts the target input and output, giving $`v\mapsto (h v^{-1})^{-1}=v h^{-1}`$. The order is valid for a noncommutative group. Each pair of inputs has exactly one chain of middle labels, so there is no cancellation in the binary field.

The result is the product of two independent wires of dimension $`k!`$ between opposite corners of the long rectangle and three independent horizontal wires of dimension $`B_0`$ of length one. The two long wires have length $`\sqrt{9+z^2}`$. By compatibility, multiplicativity and local monotonicity applied to the three bounds (3),

```math
 2\sqrt{9+z^2}\,a+3\log_2 B_0
 \ \le\ 3\left(a+k\log_2 n+z\log_2 M+(1+z)k\right).
```

Use the time class estimate and $`\log_2 n=L+\log_2 b`$ to obtain

```math
 2(\sqrt{9+z^2}-3)a
 \ \le\ 3(k L-a)+3(1+z)k+3\log_2 n+3 z\log_2 M .
 \qquad (5)
```

Integration of the increasing function $`\log_2 x`$ gives $`a\ge k(L-2)`$. The left side of (5) is $`2z^2a/(\sqrt{9+z^2}+3)\ge 17 k`$ for $`L\ge64`$. The first three terms on the right sum to at most $`15k`$ since $`\log_2 n\le2L\le k`$. Hence $`3z\log_2 M\ge2k`$, giving (2).
