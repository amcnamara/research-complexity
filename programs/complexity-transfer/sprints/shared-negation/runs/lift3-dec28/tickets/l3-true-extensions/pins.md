# A test with fixed counts and a positive control across the whole band

Use the [actual branch and representation (3)](quotient.md). Here is a subfamily where both the lower test and the cost of escaping it can be checked. Everything is over the binary field. Matrices are fixed before circuit design. There is no randomness at evaluation.

## The correlation

Take even $`n=\Theta(\sqrt P/\ell)`$ with a small fixed multiplier and $`m=n/2`$. There is an $m$ by $n$ matrix $H$ with these three properties for $`\eta=1/100`$ and $`h=\lfloor\eta n\rfloor`$.

1. Any at most $h$ columns are independent.
2. Deleting any at most $h$ columns leaves row rank $m$.
3. For every subset $I$ of positions, the columns on $I$ have rank at least $`\min(|I|,m)-h/4`$.

Indeed take independent uniform entries. The first failure probability is at most $`2^{-m}\sum_{a=1}^h\binom na`$, by testing nonzero short sums. The second is at most $`2^{m-n}\sum_{a=0}^h\binom na`$ by testing nonzero row combinations. Each binomial sum is at most $`2^{n/10}`$ for large $n$ by $`\binom na\le(en/a)^a`$. For the last property orient each submatrix as $a$ by $b$ with $`a\ge b`$, transposing if necessary. A rank deficit at least $`j=\lfloor h/4\rfloor+1`$ requires a $j$-space in its kernel. If $`j\le b`$ there are at most $`2^{bj-j(j-1)}`$ possibilities by counting ordered bases, each killed with probability $`2^{-aj}`$. Even after a factor $`2^n`$ this tends to zero.

Put $`K=\ker H`$. Two consequences will be used. For uniform $x$ in $K$, the coordinates are $h$-wise independent and uniform by property 2, which permits every assignment on the retained small set with the same number of extensions. For any $`b\le h/2`$ and $`b\le |I|\le n-b`$,

```math
 \max_z\Pr\left[\sum_{i\in I}x_iH_i=z\right]\le 2^{-b}.             \qquad (4)
```

Indeed the sum is uniform in the intersection of the column images for $I$ and its complement. Every vector of this intersection admits both representations, hence a preimage in $K$. Its dimension is the sum of the two ranks minus $m$. It equals the smaller side size if that size is at most $h$, and is at least the smaller size minus $`h/2`$ otherwise. Any fixed translation of $x$ preserves both probability bounds.

## One actual color

Use two permission columns per position in $`\mathbb F_2^n\oplus\mathbb F_2^m`$,

```math
 a_{i,0}=(e_i,0),\qquad a_{i,1}=(e_i,H_i),\qquad
 \tau=(\mathbf1,0).                                               \qquad (5)
```

