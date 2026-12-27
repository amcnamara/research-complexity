# One overlapping gate can hide a graph state sum

**CONTEXT · formal.** Use the [exact model and notation of the upper bound](upper.md). The input is the entire $N$-bit cube. Both formulas use binary addition and multiplication over $`\mathbb F_2`$, and just the final multiplication can have a shared variable in its children. In the second construction **every** variable occurs once in each factor, with no constants, and both factors are homogeneous of degree $k$. The formal output to be computed by an arbitrary arithmetic DAG is the canonical multilinear representative $L$.

The reductions in the first three sections are unconditional. The subsequent size bounds use separate external inputs.

| Family | Lower bound on exact size of $L$ | External input |
|---|---|---|
| Square grid with as many labels as rows | $`N^{\Omega((\log N)^{1/12})}`$ | EXT-GRID |
| Bounded-degree bipartite expanders | $`N^{\Omega(\sqrt{k})}`$ | EXT-EXP |
| Augmented bounded-degree bipartite expanders | $`N^{\Omega(k/(\log k)^{3/2})}`$ | EXT-POWER and NO-PORTS |

Each row works with either construction. The families use the actual number of distinct input bits, including all auxiliary variables. The last row has an extra geometric hypothesis in characteristic two. The [upper bound](upper.md) precludes a constant times $k$ in the exponent along any family with $`k\to\infty`$, assuming EXT-UP.

## The supervisor's compatible pairs

Take a finite loopless bipartite multigraph $G$ with parts $U,V$, $d$ vertices, $m$ edges and no isolated vertices. Edge occurrences are distinct. Put $`E_v`$ for the incident edges and $`d_v=|E_v|`$. With integer $q\ge2$ write $`P_v=[q]^{E_v}`$ for full local tuples. The target is the polynomial in independent vertex tables

```math
 Z_{G,q}(X)=\sum_{\ell\in[q]^{E(G)}}\prod_v X_{v,\ell|_{E_v}} .
 \qquad (4)
```

For each edge $e=uv$ directed from $U$ to $V$, create a variable $`Y_{e,a,b}`$ for every $`(a,b)\in P_u\times P_v`$ with $`a_e=b_e`$. The two incidences have the marginal sums

```math
 M_{u,e,a}=\sum_{b:\ b_e=a_e}Y_{e,a,b},
 \qquad
 M_{v,e,b}=\sum_{a:\ a_e=b_e}Y_{e,a,b}.
```

Use the product of the following two read-once formulas, with binary bracketing throughout.

```math
 F_W=\prod_{v\in W}
 \left(\sum_{a\in P_v} X_{v,a}\prod_{e\in E_v} M_{v,e,a}\right),
 \qquad W=U,V .
```

Each pair variable occurs once on its row and once on its column, in different formulas. Each vertex variable occurs once overall. If $`n_X=\sum_v q^{d_v}`$ and $`n_Y=\sum_{uv\in E(G)}q^{d_u+d_v-1}`$, then

```math
 N=n_X+n_Y,\qquad
 k=m+\min(|U|,|V|),\qquad
 \text{source gates}=n_X+2n_Y-1.
```

Indeed each local choice contributes one vertex marker and one pair variable per incidence. Within either factor the choice of terms is recoverable from its monomial, so the degrees are exact.

Expand the product and reduce each positive power to the first power, which computes $L$ by cube uniqueness. Each edge occupies one or two variables. Minimum total pair degree $m$ requires the two choices to be identical at **every** edge. Once the local vertex tuples are fixed there is precisely one common pair per edge if they agree on that edge, and none otherwise. A local tuple may have many compatible extensions. The other endpoint's own tuple fixes which extension can survive. Thus the surviving choices are bijective with global edge labelings. Their vertex markers distinguish them even after all pair labels are forgotten. Higher layers cannot cancel this layer.

Consequently substituting $`Y_{e,a,b}=z`$ **into the formal polynomial $L$** and taking the coefficient of $`z^m`$ gives (4). Substituting before reduction would retain two powers per edge. Even setting every pair variable to one after reduction can erase everything. On a two-edge path with $q=2$, each leaf marginal is then the sum of two ones, whereas (4) has four distinct monomials.

