# Counting faces when the old maximizing faces can disappear

**Author candidate for pin.** Let $`C=C_n`$, $`D=n(n+1)/2`$, $`n\ge2`$. Take the [real two-lift model](walls.md#model), with $b$ positive and $a$ negative inequalities. Write $`t=\lfloor n/2\rfloor`$, $m=n-t$, $d=tm$, $`L=t(m+1)`$. Suppose

```math
 |h_R(u)-h_Q(u)-h_C(u)|\le\eta\lVert u\rVert_2
 \quad\text{for all real }u. \qquad (12)
```

Only the positive row count is needed in the bound. Both sides are still charged in the minimum. Uniformly over every choice of the two images and their lifts,

```math
 \begin{aligned}
 \eta\le 1/(8n^5)&\ \Longrightarrow\ 2^b\ge(m!)^t,\\[0pt]
 (m!)^t &\le 2^b\big[6e(1+8\sqrt{n^3\eta})\big]^d .
 \end{aligned} \qquad (13)
```

Here $e$ is the base of natural logarithms. The second line is useful at substantially larger errors. For fixed $`K\gt0`$ and $`0\lt\gamma\le2`$, $`\eta\le K n^{-1-\gamma}`$ implies

```math
 b\ge (\gamma/2)d\log_2 n-O_K(d).
```

In particular the leading term $`\tfrac14 n^2\log_2 n`$ survives $`\eta=O(n^{-3})`$, by $`\log_2(m!)=m\log_2 m-O(m)`$. Under just [the calibrated gap hypotheses (1)–(2)](walls.md#model), [stability (7)](stability.md) gives these consequences.

* At $`\varepsilon\le 2^{-33}n^{-6}`$ the entire factorial count in (13) holds.
* At $`\varepsilon=O(n^{-4})`$ the leading term survives.
* At $`\varepsilon=O(n^{-2-\gamma})`$ for any fixed $`\gamma\gt0`$ the total cost is $`\Omega(D\log D)`$. For $`\gamma\gt2`$ use the preceding line.

No assumption that $`R=C+Q`$ follows from (12). The [one-point perturbation](stability.md#two-different-failures-of-slope-or-face-persistence) can make all the original tied prices expose just the same singleton.

## A bounded slice of prices

Use the selectors and payloads from [check-four, parts 1–2](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. At a label with selector set $I$ and payload set $S$ let $`u(X)`$ have score

```math
 P-P(|I|-1)^2+|S|^2+\sum_{i\in I,j\in S}X_{ij},
 \quad P=m^2+1,\qquad X\in[-2m,0]^{t\times m}. \qquad (14)
```

This is an affine slice of the real prices. The selector singles have coefficient $P$ and their distinct pairs $-2P$. Payload singles and pairs have coefficients one and two. Mixed entries are $X$. The constant term cancels. Thus $`\lVert u(X)\rVert\le2n^3`$, since $`P\le n^2`$ and $`D\le n^2`$. We only need absolute support error at most $`\delta=2n^3\eta`$ on this slice.

An order array $`\pi`$ gives a separate permutation of the payloads for each selector. Let $`\pi_i(j)`$ be the position starting at one. At $`X^\pi_{ij}=1-2\pi_i(j)`$ the target has value $P$. Indeed if $`|I|\ne1`$, the score is at most $`m^2`$. At selector $i$ alone the sum of the first $k$ odd numbers is $`k^2`$ and any other $k$ positions have greater sum. Exactly the $L$ labels consisting of a single selector and any prefix in its order tie, including the empty prefix. Write $`c_\pi`$ for their mean. We use only these prescribed ties and the inequalities from other labels.

## Where a small average loss must occur

Choose any vertex $v$ of $R$ maximizing at $`u(X^\pi)`$. Consider the polytope of all $X$ in the box where that same $v$ is a maximizer, allowing all ties. It is cut out by the box and the comparisons with the other finitely many visible vertices. This is a geometric existence argument. No list of comparisons is charged to the lift.

The point $`X^\pi`$ is a convex combination of vertices of this polytope. Denote a weighted average over this combination by brackets. The positive support is affine there, and the negative support is convex. Therefore

```math
 \begin{aligned}
 \big\langle h_C(u(X))-u(X)\cdot c_\pi\big\rangle
 &\le h_R(u(X^\pi))-\big\langle h_Q(u(X))\big\rangle
       +\delta-u(X^\pi)\cdot c_\pi\\[0pt]
 &\le h_R(u(X^\pi))-h_Q(u(X^\pi))+\delta-P
 \le 2\delta .
 \end{aligned} \qquad (15)
```

Some vertex of this price polytope thus has total nonnegative deficit over the $L$ prescribed labels at most $`2\delta L`$. This step does not require a radius, an angle bound, or even the same maximizing point of $Q$ at any two prices. The signs of both errors in (12) matter.

**Counting these vertices.** Record the whole exposed face of $R$ at such a vertex and the status of each mixed entry as lower endpoint, upper endpoint or interior. Two recorded vertices with the same data must coincide, even if the original choices of $v$ differ. In fact the first $v$ belongs to the shared face. Both price matrices satisfy exactly the same tight comparisons with that $v$ and the same tight box constraints. If they were different, the first could be perturbed a short distance in either direction along the joining line, respecting all the inequalities. This contradicts extremality. Thus the count is at most $`3^d`$ times the number of nonempty exposed faces of $R$.

That last number is at most $`2^b`$. Pull each face back to the feasible points of the lift. Among those take a point strict on every row that is not tight throughout the face, by averaging. Any feasible point satisfying the tight equalities must be in the face. Otherwise a short continuation past the averaged point away from it remains feasible and improves the exposing price. Equations remain true and bounded fibers are unnecessary. Distinct visible faces have distinct preimages. This uses only the face counting step of the earlier review.

**When $`2\delta L\lt1`$.** Every individual prefix deficit at the selected vertex is less than one. The difference between the deficits of consecutive prefixes bracketing payload $j$ in selector $i$ equals $`X_{ij}-X^\pi_{ij}`$ in earlier-minus-later order. Its magnitude is less than one. Thus all entries are interior to the box, and at most one order array can have selected that vertex since distinct odd entries differ by at least two. The record needs just the positive face. As $`L\le n^2`$, $`\eta\le1/(8n^5)`$ suffices. This proves the first line of (13).

## How many orders can share a record at larger error?

At one selected vertex consider two arrays $`\pi,\sigma`$ using it. For selector $i$ and prefix length $k$, let their prefix sets be $A,B$ and put $`r_{ik}=|A\setminus B|=|B\setminus A|`$. Write $`s_i(S)`$ for (14) at selector $i$ alone. At this **same** price the modular part cancels, giving

```math
 s_i(A\cup B)+s_i(A\cap B)-s_i(A)-s_i(B)
 =(k+r_{ik})^2+(k-r_{ik})^2-2k^2=2r_{ik}^2.
```

The two competitors on the left are valid labels. Thus the two prefix deficits sum to at least $`2r_{ik}^2`$. By (15),

```math
 \sum_{i,k}r_{ik}^2\le 2\delta L .
```

Every payload belongs to exactly one of the two prefixes for the lengths between its two positions, including the earlier position and excluding the later one. Consequently

```math
 \sum_{i,j}|\pi_i(j)-\sigma_i(j)|
 =2\sum_{i,k}r_{ik}\le2L\sqrt{2\delta}\le4d\sqrt{2\delta}. \qquad (16)
```

Relative to any one array using this record, count all integral displacement vectors with that one-norm bound, even ignoring the permutation restrictions. Their number is at most

```math
 2^d\binom{d+\lfloor4d\sqrt{2\delta}\rfloor}{d}
 \le \big[2e(1+4\sqrt{2\delta})\big]^d .
```

The first factor allows every sign. The binomial counts nonnegative magnitudes with the bounded sum by adding a slack entry. Use $`d!\ge(d/e)^d`$ from integrating $`\log x`$. Combining with the $`3^d2^b`$ records proves (13). No charge per tie or per visible vertex of the original target was used.

## Scope and verification

This proof uses the continuous slice throughout, including its cell vertices. The published [finite grid proof](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/grid.md) and [support call comparison](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/calls.md) at `2051c77f6f7277d7c20c4052f120c6f5c7f22209` already used mixed entries, affine cells and prefix losses. They give $`3^b\ge(m!)^t`$ from unit error on a sufficiently large finite integer box using vertex and face incidences. The hypothesis here permits (15) exactly at real cell vertices. One face plus its box status suffices in this common slice. The second line of (13) counts collisions when individual losses are allowed to be large. The finite theorem does not need any guarantee at these additional real prices.

[Faces.lean](Faces.lean) proves (15) and existence of a low-loss member given the weighted identities and inequalities, the consecutive-deficit estimate, the union and intersection inequality and its sum. All four declarations print only `propext`, `Classical.choice` and `Quot.sound`. Use the [pinned invocation](walls.md#verification-boundary) with `Faces.lean`. The geometric realization of the average, the tie and price arguments, counting and asymptotics are hand proofs. Run `python3 -B faces.py` for [finite checks](faces.py) of $409112$ relative prefix comparisons through $m=8$, $66196$ equal-size set pairs through $m=9$ and the price and dimension bounds through $n=1000$. No independent verdict or priority claim.
