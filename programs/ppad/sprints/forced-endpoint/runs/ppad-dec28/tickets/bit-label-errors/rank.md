# Stronger error bound from a matrix on one part of one layer

The [rectangle proof](errors.md) first answers the relative-error question by counting false positives explicitly. Here is a strengthening using ordinary real rank. At polynomial width, retaining almost every true word on each shore forces the scan to accept a superpolynomial multiple of the number of answers.

Keep all notation of the [main proof](errors.md#setup-and-the-stronger-tradeoff). In particular $`N=2^n`$, $`s=2ab`$, and $`F_A,F_B`$ are the two exclusive answer sets with the source removed. Write $`\alpha=2^{1-s}`$. For any sequence of these instances at fixed caps and polynomial scan width,

```math
\liminf_{n\to\infty}\frac{|F\triangle G|}{|F|}\ \ge\ 2^{-2ab}.
```

In fact if $`|G|/N`$ is at most polynomial in the old dimension then

```math
\liminf_{n\to\infty}\ \frac{\max(f_-^A,f_-^B)}{N}\ \ge\ \alpha .
```

Thus an allowance of polynomially many false positives **per answer** still forces substantial loss of real answers on one shore. For affine layer images, including the flag construction, the relative-error lower bound improves to $`1/2`$ and is sharp for the class.

## Real matrix statement

For a real array $Z$ on the entire enlarged cube put

```math
L=\max\left(1,\frac{\sum_y Z(y)^2}{N}\right),\qquad
d_D=\frac{1}{N}\sum_{u\in\{0,1\}^n} (1-Z(L_D(u)))_+ \quad (D=A,B).
```

Here $`L_D`$ encodes the **whole** layer, $`x_+=\max(x,0)`$, and the sum defining $L$ includes all illegal words. Take any order. Write $W$ for the maximum of one and all real matrix ranks across its prefix cuts. For each fixed $`0\lt\eta\lt\alpha`$,

```math
\max(d_A,d_B)\le\alpha-\eta
\quad\Longrightarrow\quad
\ln(2WL^2)=\Omega_{a,b,\eta}(B_0).
\qquad (5)
```

The same implication holds for the maximum cut rank of any tree of degree at most three with the coordinates as leaves. The graph parameter $`B_0`$ is unchanged. The assumptions do not bound entry magnitudes separately.

For $`Z=1_G`$, rank is at most scan width along the scan order. We have $`L=\max(1,|G|/N)`$, $`d_A\le(f_-^A+3)/N`$ and $`d_B\le(f_-^B+2)/N`$. These inequalities give the result on omissions for polynomial $L,W$ by taking arbitrarily small fixed $`\eta`$. To obtain the unconditional liminf on total error, it suffices to consider subsequences on which the ratio is bounded. On these $`|G|=O(N)`$ automatically. Use $`|F|=2N-5`$ and the fact that total error is at least the larger of the omission counts.

## 1. A correlation inequality

At one cut, for rectangular real matrices $Z,T$ of the same size, use the Frobenius inner product and norm. Then

```math
\langle Z,T\rangle^4\le
\mathrm{rank}(Z)\,\|Z\|_F^4
\sum_{i,k,j,l} T_{ij} T_{kj} T_{il} T_{kl}.
\qquad (6)
```

Indeed let $P$ project orthogonally onto the column space of $Z$. Apply Cauchy–Schwarz twice.

```math
\langle Z,T\rangle^2
=\langle Z,PT\rangle^2
\le\|Z\|_F^2\|PT\|_F^2
=\|Z\|_F^2\langle P,TT^\top\rangle
\le\|Z\|_F^2\sqrt{\mathrm{rank}(Z)}\,\|TT^\top\|_F .
```

Square and expand. For $T$ indicating a set of words, the four-entry sum counts **ordered pairs of its words for which both complementary splices also belong to the set**, with repetitions allowed. The test matrix $T$ below is chosen for the particular cut, layer and round. It need not be recognized by the scan.

## 2. Many witnesses survive on a selected slice

Use the two-way checks from [Section 1 of the main proof](errors.md#1-packing-at-one-cut), including every inverse helper row. They characterize the whole layer image. Take a set of $p$ zero pins from previous rounds on one shore $D$ and a packing of $`t\gt0`$ active checks with disjoint free supports. Each has a full support of size at most $s$, and the free part is nonempty. For each check fix one failing ordered pair under the zero pins.

Now let the $p$ pins take **arbitrary common values** $z$ in the pair. A check keeps its witness on its free support when its own pinned support receives zeros. The fraction $`q(z)`$ of checks keeping their witnesses has mean at least $`2^{-(s-1)}=\alpha`$ over uniform $z$, since any check reads at most $`s-1`$ pins. No disjointness of the pinned parts is needed.

Let $`d(z)`$ be the mean deficit $`(1-Z(L_D(u)))_+`$ conditional on the labels at these pins equalling $z$. Its mean over $z$ is $`d_D`$. Consequently there is a common choice with $`q(z)-d(z)\ge\eta`$. For this choice both $`q(z)\ge\eta`$ and $`1-d(z)\ge\eta`$. Use the entire set of $`N'=N2^{-p}`$ layer words with these pin values for $T$. Then

```math
\langle Z,T\rangle\ge (1-d(z))N'\ge\eta N'.
```

This step uses the actual approximant only through its correlation on the selected slice. The pins permanently added after the estimate will still be **zero** pins. The slice used for counting need never be the zero slice of the current pins.

## 3. Counting four entries and paying for the pins

Draw two independent uniform labels with the selected pin values. For each surviving check its prescribed pair on the free part occurs with probability at least $`2^{-2s}`$. These events are independent across surviving checks. Each forces failure of the corresponding layer check on the first splice. Such a splice cannot belong to the selected part of the layer, even if it is accepted or belongs to the other layer. This is why no opposite-shore guard or estimate on illegal entries of individual rectangles is needed here.

The four-entry count in (6) is at most $`(N')^2\exp(-2^{-2s}\eta t)`$. It follows that

```math
(\eta N')^4\le W(LN)^2 (N')^2\exp(-2^{-2s}\eta t),
```

so

```math
t\le \frac{2^{2s}}{\eta}
\big(\ln(WL^2)+2p\ln 2+4\ln(1/\eta)\big).
\qquad (7)
```

The estimate is also true for an empty packing. This explicitly pays for selecting a potentially tiny slice. The number $p$ occurs **additively** after taking logs.

## 4. Returning to the graph

At this cut take a maximal packing in each round and set all its unpinned support labels to zero. As in the [closure argument](errors.md#2-exact-closure-obtained-from-the-approximate-scan), every still active check loses at least one free label. Starting from $`p=0`$ there are at most $s$ rounds, each increasing $p$ by at most $`st`$. By (7) the number of pins per cut and shore is at most $`C_{a,b,\eta}\ln(2WL^2)`$ for a constant independent of the graph size, order and padding. This is because the recurrence multiplies the previous count by a fixed constant only a fixed number of times. No assumption on the number of pins was needed inside (7).

The remaining conclusion is exact closure under any two-word splice respecting the resulting zero pins. Partition into blocks with at most $`B_0`$ marked decoder names each, cutting only after a full group of marks. For a tree, root by subdividing one edge and cut whenever the remaining descendant weight first exceeds $`B_0/2`$ in postorder, with marked leaves of weight one and other leaves of weight zero. This gives at most $`2bM/B_0`$ cuts as in the [padded tree proof](https://github.com/amcnamara/research-complexity/blob/b18d259f30e0b8d2ca3ce52c66028fcac476b477/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/rank.md#count-cut-edges-by-marks-and-protect-only-old-labels). Take the union of the pin sets and add the input labels needed to recover one incident edge per pin. Replacing each descendant side in parent-before-child order gives all block mixtures, since each two-way splice preserves layer membership and those incident edges preserve the original pins. With $`\ln(2WL^2)\le c B_0`$ for a sufficiently small positive constant the enlarged pin budget therefore meets [Section 3 of the main proof](errors.md#3-applying-the-two-layer-obstruction), giving its contradiction. This proves (5).

## The permutation case

If either direction of the whole-cube bijection has locality one, that direction consists of distinct literals by bijectivity. Fixing zero rules out negations. Both directions then permute coordinates. Every active check on one shore can read **only one distinct label**, since the two edges compared are at the same vertex there. The fixed helper and colour checks do not fail. Thus no active check can read a previous pin on that shore, and $`q(z)=1`$ for every $z$ whenever $`t\gt0`$. The argument works with $`\alpha=1`$, giving the lower bound $`1/2`$ on the limiting error fraction. Conversely with identity names one can recognize $`F_B`$ alone, grouping by right vertex and excluding the two known common words. This takes constant width and misses exactly $`N-3`$ words. Permuting this order and checking the extra constant bits also works after any such change of names.


## Affine layers and the flag control

Suppose the two whole layer images are affine spaces over the binary field. This holds for the [centered flag involution](https://github.com/amcnamara/research-complexity/blob/b18d259f30e0b8d2ca3ce52c66028fcac476b477/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/flags.md) on the unary inputs, since each original proposal is affine and all flag updates use XOR. It also holds after any affine relabelling with zero padding. Matrix ranks in the following argument are over the reals.

Apply (5) to the exact indicator of $F$. Its normalized squared mass is at most two and its layer deficits are at most $`3/N`$. Hence at some cut its rank is $`2^{\Omega_{a,b}(B_0)}`$. Adding the two layer indicators and correcting at the two common words and source gives this indicator. By subadditivity of rank, at that same cut some full layer indicator $T$ has rank $`R=2^{\Omega_{a,b}(B_0)}`$ as well.

As in the [affine cut calculation](https://github.com/amcnamara/research-complexity/blob/ee0f279163595e89a1c6e626baa75f1609b490a5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/boundary.md#cancellation-at-one-cut), this matrix consists of disjoint row and column blocks. Translate to the direction space, then take cosets of the sum of its subspaces supported entirely on one side or the other. Each coset is an all-one rectangle. Sharing a row or column would identify the cosets. All rectangles have equal dimensions and rank one, so there are $R$ of them and each has $`N/R`$ entries. A pair of supported entries has both splices supported exactly when it belongs to the same rectangle. Thus the four-entry count in (6) is $`N^2/R`$.

For $`Z=1_G`$, (6) now gives on this shore $D$

```math
\frac{|G\cap L_D(\{0,1\}^n)|}{N}
\le\left(\frac{W(|G|/N)^2}{R}\right)^{1/4}.
```

With polynomial $`W,L`$ this is exponentially small in $`B_0`$. Even if the scan discards exceptional labels of its own choosing, it must omit at least $`N-3-N2^{-\Omega_{a,b}(B_0)}`$ genuine answers on that shore. The lower bound on the liminf of relative total error is therefore $`1/2`$ by the bounded-subsequence argument above. Identity achieves this limit for the class. If either locality bound is at most two then the corresponding permutation is affine. In fact each output bit is balanced under the uniform full cube, and any balanced Boolean table on at most two input bits is a literal, XOR or complemented XOR. The inverse of an affine bijection is affine too. Hence this sharp one-half result covers all such caps. The [nonlinear control](phase.md#saving-one-input-by-choosing-the-order) at $`t=1`$ gives $`1/4`$ with cap four. Thus replacing a completion that accepts many inconsistent flag settings by one that rejects almost all of them cannot retain almost all the true labels at low width.

## Formal coverage

[Moment.lean](Moment.lean) proves (6) for rectangular real matrices with arbitrary finite index types and expands the four-entry sum. The orthogonal projector calculation adapts the earlier [square trace proof](https://github.com/amcnamara/research-complexity/blob/4e115524d3e2a8ea9409e849668d567129e931f8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-width/Cap.lean) to rectangular matrices. The correlation argument uses a different test matrix and two applications of Cauchy–Schwarz. The selected-slice and probability arguments, application to scans and asymptotic consequences are hand proofs.

On Lean 4.19.0 with the local [mathlib revision](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b), `proj`, `fourth` and `four_entries` report only `propext`, `Classical.choice` and `Quot.sound`. Run from the repository root.

```sh
p=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-errors
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --trust=0 -j1 -t0 -DwarningAsError=true "../$p/Moment.lean"
)
```
