# How the bound grows near the critical error

**Quantitative refinement of the [unit-weight proof](proof.md).** In the same model put $`\delta=E-e\gt0`$, where $`E=(3+\sqrt{2})/14`$. Define $`C(e)`$ as the supremum over the eligible finite tasks of the least larger message length of a chain at pointwise error at most $1/3$. Then

```math
C(e)=\Theta\big(1+\log_2(1/\delta)\big)
\qquad(\delta\downarrow0).
```

The upper bound allows a one-bit final report. The lower bound applies without that restriction. Both statements concern unit cover weight. The [original proof](proof.md#bounding-profiles-below-the-boundary) already settles boundedness without this refinement.

## A polynomial bound for the number of profiles

[Hons, Theorem 2, v2](https://arxiv.org/pdf/2502.20461v2#page=2) suggests looking for polynomial extraction when the profiles have bounded dimension. Here the protocol bounds the depth of a complete binary mistake tree. This gives a short direct count with an explicit exponent.

Fix one observer and use the common questions and distinct answer profiles in the [last step of the proof](proof.md#one-common-report-from-boundedly-many-profiles). For a nonempty subfamily let $d$ denote its Littlestone dimension. This is the greatest depth of a complete binary tree with one question at each internal vertex and outgoing edges labeled zero and one, such that every path from the root to a leaf agrees with some profile on all its queried answers. The question at a given depth may depend on the earlier edges. A nonempty family has depth at least zero.

**Depth.** Here $`d\le 8`$. Otherwise take a tree of depth nine. For each nine-bit path fix a supplier realizing it. Test the one-bit second code on a uniform path and each of the nine questions on that path. On a fixed tape, each message predicts the next edge using only the preceding edges, since they specify the current question. The two fixed-message scores have mean zero and second moment nine as in the threshold test. Thus the expected maximum score is at most three, whereas the pointwise guarantee requires at least $`9(1-2e)\gt3`$. This argument uses the common question set and permits arbitrary dependence of the sent bit on the entire path.

**Stars.** Let

```math
M=\left\lfloor\frac{1}{(1+\lambda)\delta}\right\rfloor,
\qquad \lambda=2-\sqrt{2}.
```

By (1) and (3) of the proof, an identity submatrix after any column flips has size at most $M$. Indeed the reader knows its column and can undo the flip, giving an equality protocol. We have $M\ge2$ since $`\delta\le E`$.

**Counting.** A family of depth at most $d$ with this star bound has size at most $`(2M)^d`$. At depth zero even two distinct profiles would give a tree of depth one. For the induction step set $`B=(2M)^{d-1}`$. At each question at least one answer class has size at most $B$. Otherwise the two classes would both have depth at least $d$ by induction, and joining their trees at this question gives depth at least $d+1$. Call one such small class exceptional at this question. Ties are arbitrary.

At most one profile avoids every exceptional class since its answer is then specified at every question. For each other profile $v$ choose a question $`z_v`$ at which it belongs to the exceptional class. On these profiles draw an arc from $v$ to every other profile in its exceptional class at $`z_v`$. Outdegree is at most $B-1$. Every induced graph, forgetting orientations, therefore has average degree at most $`2(B-1)`$. Repeatedly take a minimum-degree vertex and remove it and its neighbors. At most $`2B-1`$ vertices are removed per choice. The chosen vertices are independent.

For each chosen $v$ only that vertex among the chosen ones belongs to the exceptional class at $`z_v`$. Thus the chosen questions are distinct, and flipping columns so that exceptional answers are one yields an identity submatrix. This bounds the number chosen by $M$. Including the possible profile with no exceptional answer, the original size is at most

```math
1+(2B-1)M\le 2BM=(2M)^d .
```

In particular $`K_0=(2M)^8`$ is a uniform upper bound. The representative protocol in the [proof](proof.md) needs at most $`K_0^2`$ simultaneous comparisons at any observer. Since $`1/3-e\ge1/3-E\gt0`$, an odd $`R=O(1+\log_2 M)`$ suffices. The charged lengths are $`2R,1`$. The default answers defining the exceptional classes are only a counting device and need never be communicated.

## Finite improvement on the star

Use even $h\ge2$ and pad the equality alphabet of the total family from $h+1$ to $h+2$. Put $`L=h+1`$. Use a uniform balanced partition in experiment 1 of the [star construction](proof.md#the-cost-of-a-star-of-profiles). Its collision probability for distinct inputs is $`1/2-1/(2L)`$. Increase its mixing probability from $`r=1-\sqrt{2}E`$ to $`r'=r+1/(8L)`$. Here $`1/2\lt r\lt3/4`$, so this is a valid probability.

Relative to (4), equal-pair error decreases by $`(1-u)/(8L)\ge1/(16L)`$. For unequal pairs the improvement is

```math
\frac{r'}{2L}-\frac{1/2-u^2}{8L}
\ge\frac{1}{4L}-\frac{1}{16L}=\frac{3}{16L}.
```

Approximating the finite distribution by dyadics within total variation $`1/(32L)`$ leaves both errors at most $`E-1/(32L)`$.

For $`0\lt\delta\le1/128`$ take the largest power of two $`h\le1/(64\delta)`$. Then $`h\gt1/(128\delta)`$, $h\ge2$ and $`L\le2h`$. The achieved second error is at most $`E-\delta=e`$. The first two-bit code of the total family is unchanged. By (5) in the proof,

```math
2^p q\ge\frac{h}{18\ln2}\gt\frac{1}{2304\,\delta\ln2}.
```

For $`m=\max(p,q)\ge1`$ the left side is at most $`m2^m\le2^{2m}`$. Taking logarithms gives the asserted lower order. When $q=1$ the same display forces $`p\ge\log_2(1/\delta)-O(1)`$. Thus the growing cost of approaching the boundary is present under arbitrary redesign.
