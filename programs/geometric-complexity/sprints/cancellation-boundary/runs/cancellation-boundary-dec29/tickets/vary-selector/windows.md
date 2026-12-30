# One cheap addition survives all selectors

**Uniform counterexample for BRIDGE.** Choose the addition first. Allow the adversary to see it, then choose the exposing directions and projections, including the output map. A logarithmic total loss of bits cannot guarantee shallow support for an arbitrary small lift, even if the map mixes all the coordinates.

Write $`c(x)`$ for binary singles and unordered distinct products, $`C_n`$ for their hull, $`D=n+\binom n2`$ and $`m=n-k\ge2`$. Start with $`C_n`$. Use any finite sequence of entire maximizing faces and linear maps that leaves exactly $`C_m`$. Apply these same operations to an added term $T$, using each face score in the then current space. Write $`T'`$ for the result. For every $`p\ge1`$ put $`M=2^p`$. There is a **single full-dimensional indecomposable rational pyramid** $T$ with lift inequality count at most

```math
2D+2+(2p+2)J,\qquad J\le\begin{cases}
3^{k+1}7^{2k+4} & n\ge 3k+5,\\[0pt]
2^{4n} & n\lt 3k+5.
\end{cases}
```

For **every** such sequence and **any** other terminal polytope $S$, a network computing $`h_{T'+S}`$ to unit absolute error on the terminal integer box of radius $`12M+6`$ satisfies

```math
1+2^{p-1}\le L\prod_{i=1}^{d}(1+B_i).
```

Use real signed affine combinations, finite maxima and arbitrary reuse. Depth $d$ counts maxima from inputs and constants. At level $i$ by longest maximum path, $`B_i`$ sums $`\binom s2`$ over physical maxima of arity $s$, counting slots. A free last maximum over $`L\ge1`$ outputs is allowed. With $`p=n`$ and polynomial $`L,\sum_iB_i`$ both supplied terms after this common addition require depth $`\Omega(n/\log n)`$. At $`k=O(\log n)`$ this addition has polynomial inequalities, wiring and bit length. The error test is on the exactly restricted supports. An approximate oracle on the starting box need not supply these values.

The [fixed-selector construction](../face-transfer/survival.md) at `175b98aac0e0136faccf006a10fb3f48b27d72e6` paid for the possible completions of three designated inputs for each prescribed map. This proof finds a two-dimensional direction space in every surviving set by averaging in one fixed block of $`O(k)`$ input coordinates. It needs no list of the maps or their preimages.

## A small library of directions

Pull each face score back through all preceding maps. The final polytope is the image under the composite $A$ of the hull of starting generators maximizing the pulled scores successively in order. At each step this follows from preservation of convex hulls under a linear map and the rule of keeping exactly the generators with zero deficit. Choose one surviving source word for each of the $`2^m`$ terminal generators. They are distinct since their images under $A$ are distinct. Binary vectors in a binary hull are vertices. **Every pulled score vanishes on each difference of two chosen generators.**

Assume $`n\ge3k+5`$. Fix the first $`k+1`$ bits as row positions, the next $`2k+4`$ as column positions and call the rest the tail. These positions are chosen before the adversary. The chosen words have density $`1/q`$ where $`q=2^k`$. For some fixed tail their row-column table has at least that density. There are $`a=2q`$ rows and $`b=16q^2`$ columns. At least $`2b`$ cells are marked.

