# One approximation on the whole cube

Let $N\ge1$, let $H(x,y)$ be ordinary Hamming distance between binary words of length $N$, and let $J$ be the all-ones matrix. Width counts nonnegative real outer products. Fix $`0\lt\alpha\lt1`$. A single list of row and column factors, independent of the Boolean predicate, works for all ordered pairs of distinct words. Only their nonnegative weights depend on the shift $`0\lt\epsilon\le1`$.

**Claim.** There is a matrix $C$ of equality frequencies with $C(x,x)=1$ such that

```math
 B_\epsilon=H-\epsilon J+\epsilon C,\qquad
 0\le C(x,y)\le\alpha\quad(x\ne y),\qquad
 C(x,y)=0\quad(H(x,y)=1).
```

The common approximation $B_\epsilon$ has zero diagonal, is nonnegative and is exact on all neighbors. Put $`n=2^{\lceil\log_2 N\rceil}`$, $`\beta=\min(\alpha,1/16)`$, $`s=\lceil4/\beta\rceil`$, and let $q$ be the smallest power of two at least $1+16/\beta$. Then

```math
 \begin{aligned}
 \mathrm{rank}_+(B_\epsilon)&\le
 4(q-1)sn\log_2 n + 2N\mathbf1_{\{\epsilon\lt1\}},\\[0pt]
 \mathrm{rank}(C)&\le 1+(q-1)sn .
 \end{aligned} \qquad (1)
```

Thus width is $`O(N\log(2N)/\alpha^2)`$ and ordinary error rank is $`O(N/\alpha^2)`$. Both can also be capped at $2^N$ by dimensions. Restrict rows to **all** yes words and columns to **all** no words for any nonconstant predicate. Width and ordinary error rank cannot increase. The same $C$ works before every restriction. The proof is existential and does not require a shared random seed at evaluation time.

## Starting point and obstacle

The supervisor observed that for each subset $A$ of the coordinates, subtracting the disagreement of its parity from $H$ leaves a cheap nonnegative product. Indeed, process the selected bits in any order and let $z_i$ be disagreement of the two prefix parities, with $z_0=0$. A mismatching bit toggles $z_i$. The number of mismatches on $A$ minus the final disagreement is twice the number of drops from one to zero. Each possible drop uses four rectangles according to the two row prefix values, imposing the opposite old value and the same new value on the column. Charge both orientations on each unselected bit. This costs at most $4N$ terms per mask.

A uniform subset separates each unequal pair with probability $1/2$. Averaging $`O(N/\alpha^2)`$ independent masks approximates shift $1/2$ with absolute error $\alpha/2$ simultaneously, by a Bernoulli tail bound and a union bound over fewer than $4^N$ pairs. This gives quadratic width. Doubling the subtraction in each sample would make some entries negative at distance one. To reach shift one we use larger labels, and to avoid paying for each full mask independently we share lists on a balanced tree.

## Label lists with small collision fractions

Pad words with zeros up to length $n$. Write $q=2^d$ and use labels in $`V=\mathbb F_2^d`$. For a label pair write $`D(a,c)=[a\ne c]`$. Each node spanning $b$ bits will have an ordered list of $M=sb$ linear maps from its block to $V$. Require both properties below.

1. Every nonzero difference of two block words maps to zero on at most $\beta M$ positions.
2. A difference of weight one maps to zero on **no** position.

At one bit repeat any fixed nonzero embedding $s$ times. At a parent, double each child list to length $M$ by taking two copies of each map. Write the lists as $L_i,R_i$ for $1\le i\le M$. Permute the right list by $\pi$ and take invertible linear maps $T_i$ of $V$. The parent maps are

```math
 P_i(x_L,x_R)=L_i(x_L)+T_i R_{\pi(i)}(x_R). \qquad (2)
```

For a difference supported on only one child, the fraction of zeros is unchanged from that child. In particular every one-bit difference survives every level.

For a fixed difference nonzero on both children, there are at most $\beta M$ zero positions on each side. Let $\pi$ be uniform and the $T_i$ independent uniform invertible maps, also independent of $\pi$. Put $`k=\lceil\beta M/2\rceil\ge2b`$. A zero output comes from one of two events.

