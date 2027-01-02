# Overlapping groups force simultaneous products in one joint direction

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** The [matching rule](recover.md) at `c300a73f39a369a827dc96134e544af8a2d295a4` can read an entire disjoint group by putting the row differences together. Here the groups share observations. Each physical pair entry is constant or depends on just **one** independently variable bit. Yet on every input some generated integer hit must disclose the products of **pairs** of these bits on almost all the prescribed edges at once. This holds with arbitrary nonnegative weights, additional low-degree squares chosen with complete knowledge of the input, and even a small constant error. It is a necessity for a class of certificates, independent of the method for generating them.

## Statement

Let $D$ be a simple graph with $m$ vertices, $`1\le e\le32m`$ edges and $`4096m\le r`$. On the [registered grid](../../../../MODEL.md#the-registered-test) take the family below indexed by $`u\in\{0,1\}^m`$. Its normalized loss in mode $`01`$ is $`F_u`$. All inputs are genuine. One may choose all pairs positive and a law with full support. Put $`t=\lfloor\sqrt{r/2048}\rfloor`$ and $`\tau=2^{-46}`$.

Use any number of integer affine forms $`L_s(x)=a_s+\sum_i d_{si}x_i`$ on word bits. The forms can involve every ordered row and use arbitrary precision. Coefficients, weights and all other choices can vary from input to input. Suppose

```math
 \begin{aligned}
 U(x)&=\sum_s \lambda_s g(L_s(x))+R(x),\qquad
     g(j)=(j-1)(j-2)/2,\quad \lambda_s\ge0,\\[0pt]
 U(0)&\ge 1-\tau,\qquad U(x)\le F_u(x)+\tau\quad\text{for all Boolean }x.  \qquad (1)
 \end{aligned}
```

Allow $R$ to be any sum of squares with base degree at most $t$. It suffices that $R$ be nonnegative on words and have such a representation on the pooled subcube defined below. In particular this allowance includes sums of nonnegative functions of at most $t$ bits each, using their indicator squares. The upper comparison in (1) relaxes the usual exact identity. By itself it is insufficient to certify a sign at the registered precision.

For each graph edge $`ij`$ a fixed set $`T_{ij}`$ of physical labels will be specified independently of $u$. **There is a single slot $s$ with $`\lambda_s g(a_s)\gt0`$ such that**

```math
        \sum_{v\in T_{ij}} d_{sv}\equiv u_i u_j \pmod 2
        \quad\text{on all but at most }e/65536\text{ edges}.              \qquad (2)
```

Nonnegative weights can be real with arbitrary precision. The choice of a realizing law for the same array is irrelevant. The proof charges a direction only if it contributes at the empty word.

## The arrays

Partition the active labels into groups. A clean mask chooses exactly one label per group. For each vertex $i$ take two groups with eight labels apiece indexed by triples of bits. Draw a uniform triple $`A_i`$ and an independent triple $`S_i`$ uniform subject to having sum $`u_i`$ modulo two. Use independent draws across vertices. The two selected labels are $`A_i`$ and $`B_i=A_i\oplus S_i`$.

For each edge $`i\lt j`$ and $`p,q\in\{1,2,3\}`$ add a group of sixteen labels. Choose in it the label with four bits

```math
                   (A_{ip}, B_{ip}, A_{jq}, B_{jq}).                      \qquad (3)
```

These groups overlap in the coordinates whose values they record. Put in $`T_{ij}`$ all their labels in which the first two bits differ and the last two bits differ. The number of selected labels in $`T_{ij}`$ modulo two is the product of the two sums of differences, giving $`u_i u_j`$. This identity holds on **every** consistent choice of labels.

Add $`r-2m-9e`$ singleton groups each always selected. The total number of labels so far is $`r+14m+135e\le3r`$. Leave the others unused. Optionally mix this law with the uniform law on all $r$-sets at weight $`\epsilon=1/(2^{60}+1)`$.

Each clean pair entry is constant except possibly between the two triple groups at one vertex, where the parity of their difference must match the specified bit. Indeed at most two record labels expose at most two positions per triple, on which the difference is completely uniform. A triple paired with a record reveals at most one position of the other triple on that vertex. This also has constant joint probability. Two triples on distinct vertices are independent. Pair observations involving a singleton need only the single-label law. Thus positions depending on different bits are disjoint. Integer coordinates follow by multiplying the normalized pairs by

```math
               2^{5m}(2^{60}+1)\binom{3r}{r}.
```

Every entry fits $`O(r)`$ bits, inside the registered fields. With zero subtracted fields each physical input bit is constant, a source bit or its complement. A common fixed cancellation of suitable size is harmless. A general separator must handle these encodings among all the others.

## The empty word needs a hit term

For a word on $r$ bits include the whole corresponding label group at each one, nothing else. On the resulting subcube the clean loss is $`g(j)`$ at weight $j$ since each clean mask takes one per group. At most $`16j`$ labels are included, so for $`j\ge1`$ the uniform contribution to the normalized mixture is at most $`\epsilon(16j)^2`$.

On this subcube write $`R=\|P\|_2^2`$ for a vector of polynomials of degree at most $t$. Its mean $`\bar P(j)`$ on layer $j$ is vector polynomial of degree at most $t$, by averaging a squarefree monomial of size $b$ to $`\binom jb/\binom rb`$. By (1) and the nonnegativity of every hit term,

```math
       \|\bar P(j)\|_2\le\sqrt{g(j)+\epsilon(16j)^2+\tau}\qquad(j\ge1).
```

Interpolate at zero from $`1,2`$ and $`j_i=2048i^2`$ for $`1\le i\le t`$. The [layer calculation](../cc-moment-selective/histogram.md#one-group-and-the-effect-of-repeated-draws) at `ddea60e48481ff9b334a2c506e9b8c277abe072b` gives coefficient magnitudes at most four on each small layer and $`16/j_i^2`$ on each high one. Indeed the factors from the other high nodes multiply to $`2(t!)^2/((t-i)!(t+i)!)\le2`$ at a high node, and $`\prod_i (1-2/j_i)\ge1-2\sum_i 1/j_i`$ controls the small nodes. The small layer means have norm below $`2^{-20}`$ and the high ones at most $`j_i`$. Thus

```math
             \|P(0)\|_2 \le 8\cdot2^{-20}+16\sum_i 1/j_i\lt1/8 .
```

In particular $`\sum_s\lambda_s g(a_s)\ge1/2`$. This argument includes any number of squares and any choice of basis on the original labels. The extra term need not approximate the full loss uniformly from below.

## Local tests force (2)

Fix one edge. Use its thirteen groups, four for triples and nine for their records. Call two labels incompatible if they never occur together in a **clean** mask. The following list uses only clean ties.

* One whole group or two whole groups.
* One whole group together with a label of another group.
* One whole group together with two distinct incompatible labels, both outside that whole group.

There are fewer than $`2^{20}`$ tests since there are at most 208 labels in these groups. Each clean mask hits once or twice. Each test has at most 32 labels. Thus $U$ is at most $`\tau+2^{-50}`$ there, even with the positive addition.

Call a form good on the edge if it takes values in $`\{1,2\}`$ on all these tests. Suppose $`g(a)\gt0`$. Replace $L$ by $`3-L`$ if necessary to have $`a\le0`$, preserving $g$ and all coefficient parities. For any two distinct groups the values $`p,q`$ on the individual groups and $`p+q-a`$ on their union all lie in $`\{1,2\}`$ for a good form. Hence $`a=0`$ and all the full-group values are one. Adding a single label to a different full group shows that its oriented coefficient is zero or one. Each group therefore has exactly one selected label. Adding two incompatible labels to a third group forbids selecting both. In particular the two triples at each endpoint must have the prescribed difference parity, and every record must agree in each of its four positions with the corresponding triple. This forces (2) on the edge. This proof uses only local consistency at one edge.

If the form is bad, let $T$ be the sum of its $g$ values on this list. One integer miss costs at least one, so $`T\ge1`$. Even an unbounded constant pays proportionately. For any two of the groups, with values $`p,q`$ and union value $b$,

```math
      g(a)=g(p+q-b)\le3(g(p)+g(q)+g(b))+1\le4 T .
```

The first inequality is Cauchy on the three deviations from $`3/2`$. For any fixed edge the sum of $`\lambda_s g(a_s)`$ on bad slots is at most $`4\cdot2^{20}(\tau+2^{-50})\lt1/131072`$. Average over edges. Since the total such weight over all slots is at least $`1/2`$, some active slot is bad on less than $`1/65536`$ of the edges. This proves the assertion. The test lists depend on the input only in the proof of necessity. A generator receives no compatible labels for free.

## Consequence for moment tests

For a fixed list on an input, start from normalized Boolean readings through degree $`2t`$, positive on squares of base degree $t$, and impose the single expectation inequality for each $`g(L_s)`$. If no such reading gives $`F_u\le-\tau`$, (1) holds with $`U=F_u+\tau`$. Here is the finite-dimensional justification. In the space of Boolean polynomials through degree $`2t`$ the cone of the squares and nonnegative sums of these hits is closed. Its slice of mass one under uniform word averaging is the convex hull of finitely many normalized nonzero hits and the compact set of squares of unit-norm polynomials. Every nonzero generator has positive average. Thus a point outside the cone is strictly separated by a functional nonnegative on the cone. To normalize it, its value at one must be positive. Otherwise Cauchy and idempotence kill every monomial through degree $t$, and applying Cauchy to their products kills the rest. This would contradict strict separation. Therefore exclusion of the negative reading forces membership of $`F_u+\tau`$ in this cone.

The same necessity applies when a sequence of tests has an end certificate of form (1), with all its generated hits counted once. If no slot satisfies (2), a reading at most $`-\tau`$ survives, hence also a smaller required gap. This implication concerns unlocalized expectations. Products with arbitrary word-dependent multipliers or additional restrictions on the slice need a separate argument.

## Verification

[Probe.lean](Probe.lean) proves the tight-value implications, the finite unique label conclusion, the estimate with constant four, and the weighted extraction step. From the repository root use

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-moment-joint
(cd lean && LEAN_PATH="$`(printf '%s:' "`$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$`HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../`$d/Probe.lean")
```

All six reports use only `propext`, `Classical.choice` and `Quot.sound` or a subset. The array construction, interpolation, geometry and cone duality remain hand proofs. Run `python3 -B probe.py` here. [The finite check](probe.py) compares all 15,400 label pairs over 4,096 clean edge samples. There are 64 pairs varying with each endpoint. It checks 68,921 three-value estimates and 30 interpolation sizes. It also computes the optimal two-coordinate score among local parity guesses, ten of sixteen. These checks do not establish the general bound.

The [ordered path](../cc-rational-ordered/path.md) at `c0a9a058e396b8c5eb1e1b566acc738fe75b333a` already used locally uniform partial observations, with restrictions between tuple groups forcing consistent choices in support slots. Here a single affine hit has to make simultaneous selections despite the unrestricted supplementary squares. For comparison [Lee, Prakash, de Wolf and Yuen, v2, Theorem 1.1](https://arxiv.org/pdf/1601.02311v2#page=3) give the square-root order for constant-error square approximation of the symmetric quadratic at the first two positive layers. The estimate above needs one-sided control at the origin and allows the separate hit terms. I checked their primary text and a limited citation and reference listing under the preprint identifier. The local S2AG record gave no distinct publication DOI or indexed references. The search limits of [the layout note](face.md#verification-and-comparison) apply. No independent verdict or priority is claimed.
