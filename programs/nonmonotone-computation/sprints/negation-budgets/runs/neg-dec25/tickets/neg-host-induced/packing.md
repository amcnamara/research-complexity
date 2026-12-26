# One bounded-degree graph with induced expanders at every scale

**Theorem.** There are absolute $`h,\rho\gt0`$ and $`\Delta`$ such that, for each sufficiently large $n$, one simple graph $`F_n`$ on $n$ vertices of maximum degree at most $`\Delta`$ has the following property. For **each integer** $v$ between $`\lceil\log_2 n\rceil`$ and $n$, one can choose disjoint sets of **exactly** $v$ vertices covering at least $`\rho n`$ vertices. Each set induces a graph of edge expansion at least $h$. At a given size all the induced graphs contain isomorphic spanning expanders of this quality. The graph can be generated in deterministic logarithmic space. The constants are large.

First we get sizes within a constant factor of $v$ and coverage at least half. A fixed enlargement gives exact orders. There are no prescribed controller moves in the packing problem, and there is no common reachability condition imposed on the sets. We construct the graph using subgroups that need not commute.

## Paying for every move

Use [the order construction](words.md) with its list of $`D_0=6\cdot7^s`$ moves. Pad the labels to the least power of four $`D\ge D_0`$ with idle moves. At each group element $x$ put a separate square torus of $D$ labels. Use the [eight unit shears](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L95-L108) on the labels. Also connect $(x,l)$ to $`(xg_l,l)`$ for the generator named by $l$. Use undirected edges and discard loops and repetitions. The graph has degree at most ten and exactly $`D|G|`$ vertices. This uses the idea of the [replacement product of Reingold, Vadhan and Wigderson, section 6.2](https://arxiv.org/pdf/math/0406038#page=26).

A selection retains the movements along its labels and all edges within the tori. The fraction of selected labels is at least $`7^{-25}/4`$. For the resulting subgroup $H$ we get a spanning partition into sets $`xH\times [D]`$. Each has order $`D|H|`$, and the retained spanning graphs are identical up to left translation. Any additional induced edges can only help edge expansion.

Here is the gap argument, also useful for a second label construction below. Suppose a constant fraction $`\theta`$ of the labels is retained, giving permutations $`\pi_l`$ of the base set of one part. Suppose their average has Dirichlet gap $`\lambda\gt0`$ and the local label walk has gap $`\zeta\gt0`$. The latter can be taken to be $1/24$ by the [pinned spectral bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L366-L375). For the subgroups, [the gap lemma](gap.md) supplies $`\lambda`$ uniformly. For real $f(x,l)$ let $a(x)$ be its label mean, $`V=\mathbb E(f-a)^2`$ and

```math
J=\mathbb E_{x,l} \mathbf 1_{\{l\ \mathrm{retained}\}}
       (f(x,l)-f(\pi_l x,l))^2 .
```

The expected squared difference for $a$ on retained moves is at least $`2\lambda\mathrm{Var}(a)`$, by the gap on the base. Split that difference at $f(x,l)$ and $`f(\pi_l x,l)`$. Each endpoint error, averaged conditionally, is at most $`V/\theta`$ since every $`\pi_l`$ is bijective. Hence

```math
2\lambda\mathrm{Var}(a)\le 3(2V+J)/\theta,\qquad
\mathrm{Var}(f)=V+\mathrm{Var}(a).
```

The label gap bounds $V$ by the mean label Dirichlet form divided by $`\zeta`$. Applying these inequalities to indicators gives constant edge expansion. More explicitly, for an indicator of a set of at most half the part, the variance is at least half its density. Each crossing undirected edge contributes at most a constant divided by the part order to the two averaged costs, including repeated local shears. Thus the bound survives passage to a simple graph.

## Covering the log sizes

Put $`N=\lfloor\log_2 n\rfloor`$. We measure the requested size by its log $x$. A graph on $`a\le n`$ vertices giving one such partition can be repeated $`\lfloor n/a\rfloor`$ times, using at least $n/2$ vertices. We use four graphs that way and take the simple union of their edges on the same $n$ vertices. Each repetition starts at vertex zero in its own numbering of the host, with its copies laid out consecutively. Maximum degree is at most forty. For each $x$ we need only one of the graphs. All vertices in its full repetitions are covered.

**The middle range.** For an integer $K$ use $K$ bands with $`m_b=b`$ and $`c_b=1`$. The label cost $`\log_2 D`$ is $`O(K^2)`$. By [the two order bounds](words.md#statement), for all sufficiently large $K$,

```math
\begin{aligned}
\log_2(D|G|)&\le 2^{K+1}+O(K^4 2^{K/8})\le 2^{K+2},\\[0pt]
a_b:=A_b+\log_2 D&\le O(bK^2 2^{b/8}+K^5).
\end{aligned}
```

In particular $`a_b\le 2^{b-1}`$ uniformly whenever $`2^b\ge K^{12}`$ for large $K$. Given $`K^{12}\le x\le 2^K`$, take $`b=\lceil\log_2 x\rceil`$. Then $`a_b\le x\le a_b+2^b-1`$, as $`D\ge2`$. Thus [subset sum rounding](words.md#size-and-precision) gives a log part order in $[x-28,x]$.

Take $`K=\lfloor\log_2 N\rfloor-3`$. This graph fits and reaches past $N/16$ in log size. To cover the lower end also use the same construction with $`K'=\lceil 13\log_2 K\rceil`$. Its log cost is $`O(K^{13})=o(N)`$ and its interval from $`(K')^{12}`$ to $`2^{K'}`$ includes the entire range from $`\log_2 N`$ to $`K^{12}`$ for large $n$.

**Near linear log size.** Use a separate one-band construction with $`m=\lceil\log_2(N+1)\rceil`$ and

```math
c=\frac{N-\lceil N^{2/5}\rceil}{2^m-1}.
```

Here $`0\lt c\le1`$. Both the log baseline with labels and the upper bound on the ambient log cost in excess of $`c(2^m-1)`$ are $`O(m 2^{m/8}+(m+1)^2)=o(N^{2/5})`$. So it fits, and the log sizes approximate the entire interval from $N/16$ to $`N-\lceil N^{2/5}\rceil`$ from below within $28$.

**The very top.** Here the [earlier torus construction](https://github.com/amcnamara/research-complexity/blob/5c9a04ba3d3905f4db751036f4db1b940d21b918/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-scales/slices.md) suffices. The following version uses the same label argument as above. Put $`p=\lfloor N/2\rfloor`$, $`r=\lfloor\sqrt p\rfloor`$. Use square tori with point counts $`4^1,\ldots,4^r`$ and one more of point count $`4^z`$, where

```math
z=p-2(r+1)-r(r+1)/2\ge1
```

eventually. Use one label per tuple of simultaneous lazy shear choices, sixteen choices per torus comprising eight identities and the eight shears. There are $`16^{r+1}`$ labels, so including the label torus uses exactly $`4^p`$ vertices. To freeze factor $`i\in\{1,\ldots,r\}`$ retain the labels choosing an idle letter there. One half survive. On the other factors the conditional walk is a tensor of the lazy walks. Its mean-zero norm is at most $47/48$ by taking tensor eigenbases. The label argument gives isomorphic expanders on parts of order $`4^{p-i}`$ for every fixed value of factor $i$. Keeping everything also gives the single part of order $`4^p`$. This reaches every log target between $`N-\lceil N^{2/5}\rceil`$ and $`\log_2 n`$ from below within two, since $2r$ eventually exceeds $`\lceil N^{2/5}\rceil`$ and $`\log_2 n-2p\lt2`$.

Together the four graphs give a spanning expander on each of the chosen sets of common order $`q\in[2^{-28}v,v]`$ covering at least half the host for each real target $`\log_2 n\le v\le n`$. The last variable here is the size itself. All choices are made on the same graph.

## Exact integer orders

Take $`B=2^{28}`$ and build the preceding graph on $`n_0=\lfloor n/B\rfloor`$ vertices. Add a bounded-degree spanning expander on those vertices. One elementary way is to start with the shear torus on $`\lfloor\sqrt{n_0}\rfloor^2`$ points, and replace each point by one or two vertices to reach $`n_0`$. In this and the next replacement put a clique inside each cluster and all edges between clusters of adjacent vertices.

Replace the $`n_0`$ vertices by clusters of $B$ or $B+1$ vertices totaling $n$, which is possible for all sufficiently large $n$. For $`v\le n_0`$ in the required range take the previous packing at target $v$. Each of its parts of order $q$ can be enlarged to exactly $v$ by using between one and $B$ vertices in each cluster. Use the same pattern on each isomorphic retained graph. For $`n_0\lt v\le n`$ just enlarge the added spanning expander to $v$ by using between one and the actual cluster size in each cluster. The resulting coverage is at least $1/(2(B+1))$. Degree stays bounded, since each replacement uses a bounded number of vertices per cluster.

For the expansion claim in both replacements, let a base graph have edge expansion $`h_0`$, maximum degree $`d_0`$, and cluster sizes from one to $`b_0`$. For any cut of the replacement, let $u$ be the size of the smaller side and $`p_0`$ the number of split clusters. At least $`p_0`$ edges cross inside cliques. Round every cluster to one side by choosing the side of a representative. Each side now has at least $`u/b_0-p_0`$ representatives, since split clusters accounted for at most $`b_0p_0`$ vertices. Each crossing between representatives contributes a different crossing edge. Thus the cut has at least $`\max(p_0,h_0(u/b_0-p_0))`$ edges, a constant times $u$. Extra host edges are harmless. This proves the theorem.

## Explicitness

Here a logspace generator takes unary $n$ and outputs the graph, with a fixed choice of simple graphs for the finite initial exceptions. We use [Reingold's undirected connectivity theorem, Theorem 4.1](https://www.cs.cornell.edu/courses/cs682/2008sp/Handouts/Reingold05.pdf#page=11) as a uniformity input. This part need not be assumed to get existence. No efficient evaluation of the optimal packing is required.

In each construction the total number of ambient word basis elements is $O(N)$ by [the dictionary bound](words.md#size-and-precision). This holds also during calibration if one tries up to $`2^i+1`$ extensions at position $i$. That many suffice by the factor-seven lower bound per added word. Short words are specified by a flip, phase and length, and long words by phase and length. Each letter can be recovered by modular indexing. Duplicates of short words can be suppressed by comparing to all earlier indices. Thus the basis order and the multiplication table can be scanned with logarithmic workspace, including comparison to concatenations. All thresholds use integer comparisons, with $`\lceil N^{2/5}\rceil`$ obtained by comparing fifth powers with $`N^2`$.

A three-by-three matrix over the product of these ambient word algebras occupies $O(N)$ bits. On the set of all such matrices, join each matrix to its right translates by the six positions with all the unrestricted parameter vectors. These translations have their inverses on the list, including on singular matrices. This is a polynomial-size undirected graph with logspace-accessible adjacency. Its identity component is exactly the group generated by the listed moves. Therefore membership, counting and numbering in enumeration order use logarithmic space by the cited theorem and ordinary counters. This argument also applies to an individual unrestricted positive algebra for testing $`|G_l|\ge2^{\lceil c_b2^i\rceil}|G_0|`$ in [the calibration](words.md#why-only-the-programmed-weight-varies). The individual tests only need the word dictionaries at a specified trial length. They do not depend on other group-order tests. Composition thus has bounded depth.

Finally the number of parameters, list padding, torus arithmetic, copies, cluster labels and adjacency of the four graphs can all be recovered by scans with $`O(\log n)`$ workspace. A scan over pairs of final vertices emits each actual edge once. This is a space bound, with very large polynomial time implicit. The group arguments and explicitness proof are by hand.
