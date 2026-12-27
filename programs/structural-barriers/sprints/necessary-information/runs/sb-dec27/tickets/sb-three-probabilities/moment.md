# The price of a third group

Take the binary erasure experiment in [the parent](../sb-erasure-mean/result.md) at `baedee31fb2cdcf83f2ee19cdc805eea8895dece`. Write $T$ for actual joint success, $R$ for success when only all-receiver rows remain shared, and $S$ for the [minimum-count center experiment](../sb-erasure-mean/center.md). The latter shares rows received by one minimum-count center, with all other occurrences independent. We use $S\ge R$ at fixed masks and fixed common values. Here is a sufficient comparison for $T\ge S$ with **three** types. It separates the cost of arbitrary group sizes from a single third-order term.

## Conditional laws

Give receivers independent continuous uniform marks and choose the lowest mark among those of minimum reception count. Given the chosen center, its mask $A$, its mark $u$ and its successful row values, the other masks are independent. For $`a_0=|A|`$, each other receiver's mask has its original weight multiplied by

```math
w(m)=\mathbf1_{\{m\gt a_0\}}+(1-u)\mathbf1_{\{m=a_0\}}
```

and normalized. This is the [random tie argument](../sb-erasure-mean/channels.md). For type $p$, the probability of each mask of size $m$ is proportional to $w(m)p^m(1-p)^{N-m}$. Let $H_p$ denote the probability over this mask of selecting a spanning set in a **given** full row matrix. The rows outside $A$ are still independent uniform. The conditional actual success is the expectation of the product of the $H_p$ with repetitions, and the conditional center success is the product of their separate means. A failing center contributes zero to both.

One can compare either over the entire remaining matrix or at one exposure of a fresh row. At one exposure, keep the previous values and average all future rows independently inside each $H_p$. Proving the product comparison at each such exposure makes the expected product of the conditional means nondecreasing. With at most two surviving types [the earlier argument](../sb-erasure-mean/channels.md#joint-success-versus-the-center-experiment) applies. In what follows divide each of the three scores by its own mean at the comparison in question. Zero means are trivial.

## A weighted third moment suffices

Write the three normalized nonnegative functions as $f,g,h$, with multiplicities $a\ge b\ge c\ge1$. This order is by multiplicity, independently of reception probability. Put $d=\max(0,a-b-c+1)$. Then

```math
\mathbb E[f^a g^b h^c]-1\ \ge\ a(\mathbb E[fgh]-1)-d(\mathbb E[gh]-1). \qquad (1)
```

Use arithmetic-geometric mean on $a$ numbers. Use one copy of $f^a g^b h^c$, $d$ copies of $gh$, $a-b-d$ of $g$, $a-c-d$ of $h$ and $b+c-a+d-1$ of one. All counts are nonnegative and the product is $(fgh)^a$. Subtract constants after taking expectations. [Three.lean](Three.lean) verifies the pointwise step for positive arguments by logarithms. Continuity or a zero left side in the arithmetic-geometric mean comparison takes care of zeros.

Thus when $a\lt b+c$ one only needs $`\mathbb E[fgh]\ge1`$. Even for larger $a$, the excess over one need only cover the fraction $d/a$ of the pair excess for the other two types. Pair correlation itself is nonnegative by [the one-row proof](../sb-erasure-mean/responses.md#two-different-counts-suffice-for-the-covariance-step).

For comparison, without a fixed center even three arbitrary independent mask laws satisfy $`\mathbb E[fgh]\ge\mathbb E[gh]`$ under normalization by their unconditional single probabilities. At fixed masks, factor off the first receiver [as a pivot](../sb-erasure-mean/flags.md#proof-of-the-probability-comparison), with no common rows reserved. Any row outside the pivot is shared by both remaining receivers or is private, so the outside kernels coincide. This argument needs no splitting of rows seen by the pivot. Average over independent masks. The scalar result then proves a product-of-marginals lower bound for arbitrary multiplicities. The assigned $R$ shares more than the product of marginals does. The conditional comparison is the important one.

## One exposure in characters

For one uniform binary row $y$, each normalized score has the form

```math
f(y)=1-\sum_{v\ne0}F_v(-1)^{v\cdot y}
```

with $F_v\ge0$ and $\sum_v F_v\le1$, and similarly $g,h$ with vectors $G,H$. Indeed a fixed mask and fixed other values require either a constant decision or avoidance of one hyperplane. Extend the arrays by zero at the zero index. The pair excesses are the scalar products. In the triple expansion only triples with vanishing sum survive beyond pairs. Using (1), it suffices that

```math
\sum_{v,w}F_vG_w H_{v+w}\ \le\ F\cdot G+F\cdot H+(1-d/a)G\cdot H . \qquad (2)
```

This inequality is trilinear in the **unnormalized** scores after multiplying through by the three means. For instance the first scalar product then has the mean of the third score as a factor. Consequently it suffices to check (2) separately at three fixed mask sizes, letting each mask be uniform of that size. The actual Bernoulli comparison averages these inequalities with the common truncation above. A negative term before this average does not establish a negative comparison. Dropping the nonnegative last term gives a sufficient test independent of multiplicities.

## Checks and limits

[moments.py](moments.py) uses [the parent enumeration](../sb-erasure-mean/finite.py) at the pinned revision. It sums the left side of (2) by integer arithmetic and compares to the two smallest pair terms with means restored. At $N=9$, dimensions two through six, 42947 triples including repetitions pass this stronger test. The maximum ratios to the sum of the two smallest pair terms are respectively $1/9,1/7,3/20,4/27,1/7$. These sizes already have a proof in the parent. The test distinguishes this third-order criterion from the previous coefficient order.

For the [prefix of length seventy](../sb-erasure-mean/obstruction.md) in dimension five, the reciprocal comparison fails at counts five and six. At counts five, six and seven the normalized triple is $23848445470685/21953133816029$, strictly above the largest pair $48517469/47153341$. The script verifies both assertions.

For an adverse control take the three nonzero vectors in a binary plane as the fixed prefix. Each of three receivers sees a different prescribed prefix vector and also $y$. Each succeeds with probability $1/2$, every pair with $1/4$, and all three with probability zero. This disproves a deduction from pair covariance alone. It fixes different requests at the same count and gives no counterexample for the assigned independent channels.
