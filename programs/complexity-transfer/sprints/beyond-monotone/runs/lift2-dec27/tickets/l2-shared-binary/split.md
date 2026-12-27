# Separating the private changes of different blocks

**Candidate finite lemma.** All spaces are finite dimensional over the binary field. At each edge $h$ of a simple graph $H$ allow a pair of vectors in two spaces shared across the edges. Write $B(H)$ for the largest number of edges one can mark subject to both conditions below.

* At each vertex the sum of the tensor products of incident pairs vanishes.
* The first vectors of the marks are independent, and so are their second vectors.

Zeros are allowed. See the [paired-stub bound](https://github.com/amcnamara/research-complexity/blob/051917bbc37d93f6ab199eea2298e612e431ae2a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/hosts.md) for expanding graphs on which $B(H)$ is small. The following argument extends the [one-direction repairs](https://github.com/amcnamara/research-complexity/blob/051917bbc37d93f6ab199eea2298e612e431ae2a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/transport.md#conserved-directions-and-their-cost) to all the tests of a block at once. It works by projecting **spaces of functions**. The actual sets of private inputs are never shrunk.

## Statement

Let $`P=\bigoplus_{i=1}^r P_i`$ and let $R$ be a subspace. Assign a vector $`p_h\in P`$ to each edge. For block $i$ take any finite set of tests $y$, each specifying a scalar vector $q(i,y)$ on the edges. Write

```math
L_w(q)=\sum_{h\ni w} p_h q_h .
```

Suppose that for every $i,y,w$ we are given $`f_{i,w}(y)\in P_i`$ with

```math
L_w(q(i,y))-f_{i,w}(y)\in R. \qquad (1)
```

There are pairwise edge-disjoint sets $`U_i`$ and, for each block, two nonnegative integers $`b_i,d_i`$ with

```math
\sum_i b_i\le \dim R+B(H),\qquad \sum_i d_i\le 2B(H). \qquad (2)
```

For each $i$ there are fixed vectors $`a_{ih},e_{ij},g_{iwj}\in P_i`$ and scalar functions $`t_{ih},u_{iwj},c_{ij}`$ of the test, with

```math
f_{i,w}(y)
=\sum_{h\ni w:\ h\in U_i} a_{ih} t_{ih}(y)
 +\sum_{j=1}^{b_i} e_{ij} u_{iwj}(y)
 +\sum_{j=1}^{d_i} g_{iwj} c_{ij}(y). \qquad (3)
```

The first summand uses the **same** two factors at both endpoints of an edge. The second has a short list common to all vertices on the vector side. The third has a short list common to all vertices on the scalar side. In a communication application the two lists can each be sent once. All three features are needed. A separate low rank at each vertex would not suffice.

## Maintaining a marked space

Process blocks in any one fixed order. Maintain a growing subspace $`T\subseteq P`$, initially $R$. Write $`\bar p_h`$ for the class of $`p_h`$ modulo $T$ and keep the active edges $A$ with $`\bar p_h\ne0`$. Maintain a space $V$ of scalar vectors on $A$, initially zero, satisfying

```math
\sum_{h\in A:\ h\ni w}\bar p_h z_h=0
\quad\text{for every }z\in V\text{ and vertex }w. \qquad (4)
```

Whenever $T$ grows, project $V$ to the surviving edges. Equation (4) persists. The pairs of $`\bar p_h`$ and coordinate readouts on $V$ conserve their tensor products by (4). Call $V$ marked if there are $`\dim V`$ simultaneous independent marks among these pairs. Begin and end each of the following two operations with a marking.

1. **Delete one block space.** Replace $T$ by $`T+P_i`$, projecting as above. Repair until marked.
2. **Adjoin one direction.** Choose a test $y$ of the current block with $`q(i,y)|_A`$ outside $V$. Adjoin that restriction and repair until marked. Repeat this single operation while such a test exists.

Indeed (1) guarantees (4) for every test of this block once the first operation has been made. Each addition enlarges the span before its repairs. A test already included remains included on all future projections, so there are only finitely many additions.

**Repair.** If $V$ is unmarked, [matroid intersection, Theorem 6.1](https://math.mit.edu/~goemans/18453S17/matroid-intersect-notes.pdf#page=4) for the two lists gives some $`S\subseteq A`$ with

```math
j=\dim\langle\bar p_h:h\in S\rangle
\lt \dim V-\dim V|_{A\setminus S}
=\dim\{z\in V:z|_{A\setminus S}=0\}.
```

Here $`V|_{A\setminus S}`$ denotes the image under coordinate restriction. All active first factors are nonzero, so $`j\ge1`$. Add the span of $`p_h`$ for $`h\in S`$ to $T$. This increases its dimension by $j$. All edges of $S$ leave $A$, possibly along with others. Projecting $V$ loses at least $j+1$ dimensions. Repeat as needed. This repair cannot continue indefinitely.

## Accounting per operation

Let $D$ be the edges discarded in an operation, including all its repairs. Let $`\ell`$ be the dimension lost from the **old** $V$ by projection away from $D$. Its subspace supported in $D$ has dimension $`\ell`$. Restrict the old marked readouts to that subspace. They still span the dual, and those outside $D$ vanish. Choose $`\ell`$ independent ones there, retaining the corresponding old first factors. By (4) applied on the subspace, these pairs on $D$ conserve by themselves. This uses precisely the [restriction of marks](https://github.com/amcnamara/research-complexity/blob/09807067f1e1b13162a8e6cf6a4b4dafbe930600/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense/Loss.lean).

The discarded sets of all operations are disjoint. Use direct sums on **both** sides to combine these assignments with the final marking, putting zero on initially inactive edges. The conclusion holds even if different summands use a common vertex. Thus

```math
\sum \ell+\dim V_{\mathrm{end}}\le B(H).
```

Write $a=0$ for a deletion and $a=1$ for an addition. Let $s$ be the increase in final dimension over the projected old space in this operation. Then $`0\le s\le a`$ and the dimension change is $`s-\ell`$. Thus $`\sum s\le B(H)`$. An addition with $s=0$ needs a repair. The total loss then is $`\ell+1`$, at least two by the strict inequality in the repair. Therefore every addition costs either a surviving increment or at least one old dimension. The total number of additions is at most $2B(H)$.

The sum of all repair costs $j$ is at most $`\sum\ell`$. Indeed, in a deletion all projection losses total $`\ell`$. In an addition the repairs lose $`\ell+1-s`$ dimensions. If there is a repair, its strict surplus saves at least one, leaving cost at most $`\ell`$. With no repair the cost is zero. This is why we restore a marking after **each** new direction.

Let $`T_i`$ be the subspace at the start of block $i$. Put $`b_i=\dim(T_i\cap P_i)`$ and let $`d_i`$ count the additions in that block. The block deletions raise dimension by exactly $`\dim P_i-b_i`$. At the end $T=P$. Hence

```math
\sum_i b_i=\dim R+\sum_{\mathrm{repairs}}j .
```

This identity counts even a repair mixing many future blocks only once. It proves (2). Set $`U_i`$ to the union of the discarded sets during block $i$.

## Recovering all original tests

Fix $i$ and use $`T_i,A,V`$ as they stood **before** deleting $`P_i`$. Choose a linear map $`\pi:P\to P_i`$ vanishing on $`T_i`$ that is the identity on a complement of $`T_i\cap P_i`$ inside $`P_i`$. Extend from the direct sum of this complement and $`T_i`$. In particular $`f-\pi f\in T_i\cap P_i`$ for every $`f\in P_i`$. Take a basis $`e_{ij}`$ of that intersection. Its coefficients in $`f_{i,w}(y)-\pi f_{i,w}(y)`$ give $`u_{iwj}(y)`$.

Let $`q^1,\ldots,q^{d_i}`$ be the **whole** test vectors chosen during this block. On $`A\setminus U_i`$ the vector $q=q(i,y)$ agrees with

```math
z+\sum_j c_{ij}(y)q^j,\qquad z\in V.
```

This follows by projecting generators through each operation, and from the stopping rule. Extend $z$ by zero off $A$. All coefficients and $z$ may be chosen from $y$ alone. By (4), $`\pi L_w(z)=0`$. On edges outside $A$ we have $`\pi p_h=0`$. Now (1) gives

```math
\pi f_{i,w}(y)=
 \sum_{h\ni w:\ h\in U_i}\pi p_h
  \left(q_h-z_h-\sum_j c_{ij}(y)q^j_h\right)
 +\sum_j (\pi L_w(q^j)) c_{ij}(y).
```

These are the first and third terms of (3). The second restores exactly the lost component. This proves the lemma. In particular, there is no requirement that $`P_i`$ have a basis of local input bits, that the tests be linear in their inputs or that the maps be injective.
