# High rank hidden in the off-column zeros

**A necessary cancellation test for arbitrary width.** In the full sum the off-column matrix vanishes identically. Retain at most one of the two residual products per physical gate, using one common choice across all prices and columns. A graph at counting size must then expose nearly cubic off-column rank on **almost every** such choice. Even choosing a dense right basis **after** seeing the retained slots cannot remove it. The test concerns partial sums on the given graph. The choices are observations of its residuals, not new gate evaluations or claims about attainable activation patterns.

## Quantifiers and statement

Use [the signed test (1)–(3)](groups.md), with $`t,p,q`$ proportional to $`n`$, $`a=tp`$ and any fixed allowed $`C`$. Fix the graph, compatible continuations and left probes as there. More generally the argument only needs (3), linearity in the right probes, and one common ternary tag at each gate forcing every crossed slot product to vanish on equal tags. There may be arbitrary variation on either side, including the separate linear sections in (3). Write $`N_0=2^a`$ for the number of arrays. It suffices to consider $`G\le qa`$ since higher cost already reaches the cubic scale. Let

```math
 L_*=\log_2(4G/a),\qquad d=\left\lfloor\frac{a}{24L_*}\right\rfloor,
 \qquad h=\lfloor d/64\rfloor,\qquad s=p+q.                               \qquad (6)
```

The ternary records distinguish all arrays by (3), so $`3^G\ge 2^a`$, $`L_*\ge1`$. In the section version the number of right parameters $`2q`$ is at most $`s`$. In either case $`s\log(d+1)=o(d)`$ and $`G=o(ad)`$.

* Choose a list $`\mathcal H`$ of at most $`4d`$ arrays **after** the responses are fixed, but **before** choosing any right basis or slot marks. In fact independent uniform sampling of $`4d`$ arrays succeeds with probability $`1-2^{-\Omega(ad)}`$.
* Independently at each physical gate mark the first slot, second slot or neither, with equal probabilities. Write $`K`$ for the sum of marked $`T_\ell`$ on $`\mathcal H`$, as defined after (3). All rows use the same marks. For every admissible system $`w_k^\top C v_j=\delta_{kj}`$ write $`K_{kj}`$ for its array blocks. Allow any subset $`J`$ of the $`q`$ column labels and use just its principal block matrix $`K[J,J]`$.
* Except on a fraction at most $`2^{-\Omega(d)}`$ of the $`3^G`$ markings, **simultaneously** for every such system and subset,

```math
 \mathop{\mathrm{rank}}K_{jj}\ge h+1 \quad(1\le j\le q),\qquad
 G+\mathop{\mathrm{rank}}\mathrm{Off}\big(K[J,J]\big)
       \ge |J|(h+1).                                                       \qquad (7)
```

Here $`\mathrm{Off}`$ zeros the diagonal blocks, keeping all other entries. The second bound follows from the first by rank subadditivity, since $`K`$ sums at most $`G`$ outer products. On the full sum **before marking**, each diagonal block has rank at most two, all other blocks vanish, and all ties have been retained. The rank in (7) can be measured solely on the off-column partial sums, even if the diagonal blocks are discarded from the data.

For all independent orders, use the repeated arrays inside them for $`\mathcal H`$ and the literal columns. Enlargement to the whole table cannot lower the rank of the displayed submatrix. For a dense change of basis the zero test concerns the repeated subfamily or (1). This does not assume that two different literal order maps commute with the change.

## Work consequence

Suppose that on a fraction $`2^{-o(d)}`$ or greater of markings, one can find a right basis, preimages and $`|J|\ge\gamma q`$ for fixed $`\gamma\gt0`$ with off-column rank at most $`R`$. Then

```math
 (G+R)\log_2(4G/a)=\Omega(qa).                                           \qquad (8)
```

One may use the full table, or require this hypothesis on the short list in (7). For a short list it suffices that the property hold on a positive fraction of uniform lists for sufficiently large sizes. The graph and responses are fixed before sampling. A bound in expectation over marks also suffices up to doubling $`R`$, by Markov's inequality. At $`G=O(D\log D)`$ this forces $`R=\Omega(D^{3/2}/\log\log D)`$. In particular $`R\le kG`$ with $`k=o(\sqrt D/(\log D\log\log D))`$ excludes counting size, and polylogarithmic $`k`$ forces $`G=\Omega(D^{3/2}/\mathrm{polylog}\,D)`$. This permits individual labels responding densely, and large cancellations that occupy a limited joint rank. It does not assert an upper bound on $`R`$ for arbitrary graphs.

