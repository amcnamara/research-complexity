# Exact costs on two choices of diagonals at the same cut

There is a bank for which the choice of labels matters even after fixing a balanced cut, a disjoint linkage and a **maximum** mask. This comparison uses actual ranks. There are no constant trits to remove on the first square. Its full crossed product realizes **all** response vectors. The number of diagonal labels exceeds the number of frequencies by a superpolynomial factor.

Use the [print, normalization and three ranks](reduction.md#three-ranks-on-the-same-labels). There are arbitrarily large selectable prints with a nonadaptive linear bank of $`t=\Theta(r/\log r)`$ independent trits such that the following holds on **every** cut with at least $`r/3`$ data sites on both sides. Write $`b=\Theta(\log r)`$ and $`n=\lfloor t/2\rfloor`$ with explicit choices below.

* There is a diagonal set $X$ with **exact** parameters

```math
K=(2b)^t 2^n,\qquad h=(2b)^t,\qquad d=2^n,\qquad L=(3b)^t .
\qquad (11)
```

* Every nonempty subset $`X'\subseteq X`$ satisfies $`L(X')\ge (3/2)^t2^{-n}|X'|\gt |X'|`$. Yet $`K/h=d`$ is superpolynomial. Allowing different weights at different frequencies would give sum $`3^t`$ on $X$ by separately inverting every phase.
* On the very same active paths, keeping all other print bits pinned as before, there is also a diagonal set $Y$ of size $`2^{bt+n}=2^{\Theta(r)}`$ with every cross pair reached. Thus $`h(Y)=1`$, $`d(Y)=|Y|`$ and $`L(Y)=3^t`$. This bank forces exponential bond for every choice of tree and every completion.

These statements place a limit on transferring a successful support-rank argument to a common weight on **its own** labels. The universal question permits choosing $Y$. We first prove the matrix calculation, then realize it at every cut by the same physical bank.

## A row with just two possible phases per block

In a block use $`3b`$ matched paths. Divide their indices into $b$ singletons and $b$ pairs. To encode a symbol among these $`2b`$ choices, put ones exactly on its singleton or pair. In each of the first $n$ blocks include three more paths, with all three data bits equal to one extra free bit. Use the same encoding on both sides. The target is equality of the full words. The diagonal labels are written $`x=(s,w)`$ for a list of $t$ symbols and $n$ free bits.

On each block take the response

```math
q_j(x,y)=\sum_{i\ \mathrm{in\ block}\ j} x_i(1-y_i)
        =c(s_j)[s_j\ne s'_j]\pmod 3
```

where the middle sum uses the actual data bits along the paths, $`y=(s',w')`$, and $`c(s_j)`$ equals one for a singleton and two for a pair. The three extra paths collectively contribute zero. An invertible ternary linear recombination of these responses just permutes frequencies. Every response vector is possible by choosing equal symbols for zero and a symbol of the requisite size against a distinct symbol otherwise. The reached relation is exactly $`s=s'`$.

Every feasible matrix for $h$ is block diagonal with one nonzero block per symbol list. Taking all ones within each block gives equality in the lower bound $`(2b)^t`$. The required bit on each such block is the identity on the free words. Thus every binary filling has rank at least $`2^n`$, achieved by equality of the free words alone. This upper bound concerns only this product at this history.

### Lower bound for every single weight

Take any subset of labels and choose one representative of each occupied symbol list. There are at least $`|X'|/2^n`$ representatives. Restrict the weight and all phase matrices to this square. For any translate

```math
\alpha+\{0,1\}^t\subseteq\mathbb F_3^t
```

the sum of the ranks on its $`2^t`$ frequencies is at least the representative count.

Indeed on a fixed row, for each coordinate $j$ the two frequencies $`\alpha_j,\alpha_j+1`$ give the identical value one on a match and distinct values $`a=\omega^{\alpha_j c(s_j)}`$, $`a'=\omega^{(\alpha_j+1)c(s_j)}`$ on a mismatch. Use coefficients $`a'/(a'-a),-a/(a'-a)`$ to get one on a match and zero on a mismatch. Multiply these identities over the slots. This is a sum of the phase matrices scaled by individual row factors. The common weight factors out of the sum, leaving the identity since the representatives have distinct symbol lists and every diagonal weight is one.

Each row scaling can only decrease rank. Summing over all $`3^t`$ translates counts each frequency $`2^t`$ times. This proves the subset bound and gives $`L\ge(3b)^t`$ on $X$. [Boxes.lean](Boxes.lean) checks the two-scalar identity and the counting step with arbitrary row-scaled factorizations.

### An attaining weight

Pair each singleton symbol with a different double symbol. Give weight one exactly when the two symbol lists agree in the **pair of symbols** to which they belong at every slot. Give weight zero elsewhere, ignoring the free bits. Within one pair of symbols the trit table is

```math
\begin{pmatrix}0&1\\2&0\end{pmatrix}
```

in singleton-first order. This is a difference of two potentials, so every character table on this pair has rank one. Their products still have rank one on each full block, including the repetitions from free bits. There are $`b^t`$ disjoint blocks. Each frequency thus costs exactly $`b^t`$, giving (11). This uses one weight and works even at frequency zero.

### Another choice at the same mask

Regroup the paths within each block into triples. Put an arbitrary bit on each triple, independently on each side. Every response now vanishes on all pairs, and equality on the path data is equality of the triple words. These are the claimed labels $Y$. The all-ones weight attains the minimum, since every weighted frequency has a nonzero diagonal. No switch changes in passing from $X$ to $Y$.

## Make the blocks available after every cut

Use the top layer of 32 independent permutations in [the selectable construction](../bit-shared-transcripts/routing.md#masks-that-select-comparisons-after-any-cut) at `7a930354fed7352b06bd7f8dafb15929da95c900`. The size $r$ is a sufficiently large power of two. Keep all routing edges. For choosing observations ignore loops on the data indices and repeated unordered index pairs, retaining at most one edge per pair. The number ignored can be taken to be $`o(r)`$. Indeed the expected loop count is bounded, as is the expected number of reversed pairs within one permutation by counting transpositions. Between two different permutations the expected numbers of coincident and reversed edges are at most one each. Markov's inequality suffices. These choices only concern which quadratic terms to use.

Take $g$ the largest power of two at most $`\log_2 r`$. Uniformly partition the $`32r`$ edge positions, including those to be ignored, into $`M=32r/g`$ bins of size $g$, independently of the permutations. Take

```math
t=\lfloor M/2^{17}\rfloor,\qquad b=\lfloor g/2^{20}\rfloor .
```

We require two properties.

1. Before ignoring any edges, every collection of at least $`3M/5`$ bins joins every two disjoint quarters of the data indices by some directed edge from the first quarter into the second.
2. Give the bins ternary column vectors $`v_j\in\mathbb F_3^t`$ such that for every nonzero linear functional at least $`3M/5`$ vectors have nonzero value.

For the first property fix two disjoint quarters and a bin collection. Conditional on the permutations, if there are $H$ crossing edges from the first quarter to the second, missing all of them under random binning has probability at most $`(2/5)^H`$ by sampling positions without replacement. Average this last bound by independently marking each tail in the first quarter in each permutation with probability $`3/5`$. It is the probability of no marked edge crossing. If there are $u$ marks in one permutation, its marked images avoid the second quarter with probability at most $`(3/4)^u`$. Thus the overall probability is at most $`(17/20)^{8r}`$. Union bounding costs at most $`3^r2^M`$, which suffices since $`3(17/20)^8\lt1`$ and $`M=o(r)`$. The original property joining arbitrary input and output quarters, without bin restrictions, also holds with probability tending to one by the previous construction. Fix a joint choice including the bound on ignored edges.

For the second property independent uniform columns suffice. For each functional the number of nonzero evaluations is a sum of independent Bernoulli variables of mean $`2/3`$ each. The lower tail costs at most $`\exp(-2M/225)`$ by Hoeffding's inequality, beating $`3^t`$. Fix the columns before the input or the tree.

### Physical bank

Let $`z_i`$ denote the data bit at site $i$, $`a_e`$ the direct edge enable, and $`j(e)`$ its bin. The full response vector is

```math
\sum_{e=(i,j)\ \mathrm{retained}} v_{j(e)}\, z_i(a_e-z_j) .
```

All the differences and products take $`O(r)`$ receiving wires and $`O(r)`$ physical products. The final mixing takes $`O(rt)`$ coefficients and operations directly. Only the $t$ completed trits are exposed. Each mixed coefficient on a data bit and its own enable is specific to that edge. The selected basis below therefore also proves independence of the responses modulo affine terms. [Removing dependent square coefficients](reduction.md#prints-and-admissible-choices) retains the entire response vector at a fixed linear cost. No assumption on access to intermediate values is used.

### Selecting an induced matching in basis bins

At a balanced cut write $A,B$ for its data index sets, with at least $`r/3`$ each. In the undirected graph of retained edges each data site has degree at most 64. Choose bins one at a time to obtain a basis of their vectors. Retain $`3b+3`$ disjoint edges from each bin, directed from $A$ into $B$, with **no other retained edge** between any of the chosen endpoints.

Suppose fewer than $t$ bins have been chosen. Exclude all chosen endpoints and all their neighbors. At most $`130tg\le130r/4096`$ indices are excluded, so more than $`r/4+r/24`$ remain on each side. Take a nonzero functional vanishing on the chosen vectors. Among bins with nonzero value, property 1 and property 2 imply that a maximal directed matching between the remaining sides before ignoring edges leaves fewer than a quarter on at least one side. It therefore has at least $`r/24`$ edges. After dropping ignored edges at least $`r/32`$ remain eventually.

One eligible bin contains at least $`r/(32M)=g/1024`$ of these disjoint edges. Within this bin greedily keep one edge at a time, removing the matching edges touching its endpoints or their neighbors in the **entire** retained graph. Each step removes at most 130 matching edges, so there are at least $`3b+3`$ choices in total for large $g$. Keep that many. The functional ensures the new vector adds one dimension. This proves the selection by induction.

Use $`3b+3`$ edges of each of the first $n$ selected bins and $`3b`$ of each other selected bin. Activate those direct routes and their output tests with all other switches and data pinned to zero. Every unused observation term vanishes since at least one of its data positions is unused and its enable is zero. On the selected paths the bank is exactly the invertible linear mixing of the block responses computed above. The mask is maximum for this linkage since all paths are active and all-zero data reach the baseline. The number of used paths $`3bt+3n`$ is linear in $r$. Every asserted product is entirely promised. This completes the all-cut construction.

## Boundary of the example

The lower bound for $X$ uses the bank's fixed list of complete answers even when passing to a subset. It already holds on $X$ itself where **every** joint answer occurs, and would survive any invertible affine rebasing of those trits with replies centered. In particular the obstruction on $X$ does not rely on a constant padding coordinate. The inability to save on $X$ and the exponential saving on $Y$ can both persist after any physical redesign computing the same list. A replacement list can, for example, read the $n$ free bits of one prescribed product with sublinear additional trits. The exhibited products need not be witnesses against a replacement list. And the propagation circuit on these prints is still linear in $r$.

The proof of the wiring, joint design and counts is by hand. The two Lean reports use only `propext`, `Classical.choice` and `Quot.sound`. Replay with [the pinned toolchain](reduction.md#the-change-in-asymptotic-target).

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-common-weight
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Boxes.lean")
```