The first component forces exactly one choice per position in a successful sum. Write $`z(y)`$ for the actual raw word enabling option $`y_i`$ only, at every position. Its sign is positive precisely for $`y\in K`$. Every nonempty set of at most $h$ changes of option at a positive word gives a negative by property 1. All signs here and below mean actual membership in the appropriate closure, by the [placement](../l3-slack-sets/host.md#statement). This uses both directions of that placement, since absence from a span alone would not guarantee membership in $V$ on a general physical word.

The $`2n`$ columns and $`O(n^2)`$ ones fit [(2)](quotient.md#exact-representation-on-the-concentrated-placement). Use the [good block](../l3-slack-sets/transfer.md#exponentially-many-choices-on-one-range) starting at $`w\in[P/4,P/2]`$ and keep its width $W$, remainder $a$ and length $`d=\lfloor u/16\rfloor`$. Put both options of each position in the same eligible group, using one group or distributing the positions evenly among any $`k_0=\Theta_C(u)`$ eligible groups with $`k_0\le\lfloor W/8\rfloor`$. Both choices of placement work. Set the constant raw weight contribution to $`w-n`$. In group $i$ with $`q_i`$ positions, require $`q_i+\Delta_i`$ enabled options, with $`\Delta_i\ge0`$ and $`\sum_i\Delta_i\lt d`$. Quantify over **all** settings at these counts.

At $`\Delta=0`$ take the missing vector and add the balanced allocation of $a$ among any fixed $T$ of size $`\lfloor W/8\rfloor`$ containing the used groups. This gives the same live vector and color throughout. The slack increases there by exactly $`\Delta`$ from the initial allocation, each initial share at least two. The margins and exterior signs are those of the [true support test](../l3-slack-sets/reserve.md#the-sufficient-hypothesis). The old rank and feature rank are fixed at the bottom layer and constant together on a common subinterval of $`\Omega(u)`$ weights by the affine count laws. The component rank is zero. In particular at all $`z(y)`$ every group total, earlier selector and exterior sign is identical. We do not freeze other positive preprocessing on the strength of these counts.

The test can also be put at **every** weight of this band in a single placement. Add $d$ zero columns in a used group, unchanged lower endpoints. For total increase $`j\lt d`$ turn on the first $j$ of them permanently in that test. They leave the projected dependencies of the options unchanged. This covers every layer of the common subinterval, even if it misses the bottom layer. More generally distribute $d$ extra zero columns per used group to permit every allocation, still within (2). Freeze the extra bits for each test. Both closures and the affine count laws still apply.

## An escape using projections of the positive inputs

In fact this whole restricted band, including arbitrary settings of any extra permissions just described, has a single cheap positive decision. First require at least one option per position, else success is impossible. On passing this guard there are fewer than $d$ positions with both options. The following construction uses only the upper bound on that number. It also works for total increases below $`2W`$ by changing $d$ to $`2W`$.

Fix a family of sets $J$ of $`\lfloor h/2\rfloor`$ positions so that every set of at most $d$ positions is contained in one of them. Size

```math
 N=O\left((4/\eta)^d (d+1)\log n\right)                         \qquad (6)
```

suffices. A uniform such set covers a prescribed $d$-set with probability at least $`(\eta/4)^d`$ for large $n$, as $`d=o(n)`$. Independent trials and the union bound over at most $`n^d`$ sets prove existence. Projection of $K$ off any $J$ is injective by property 1. Fix a linear left inverse on the image, extended linearly to the whole coordinate space off $J$.

For each $J$ OR the following two positive tests.

* At least one position **outside** $J$ has both options.
* Apply that fixed linear map to the option bits off $J$ in both polarities, using the two options as the two inputs. Check that the result belongs to $K$ and that at every position its indicated option is allowed.

For the second test each binary sum uses constant many AND and OR gates to give the two output bits for equality and inequality. A coordinate and its opposite therefore cost $`O(n)`$ even for dense maps. Check $H$ in the same way. The permission comparison at each position uses an OR of two conjunctions. AND the results of all trials with the initial guard. Where the first test fires, there is no correctness assumption on the second.

On success every trial without a double outside $J$ sees the exact projection of any successful choice. Its extension is that choice. Conversely at least one trial contains all doubles in $J$, so acceptance after the guard produces an actual feasible choice by the second test. These arguments cover settings with missing pairs, conflicting permissions, and all allocations at once, on both signs. By monotonicity the same circuit works on the upward and downward closures generated by these restricted positives and negatives, respectively.

The cost is $`O(Nn^2+n)`$ physical positive gates with zero NOTs. The data of (5) and the positions are fixed on this restriction. For the prescribed $d$, even $`2^{O_C(u)}`$ copies plus the earlier $`O_C(P^7)`$ preprocessing fit $`P^8`$ with a sufficiently small linear multiplier on $u$. This does **not** choose among different physical placements. For the general quotient in (11), the first missing premise is a mandatory choice at each private coordinate with only a small excess of options. In (17) even the zero columns can absorb the weight constraint. Also two positions with identical second columns in (5) already destroy injectivity for an omission containing both. Thus (6) by itself gives no continuation for the full promise.