## One list carrying all the right probes

Fix $`\theta=(v,w')`$ with $`(w')^\top C v\ne0`$. A slot gives two vectors over the arrays,
$`u_\ell(\cdot,v)`$ and $`b_\ell(\cdot,w')`$. We want $`d`$ slots from **distinct** gates with the first vectors independent and the second vectors also independent, on the same list $`\mathcal H`$.

At each of the $`2G`$ slots choose either the first or the second vector. Call this choice a partition. For each array $`A`$ collect the chosen entries into $`Z_A(\theta)\in\mathbb R^{2G}`$. Its pattern of nonzero coordinates determines $`A`$. Indeed if $`A,B`$ had the same pattern then each crossed slot product $`b_\ell(B,w')u_\ell(A,v)`$ would vanish. A nonzero chosen forward entry at $`A`$ forces a nonzero one at $`B`$ and thus a zero backward entry there. The other choice works in reverse. This contradicts (3) for distinct arrays.

A space of dimension at most $`3d`$ can therefore contain at most

```math
 \sum_{i=0}^{3d}\binom{2G}{i}
 \le (2eG/(3d))^{3d}\le 2^{3a/4}                                       \qquad (9)
```

of the points. Here $`e`$ is Euler's number. For the first count, take a basis of the vanishing coordinate forms restricted to the space. Its indices determine the entire vanishing set. The binomial bound follows by weighting by $`(3d/(2G))^i`$. For the last step use monotonicity in $`3d\le a/(8L_*)`$ and $`\log_2(4e\,2^{L_*} L_*)\le6L_*`$.

