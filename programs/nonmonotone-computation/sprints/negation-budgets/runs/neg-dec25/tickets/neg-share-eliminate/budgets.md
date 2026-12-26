# Removing one NOT at a higher budget

This is a consequence of the [logarithmic cost comparison](price.md). It uses a single increasing output throughout. A deterministic lower bound compares exact circuits on both sides. A randomized lower bound compares distributions on both sides, with pointwise success at least $`2/3`$ and size and NOT caps on **every** trial.

Let $`a\gt1`$ and the integer $`d\ge1`$ be fixed. Let $`p=p(N)\ge0`$ be integer valued, with $`p=o(\log N)`$. Write $`q=p+d`$. For each of the two models, at infinitely many lengths $N$ there is a total increasing bit of size at most $`N^a`$ with $q$ NOTs for which every implementation with $p$ NOTs in the same model needs size at least

```math
N^{a\,2^d-o(1)}. \qquad (13)
```

In particular deleting just the last allowed gate costs nearly a square in the worst case at **each** of these budgets. For $`p=0`$ the [main comparison](price.md) already permits exact source versus randomized recovery. That mixed-model assertion is not needed here for $`p\gt0`$.

## A rank test for OR

A score for a bit $f$ means $`2r+f`$ where $r$ has integer values from zero to $W$ and every threshold of the score has a positive circuit. Call $W$ its width. The even cuts show $r$ is nondecreasing. We use the following special case of [Fathi, Lemma 8 and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9).

Suppose $f$ is OR of $t$ disjoint copies of a nonconstant increasing bit $h$. If $`W\lt t`$ and each cut costs at most $P$, then $`M(h)\le P`$. Initially set all blocks low. With earlier blocks fixed at no points and later blocks zero, vary the next block. Let $l$ be the rank before varying it. If every no point on this block keeps rank at most $l$, the odd cut at $`2l+1`$ computes $h$, since all yes points have rank at least $l$ by monotonicity of rank. Otherwise fix a no point of rank greater than $l$. There cannot be $t$ such increases. [Rank.lean](Rank.lean) checks this extraction and the strict width inequality used below.

Conversely if each copy has width $w$ and per-cut cost $K$, use total rank $`r=\sum_i r_i`$ of width $tw$. Count the even cuts positively. At total $g$ recover an entry by OR over $`j=0,\ldots,w`$ of its odd cut at $`2j+1`$ AND the test that the other ranks sum to at least $`g-j`$. This vanishes below total $g$. At equality only the correct $j$ contributes. OR over entries and include $`[r\ge g+1]`$ for the odd cut of $f$. This gives all cuts together in size $`(K+1)\,\mathrm{poly}(t,w)`$ with an absolute exponent. See Fathi, Proposition 11. Bisection recovers the answer with $`\lceil\log_2(1+tw)\rceil`$ NOTs.

## Apply the test

Use the unpadded parent $h$ of (4) with $`b=2^d`$, so that $`M(h)\ge K^{b-o(1)}`$ and the input length $`m=K^{o(1)}`$. There is a score of width $`b-1`$ with per-cut cost $`O_d(K)`$. The rank is the index of the weight subinterval, clamped at the extremes. The rank thresholds are weight comparisons and the odd cuts are the clipped child functions themselves.

**Exact circuits.** Take $`t=2^p`$. The width of the sum is $`2^p(2^d-1)\le2^q-1`$. Conversely a size-$`u`$ circuit with $p$ NOTs has a score of width at most $`2^p-1`$ with cuts of size at most $u$ by the [frozen transcript argument](../neg-share/proof.md). Therefore $`u\ge M(h)`$.

**External mixtures.** Now take $`t=3(2^p-1)+1`$. Its total width $`W=t(b-1)`$ satisfies

```math
3(2^q-1)-W=3\cdot 2^p+2b-5\gt0.
```

The [scalar pairing construction](../neg-share-coins/examples.md) uses $q$ NOTs. It retains $`\min(W,2^q-1)`$ of the descending pairs in the score table and fills discarded pairs with one common fair bit. If some pairs are discarded, a uniform rotation gives success at least $`(1+(2^q-1)/W)/2\ge2/3+1/(6W)`$. Taking a uniform draw from a power of two at least $`12W^2`$ modulo $W$ costs at most $`1/(12W)`$ in probability. Thus finite fair external bits suffice.

Conversely a size-$`u`$, $`p`$-NOT trial for this OR yields an exact score of width $`3(2^p-1)=t-1`$ by [scalar rounding](../neg-share-coins/proof.md) at `8a3f769a31d621bcd1869125fb84b309f1337f4e`. Use the single-address list good on all $tm$ bits. Its length is polynomial in $`tm,2^p`$. Each sample needs $`O(2^p)`$ frozen cuts costing at most $u$ each. Positive counting and comparison cost only a polynomial in the list length and $`2^p`$. In particular each final cut costs $`(u+1)\,\mathrm{poly}(tm,2^p)`$, **linear** in the supplied size plus one. The OR test gives this same upper bound on $`M(h)`$. The rounding and pairing arguments are previous hand results. Their exact constants matter for this application.

## Length and order of choices

Use ignored bits only after constructing the OR. The lower argument first fixes them, so rounding is charged on $tm$ inputs. For both upper bounds there is a fixed $C$ depending on $d$ with total size at most $`CK\,2^{C(p+1)}`$, including bisection or pairing. Choose the least integer $`N\ge K^{1/a}`$ such that

```math
CK\,2^{C(p(N)+1)}\le N^a.
```

Such an $N$ exists and has $`N=K^{1/a+o(1)}`$. For every fixed $`\xi\gt0`$ the integer $`\lceil K^{1/a+\xi}\rceil`$ eventually qualifies since $`p(N)=o(\log N)`$. No monotonicity of the allowance is required. It follows that $`tm=K^{o(1)}\lt N`$, so padding is legal. The lower bound $`u+1\ge K^{b-o(1)}`$ now yields (13). Every fixed parameter choice gives an unbounded sequence of lengths. All subproblems use the external sparse input of (4).

## The distinction between fixed and growing budgets

For **any** integer allowance $`w(N)`$ tending to infinity there is a nonuniform increasing family of size at most $`N^a`$ using at most $`w(N)`$ NOTs whose randomized positive size is superpolynomial in the sense of having no polynomial upper bound. For each $j$ apply the exact-source, positive-trial bound in (2) with fixed budget $j$ and take a strictly larger qualifying length where $`w(N)\ge j`$ and $`R(f)\gt N^j`$ (start with $j$ sufficiently large). Use zero at other lengths. This diagonal claim concerns a sparse sequence of lengths. It gives no uniform family or eventual lower bound at all lengths.

In contrast a universal polynomial bound for eliminating **one** NOT on increasing targets would automatically handle each fixed number, with a degree allowed to depend on that number. Indeed an exact fixed-budget circuit has a score of constant width. Clip $f$ to any interval of ranks by zero below it and one above. These functions are increasing. On singleton ranks they are the odd cuts. Two adjacent clipped functions combine with one NOT on their rank boundary, just as in (4). Apply the hypothetical elimination bottom up for constantly many stages. This also handles each fixed external trial budget by scalar rounding first. Thus no universal degree independent of the fixed allowance is possible, even if polynomial elimination of the last NOT holds.