There are two different rows and three different columns with all six cells marked. Indeed at most $b$ marks have no other mark in their column. At each remaining mark choose another marked row in its column. Record the ordered pair of rows, starting with the original row. There are more than $`2a^2`$ records. Some ordered pair occurs at least three times, necessarily in distinct columns. This is the usual [Kővári–Sós–Turán count](https://doi.org/10.4064/cm-3-1-50-57), in the form checked in [Rectangles.lean](Rectangles.lean). Compare [Fenner et al., Theorem 2.7](https://arxiv.org/pdf/1005.3750v2#page=5) for the related two-by-two count.

Write $`C_{ij}`$ for the six source generators at rows $`r_0,r_1`$ and columns $`s_0,s_1,s_2`$, each with the common tail. Form two directions

```math
U_j=C_{0j}-C_{1j}-C_{00}+C_{10},\qquad j=1,2 .
```

All entries cancel except row-column products. There the array is $`(r_0-r_1)(s_j-s_0)^\top`$. Thus both directions occur together in the following **fixed** list. Enumerate one ternary row vector and at each column position one pair $`(v,w)`$ from

```math
(0,0),\quad \pm(1,0),\quad \pm(0,1),\quad \pm(1,1).
```

These are the possible pairs of differences from a common binary value. Use the two corresponding outer products and put zero elsewhere. They give the displayed bound on $J$. Zero or redundant candidates may be kept. No index is reserved for the tail.

**Why the image is still a plane.** Any six distinct correlation generators are affinely independent. More generally a nonzero affine dependence needs at least eight words. Discard zero coefficients. Their sum is zero, so two words differ in some bit. Split by that bit. Each part has zero total coefficient and zero single moments, by expanding the bit or its complement against the original moments through degree two. Split each nonempty part again at a varying bit. This gives four nonempty parts, each still of total coefficient zero and thus of size at least two. See [Moments.lean](Moments.lean). On three bits the parity signs show sharpness. Compare the minimum-volume statement for integer trades in [Ghorbani et al., Lemma 4](https://arxiv.org/pdf/1810.02296#page=6). Here we used only support and real coefficients.

The two alternating coefficient vectors are independent and sum individually to zero. Their images $`AU_1,AU_2`$ must be independent by the six-point fact. Their entries are integers of magnitude at most two, **even for real maps**, because they are alternating sums of binary terminal vertices. This argument uses only the number of chosen words and their distinct images. An arbitrary table of words need not itself be an exposed face.

## Installing every plane and ruling out the apex

Use [CANCEL's cyclic polygon and probe](../deep-summand/depth.md) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891`. For every listed pair install one image of

```math
P_p=\mathrm{conv}\{(i,i^2):0\le i\le M,\ i\text{ integral}\},\qquad
(s,t)\longmapsto sU_1+tU_2 .
```

Sum these polytopes. All contain zero. Define $`\ell`$ to read the singles with coefficients $`1,2,\ldots,2^{n-1}`$ in powers of two, and put $e$ on the first single with value one. Thus $`\ell(e)=1`$ and $`\ell`$ separates all starting generators. All listed directions lie in $`\ker\ell`$. Add the image of $`[-3,3]^D`$ under $`z\mapsto z-\ell(z)e`$, obtaining a base $K$ spanning that hyperplane. Set $`T=\mathrm{conv}(K\cup\{e\})`$. A pyramid is indecomposable under Minkowski addition up to translation and homothety by [Wang and Yost, Theorem 2(i)](https://doi.org/10.1515/advgeom-2026-0006), or by the triangular edge argument in [the earlier proof](../face-transfer/survival.md#one-addition-for-all-completions).

Any nonzero score $w$ annihilating a difference $g$ of distinct source generators strictly favors the base over the apex. Indeed $`e-g/\ell(g)`$ lies in $`\ker\ell`$, has entries of magnitude at most two and gives the same value as $e$. It lies in the relative interior of the projected box. The score is nonconstant there since a nonzero multiple of $`\ell`$ could not annihilate $g$.

Hence the first nonzero pulled score removes the apex. Every pulled score vanishes on the designated polygon. Maximizing faces of a sum add, as nonnegative deficits add. The designated polygon therefore remains whole through all restrictions in original coordinates, and the final map projects it onto the witnessed plane. This works for ties and arbitrary interleaved maps, even if the first maps already have a kernel.

## Integer probes

Pick two coordinates with a nonzero minor in the two columns $`AU_1,AU_2`$. Call the corresponding matrix $H$. For $`0\le j\le M`$, choose the price on those two entries by

```math
v(j)=\mathrm{sign}(\det H)\,\mathrm{adj}(H^\top)(6j,-3)^\top .
```

Use zero elsewhere. This is an affine line with integer samples bounded by $`12M+6`$. Its two evaluations are $`|\det H|(6j,-3)`$, so the designated support contributes $`3|\det H|j^2`$. If all previous pulled scores were zero, the same formula still works. Among at least eight terminal vertices two agree on the tested pair of entries. Their source difference is annihilated by every $`A^\top v(j)`$, which is nonzero. Thus these probes strictly favor the base as well. In both cases all remaining contributions at the samples are values of one convex function of $j$.

For clarity, the second differences are at least six before error and at least two after error. Each disjoint open interval $`(2i,2i+2)`$ between successive even samples contains a knot. On one affine interval each incoming pair at a maximum introduces at most one new crossing unless identical. Refining level by level and allowing at most $L$ pieces for the final upper envelope gives exactly the bound stated above. This is CANCEL's argument, used once for the surviving factor.

## Small dimensions and cost

If $`n\lt 3k+5`$, list all ordered quadruples of distinct source generators $`q_0,q_1,q_2,q_3`$. Put $`g_i=q_i-q_0`$. This time install the two directions

```math
U_i=g_i-\frac{\ell(g_i)}{\ell(g_3)}g_3,\qquad i=1,2 .
```

Use the same box and apex. Choose the quadruple over terminal words $`00,10,01,11`$ on the first two bits with all other bits zero. This quadruple exists since $`m\ge2`$. Use terminal prices $`6j,-3,-6j+3`$ on those singles and their product. They annihilate $`Ag_3`$ and recover $`6j,-3`$ on $`AU_1,AU_2`$. This proves the same bound including the zero-score case. Denominators are nonzero and use at most $`n+1`$ signed bits.

Each polygon uses the bounded folded lift with $`2p+2`$ inequalities from [CANCEL](../deep-summand/depth.md#a-folded-lift), a case of [Bogomolov et al., Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3). Form a product for the sum. Homogenize each bounded factor by the same mass $`\lambda\in[0,1]`$, scale constants by this mass and add $`(1-\lambda)e`$ at the output. At mass zero the recession outputs vanish. This gives the asserted inequality count. The graph is a disjoint set of fold chains and box intervals sharing the mass, with a common signed linear readout. Equations and additions can share doublings. In the large case each plane uses $`O(k^2+1)`$ listed entries and in the small case $`O(D)`$, also $`O((k+1)^2)`$ there. A bound on the binary description is

```math
O\big((D+J(p+(k+1)^2))(n+\log(2+p+J))\big)
```

including indices, the separating functional and signed rationals. It prints in polynomial time in this bound. Evaluating the original support uses the blocked folds in parallel, $`O(D)`$ box gates, one more maximum for the apex and signed affine wiring. Its depth is $`O(1+p/\log(2p))`$ with polynomial comparison cost for $`k=O(\log n)`$ and polynomial $p$. For large $n$ the displayed list of planes is independent of $n$ at fixed $k$. The added box and apex can be omitted if indecomposability is unnecessary.

The construction is an external common addition. For any supplied pair $`C_n+Q=R`$ add $T$ to each term at the above lift price per side. At every restriction the new terms are the sums of their restricted old terms with the restricted addition. No cheap lift of $R$ is assumed or produced. One can still remove the entire common addition. For invertible reparametrization $U$ transport $T$ by $U$ and scores by inverse transpose, or absorb the change in the composite map. Real maps preserve the depth statement. A terminal change of units may change an integer box. For rational maps one must pay the matrix data and denominators separately. Translating output coordinates only adds affine support terms, with shifts split consistently across a sum.

## Checks

Run `python3 -B windows.py` here. The [tests](windows.py) cover every deletion of the indicated sizes for $`(n,k)=(5,0),(8,1),(11,2)`$, with and without switching the cut reference. They check 128 cases with the squared register and a second normal giving the same face, 48 arbitrary density lists with no exposure claim, the eight-point dependence, and 45384 short-case quadruples. The two Lean files verify the incidence inequality and the minimum support argument. Numerical thresholds, the face operations, cost accounting and universal conclusion are human proofs.