## One input per incidence and local tuple

Here $G$ can also be nonbipartite. Replace the entire input by the variables $`Y_{v,e,a}`$ for $`e\in E_v`$ and $`a\in P_v`$. Define

```math
 \begin{aligned}
 A &= \prod_v\left(\sum_{a\in P_v}\prod_{e\in E_v} Y_{v,e,a}\right), \\[0pt]
 B &= \prod_{e=uv}\left(\sum_{j=1}^q
       \left(\sum_{a\in P_u:\ a_e=j}Y_{u,e,a}\right)
       \left(\sum_{b\in P_v:\ b_e=j}Y_{v,e,b}\right)\right).
 \end{aligned}
 \qquad (5)
```

In $A$ the tuple picks all its incidences together. In $B$ each variable occurs at one edge, in precisely one class $`j=a_e`$. Thus both formulas read every input exactly once. Each term uses one variable per incidence. From a term in either factor we recover the chosen tuple per incidence and hence all summation choices, including the label at the edge in $B$. This proves absence of internal cancellations. The counts are

```math
 N=\sum_v d_v q^{d_v},\qquad
 \deg A=\deg B=k=2m,\qquad
 \text{source gates}=2N-1 .
```

The support of a reduced product of two monomials is the union of their supports. For two sets of size $k$ this union has size $k$ exactly when the two sets coincide. Thus the component of degree $k$ of $L$ is the coefficientwise (Hadamard) product of the factors. The common monomials use a consistent tuple per vertex and a common label per edge. Each occurs exactly once as an ordered pair of terms. This also handles characteristic two, where some *higher* terms can disappear in pairs.

Choose one designated incident edge $`e(v)`$ at each vertex. In the component of degree $k$ send $`Y_{v,e(v),a}`$ to $`X_{v,a}`$ and all other variables to one. The result is (4), with one distinct term per labeling. This explains why the degree test precedes the projection. The new input length is at most the maximum degree times the total vertex table length.

## Exact cost even with arbitrary redesign

Let $s$ be the size of **any** formal circuit for $L$ and write $C$ for exact circuit size. In the first construction truncate the substitution in $z$ through degree $h=m$. In (5) send every variable to $z$ times its projected value and truncate through $h=k$. At each input the coefficient vector is free. An addition costs at most $h+1$ binary gates. At a product, coefficient $j$ uses $j+1$ multiplications and $j$ additions. Thus in both cases

```math
 C(Z_{G,q})\le (h+1)^2s .
 \qquad (6)
```

This is ordinary truncated convolution over the base field. It neither divides by a factorial nor interpolates in a small field. Arbitrary reuse and intermediate degrees are allowed. An input-output circuit with just the same Boolean values need not support this extraction. In fact (5) itself evaluates the bit using $2N-1$ XOR and AND gates. The source root has formal degree $2k$ and its component of degree $k$ vanishes.

## Square grids

