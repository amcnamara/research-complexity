# Odd-cut prefixes cost exponentially many factors at every positive shift

**Candidate comparison for FACE.** Let $n\ge4$ be even, $`E=E(K_n)`$ and $`N=\binom n2`$. Fix one ordering of $E$. Rows $x$ are either all perfect matchings or all subgraphs in which every degree is odd. Columns $`y=\delta(S)`$ are all cuts of odd vertex sets. Complementary shores may be identified. Put $`b_e=x_e y_e`$. At edge $e$ let $F$ be the preceding edges, $`Z_F=\sum_{f\in F}b_f`$, and define

```math
 W_e=b_e(1-t(-1)^{Z_F}),\qquad 0\lt t\le1.
```

Width means exact real nonnegative rank with one factor depending on $x$ and the other on $y$. For each order take the maximum width of its individual $`W_e`$. Write $`B_{\rm PM}`$ and $`B_{\rm odd}`$ for the respective minima of this peak over orders. Uniformly for **any** positive $t$ through one, even chosen separately at every length,

```math
 \Omega(2^{n/2})\le B_{\rm PM}\le \mathrm{Fib}_{n-1},
 \qquad B_{\rm odd}=2^{n-3}-[t=1]. \qquad (1)
```

Fibonacci numbers start at zero and one. Both classes obstruct the proposed termwise construction, with an exponential difference in their optimal peaks. There is no assumed precision bound. Both lower bounds already hold for ordinary real matrix rank.

The sum is correct. Summing row degrees over $S$ gives $`Z_E\equiv |S|\equiv1\pmod2`$. For $`P_F=Z_F\bmod 2`$ in bits,

```math
 b_e(-1)^{Z_F}=P_{F\cup\{e\}}-P_F,\qquad
 \sum_{e\in E} W_e= Z_E-t .
```

