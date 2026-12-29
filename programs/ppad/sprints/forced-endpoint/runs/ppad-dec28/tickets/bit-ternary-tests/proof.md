# A ternary transcript and a binary tree

**TENSOR · bit-ternary-tests · sharing · candidate.** For the locality-two wiring of [bit-paired-features](../bit-paired-features/proof.md) at `7aba5625771b07e55519937953414764a0e50065`, allow each adaptive probe to return the complete sum modulo three of arbitrary functions of pairs of records. Even with unlimited overlap and a separate choice of tree per transcript, polynomial bond dimension requires depth

```math
t=\Omega\left(\frac{r\log\log r}{(\log r)^2}\right)
 =\Omega\left(\frac{N\log\log N}{(\log N)^3}\right).
```

Here $r$ counts independent data sites and $N$ counts printed bits. Everything is deterministic and exact. The statement holds for every Boolean completion. The auxiliary calculations through the construction of a reached square use $`\mathbb F_3`$. Only the leaf factorization uses $`\mathbb F_2`$. All logarithms below are base two unless indicated.

## Model and information costs

For each sufficiently large vertex length $m$ use two sorted names per record and four truth bits, allowing ignored names. Put $`q=2\lceil\log m\rceil+4`$ and $`N=2mq`$, with successor records followed by predecessor records. Fix all wiring before choosing a representation. The wiring is available for free.

At node $j$ the representation selects $`p_j`$ arbitrary pairs of records and one function into $`\mathbb F_3`$ per occurrence. It receives **only the sum**, with three distinct responses. Both lists and stopping may depend on the preceding responses. A repeated occurrence is charged again. The number of summands evaluated along one path is $`\sum_j p_j`$. The number of possible paths through depth $t$ is at most $`3^t`$, so a fixed-length index for the transcript costs at most $`\lceil t\log 3\rceil`$ bits, or use two bits per trit. Neither the individual values nor intermediate partial sums are available to the controller.

At fixed wiring an explicit summand needs two record addresses and 256 trits for the two four-bit truth tables as input. Listing the whole probe therefore uses $`O(1+p_j(\log m+512))`$ bits with delimiters and at most $`p_j`$ additions of trits. Without specializing the names one can store $`2^{2q}`$ trits per table. The control tree may have $`(3^t-1)/2`$ internal nodes. The theorem grants unbounded nonuniform storage and computation on past trits.

Each transcript selects a binary tree with every raw printed bit at one leaf, in arbitrary order, and tensors over $`\mathbb F_2`$. The scalar output must be correct at **every promised input reaching it**. All other entries at that transcript are free. Let $D$ be the worst bond dimension, or the worst sum of dimensions at an edge for sums of networks using the same tree there. Each edge bounds binary matrix rank by contracting the two sides. One dense tree of width $D$ uses $`O(ND^3+N\log(ND))`$ bits including labels and dimensions. No uncharged new features enter it. All these costs refer to representations of a bit, with no search task.

## A fixed graph and an adaptive cut