We also use a polynomial count. For $`m`$ real polynomials in at most $`s`$ variables of degree at most $`b`$, there are at most $`(1+mb)^s`$ distinct zero patterns. For each realized support take the product over its indices. Evaluate these products at realizing points in order of increasing support size. This gives a triangular matrix with nonzero diagonal by containment. The products are independent in degree at most $`mb`$, with at most $`(1+mb)^s`$ monomials. This is the argument of [Rónyai, Babai and Ganapathy, Theorem 1.1 and Section 3](https://people.cs.uchicago.edu/~laci/papers/zero.pdf#page=2).

Sample $`4d`$ arrays independently with replacement. Failure of rank greater than $`3d`$ for some partition and probe means that some $`k\le3d`$ positions form a basis of the sampled $`Z`$ vectors. Fix the partition, positions and arrays at these positions. For each of the $`N_0`$ possible other arrays, form the sum of squares of the order-$`(k+1)`$ minors after adjoining its vector to these $`k`$. This is a polynomial in $`\theta`$ of degree at most $`2(k+1)`$. Where the proposed basis is independent, its zero indicates membership in the span. By the polynomial count, at most $`(1+2N_0(3d+1))^s`$ different membership sets can occur. Keep only sets arising from valid probes and independent bases. Each has relative size at most $`2^{-a/4}`$ by (9). At least $`d`$ independent samples must land inside one such set. Thus the failure probability is at most

```math
 2^{2G+4d}\big(1+2N_0(3d+1)\big)^s 2^{-ad/4}=2^{-\Omega(ad)}.             \qquad (10)
```

Fix a successful list, deleting repeats. At any valid $`\theta`$, choose an inclusion-maximal collection of slots from distinct gates independent on both sides on this list. If it has size $`r\lt d`$, then at every unused gate each slot belongs to one of the two selected spans on its corresponding side, by maximality. Choose that side. At used gates choose the forward side for both slots. All chosen forward rows lie in dimension at most $`2r`$ including the unselected siblings, and all chosen backward rows in dimension at most $`r`$. This partition has rank at most $`3r`$, impossible. This proves the desired simultaneous selection, allowing its indices to depend on $`\theta`$.

## Uniformity after the marks are revealed

For each possible selection of $`d`$ slots on distinct gates and each pair of row and column lists of size $`d`$ from $`\mathcal H`$, take the product of the two determinants of their response matrices. These are polynomials of degree at most $`2d`$ in $`\theta`$. Retain a basis of their span from this family, at most $`(2d+1)^s`$ products. For every valid $`\theta`$ some retained product is nonzero, by the simultaneous selection. This reduction precedes the marks.

Fix one retained product and the associated slots. At each of these $`d`$ gates call it free if the chosen slot or neither is marked. Otherwise its sibling is marked. The number $`m`$ of free gates has $`\mathbb E[2^{-m}]=(2/3)^d`$. Thus $`\Pr(m\lt d/2)\le(2\sqrt 2/3)^d`$. Condition on the free positions and all other marks. The free bits $`\varepsilon_i`$ for keeping the chosen slots are independent and fair. Extend by zeros to the other selected positions.

On the chosen $`d`$ by $`d`$ minor of the marked pairing at $`(v,w')`$ one obtains

```math
 M(\theta)+B(\theta)\mathop{\mathrm{diag}}(\varepsilon)U(\theta).
```

Here $`B`$ has the selected backward columns, $`U`$ the selected forward rows. All other marked contributions, including marked siblings, are in $`M`$. Entries of $`B,U`$ are linear and those of $`M`$ have degree at most two. Where the determinant product $`\Delta=\det B\det U`$ is nonzero, left and right multiplication by adjugates preserves rank and gives

```math
 F(\theta)+\Delta(\theta)\mathop{\mathrm{diag}}(\varepsilon),\qquad
 F=\mathop{\mathrm{adj}}(B) M\mathop{\mathrm{adj}}(U).                    \qquad (11)
```

All entries now have degree at most $`2d`$. Suppose rank at most $`h`$ occurs somewhere on this set of probes. Choose row and column sets $`I,J'`$ of a nonsingular minor of the actual rank $`r\le h`$ and specify the at most $`2h`$ bits there. Use the empty determinant one at rank zero. For every free $`i`$ outside $`I\cup J'`$, border the pivot minor by row and column $`i`$, both last. Its determinant is zero, and equals

```math
 P_i(\theta)+\varepsilon_i\Delta(\theta)\det(\text{pivot}),
```

where $`P_i`$ uses bit zero at $`i`$. No other unknown bit enters. Thus $`\varepsilon_i=0`$ exactly when $`P_i(\theta)=0`$. These polynomials have degree at most $`2d(h+1)`$. Their joint zero patterns cover every possibility even when the probe is chosen after all bits are known.

There are at most $`(\sum_{r\le h}\binom dr)^2\le(64e)^{d/32}\le2^{d/4}`$ pivot choices, then $`2^{d/32}`$ choices for their bits. For $`m\ge d/2`$ the remaining pattern count divided by the full $`2^m`$ choices, including these costs, is at most $`2^{-7d/32}(1+2d^2(h+1))^s`$. Union over the retained products bounds the total failure probability by

```math
 (2d+1)^s\left((2\sqrt 2/3)^d+2^{-7d/32}(1+2d^2(h+1))^s\right)
   =2^{-\Omega(d)} .                                                      \qquad (12)
```

Outside this event every valid pair has marked rank greater than $`h`$ on $`\mathcal H`$. In particular this holds on every diagonal after any admissible right change of basis. This completes (7). No probability is assumed on the actual gate signs or on endpoint continuations.

## What is priced

Marking is a test of an exact decomposition. There is no claim that the marks can be prescribed by a single price. Conditioning only on realizable gate words, sampling the two slots together, or readjusting all continuations after a mark would require other proofs. The proof works after fixing **any** responses allowed by (3). It also works simultaneously for a preselected menu of $`2^{o(d)}`$ such choices by the two failure bounds. It does not automatically handle all choices of $`C`$ in one sample. The statements for any single $`C`$ have constants independent of that matrix.

[Border.lean](Border.lean) proves the bordered determinant identity and the zero test for the hidden diagonal entry given an invertible pivot, the nonzero scale and the vanishing enlarged determinant. Pivot selection, the polynomial argument, the probability bounds and the conclusion about physical work are hand proofs.