This telescope is the one in [Part, Lemma 3.27](https://arxiv.org/pdf/2611.01055v1#page=36), used for unlifted Tseitin in [Lee, Theorem 1.4](https://zenodo.org/records/24668142/files/Main.pdf#page=9). Here both players determine each crossing bit. The theorem prices the actual terms separately. **It supplies no width lower bound for the unrestricted sum.** Indeed the ordinary rank of the sum is at most $N+1$. The oriented cut and ordinary Hamming matrices are also different.

## Exact gate count for matchings

Write $`e=uv`$. Discard zero rows and columns outside $`x_e=y_e=1`$. Orient every remaining shore to contain $u$ and omit $v$. On $`V'=V\setminus\{u,v\}`$ the shore $R$ can now be **any even set**. The matching left over is any perfect matching $M$ on $`r=n-2`$ vertices. Color the edges of this smaller clique red if in $F$ and blue otherwise. Let $`A(M)`$ be the vertices covered by red matching edges. Each such edge contributes the sum of its two shore bits modulo two, so the sign is

```math
 \chi_A(R)=(-1)^{|A\cap R|}.
```

Two such characters agree exactly for equal or complementary masks $A$. For masks outside one such class, choose one vertex in their symmetric difference and one outside it. Toggling these two shore bits permutes even sets and negates the product of the characters. This proves orthogonality. It also proves zero mean for every nontrivial character.

Let $q$ count attained masks modulo complementation. Let $h$ indicate attainment of the trivial class, equivalently a monochromatic perfect matching on the residual clique. Then

```math
 \mathrm{rank}(W_e)=\mathrm{rank}_+(W_e)=q-h[t=1]. \qquad (2)
```

Indeed the rows are $`1-t\chi_A`$. Pairing a relation with each nontrivial character kills every coefficient of that class, after taking one row per class. A constant row remains only if attained and nonzero. Grouping equal nonzero rows and filling out discarded coordinates by zero gives the matching nonnegative upper bound. This proves the assertion even for arbitrarily small real $`t\gt0`$. At zero shift the gate itself is one outer product.

**Small and mixed cases.** A monochromatic residual clique has width one below unit shift and zero at one. On four residual vertices it suffices that each of the three pairs of opposite edges be monochromatic within the pair. The six nonconstant colorings of this form give the same exception. With at least six residual vertices, any two disjoint edges of different colors extend to a mixed perfect matching. If all disjoint edges have the same color, so do adjacent edges, by comparing with a common disjoint edge.

**Disjoint squares.** The supervisor proposed alternating disjoint mixed four-cycles. On a cycle the two alternating matchings change the mask exactly at vertices incident with both colors along the cycle. A nonmonochromatic cycle has at least one such vertex, including when the alternating matchings themselves are monochromatic. Choose the two states independently on $k$ disjoint cycles and fix a matching on the rest. This gives $`2^k`$ distinct masks and at least $`2^{k-1}`$ classes. With one spare vertex the quotient loses nothing. Equivalently fix the gate crossing, toggle one transition vertex per chosen cycle and use a spare vertex to maintain even parity. This gives independent cut bits on the squares up to a common column sign.

At a halfway prefix, deleting $u,v$ changes either color count by only $`O(n)`$. Greedily remove mixed squares until the remaining clique is monochromatic or has at most three vertices. Any two edges in a clique of order at least four lie on a common four-cycle. Since each color had at most $`r^2/4+O(r)`$ edges, at most $`r/\sqrt 2+O(1)`$ vertices remain. This already gives an exponential bound in every order.

## Counting masks more sharply

Here is a second argument that also works at a balanced tree split. On $`r=2m`$ residual vertices suppose the red fraction is $\alpha$. In a uniformly random perfect matching let $J$ count red edges. The random choice is for counting only. Each edge occurs with probability $`1/(2m-1)`$. Incident distinct edges have nonpositive covariance. Disjoint edges have covariance

```math
 \frac{1}{(2m-1)(2m-3)}-\frac{1}{(2m-1)^2}=O(m^{-3}).
```

Consequently $`\mathbb E J=\alpha m`$ and $`\mathrm{Var}(J)=O(m)`$. At least half the matchings have $`|J-\alpha m|\le C\sqrt m`$ for an absolute constant $C$. For any one mask of size $2j$, all the edges of a realizing matching stay within that mask or its complement. Its probability is at most

```math
 \frac{(2j-1)!!(2m-2j-1)!!}{(2m-1)!!}
 =\frac{\binom m j}{\binom{2m}{2j}}
 =O(2^{-m H_2(j/m)}), \qquad (3)
```

where the estimate uses Stirling on compact subintervals of $(0,1)$ and $`H_2(p)=-p\log_2 p-(1-p)\log_2(1-p)`$. The elementary counting step is the usual fixed-vertex-set bound for products of matching families.

At a halfway gate $`\alpha=1/2+O(1/m)`$. Throughout the band, $`H_2(j/m)=1-O(1/m)`$. No individual mask therefore accounts for more than $`O(2^{-m})`$ of the full probability. There are $`\Omega(2^m)`$ distinct masks, which proves the lower bound in (1) by (2). More generally, for $`1/3-O(1/m)\le\alpha\le2/3+O(1/m)`$ there are at least $`2^{m H_2(1/3)-O(\sqrt m)}`$ masks. The estimate counts all their sizes together.

For the upper bound order the pairs lexicographically by smaller endpoint first. At a pivot with smaller endpoint $i$, let $a$ count the remaining vertices smaller than $i$. Precisely the residual edges touching these $a$ vertices are red. A mask consists of all $a$ and $j$ more vertices partnered to them, with $`j\le a`$. Hence the count is bounded by

```math
 \sum_{j=0}^{\min(a,r-a)}\binom{r-a}{j}
 \le\sum_{j=0}^{\lfloor r/2\rfloor}\binom{r-j}{j}
 =\mathrm{Fib}_{r+1}.
```

The final count tiles a line of length $r$ by units and dominoes. This leaves the exact optimal exponent for matching rows open.

## Exact count on all odd-degree rows

Let $`G=E\setminus(F\cup\{e\})`$ be the suffix. For an edge set $D$ let $`U_D`$ be the binary span of its endpoint vectors, with $\partial$ denoting the incidence map. This span consists of vectors even on each connected component, counting isolates. The converse follows by pairing the specified vertices in each component and adding paths modulo two. Let $w$ be the vertex indicator of $`V'`$. On the active rows the prefix vector $`a=\partial(x\cap F)`$ ranges over exactly

```math
 U_F\cap(w+U_G)=a_0+(U_F\cap U_G).
```

Indeed we can choose the edges in $F$ and $G$ separately and add $e$. Let $\pi$ delete the two pivot coordinates and quotient by the all-ones vector on $`V'`$. The signs on even $R$ now have the form $`(-1)^{a_u}\chi_{\pi a}(R)`$. Set $`p=\dim\pi(U_F\cap U_G)`$ over the binary field.

**A positive constant sign is always attained on the clique.** If $F$ or $G$ is connected, route $w$ in that color alone, giving $`a=w`$ or $`a=0`$. Otherwise each color isolates one of the two opposite pivot endpoints. To see this, for disconnected $F$ all cross-component edges except possibly $e$ belong to $G$. A complete multipartite graph on those components stays connected after one edge deletion unless it is a star whose leaf is separated by that deletion. In fact every edge lies in a triangle with a third part or a square with two nonsingleton parts. In the star case $G$ contains all edges from its center to $`V'`$. They have incidence $w$ since $`|V'|`$ is even. This also supplies $`a=0`$.

Thus the attained frequencies are the full linear space $`\pi(U_F\cap U_G)`$. They give at most $`2^p`$ distinct active columns, since each column is determined by the signs on a basis. The $`2^p-1`$ nontrivial frequencies give independent rows even if one chooses just one of two signs per frequency. The remaining dimension is supplied by any nonzero constant row. If $`t=1`$ and the negative constant sign never occurs, no frequency can have both signs. Otherwise their difference in incidence vectors, added to a vector giving the positive constant, would give the negative constant. In this case grouping by rows gives the upper bound one smaller. Hence

```math
 \mathrm{rank}(W_e)=\mathrm{rank}_+(W_e)=
 2^p-[t=1\ \text{and the negative constant sign is absent}]. \qquad (4)
```

The negative constant sign occurs exactly when some attainable vector with $`\pi a=0`$ has $`a_u=1`$. This criterion includes the two pivot coordinates, which cannot generally be discarded for odd-degree rows.

The ordinary incidence connectivity of the prefix is $`\lambda(F)=\dim(U_F\cap U_{G\cup\{e\}})`$. It is the rank-sum-minus-total convention of [Kashyap, §2](https://arxiv.org/pdf/0705.1384v1#page=4). It satisfies $`\lambda(F)-3\le p\le\lambda(F)`$. Removing $e$ costs at most one dimension and the kernel of $\pi$ on even vectors has dimension two, generated by the pivot pair and $w$. The connectivity is a standard code parameter. Formula (4) also needs the gated affine slice and the sign test.

## Optimizing the peak on odd-degree rows

There are $`2^{n-3}`$ active columns. Some pivot in every order has all $`2^{n-3}`$ frequencies. Take the first edge $`e=uv`$ making the prefix connected, so $F$ has two components, containing $u$ and $v$ separately.

* If $G$ is connected, then $`U_F\cap U_G=U_F`$. Every pattern on $`V'`$ extends to $`U_F`$ by choosing each pivot bit to repair its component.
* Otherwise $F$ has an isolated endpoint, say $u$, and is connected on the other vertices by the star argument. Use the **immediately preceding** edge $f$. Its suffix contains the full star of $u$ and is connected. Before $f$ the graph on $`V\setminus\{u\}`$ is connected or splits into two components each containing an endpoint of $f$. Represent each frequency modulo complementation by its representative with coordinate $u$ zero. Fill in the endpoints of $f$ to make each component even. This proves surjectivity at $f$.

This proves the lower bound in (1) on odd-degree rows. To attain the upper bound also at unit shift, reserve four vertices $u,v,x,y$. First process all edges touching $v$ or $y$ within $`V\setminus\{u,x\}`$. Next process, in this order,

```math
 xy,\quad uv,\quad vx,\quad uy.
```

Then process all remaining edges. Any order within the first and last groups works. At a gate of the first group two nonpivot coordinates $u,x$ are identically zero in the prefix incidence. At a gate of the last group the same holds for $v,y$ in the suffix. The prefix and suffix signs agree on the active block because the full crossing count is odd and the pivot crosses. Two fixed nonpivot zeros give at most $`2^{n-4}`$ frequencies. For the first two middle gates one pivot endpoint is isolated in the prefix, respectively $x,u$. For the last two one is isolated in the suffix, respectively $v,y$. Taking that endpoint inside the shore excludes a negative constant sign, so (4) gives width at most $`2^{n-3}-1`$ at one. This proves the exact peak. For $n=2$ the only entry is $`1-t`$.

## A narrow example and checks

In a ladder of two rows and $s$ columns, process each rung and then both rails to the next column, from left to right. At most two vertices touch edges on both sides of any prefix boundary. The incidence intersection is even and supported there, so has dimension at most one. On active odd-degree rows there are at most two prefix vectors, hence at most two sign rows even before quotienting. This upper bound works without the clique argument and survives restriction to matchings. The termwise cost is linear in the number of edges even though the ladder has $`\mathrm{Fib}_{s+1}`$ perfect matchings, by the first-rung recurrence.

[Prefix.lean](Prefix.lean) checks the single-bit identity, cancellation by permutation and independence of shifted nontrivial characters assuming the orthogonality identities. Its coefficient lemma permits an extra constant. [gates.py](gates.py) checks the combinatorial labels and rank predictions with exact arithmetic. Run from this directory with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` on `LEAN_PATH`.

```sh
lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Prefix.lean
python3 -B gates.py
```

All four axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The finite replay checks all residual colorings for matching gates at $`n=4,6,8`$, including the six mixed constant cases at six vertices. It checks all 16,384 colorings at one fixed gate of $`K_6`$ against every active odd-degree row. Integer row reduction at shifts one and $`2^{-101}`$ tests each distinct small sign family, using the complete character family at eight vertices. The proposed odd-degree order attains both peaks at every even size from four through twelve. All 16,384 odd-degree row and odd-cut pairs at six vertices satisfy the telescope. A seven-column ladder passes the two-vector test. The rank counts, probability estimates and extremal arguments are hand proofs pending independent review.
