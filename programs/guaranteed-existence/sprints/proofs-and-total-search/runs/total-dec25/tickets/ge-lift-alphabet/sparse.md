# An odd matching instance with a one-sided pigeonhole obstruction

**Claim.** For all sufficiently large $h$ there is a connected simple graph $G$ of maximum degree six on an odd number of vertices. It contains an independent set $U$ of size $h$ whose entire neighborhood $V$ has size $h-1$. For [the prefix clauses](alphabet.md) on $G$ with arbitrary public incidence orders, the width $d$ there satisfies

```math
3h\le N=3|E(G)|\le 63h,\qquad d\ge 2^{-63}N \quad\text{over }\mathbb F_3 . \qquad (D)
```

The same degree proof works over any field of characteristic different from two. Every prefix and edge variable is independently assignable in the target. On a bipartite graph with imbalance one, imposing exact coverage on both sides lets us subtract the two sides' width-three sums to give an immediate refutation. We allow a hole to be filled from outside $U$ and make the simultaneous filling of vacancies subject to a parity condition.

## Two graphs from three permutations

Start from the three-permutation construction in [CubicMatching, §3.1](https://github.com/amcnamara/research-complexity/blob/5777f0b2b3c39b223da161056dcde780b5f837d1/preprints/CubicMatching.pdf). The boundary argument is recalled here. We also need connectivity and balanced cuts after contraction.

Choose three independent uniform bijections from $U$ to $h$ holes, delete a fixed hole and merge parallel edges. Call the resulting bipartite graph $B$ with remaining holes $V$. Retain the first matching as the anchors of its $h-1$ matched pigeons. Anchor the remaining pigeon at any surviving neighbor. Write $a(u)$ for the anchor. Make a multigraph $H$ on $V$ with one edge from $a(u)$ to $v$ for each $uv$ of $B$ with $`v\ne a(u)`$. Keep these edge identities. There are no loops. This contracts each pigeon into its anchor. At most two pigeons are anchored at any hole. Its degree in $H$ is at most five, since each anchored incidence contributes at most two edges and each other incidence contributes one.

Take $`\eta=2^{-48}`$ and $`s=\lfloor\eta h\rfloor`$. All three properties below hold jointly with probability tending to one.

* **Boundary in the simple graph.** For $`1\le t\le s`$ every set of $t$ pigeons has at least $t/2$ unique neighbors. Indeed if there were $r$ neighbors of which fewer than $t/2$ were unique, then $`2r-t/2\lt3t`$. All three original images lie in a common set of $`b=\lfloor 7t/4\rfloor`$ surviving holes and the deleted hole. By sampling without replacement the probability of any such failure at $t$ is at most

```math
\binom ht\binom{h-1}b\left(\frac{b+1}{h}\right)^{3t}
\le [27 e^3(t/h)^{1/4}]^t .
```

Here $`t\le b\le 7t/4`$ and $`b+1\le3t`$. The summands tend to zero individually and are bounded by $`2^{-t}`$. In particular there is no isolated pigeon.

* **Connectivity.** If $B$ is disconnected, choose a component missing the extra pigeon of the first matching. It consists of $t$ holes and their $t$ matched pigeons. The preimages of these holes under all three original permutations must be the same set. The probability of any such pair of sets is bounded in total by

```math
\sum_{t=1}^{h-1}\binom{h-1}t\binom ht^{-2}
\le\sum_{t=1}^{h-1}\binom ht^{-1}=O(1/h),
```

using $`\binom h2`$ for the interior lower bound. Thus $H$ is connected as well.

* **Balanced cuts.** In $H$ every shore $S$ between one third and two thirds of $V$ has at least $h/6000$ crossing edges, counting multiplicity. Otherwise set $`A=a^{-1}(S)`$. Its size $j$ is $`|S|`$ or $`|S|+1`$, hence between $h/4$ and $3h/4$ for large $h$. Before merging and deleting, the cut with shores specified by $A$ and $S$ crosses at most $`3h/6000+3\le h/1000`$ edges. For permutation $`\pi_i`$ its crossing count is $`|\pi_i(A)\mathbin{\triangle} S|`$. Thus both the second and third images are within Hamming distance $h/500$ of the first. There is no need to guess $S$. For each fixed $A$, conditional on the first image the other two are independent uniform subsets of size $j$. A ball has size at most $`L=(h+1)(500e)^{h/500}\le 2^{h/30}`$ eventually, by the binomial bound. Union over $A$ costs at most

```math
\sum_{h/4\le j\le 3h/4} L^2/\binom hj=o(1)
```

since $`\binom hj\ge 2^{\min(j,h-j)}`$. This implication holds for any choice of the last anchor, even one made after seeing all permutations.

Fix a successful graph. This is nonuniform existence. Selecting the first successful triple and anchor by exhaustive enumeration is finite. No efficient deterministic selection is used.

## Two separating functionals

For the weights use any field in which two is invertible. The assignments are bits. A normalized functional here is a linear map on all functions on a finite cube sending one to one. It is equivalently a list of field weights, possibly signed, with total one. It kills a family of subcubes if their indicators have value zero.

**Pigeonhole input.** On bits $`x_{uv}`$ of $B$ require each pigeon to select exactly one edge and each hole at most one. Use the clauses for a missing pigeon and all pair conflicts at **both** ends. By [Mikša and Nordström, JACM 71(6), 2024, Theorem 5.8, (3.7a–c)](https://doi.org/10.1145/3675668), the polynomial calculus refutation degree is strictly greater than $`(1/2)s/(2\cdot3)=s/12`$ over every field. Their polynomial convention uses zero for selected, an affine complementation here. The graph has left degree at most three and the required boundary on sets up to $s$. There is no onto axiom at holes.

Any identity of the kind in [the rank test](alphabet.md) of width at most $s/12$ would give a multilinear polynomial calculus refutation of that degree. Start with the violated axiom, multiply successively by additional literals using subtraction for complements, and add the weighted products. The unique multilinear representative of the resulting function is one. Thus one lies outside this span. Linear separation gives a normalized functional $P$ killing every subcube fixing such a violation with width at most $s/12$.

**Parity input.** On independent bits $`t_e`$ of $H$ require at each hole $v$ parity

```math
\bigoplus_{e\ni v}t_e = b_v,\qquad
b_v = 1\oplus (|a^{-1}(v)|\bmod 2).
```

The charges have odd sum since $`|V|+|U|=2h-1`$. Write $`\delta S`$ for the cut of a shore and $`\chi_F(t)=(-1)^{\sum_{e\in F} t_e}`$ for a parity character. Characters form a basis since two is invertible. Define $T$ on a character with $`|F|\lt h/6000`$ to be zero unless $`F=\delta S`$. For a cut take the unique shore smaller than $`|V|/3`$ and give it value $`(-1)^{\sum_{v\in S} b_v}`$. Connectivity implies two shores of one cut are equal or complementary. The cut bound ensures one is small. Give larger characters value zero. In particular $T(1)=1$.

For a pattern fixing fewer than $h/6000$ bits, including every incident bit at $v$, multiplying its indicator by $`\chi_{\delta\{v\}}`$ multiplies its functional value by $`(-1)^{b_v}`$. Indeed every character in the expansion and its toggle stay inside the same support. Noncuts stay noncuts. A small shore toggled at $v$ remains small since its size changes by one and the new cut cannot be balanced. This proves the rule by linearity. Pointwise the multiplier is the sign of the fixed parity. A violation gives the opposite sign, so the functional value is zero.

## Ordinary matching and the local substitution

Build $G$ starting with $B$. For each $v$ attach a private clique with a separate port for each incident edge of $H$ and one vacancy port. Add one dummy vertex exactly when needed to give this clique even order. Join $v$ to its vacancy port, and for each edge of $H$ join its two assigned ports. There are at most six vertices per clique. Parallel edges of $H$ use distinct port pairs. Thus $G$ is simple, connected, of odd order and has maximum degree six. There are at most $3h$ original edges, $2h$ links between cliques, $h$ vacancy edges and $15h$ internal edges. The independent set $U$ still sees only $V$.

Map any source word $`(x,t)`$ to a single target word by the following total rule.

1. Use the $x$ bits on $B$. Select the vacancy edge at $v$ exactly when all its $x$ bits are zero.
2. On the link for $`uv\in E(B)`$ with $`v\ne a(u)`$ use $`y_e=t_e\oplus x_{uv}`$.
3. In each clique pair the vertices still free of selected external edges in public order, leaving the last one unmatched if necessary. Set all other internal bits to zero. Set each target prefix to the actual OR through its position.

Fix a hole and expose the set $`R_v`$ consisting of its incident $x$ bits, the other $x$ bits at all pigeons anchored there, and its incident $t$ bits. The size is at most $`3+4+5=12`$. This fixes the vacancy, all external selections at the clique and its internal matching. If there is no hole conflict there and no pigeon error at any of these anchors, the parity of the number of selected external ports is

```math
\begin{aligned}
&1\oplus\bigoplus_{u:\,uv\in E(B)} x_{uv}
 \oplus\bigoplus_{e\ni v}y_e\\[0pt]
&\qquad=1\oplus\bigoplus_{u:\,a(u)=v}\ \bigoplus_{w:\,uw\in E(B)}x_{uw}
 \oplus\bigoplus_{e\ni v}t_e
 = b_v\oplus\bigoplus_{e\ni v}t_e .
\end{aligned}
\qquad (E)
```

Non-anchor incidences cancel twice. Every anchored pigeon contributes one. With correct parity at $v$ the unused ports and dummy vertices are even in number, so all clique vertices are matched exactly once. The hole itself is also covered exactly once. A hole conflict, an anchored pigeon error or a parity error is fully fixed by $`R_v`$. A pigeon site on its own needs just its at most three incident $x$ bits.

For each target bit choose a fixed support as follows. A clique edge or a clique prefix uses $`R_v`$. A shared link needs only its own $`x,t`$ pair. Use the incident $x$ bits for a vacancy and the single $x$ for an original edge. For a hole prefix use $`R_v`$ and for a pigeon prefix use its incident $x$ bits. In particular every prefix clause **contains a prefix variable** with a support sufficient to check the whole site. If a target clause fails under this map, these supports therefore already fix some violated source clause or parity pattern. This check includes terminal clauses. No promise about actual communication inputs is involved.

Take a target refinement of width $w$ with $`12w\lt\min(s/12,h/6000)`$. Partition its inverse image by fixing the union of these supports. Each cell is a product of two source subcubes. On every nonempty cell one factor is killed by $P$ or $T$ by the preceding local test. Thus the product functional $`P\otimes T`$ applied after substitution is normalized and kills every such refinement. A width identity with this maximum width is impossible. For sufficiently large $h$,

```math
d\ge \frac{1}{12}\min(s/12,h/6000)
\ge \frac{2^{-48}h}{288}\ge 2^{-63}N .
```

Here $`s\ge 2^{-48}h/2`$ and $`288\cdot 63\lt 2^{15}`$. This proves (D). The product argument is on the **lower-bound witness**. The target has only the edge and prefix variables of one graph and only their failed clauses as answers.