**EXT-GRID · EXTERNAL-PREPRINT.** Take the grid row of [OpenAI, *Paths, trees and grids separate Valiant's hierarchy*, 24 November 2026, main theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/intro.tex#L39-L60). Use only the implication that for side $r$ and $q=r$, (4) over $`\mathbb F_2`$ has exact size at least $`r^{\Omega((\log r)^{1/12})}`$. The stated degree-component border model would suffice.

Here $`m=2r(r-1)`$, $`k=\Theta(r^2)`$, and $N$ is at most $`r^6+2r^9`$ for pairs and $`4r^6`$ for incidences. In particular $`\log N=\Theta(\log r)`$. The polynomial factor in (6) is absorbed, giving the first row. A row-by-row **upper** bound on the target itself has exponent $O(r)$ to base $q$, by keeping the labels across a moving row boundary. An extraction of (4) alone from this particular grid would not certify an exponent larger than that.

## Expanders

**EXT-EXP · EXTERNAL-PREPRINT.** Use [Zhou, arXiv:2611.38525v3, Theorem 6.22, (45) and Remark 7.6](https://arxiv.org/pdf/2611.38525v3), independently of EXT-UP. We use its finite lower bound over $`\mathbb F_2`$ for (4). To make the application explicit let $`w=\log_2 q`$ and let $b$ be the minimum number of crossing edges over cuts with both sides of size at least $d/3$. Orthogonal unit vectors per edge give the statement we need

```math
 \log_2\!\big(C_0(C(Z_{G,q})+1)(d+1)^2\big)
 \ \ge\ w\sqrt b-\sqrt{mw\mu d},
 \qquad \mu\le C_1\sqrt{\log_2(2m)} .
 \qquad (7)
```

For parallel edges group the labels on a pair into one wider wire. With multiplicities $`a_e`$ the squared cut length in units of $`w^2`$ is then the sum of $`a_e^2`$ across the cut, at least $b$. Total logarithmic weight is still $mw$. The mean width estimate follows from the expected maximum of $2m$ centered standard Gaussians, with dependence allowed, by the exponential moment bound. A flattening of rank $`q^b`$ on each fixed cut alone would not imply (7), since the summands of the circuit decomposition can use different cuts.

Take $`m=\Theta(d)`$, bounded maximum degree and $`b=\Omega(d)`$. Use $`w=\lceil Dd\sqrt{\log_2(2d)}\rceil`$ for a sufficiently large absolute $D$ on the family below. Then the error in (7) is at most half the main term. In both constructions $`\log N=\Theta(w)`$ and $`k=\Theta(d)`$. By (6) the loss on the log scale is $O(\log d)$, giving $`N^{\Omega(\sqrt{k})}`$. This is also

```math
 2^{\Omega\left((\log N)^{3/2}/(\log\log N)^{1/4}\right)} .
```

**Existence and selection of the graphs.** Here is a direct way to avoid any expansion hypothesis. For even $d$, take 32 independent uniform perfect matchings across two equal parts. For a set of size $a$ with $`1\le a\le d/2`$, use its larger side of size $u\ge a/2$ as the domain of each permutation. If fewer than $a$ edges leave the set then among $M=32u$ images at most $M/16$ miss the other selected side. A prescribed list of hits has probability at most $`(a/d)`$ per hit multiplicatively, by sampling without replacement within each permutation. Union bounding the exceptional positions gives probability at most

```math
 (16e)^{M/16}(a/d)^{15M/16}
 \le (a/d)^{9M/16}\le (a/d)^{9a}.
```

Here $`(16e)^{1/16}\le 2^{3/8}`$ and $`d/a\ge2`$. Summing over the sets costs at most $`\sum_{a\ge1}(e/256)^a\lt1`$. Thus a choice with at least $a$ edges leaving every such set exists. It can be selected in time polynomial in $N$ in these regimes. Fix permutation entries successively without increasing the expected number of bad sets. For each candidate value enumerate all sets. For a given set convolve the hypergeometric counts of additional internal edges in the remaining independent partial matchings. Explicitly, if a matching has $p$ free sources, $u'$ selected free sources and $v'$ selected free targets, its additional internal count $j$ has probability $`\binom{v'}j\binom{p-v'}{u'-j}/\binom p{u'}`$. Already fixed hits are added. Rational arithmetic has polynomial bit cost in $d$ using the product of remaining permutation factorials as common denominator. This costs $`2^d d^{O(1)}`$ in total. Alternatively, the lower bound holds for every expanding choice and requires no selection procedure.

## A stronger rate under a separate geometric hypothesis

We can get within a polylogarithmic factor of $k$ in the lower exponent. This argument uses neither EXT-GRID nor EXT-EXP.

**NO-PORTS · ADDITIONAL HYPOTHESIS.** Assume that characteristic two does not admit ports in the sense of [OpenAI, *Circuit lower bounds for Hamiltonian cycle and the permanent*, Section 2.2](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf#page=8). Specifically, there is no fixed positive degree and sequence of regular symmetric multigraphs of that degree and unbounded orders with one constant bounding mean squared distance between uniform independent vertices by that constant times mean squared distance across a uniform arc, for **every** placement in the characteristic-two spectral Hadamard spaces of that section. Ordinary graph expansion is a different condition. We have no proof of NO-PORTS.

**EXT-POWER · EXTERNAL-PREPRINT.** Use [Theorem 3.1 of the same manuscript](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf#page=10) under NO-PORTS. Specialize to sufficiently large $`n=2^l`$. It gives a binary-valued tensor $T$ on $n$ positions of common side $p$ with $`\log_2 p=\Theta(nl^{3/2})`$. For each $`h\ge1`$ the coefficient polynomial of the grouped power $`T^{\otimes h}`$ requires exact gate size at least $`p^{\Omega(hn/\sqrt l)}`$ over $`\mathbb F_2`$. The source proves a degree-component border estimate in this branch. We use only the displayed implication for $h=n$. The general Hamiltonian cycle bound across the two branches would not supply it.

**Transport to bounded degree.** Take the expander above with $d=2n$, naming each part by the $l$-bit words. Add two shift edges from each left word $u$ to the right words obtained by dropping its first bit and appending one bit, and one matching edge between the two copies of each word. All are separately named even if parallel. The resulting bipartite graph has degree 35, $m=35n$ and retains the cut guarantee.

For every ordered pair of distinct left words $i,j$, transmit one independent label from $[p]$ from $i$ to $j$. Starting at $i$, append the bits of $j$ in order, each time following the corresponding shift edge and then using the matching edge back to the left. At time $a$ the current word is the last $l-a$ bits of $i$ followed by the first $a$ of $j$. Thus each fixed step uses a given return edge at most $n$ times across the pairs, since fixing the word specifies $l$ of the $2l$ bits. A shift edge has the same upper bound. Each edge carries at most $nl$ uses, counted with repeated visits. Set

```math
 q=p^{nl}.
```

Regard an edge label as $nl$ independent coordinates in $[p]$. Assign a different coordinate to each use on that edge. Set vertex-table entries to zero unless all unused coordinates have one fixed value and each internal visit passes the corresponding coordinate through unchanged. A revisit uses its own two coordinates. The acceptable edge assignments now correspond bijectively to the independent labels $`a_{ij}\in[p]`$ on ordered pairs, one per directed demand. There is no extra factor from unused wires.

**Which polynomial results?** The centered-star construction is from [Brand et al., CCC 2026, proof of Lemma 20](https://doi.org/10.4230/LIPIcs.CCC.2026.11), also in [Zhou, Theorem 5.12](https://arxiv.org/pdf/2611.38525v3). Here is the substitution. At a valid right vertex put one. At a valid left vertex $i$ put the linear form

```math
 \sum_{b=1}^p
 T_{a_{i1},\ldots,a_{i,i-1},b,a_{i,i+1},\ldots,a_{in}}\,
 X_{i,(a_{1i},\ldots,a_{i-1,i},b,a_{i+1,i},\ldots,a_{ni})}.
 \qquad (8)
```

The outgoing labels fill the other positions of copy $i$ of $T$. The incoming labels give the other copies' indices at position $i$. Expanding (8) at all left vertices therefore sums over a full $n$ by $n$ array exactly once. Its rows index the factors $T$, its columns index the variables. The coefficient polynomial obtained is precisely that of $`T^{\otimes n}`$ with grouped legs. At most $`p\sum_v q^{d_v}`$ additions are needed to prepare these substitutions, polynomial in the actual number $N$ of inputs of either construction. Even though these substitutions occur at the end of the reduction, no assumption of free linear forms is necessary.

Combining with (6), since $`k=\Theta(n)`$ and $`\log N=\Theta(nl\log p)`$, yields

```math
 (k+1)^2s+N^{O(1)}
 \ \ge\ p^{\Omega(n^2/\sqrt l)}
 \ =\ N^{\Omega(k/(\log k)^{3/2})}.
```

The exponent diverges, absorbing both overheads. The polynomial being bounded is still the unique multilinear representative on the entire original input cube. All substitutions, including (8), take place on formal polynomials after extracting that representative.