Use the [promised family](../bit-paired-features/proof.md#the-promised-family) and [cut extraction](../bit-paired-features/proof.md#choose-the-matching-after-reaching-a-leaf) at the revision above. We recall the reduction to specify the quantifiers and the coordinates used in the new field.

* Take the largest multiple $r$ of twelve with $`49r+2\le m`$. Fix a graph on $r$ data sites with $`b\le24r`$ edges joining every two disjoint sets of $`r/4`$ sites by at least one edge. The union of 24 random permutations viewed as edges suffices with positive probability, since $`3^r(3/4)^{6r}\lt1`$. Erase loops and repeats.
* Vertices have tags 00, 01, 10, 11 and data, check and feedback registers $`(u,c,h)`$ of lengths $`r,b,b`$. Successor tags in that order are 01, 10, 00, 00, predecessor tags are 00, 00, 01, 00. Successor data table $i$ on the tags is $`(0,x_i,1,0)`$. Checks output zero, feedback outputs $`c_e\land\neg h_e`$. Predecessor payload is $`(0,G(u),h)`$ with $`G_e(u)=g_e(u_i,u_j)`$ for edge $`e=ij`$ and $`g_e(0,0)=0`$. Any padding ignores its inputs and outputs zero in both maps.
* A mutual tail must have zero data and padding, and $`h_e=c_e\land\neg h_e`$ forces $`c=h=0`$. The only possible mutual tag transitions are 00 to 01 and 01 to 10. The zero source has predecessor itself and points to the blank tag-01 vertex. Exactly when $`G(x)=0`$, that vertex points to a tag-10 vertex. Vertices outside this path are isolated. Thus every assignment is promised with one other endpoint of colour $`[G(x)=0]`$ under the [specified conventions](../../../../../../CONTROL.md).
* Use $`g_e(a,b)=z_e(a\oplus b)`$. Both occurrences of $`z_e`$ are in one record, and each $`x_i`$ is a single raw bit. First follow the path with all data and masks zero, of length $`\ell\le t`$. Only now take its tree. Descend toward a child with the most data until it has at most $`2r/3`$ data sites. The cut has at least $`r/3`$ on each side. A maximal crossing matching has $`k\ge r/12`$ edges, since a smaller one leaves two unmatched quarters. Set all other masks and all unmatched data to zero.

Write $`x,y`$ for the two $k$-bit words in matching order and $z$ for the remaining masks. The target is agreement at the active sites. A record depends on at most one binary parameter. On these inputs each summand has degree at most two over $`\mathbb F_3`$ by interpolation on two Boolean variables. Subtract the actual answer from each sum on the chosen path to obtain polynomials $`Q_j(z,x,y)`$. Their simultaneous vanishing exactly describes that path by induction on the answers. In particular

```math
P(z,x,y)=\prod_{j=1}^{\ell}(1-Q_j(z,x,y)^2)
```

has degree at most $`4\ell`$, is the ternary indicator of the transcript, and is one at the origin. Repetition and adaptation leave this degree bound unchanged.

## The heavy mask survives

On a Boolean cube of dimension $a$ over any field, a nonzero polynomial function of degree at most $d$ is supported on at least $`2^{a-d}`$ points. Multilinearize and choose a monomial of highest degree with nonzero coefficient. Every assignment outside the monomial preserves that coefficient, hence has a nonzero extension by uniqueness of multilinear interpolation. This is also a special case of [Bishnoi et al., Theorem 1.1](https://arxiv.org/pdf/1508.06020v2#page=3).

Choose a mask of maximum weight admitting some $w$ with $`P(z,w,w)=1`$. Use one Boolean variation bit per matched site. At an active site toggle both data bits together relative to $w$, by the affine map $`v_i\mapsto w_i+(1-2w_i)v_i`$ over $`\mathbb F_3`$. At an inactive site instead vary its mask and leave both copies of the data fixed. The restricted polynomial is one at zero. Its support has size at least $`2^{k-4\ell}`$. Every surviving variation leaves all inactive sites unchanged by maximality. This gives at least that many reached diagonal words at **one mask** with inactive data fixed.

Pin this mask on both sides, wherever its two printed occurrences lie. There are $`n\ge k-4\ell`$ active sites. On them, write $`Q(x,y)`$ for the vector of the $`\ell`$ remaining quadratic polynomials. There is a Boolean word $b$ with $`Q(b,b)=0`$. Every reached pair now has target $`[x=y]`$. Our task is to find a set $S$ with $`Q(S,S)=0`$, meaning vanishing on every ordered pair. This will be a true identity submatrix of the leaf in any characteristic.

## Doubling a square while changing its base

At recursion depth $j$, some coordinates are pinned identically in both words. There are $`m'`$ free coordinates and a list of at most $`4j\ell`$ scalar affine constraints on **each word separately**, the same list on each side. Maintain a feasible Boolean base $b$ meeting the pins, the list and $`Q(b,b)=0`$. Initially the list is empty. Call all such words candidates.

Suppose two distinct candidates $x,y$ also satisfy $`Q(x,y)=Q(y,x)=0`$. Set $`d=y-x`$ in the ternary field. Pin the positions of their disagreement to the values in $x$. For arbitrary words $u,v$, the two first differences are affine, with expansions

```math
\begin{aligned}
Q(u+d,v)-Q(u,v)&=Q(x+d,x)-Q(x,x)+A(u-x)+B(v-x),\\[0pt]
Q(u,v+d)-Q(u,v)&=Q(x,x+d)-Q(x,x)+C(u-x)+E(v-x).
\end{aligned}
```

The four linear maps depend on $d$. Add the four vector equations $`A(w-x)=B(w-x)=C(w-x)=E(w-x)=0`$ to the list for a word $w$. Retain the old list. The new base $x$ satisfies everything.

For any reached pair $u,v$ in the new problem, independently add $d$ to either or both words. Each resulting word is Boolean by the pins. Both choices obey the old list since $x,y$ obeyed it. The two single changes preserve the probe vector by the displayed equations. For the joint change expand the second difference about $`(x+d,x)`$ instead. Its value there is $`Q(y,y)-Q(y,x)=0`$, and the linear increments are $`C(u-x)+E(v-x)=0`$. Thus a square in the smaller problem doubles to two disjoint copies with every cross entry reached. Iterating $h$ times gives a square of order $`2^h`$ by starting at the final base and unwinding. The blocks of changed coordinates are nonempty and disjoint.

As a first bound, set $x=b$ and vary $y$ only on a fresh pool of $`12\ell+8j\ell+1`$ free positions. The old list and the three vector equations for $`(x,y),(y,x),(y,y)`$ have a joint indicator of degree at most $`8j\ell+12\ell`$ on this pool. The support bound gives a second word. Summing the pool sizes and including the mask loss gives a finite guarantee for every $`h\ge1`$.

```math
k\ge 4t(h+1)^2+h\quad\Longrightarrow\quad D\ge2^h.
```

## A shorter move by counting nearby pairs

Define $`V(a,s)=\sum_{i=0}^{s}\binom{a}{i}`$ with out-of-range entries zero. Take positive integers $h,s$ such that

```math
\begin{aligned}
 k&\ge 4t+2hs,\\[0pt]
 V(k-4t-2s(h-1),s)&\gt 2^{4t+8t(h-1)} V(k+1,4t).
\end{aligned}
```

Then $`D\ge2^h`$. The proof allows both endpoints of a move to change from the current base.

At step $`0\le j\lt h`$, at least $`m'\ge k-4t-2sj`$ coordinates remain free. The candidate indicator uses the old list and $`Q(w,w)=0`$, hence has degree at most $`4t+8tj`$ over $`\mathbb F_3`$. It is nonzero at the base. Each candidate belongs to $`V(m',s)`$ balls of Hamming radius $s$ in the free cube. Some ball therefore contains more than $`V(k+1,4t)`$ candidates.

On these candidates take the matrix over $`\mathbb F_3`$ with entries

```math
C(x,y)=\prod_{j=1}^{\ell}\big(1-Q_j(x,y)^2\big)\big(1-Q_j(y,x)^2\big),
```

where masks and other fixed coordinates have been substituted. Its total degree is at most $`8t`$. After multilinearization group by the row monomial whenever its degree is at most $`4t`$. Otherwise group by the column monomial, whose degree is strictly less than $`4t`$. Each group has ternary rank at most one. The total number of groups is at most $`V(m',4t)+V(m',4t-1)=V(m'+1,4t)`$, taking a negative cutoff as zero.

All diagonal entries are one. If there were no compatible distinct pair, this would be an identity matrix larger than its rank bound. Hence two candidates in the ball have both cross probes zero and differ in at most $`2s`$ coordinates. This supplies the next doubling step. After $h$ steps the reached square is an identity matrix of rank $`2^h`$ **over the binary field**. No rank of a ternary matrix has been used as a bound on its binary rank.

## Depth and bond

For $`t=0`$ the whole matching gives $`D\ge2^k`$. Otherwise let $`L=k/t`$, $`b=\log L`$. When $`L\ge2^{20}`$ choose

```math
h=\left\lfloor\sqrt{Lb}/32\right\rfloor,\qquad s=\left\lfloor k/(4h)\right\rfloor .
```

Then $`h\ge b`$, $`\log h\ge b/4`$ and $`s\ge k/(8h)`$. Indeed $`h\ge\sqrt{Lb}/64`$, $`2^b/b`$ is increasing in this range, and $`h\le k/4`$. We have $`2hs\le k/2`$ and $`M=k-4t-2s(h-1)\ge k/3`$. Thus

```math
\log V(M,s)\ge s\log(M/s)\ge (k/(8h))\log h\ge kb/(32h)\ge32th .
```

Here $`\binom Ms\ge(M/s)^s`$ follows by comparing factors. Meanwhile $`V(k+1,4t)\le(e(k+1)/(4t))^{4t}\le L^{4t}`$ by the binomial theorem with weight $`4t/(k+1)`$. The logarithm of the required right side is at most $`8th+4tb\le12th`$. This proves

```math
\log D=\Omega\left(\sqrt{(k/t)\log(k/t)}\right)
```

as $`k/t`$ tends to infinity. If $`D\le N^c`$ for fixed $c$, either $`L\le\log N`$ or $`\log L\ge\log\log N`$. In the latter case $`L\log L=O_c((\log N)^2)`$ for large $N$. Since $`k\ge r/12`$ and $`r=\Theta(N/\log N)`$, both cases give the stated depth bound. This is a necessary cost. Reading the entire truth data in $`6m`$ probes is possible by taking six ternary digits for each pair of four-bit tables. A separate constant output per transcript gives bond one for any completion at the fixed wiring with potentially exponential storage. No efficiency of constructing these constants is asserted.

## Derivation and verification

The rank grouping follows [Croot, Lev and Pach, Lemma 1](https://arxiv.org/pdf/1605.01506v2#page=2) in the form applied to two separate words in [the binary ticket](../bit-paired-features/proof.md#price-the-pair-interactions). [Cohen and Tal, RANDOM 2015, Theorem 19](https://drops.dagstuhl.de/storage/00lipics/lipics-vol040-approx-random2015/LIPIcs.APPROX-RANDOM.2015.680/LIPIcs.APPROX-RANDOM.2015.680.pdf#page=15) grow affine subspaces for multiple polynomials over their ambient field. A ternary affine line cannot stay inside the Boolean cube. The closer comparison is [Alrabiah, Chattopadhyay, Goodman, Li and Ribeiro, ICALP 2022, Theorem 3 and Section 5.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol229-icalp2022/LIPIcs.ICALP.2022.10/LIPIcs.ICALP.2022.10.pdf#page=18). Their Theorem 5.2 and Lemma 5.3 use low-weight solutions in characteristic two. Here the difference of Boolean solutions may have negative coordinates. Moving the base, checking both cross entries and retaining four linear conditions lets each difference be used on a Boolean face in both words. All bounds above were derived directly. Priority for this application is open.

I authored the earlier two tree tickets. Before comparisons I predicted a square with logarithmic size of order $`\sqrt{k/t}`$ by taking disjoint blocks. The stronger ball estimate followed the local-source comparison. I expected the binary rank of the old mask to be the failing step.

[Lift.lean](Lift.lean) checks the four linear conditions and Boolean lift in `advance`, the recursion and binary factorization consequence in `squares` and `bond`, and the counting and ternary rank argument in `supplyStep`. The formal recursion assumes a supply of short compatible pairs. The formal counting lemma takes the volume, size, diameter and rank estimates as premises. The graph reduction, polynomial estimates supplying these hypotheses and asymptotic choices are hand proofs. This is internal verification. Use Lean 4.19.0 with sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Axiom reports contained only `propext`, `Classical.choice` and `Quot.sound`.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-ternary-tests
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Lift.lean")
```
