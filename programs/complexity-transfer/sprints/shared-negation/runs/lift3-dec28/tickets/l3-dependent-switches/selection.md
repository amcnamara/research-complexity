# A signed decision on the switch restriction and a smaller raw residual

Use the [same comparison and reviewed bits](transfer.md). Fix $`0\lt\delta\le1/16`$ and $`d_0=\lfloor\delta P\rfloor`$. Select a set $\mathcal J$ of at most $`O(P/A)`$ exact data weights, with $`A=\ell`$ or $`A=\sqrt\ell`$. This permits **all** data values at a selected weight, including unrelated switch wirings. Here is a single circuit on the original raw ports.

1. At selected weights it decides every promised word with at most $d_0$ omitted pairs for which $Q$ is empty or its direction space has at most $`P^{1/4}`$ nonzero vectors supported on at most $d_0$ positions.
2. It also decides the full promise outside the reviewed disagreement set. The joint price on this restriction is $`\ell-\log_2 A+O_\delta(1)`$ NOTs and $`O_\delta(P^7)`$ gates. No recognition of a distance condition is needed.
3. The undecided words have an internal two-bit test. A raw residual correct there on the closures suffices for a full decision at the cost below. This is a new use of the reviewed merge. The restriction in item 1 is **not** assumed for this full implication.

In particular one fixed template with arbitrary translations, parameters and opening orders has one data weight by [the data calculation](refine.md#scaling-and-a-limitation-of-this-extension). An installation with the [all-prefix necessity hypothesis](laws.md#dependence-and-the-two-endpoints) through $d_0$ therefore admits the stronger signed upper on this whole range, including every such residual test. It does not need a different circuit at each mask. The bound holds at every sufficiently large order with fixed $\delta$ and fixed exponent, even if the projection has an exponential number of points.

## Use raw weight once, even with many data slices

There is a selection issue in [the full monotone observation](windows.md). Paying separately for the opening rank at every data weight could cost a product in place of a sum. We replace the variable windows with one width chosen using $\delta$, and align it with a second **raw** quotient.

Choose a fixed integer $`C\ge 256/\delta`$. Take

```math
 g=\left\lfloor\ell/(8\log_2(4C))\right\rfloor,\qquad b=Cg,\qquad
 R'=\lfloor |x|/(g+1)\rfloor.
```

Use the same unions as in the [stopped recursion](windows.md#stop-at-large-unions). There are at most $`b(eC)^g=O_\delta(P^{1/4})`$ per anchor. Each terminal has at most $`3v/C\le d_0/32`$ active vertices eventually. At every input specified in item 1, the possible differences are on at most $`d_0+d_0/32`$ vertices. The [list proof](windows.md#why-there-is-no-overflow-on-the-stated-chains) uses $d_0$ throughout in place of $r$ and bounds the list even for small $r$. Thus **every** anchor uses the same width. Compute its two root answers once for each $`0\le a\le v`$ at each selected data weight.

Take the sum of the positive unary cuts of the original quotient $R$, those of $R'$, and the two guards $`[|B|\ge j],[|B|\ge j+1]`$ for each $`j\in\mathcal J`$. Call the sum $Y$ and the length of this entire bit list $M$. It costs

```math
 M=\lfloor P/w\rfloor+\lfloor P/(g+1)\rfloor+2|\mathcal J|=O_\delta(P/A)
```

entries. Use the [omitted-bit trick](refine.md#one-monotone-score) with the exact flags of $Y$ to get both signs of every entry. Consequently both quotient values and all selected data matches are available. Omitted-bit counts on $B$ at a match give both signs of the data themselves. The sum and sign tables cost $`O(P^3)`$ gates. At the matched weight let $s_B$ equal the number of enabled ports outside $T$, plus $`|T|`$. This is computed in both signs from the data. When $N$ holds,

```math
 |x|=s_B+r.
```

For $`R'=z`$ the corresponding range of $r$ is $`[(g+1)z-s_B,(g+1)z+g-s_B]`$ intersected with $`[0,v]`$. Select every anchor in this range, include the positive guard $`[r\ge a]`$ and combine as in [the rank argument](windows.md#passing-both-answers-upward), ANDing with $N$. When $N$ fails, the offset identity is unneeded. Even enumerating $`j,z,s_B,a`$ for routing takes $`O(P^4)`$ gates. There is no extra copy of the recursion per offset. Use $`D=0,H=1`$ when no weight matches. These assignments are selected by the signs already supplied. The two resulting bits are positive functions of raw inputs and selector flags.

## Where a general decision is still needed

Output

```math
 F_- \lor \big(F_+\land (D\lor (H\land G))\big).
```

It suffices for $G$ to be right on the original closures only when

```math
 (F_-,F_+,D,H)=(0,1,0,1).
```

Indeed $D$ never accepts a negative and $H$ never rejects a positive on the matched calculation. These two obligations also hold at unselected data. The agreed value is the answer, and item 1 excludes disagreement. A single constant in place of $G$ works on the entire stated restriction.

For a raw residual with $u$ binary gates and $`k\le\lceil\ell\rceil`$ NOTs use the [substitution in the reviewed replay](refine.md#one-monotone-score), now with the displayed $Y$. The addition and search only need positive unary cuts of this integer in place of the original quotient. At the end its exact flags suffice for all the routing just described. With $`h=\max(k,\lceil\log_2(M+1)\rceil)`$ and $`d=\lceil\log_2(h+1)\rceil`$ the full price is

```math
 h+3\ \text{NOTs},\qquad (2d+3)u+O_\delta(P^7)\ \text{gates}.
```

Thus $`k\le\ell-\log_2 A+O(1)`$ and $`u=o(P^8/L)`$ suffice for the literal eighth power. With $`u=P^8`$ the estimate gives only degree $`8+\epsilon`$ for every fixed $`\epsilon\gt0`$. Each implication applies order by order, so a subsequence premise supplies only a subsequence. There is no unconditional unbounded improvement for the **full** promise here. Among the first missing inputs are unselected data weights and exterior systems with large feasible projections on the terminal unions. The corresponding lower-bound transfer still requires a height test beyond [the escaped class](windows.md).
