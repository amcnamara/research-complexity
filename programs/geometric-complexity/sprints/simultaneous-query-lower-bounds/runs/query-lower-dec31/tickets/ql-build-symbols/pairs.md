# A charge for pairs of addresses with arbitrary output directions

**BUILD · obstruction using addresses.** There is a second test with **no hypotheses on angles, real multipliers, independence of directions, or conditioning**. It applies even to [the directions defeating the oblique test](limit.md). It charges overlaps of actual address cells. The charge may be large, so this does not yet decide the unrestricted slot question.

Use $n$ slots on $m$ signs with $j$ outputs in tagged coordinates. Allow $q$ letters per slot, a fixed real direction, an arbitrary real multiplier, and a fixed scalar form per letter. Use any fixed change of basis to put the target in the stated tagged coordinates. As in [the first estimate](conditioning.md#set-up-and-charge), allow $e$ extra vector functions in the span needed to contain the $`mj`$ target columns $`e_s\tau_s(x)x_l`$, with $`|\tau_s(x)|=1`$. Use any probability law $p$ on words where the containment holds. Write $H$ for its relative entropy from uniform, using natural logarithms.

Index by $i$ the nonempty **active** cells, each a letter of a slot intersected with the nonzero set of its multiplier. Ignore zero directions. Write $`S_i`$ for the cell, $`p_i=p(S_i)\gt0`$ and $`p_{il}=p(S_i\cap S_l)`$. Cells of one slot are disjoint. Choose any $`c_i\ge0`$ satisfying

```math
        p_{il}\le c_i p_l+c_l p_i \qquad(i\ne l).                   \qquad (1)
```

With $`b=\max(1,\lceil 2n/j\rceil)`$ and $`K=2b`$, full recovery requires

```math
 \frac{mj}{4}\le
 8n(H+\log(q+1)+1)+4jH+4e+32K\sum_i c_i .                           \qquad (2)
```

In particular for $`j=u`$, $`n=O(u)`$, $`q=u`$ and $`e=0`$, **any** choice of law and charges giving $`H=O(\sqrt u\log u)`$ and $`\sum_i c_i=O(u^{3/2}\log u)`$ rules out the requested escape.

* If for each pair at least one of the two conditional probabilities of one cell given the other is at most $`\eta`$, use $`c_i=\eta`$ throughout. This gives $`m=O(H+\log u+u\eta)`$. Pairwise independent active letters on uniform words allow $`c_i=p_i/2`$, hence $`m=O(\log u)`$, even with unequal letter probabilities.
* More generally the event rule may ignore $`O(u^{3/2}\log u)`$ individual cells altogether, charging each by $1$ in (1). One can instead charge them by dimension through $e$. Small multiplier values are never equated with zeros.
* The law may fix or avoid exceptional words, paying their entropy cost. The test concerns the symbols **as used**. Pairwise independence of nominal letters need not give independence after masking by zero multipliers.

## 1. Remove excessive directional density

Choose a linear subspace $D$ maximizing the number of slot directions it contains minus $`b\dim D`$, using nonzero directions. The score is at least zero and $`\dim D\le n/b\le j/2`$. A maximum exists since the score takes finitely many values. Project the entire identity onto $`D^\perp`$ by $P$, write $`J=j-\dim D`$ and omit zero projected slots. Every subspace of dimension $r$ in this complement contains at most $`br`$ remaining slot directions counting repetitions, or adjoining it to $D$ would improve the score. Normalize these directions to unit length. Denote by $`v_i`$ the resulting direction of the slot of cell $i$. All subsequent sums are on the remaining cells unless stated otherwise.

For any positive definite operator $W$ on the complement with $`W\preceq I`$, and any set of at most one active cell from each slot, we have a uniform finite lower bound

```math
 \sum_{i\ \mathrm{selected}}\log(v_i^\top Wv_i)\ge b\log\det W-C_0.                                                  \qquad (3)
```

Here $`C_0`$ may depend arbitrarily on the directions. For every $`r\lt J`$, no $`br+1`$ slots can all lie within a sufficiently small distance $`\varepsilon\gt0`$ of one $r$-plane. Otherwise compactness of orthogonal projectors and finiteness of the slot family would put that many in an $r$-plane. Use a common $`\varepsilon\le1`$. Sort the eigenvalues of $W$ increasingly. Beyond the first $`br`$ positions in the increasingly sorted quadratic forms, each is at least $`\varepsilon^2`$ times eigenvalue $`r+1`$ by using the bottom $r$ eigenvectors. Multiply these estimates, noting each eigenvalue occurs at most $b$ times and all are at most one. This proves (3).

## 2. One output weight at each word

Let $`f_i`$ be the scalar response coefficient supported exactly on $`S_i`$, with any fixed normalization absorbed in the forms. On the support of $p$ choose positive definite operators $`W(x)\preceq I`$ minimizing

```math
 \sum_i p_i\log M_i
 + K\mathbb E_p[\mathrm{tr}(W-I)-\log\det W],
 \qquad M_i=\mathbb E_p f_i^2 v_i^\top W v_i .
```

There is a minimum away from singularity. Jensen's inequality on each cell bounds the first sum below by a finite constant plus $`\mathbb E_p\sum_{i:x\in S_i}\log(v_i^\top W(x)v_i)`$. The constant includes $`\sum_i p_i\log p_i`$ and the integrals of $`\log f_i^2`$ on their active sets. Use (3) at each word. The objective is bounded below by a fixed constant plus $`(K-b)\mathbb E_p[-\log\det W]`$, which diverges on approach to any singular boundary on this finite support.

At a minimum the derivative at each word divided by its probability is the symmetric operator

```math
       G=\sum_i p_i f_i^2 v_i v_i^\top/M_i + K(I-W^{-1}).
```

All small negative rank-one variations are feasible, so $`G\preceq0`$. On the eigenspace of $W$ for eigenvalue $1$, the quadratic form of $G$ is nonnegative, so $G$ kills that space. On its orthogonal complement both signs of small variations are feasible and the compression is zero. Hence $`G=0`$. For the vector functions $`A_i=W^{1/2}v_i f_i/\sqrt{M_i}`$ this says

```math
 \mathbb E_p\|A_i\|^2=1,\qquad
 \sum_i p_i A_i(x) A_i(x)^\top=K(I-W(x))\preceq K I .              \qquad (4)
```

Taking traces and averaging gives $`\mathbb E_p\mathrm{tr}W=J-\sum_i p_i/K\ge j/4`$ since $`\sum_i p_i\le n`$. The same weight $`W^{1/2}P`$ is applied to every column of the exact identity, including the target. This is a proof device, with no change in the allowed measurements.

## 3. Actual intersections and the target

In the Hilbert space of vector functions under $p$, form the matrix $A$ of these columns. For $`i\ne l`$ put $`z_{il}=\mathbb E_p\langle A_i(x),A_l(x)\rangle^2`$, and $`z_{ii}=0`$. Cauchy–Schwarz on the joint support gives $`|\langle A_i,A_l\rangle|^2\le p_{il} z_{il}`$ off the diagonal. By (4) we have $`\sum_l p_l z_{il}\le K`$. Thus

```math
 F=\|A^* A-I\|_{\mathrm F}^2
 \le\sum_{i,l} p_{il} z_{il}
 \le 2K\sum_i c_i .                                                 \qquad (5)
```

Write $T$ for the weighted target. Its squared Frobenius norm is $`m\mathbb E_p\mathrm{tr} W\ge mj/4`$ because at each word the unweighted target times its transpose is $`m I_j`$. As in [the group energy argument](blocks.md#4-the-surviving-target-energy), contraction can only decrease its Gram matrix. The target energy in $r$ arbitrary dimensions is at most $`4r+4jH`$ by the sign moment bound. For a unit column $`A_i`$ on its cell, test against the original tagged signs with the vector function $`(W^{1/2}P)^* A_i`$, supported there and of norm at most one. The same rank-one moment estimate yields

```math
 \|T^* A_i\|^2\le p_i (4H(p\mid S_i)+2).
```

Include the zero event as a dummy letter when summing conditional entropy deficits. Each slot costs at most $`4H+4\log(q+1)+2`$. At most $`4F`$ eigenvalues of $`A^*A`$ lie below $`1/2`$. Charging these and the $e$ extra dimensions by the arbitrary-space estimate, and the rest by $`2\|A^*T\|_{\mathrm F}^2`$, proves (2).

## A necessary pattern of overlaps

For uniform words with all active probabilities in $`[a/u,B/u]`$ for fixed positive constants $a,B$, an escaping sequence must have disjoint pairs of cells with

```math
         \sum_{\mathrm{pairs}}\frac{p_{il}}{\max(p_i,p_l)}
             =\Omega(mu) .
```

Indeed take a greedy matching in decreasing order of these ratios, matching cells once, and stop at zero. Every positive edge has an endpoint matched at at least its own ratio. Give each matched endpoint charge $`B/a`$ times its matched ratio and others zero. This satisfies (1), even when only one endpoint covers the edge. Apply (2) with $`n=O(u)`$, $`j=q=u`$ and $`e=0`$. Disjointness here concerns cells, so one slot may be represented many times. Identical partitions across many slots can easily meet this necessary condition without any saving. They are not evidence for an escape.