* **Both labels vanish.** For any specified $k$ positions among the left zeros, their distinct partners are all right zeros with probability at most $\beta^k$ by sampling without replacement. Hence the probability of at least $k$ such positions is at most $`\binom{\lfloor\beta M\rfloor}{k}\beta^k\le(2e\beta)^k`$.
* **Nonzero labels cancel.** Conditional on any permutation, a nonzero vector has uniform image among the $q-1$ nonzero vectors under a uniform invertible map. This follows by extending each vector to a basis. The probability of at least $k$ cancellations is at most $`\binom Mk(q-1)^{-k}\le(2e/(\beta(q-1)))^k`$ by independence across list positions.

Each bound is at most $2^{-k}$. If both counts are smaller than $k$, their sum is less than $\beta M$. By linearity only the $2^b-1$ nonzero differences need testing. The failure probability is at most $`2(2^b-1)2^{-2b}\lt1`$ for $b\ge2$. Fix a successful choice at this node. Proceed upwards, keeping all the lists fixed once chosen. The proof does not resample for a pair or a predicate.

## Four terms per nonzero binary character

Each pairing in (2) takes two row labels $a,b'$ and two column labels $c,d'$, where $b',d'$ already include the map $T_i$. Its local contribution is

```math
 G=D(a,c)+D(b',d')-D(a+b',c+d').
```

This is nonnegative. To price it, for a binary linear functional $\chi$ on $V$ write $`D_\chi(a,c)=[\chi(a)\ne\chi(c)]`$. For any nonzero difference exactly half of the $q$ functionals give one, by toggling a functional nonzero on that difference. Thus

```math
 D(a,c)=\frac2q\sum_{\chi\ne0}D_\chi(a,c).
```

The difference of the two output bits is the XOR of the two input differences. For bits $u,v$, $`u+v-(u\mathbin{\oplus}v)=2uv`$. Consequently

```math
 G=\frac4q\sum_{\chi\ne0}\sum_{u,v\in\{0,1\}}
 [\chi(a)=u,\ \chi(b')=v]\,
 [\chi(c)=1-u,\ \chi(d')=1-v]. \qquad (3)
```

Each row test uses only the row word, each column test only the column word. Formula (3) charges $4(q-1)$ nonnegative rank-one terms. Larger labels therefore cost linearly in the alphabet per merge.

## Telescoping and error rank

Let $D_v$ be average label disagreement at node $v$. Average (3) over its $M$ pairings. Both copies of each child map have equal weight, the permutation is bijective, and $T_i$ preserves disagreement. The average is exactly

```math
 D_{\rm left}+D_{\rm right}-D_v .
```

Each internal child contributes once with each sign. The leaves sum to $H$, so all paid terms together give $H-D_{\rm root}$. Writing $C=J-D_{\rm root}$ gives the claim at $\epsilon=1$. Each level of internal nodes has $sn$ pairings and there are $\log_2 n$ such levels. At smaller shifts use

```math
 B_\epsilon=(1-\epsilon)H+\epsilon(H-D_{\rm root}).
```

The two oriented mismatches for each original bit supply $H$ with $2N$ terms. For $N=1$ the internal sum is empty and the same formulas apply.

The root collision matrix $C$ is the average of $sn$ label equality matrices. Each is a sum of outer squares of the $q$ label indicators. Their sum as vectors is the constant vector for each map, so all their spans together have dimension at most $1+(q-1)sn$. This proves (1). Equivalently a single equality matrix is the average over all $\chi$ of the outer squares of the Walsh vectors $`(-1)^{\chi(P_i(x))}`$. Distinct binary masks on the unpadded bits give orthogonal vectors, all with positive weights. Counting the distinct masks gives the **exact full error rank** for a chosen list. This last assertion need not hold on a restricted rectangle.

## Evidence and context

[Exact replay](common.py) fixes lists and verifies all nonzero differences at every node, the four orientations, the weighted sum over all levels, the Walsh expansion and all ordered pairs at three shifts. It uses the proof constants on four bits and smaller directly tested lists on seven and eight bits. A seeded finite example does not derandomize the general existence proof. [Lean](Merge.lean) verifies the local price, its normalization given character counts, layer cancellation and interpolation.

The [original prefix calculation](https://github.com/amcnamara/research-complexity/blob/595d59281ed0831e7714c694a4cb50bc6e8874e6/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-shift/parity.md#upper-bound-on-the-same-rows-and-columns) had a parity promise on the two classes. This construction has only the unequal-word promise. The distinction from an ordinary encoding size bound matters. For instance [Drucker and Li, v1, Theorem 1.1](https://arxiv.org/pdf/2402.00378v1#page=2) gives good binary codes with efficient encoding circuits. Circuit size alone does not give the balance of disagreement weights needed at every merge. The tree pays for all multiplicities explicitly. Independent review and priority are open.
