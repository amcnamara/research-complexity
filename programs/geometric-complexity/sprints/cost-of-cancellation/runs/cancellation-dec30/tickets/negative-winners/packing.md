# Minimizing over all two-selector joins preserves the worst exponent

The [local test](local.md) can ignore additions that inflate global counts. There is nevertheless a simultaneous obstruction. **At budget $`a\sim cD\log D`$, the supremal exponential rate per row of the minimum local count over all standard two-selector joins is exactly the supremal rate for unrestricted shadows.** Here $c$ is any fixed positive constant, and the rate is defined over sequences below. This is an equality of extremal rates. It allows a different sequence of dimensions. It does not assert equality of finite maxima. Use binary logarithms.

## Family of prices

Use cut coordinates on labels $`0,\ldots,n`$. A word $x$ gives cut entries $`x_i`$ on $`0i`$ and $`x_i+x_j-2x_ix_j`$ on $ij$ away from zero. This is an invertible linear change. A cut is represented by sides of all labels modulo simultaneous reversal.

Consider **every** edge $e$ and every $`w\in W_e`$ where both endpoints maximize and the target maximizing face also contains the following set. For a set $B$ of at most $f$ cut labels, pin their sides and let **all other sides vary freely**. Such prices include every price exposing a standard edge join from [the two-selector construction](../merged-fan/edge.md#an-exposed-join-at-any-two-words) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa` with $f=3$, under arbitrary cut-label permutations and side complements. Indeed the entire base fixes just a root and the two selectors. Changing the root acts by XOR on the remaining coordinates. In the cut representation these transformations just permute or complement cut entries.

Let $`J_e(w)`$ count projected strict winners arbitrarily near $w$ on the open wall as in [equation (11)](local.md#which-winners-are-needed). We can require $`w\ne0`$ and restrict to exactly the standard joins, or include the whole larger family and even $w=0$. The proof works in either case.

## One negative polytope

Take any nonempty shadow of dimension at most $k$ with $N$ vertices from an extension with $s$ inequalities. Choose integers $`r,g`$ with $`r^2\ge k+3`$ and $`g\ge f+2`$. Put $`n=rg`$, $`D=n(n+1)/2`$ and $`p=\binom g2`$. There is **one full-dimensional** $Q$ with at most $`a=ps+D+1`$ inequalities such that

```math
 J_e(Q)\ge N^p\quad\text{on every edge},\qquad
 J_e(w)\ge N^{\binom{g-f}2}\quad\text{for every indicated pair }(e,w).
                                                                        \qquad (14)
```

If the input extension is a simple polytope then the output extension is also a simple polytope. Adding any other common summand cannot lower the counts certified in (14).

**Place independent factors.** Partition the $n$ nonroot indices into $g$ disjoint groups of size $r$. For each unordered pair of groups use just the $`r^2`$ displayed pair products across the two groups. In this coordinate subspace at most three independent equations ensure orthogonality to all [five price features](shadows.md#five-price-features). The two linear features already vanish on pair coordinates. Thus an affine injection on the span of the given shadow, after centering, places one copy in that orthogonal complement. All $p$ placements have disjoint coordinate supports. Add their images and a full-dimensional simplex. Product lifts give the budget and simplicity assertions. The same negative term works for every target price. In the exact-pair setting one can add it to both terms of any pair at that budget on each side.

**Ignore affected groups.** Pull the price $w$ to the cut display. Its coefficient on any edge between two labels outside $B$ is zero. Indeed the score is constant on the specified cuts. Take the mixed second difference in those two unrestricted bits with all other labels fixed. This reads minus twice the coefficient of their mutual edge. Returning to the original display, the pair-product coefficient is also zero. This argument still works when label zero is outside $B$, because the cut entries are unchanged by reversing all sides. Therefore every factor on two groups avoiding $B$ is constant in score at $w$, and at least $`\binom{g-f}2`$ factors survive whole in the winning face. For $w=0$ all $p$ survive.

**Make all choices simultaneously.** On the surviving factors the sum is a direct product in disjoint coordinates. Every tuple of vertices is a vertex, and its sum lies in the common orthogonal complement of the five price features. By the proof of [equation (6)](shadows.md#five-price-features), choose a price in $`U_e`$ selecting that tuple strictly. This works for the entire product regardless of its dimension inside the complement. Preserve these strict choices while perturbing inside $`W_e`$ to separate the distinct projected vertices of the remaining winning summands at $w$, including the simplex face and any further addition. Ties along the projection kernel can remain. The projected sum now has one winner. Two different tuples cannot yield the same projected point since at the first exposing price every decomposition of such a point would have to maximize separately. Apply (11) to return to actual prices arbitrarily near $w$. This proves (14), without adding separate costs across prices or assuming deletion of any term.

## Rates

Define $`E(c)`$ as the supremum over sequences $`k\to\infty`$, $`s/(k\log k)\to c`$ and shadows of dimension at most $k$ with budget $s$, of $`\limsup (\log N)/s`$. Define $`E_{\mathrm{join}}(c)`$ analogously with $`n\to\infty`$, $`a/(D\log D)\to c`$, requiring full-dimensional $Q$ and replacing $N$ by the minimum of $`J_e(w)`$ over the indicated family with fixed $`f\ge3`$. Use either family above. Then

```math
 \tfrac12\ \le\ E_{\mathrm{join}}(c)=E(c)\ \le\ \tfrac14\log(27/4).
                                                                        \qquad (15)
```

All statements also hold if both definitions require simple bounded extensions. The upper comparison is immediate since each count is at most the total number of vertices of $Q$. For the reverse comparison take **any** sequence in the definition of $`E(c)`$, and for large $k$ put $`r=\lceil\sqrt{k+3}\rceil`$ and $`g=\lceil\log k\rceil`$. Then

```math
 \frac{pk}{D}\longrightarrow1,\qquad
 \frac{\log D}{\log k}\longrightarrow1,\qquad
 \frac{a}{ps}\longrightarrow1,\qquad
 \frac{\binom{g-f}2}{p}\longrightarrow1.
```

Indeed $`D\sim k(\log k)^2/2`$ and $`ps\sim cD\log D`$. Apply (14) and take the limsup. The lower constant follows from the [simple cube shadow](shadows.md#producing-the-vertices) with $`m=\lfloor s/2\rfloor`$, and the upper constant from [the polar calculation](polarity.md#finite-statement). No extremizer or optimal rate between these constants is assumed.

**Scope.** The upper theorem in [the local calculation](local.md) still constrains the dimension of an exposed preimage. These products deliberately retain entire lifts of many factors. They need no genericity. The separate [open set of full-rank projections](shadows.md#restoring-full-dimension) concerns unlocalized counts. The prices in (14) must leave a large coordinate subcube free in cut coordinates. For example a face enforcing a relation inside each pair of a perfect matching of the cut labels need not do this. This is an important difference from [arbitrary signed block restrictions](../shallow-image/blocks.md). And a large winner count alone is no evidence that a cheap positive representation exists.
