# How many repetitions can a random sample see?

**RESTRICT · decision on the sampling variant.** Even replacing the full span in [the disjoint-set payment](paired.md#a-cost-bound-for-disjoint-free-sets) by a polynomial sample does not uniformly control its repeated charge. At the **same** sample size, on the **same** real full-grid dictionary, with high probability one policy hides the change of decoder from the sample and another reveals the entire repeated space. The mean sign costs agree. This separates sample behavior from a lower bound on access.

## A valid finite payment

Use $m$ inputs, $j$ outputs and $L$ decoder columns, all linear maps recovered, $`A(-x)=-A(x)`$. Subtraction on complementary binary requests always gives this odd convention. Let $n$ independent uniform anchor words be shared by all $m$ tests. For a coordinate $r$, free just $r$ and freeze the remaining coordinates to those in the anchor and to their negatives. The paired active union is formed before any projection. For anchor $x$ and $x'$ with the sign at $r$ flipped it is exactly the union at $x$ and $x'$, by oddness. The singleton rows (1) are the rows of

```math
 x_r\big(A(x)-A(x')\big)/2.
```

Write $`U_r[n]`$ for their span over the anchors, $`K_r[n]=U_r[n]\cap\ker\pi`$, $`H[n]=\sum_r U_r[n]`$ and $`K[n]=H[n]\cap\ker\pi`$. Keep the true activation probabilities $`p_i`$ for the pivot price $`\lambda`$ in (7). Define the loss

```math
 \mathcal L_n=\sum_r\lambda(K_r[n])-\lambda(K[n]).
```

For a **fixed** list, with failure probability at most $`mL\,2^{-nj/(2L)}`$,

```math
 mj/8\le\sum_r\lambda(U_r[n])\le\lambda(H[n])+\mathcal L_n\le s+\mathcal L_n . \qquad (14)
```

Indeed let $`a_{ri}`$ be the fraction of anchors whose paired union at $r$ includes column $i$. The count $`na_{ri}`$ is a sum of independent indicators of mean at most $`2p_i`$ each. Hence $`\mathbb E 2^{na_{ri}}\le (1+2p_i)^n\le 2^{4np_i}`$. By Markov's inequality and a union bound, except with the stated probability every $`a_{ri}\le4p_i+j/(2L)`$. Any pivot set of $`U_r[n]`$ retains rank $j$ at every anchor, so the sum of $`a_{ri}`$ on it is at least $j$. The stated bound gives pivot price at least $`j/8`$. Use the disjoint images in (8) for the rest. The pivot sets and even the bases of the sampled row spaces may be chosen after sampling. The probability bound on activations presumes that the list was fixed.

## Two policies on one dictionary

Take odd $`h\ge9`$, $`b=2^{2h}`$, $`j=m=bh`$, $`N=2^{h-1}`$ and $`q=bj`$. Use the four copies of the antipodal block table in [the switched example](switch.md#actual-overlap-larger-than-the-proposed-milestone-budget). Take the same four signed permutations with only linear functions in common. Use the same column sums and the same nonbinary decoder. Only the choice of a copy on binary requests changes. Both policies still use one common set for all outputs, serve the full integer grid within $`m^3`$ storage, and cost $`O(m^2/\log m)`$ in the worst case. For sign tests drop the identically zero decoder columns of the column sums and the separate nonbinary store. Thus $`L=4bjN`$. Each policy has exactly $q$ active columns at every sign word.

**Rare switch.** Keep [the rare choice](switch.md#an-exponentially-rare-change-of-decoder). With failure probability at most $`n2^{1-m/8}`$, all sampled paired tables agree with the first copy. Then $`K_r[n]`$ lies in the corresponding residual space for the unswitched table, on the first copy's coordinates. Their true weights can only have decreased. Monotonicity by (7) and the calculation after (8) give

```math
 \mathcal L_n\le \sum_r\lambda(K_r[n])\le mj(1/2-1/N). \qquad (15)
```

The span over **all** fixings, in contrast, has loss at least $`(m-1)q/16`$ for sufficiently large $h$ by (13).

**Frequent switch.** Divide the original blocks equally among the eight triples of bits. Let $`D_1`$ contain all the input positions. Let $`D_2,A,B`$ each be the union of blocks with one designated bit equal to one, using the three different bits in that order. Use the switch from (9) with $`k=2`$. In other words, use the first copy unless $`x^{D_1}=x^{D_2}=1`$, in which case select by $`(x^A,x^B)`$. All four sets have even size. Every nonzero symmetric difference has size $`m/2`$ or $m$, greater than $`2h`$. The first two sets generate every pattern on each singleton since $`D_1`$ contains every coordinate. The contrast proof of (9) therefore gives $`K_{\{r\}}=K`$ for all $r$.

The pivot lower bound in (9) still holds. Indeed in (11), conditional on all original antipodal block classes, the orientations are independent and fair. Each orientation flip changes the product on its own block because $h$ is odd. Thus the two gate signs are independent and fair even given the classes. One quarter of the orientations enter the gate. Whenever the stack is nonzero, at least one half of the orientations have a nonzero ordinary sum. Even losing all the gated orientations leaves at least one quarter. This gives exactly (11), hence (12) for every new list in the frequent policy's function space whose span contains all linear maps and whose mean $`s\le mj/128`$.

There is also an exact price in the displayed basis. The four branches have probabilities $`13/16,1/16,1/16,1/16`$. In a branch of probability $w$ every column costs $`w/N`$ since the branch is independent of its local signs. All $L$ functions are independent by the branch norm argument in [the construction](switch.md#an-exponentially-rare-change-of-decoder) and independence within each ordinary block table. Thus $`H=\mathbb R^L`$ and $`K=\ker\pi`$. Omitting $mj$ coordinates from the list leaves a pivot set of $K$ precisely when the omitted stored matrices are a basis of the data space. Indeed the coordinate projection is injective on the kernel exactly when there is no relation supported on the omission. The largest possible weight can be omitted using only the first copy, which spans the data space. Consequently

```math
 \lambda(K)=q-\frac{13mj}{16N}. \qquad (16)
```

## One sampling event for every basis

In the frequent policy every scalar entry in the whole decoder span uses at most the following common collection of Fourier indices. In each copy take the $N$ odd subsets on each of its $b$ blocks. Translate these indices by the 16 symmetric differences of the four sets in the switch. Thus a common upper bound on the number of indices is

```math
 M=64bN=16L/j.
```

For the paired singleton rows at $r$ keep the indices containing $r$ and remove $r$ from each. Denote the resulting collection by $`\mathcal S_r`$. Every entry of the paired rows is a linear combination of these characters on the frozen signs. All the function space's generators, even if chosen later, use this same collection.

For $`d=|\mathcal S_r|`$ the vector of character values has squared norm $d$ and second moment matrix the identity. If previously sampled vectors have codimension $l$, the expected squared projection of the next vector onto the orthogonal complement is $l$. The probability of increasing rank is at least $`l/d`$. Thus the expected codimension after $n$ independent samples is at most $`d(1-1/d)^n\le d\exp(-n/d)`$ for $`d\ge1`$. The empty case needs no samples. A union bound shows that except with probability at most $`mM\exp(-n/M)`$, all $m$ evaluation matrices have full column rank. This elementary estimate also follows from [Tropp, Matrix Chernoff II, Corollary 5.2, v7, pp. 20–21](https://arxiv.org/pdf/1004.4389v7#page=20) by applying the lower tail to the outer products and taking the endpoint.

On that event every coefficient row is a combination of the sampled rows, **using the same interpolation across all outputs and all columns**. Thus $`U_r[n]=U_{\{r\}}`$ from (8). Their sum contains every odd row since every odd index contains some $r$. It follows that $`K[n]=K_r[n]=K`$ for every $r$. The loss for the displayed table then equals

```math
 \mathcal L_n=(m-1)\left(q-\frac{13mj}{16N}\right). \qquad (17)
```

Even if a new list of arbitrary real linear combinations is chosen *after seeing the anchors*, as long as it still recovers all linear functions and has $`s\le mj/128`$, the same event gives $`\mathcal L_n\ge(m-1)q/16`$ for that list. Indeed interpolation still holds for its coefficient rows, and the full residual bound applies anew to its own weights. The earlier concentration bound for (14) is unnecessary in this step. This includes every invertible change of measurement basis with the inverse change of the decoder whenever the mean stays in range.

For example take $`0\lt\eta\lt1`$ and

```math
 n=\left\lceil M\ln(mL/\eta)\right\rceil .
```

Then the failure probability for interpolation is at most $`\eta`$ since $`M\le L`$. The failure estimate in (14) is also at most $`\eta`$ per fixed displayed policy since $`nj/(2L)\ge8\ln(mL/\eta)`$. At $`\eta=1/m`$, (15) and (17) hold simultaneously on the same anchors with probability tending to one. The ratio between the larger loss and the upper bound on the smaller one grows on the order of $b$. All sampling here is a proof device. Both policies are deterministic and exact for every request.

**Scope and next decision.** This defeats a uniform $`O(\sqrt m\,s)`$ bound on the sampled loss at this size for supplied policies and their comparable-cost reorganizations in the same span. The matching budget $`O(s\log(2L))`$ fails there as well. The unswitched policy is still available and uses different decoder functions. A surviving question is whether one can always reselect the **functions themselves** at comparable cost to control the overlap. Neither a smaller-sample result without the activation guarantee nor a different way of combining local ranks is excluded.

## Checks

* [Sample.lean](Sample.lean) proves the simultaneous recovery of the coefficient rows from scalar interpolation by annihilators, and the empirical pivot charge given the mass and deviation inequalities. Both Lean 4.19.0 axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The probability arguments, switch and rank bounds are hand deductions.
* [sample.py](sample.py) checks a toy with $`h=3,b=8,m=j=24`$ and four copies on two partitions, using exact integer elimination. The 16 shifts have minimum separation 12. The 40 low characters give 640 translated characters in complementary pairs. On even anchors complementary characters agree, and the singleton evaluation row differs from the corresponding character values only by the anchor's sign at $r$. The test groups the even anchors by their three remaining signs. All eight groups have rank 40 on the low characters. The eight character combinations of these signs form an invertible Walsh matrix, giving simultaneous interpolation rank 320. Independent output copies give $`s=192`$, pivot price 75 and loss 1,725 from 2,048 fixed draws. The ordinary full loss is 96. This is an algebra check below the size range of the cheap-generator estimate.
* The two policies and sample comparison are author deductions using [the paired accounting](paired.md) and [the switch](switch.md). The scalar random spanning bound is standard. No independent verdict or claim of priority is made.

From the repository root use

```sh
D=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-restrict
python3 -B "$D/sample.py"
node graph/github_math.cjs "$D/sample.md"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Sample.lean"
)
```
