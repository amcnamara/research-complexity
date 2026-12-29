# Removing mixed settings rules out exponential mass in the parity list size

**Candidate for [mass](../../../../../../OBLIGATIONS.md).** Let a whole independent Boolean cube print promised unary descriptions by literals and constants. If $s$ is the minimum number of printed literal products modulo two and the vertex width $m$ is polynomial in $s$, then the minimum exact real absolute mass is at most

```math
 2^{O(\log^3(s+1))}=2^{o(s)} .
```

In fact disjoint products with unit positive coefficients suffice. Thus an exponential rate in $s$ requires dropping at least one hypothesis. The [earlier mixed construction](https://github.com/amcnamara/research-complexity/blob/1e0b9841b4de6db68597632f3439e74ff58ac086/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unary-gap/costs.md) attains $`(3^s-1)/2`$ at polynomial width using the freedom on mixed inputs.

**The new upper bound cannot be reduced to a polynomial in general.** On [one sequence of entirely promised faces](blocks.md) of polynomial width, the minimum exact real literal mass is

```math
 2^{\Theta((\log s)^2/\log\log s)} .
```

A single affine indicator on the same printed bits suffices there. Even under [fixed positive pointwise error](error.md) below one half the literal mass on these faces is superpolynomial in $s$. These lower and upper rates leave the optimal subexponential bound open. All logarithms in the size bounds are base two.

## What is priced

Use the [source and mutual-edge conventions](../../../../../../CONTROL.md). For each size choose two maps $`S,P`$ on $m$-bit vertices. Each output is a constant or a function of one named vertex bit. Across the raw data cube each cell of the **printed** maps is a constant, a data bit or its complement. Names may change. At every raw setting the source is valid and every other endpoint, of either type and in any component, has the same first bit. No external restriction on the data or extra input is permitted.

One fixed finite sum per size must give that bit on the whole image. Off the image the sum is free. A product may conjoin arbitrarily many literals of the binary print, including name fragments, arities and tables. It need not certify a colour on its own. Coefficients may be chosen afresh for the two prices, with no randomness, error, extension variables, shared computations or threshold at the output. Count nonzero terms over $`\mathbb F_2`$ and separately sum absolute real coefficients of arbitrary precision after collection. Charge the empty product when used. The results still hold for a free constant, as detailed below.

Write $`w=\lceil\log_2(m+1)\rceil+3`$ for the record width with a one-bit arity, a one-based name field and two table bits. There are $`N=2mw`$ printed bits at fixed dimension. A fixed header has no effect on either minimum. Discard unused raw coordinates, leaving $`n\le N`$ visible independent bits. Every product pulls back to zero or one cube. Conversely each visible bit has a fixed representative cell up to negation. Substitution in either direction never increases either cost, so the two minima agree with the respective raw minima. This accounts for arbitrary redesign and for all repetitions of a data bit.

## From unary records to a short constant face

The [earlier projection obstruction](https://github.com/amcnamara/research-complexity/blob/1e0b9841b4de6db68597632f3439e74ff58ac086/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unary-gap/projection.md) used a short constant face to save the largest coefficient of the XOR expansion. Here we use such a face at **every residual function** in a new partition. The [three-step calculation](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/wires.md#why-three-successor-values-suffice-for-affine-maps) gives the underlying endpoints.

After any partial assignment, let $`u=S(0),v=S(u),t=S(v)`$. For one chosen input, fixing a whole output record costs at most $w$ further data bits. The name in that record determines the next record backwards, so a coordinate of a composition of length $k$ costs at most $`kw`$ bits to freeze. This allows complemented copies, repeated names and maps with arbitrary input occurrence.

1. If $`P(v)\ne u`$ somewhere, choose a failing coordinate $i$ at that setting. Fix the records determining $`P(v)_i,u_i,u_1`$. They cost at most $`(3+1+1)w`$. Throughout this face $u$ is a sink of the fixed colour.
2. Otherwise the first equality holds throughout. If $`P(t)\ne v`$ somewhere, fix $`P(t)_i,v_i,v_1`$ at a failing coordinate. The cost is at most $`(4+2+2)w`$. The vertex $v$ is a sink distinct from zero because it has an incoming edge.
3. Otherwise $u$ and $v$ are both heads and tails throughout. They are distinct since $`P(u)=0`$ and $`P(v)=u\ne0`$. Unary maps are affine over the binary field. Hence the fixed point sets of the two compositions are closed under threefold XOR. Zero is a tail and has no incoming edge. Thus $`u\oplus v`$ is a nonzero tail by closure on $`0,u,v`$. If it were a head then closure on it and $`u,v`$ would give zero as a head. It is an extra source. Fixing $`u_1,v_1`$ costs at most $`3w`$.

In each case all remaining inputs are promised. The identified endpoint therefore certifies their common **answer value**, even if its remaining coordinates vary. This is where mixed settings could invalidate the restriction argument. No bound on the cost of finding a failing input is assumed.

## Accounting for the entire parity list

Apply the [conversion lemma](conversion.md) with $`h=8w`$ and $`\ell=\lceil\log_2(s+1)\rceil`$. On each restriction the parity price, allowing an offset, drops on at least one branch of some free variable by a fraction at least $`1/(16w)`$. The proof telescopes the changes when pinning a constant face. It allows a fresh minimum list at every stage. There are at most $`B=(16w-1)\ell`$ marked drops along a path. The exact real mass $L$ satisfies

```math
 L\le\sum_{j=0}^{\min(n,B)}\binom{n}{j}\le(n+1)^B,\qquad
 \log_2(1+L)=O\big(1+\log^2(m+1)\log(s+1)\big).
```

The construction pays for any constant on the real side and works even if $s$ is measured with a free offset. If $s$ tends to infinity and $`L\ge 2^{c s}`$ for a fixed $`c\gt0`$, this forces $`m\ge2^{\Omega(\sqrt{s/\log(s+1)})}`$. In particular the previous additive saving is now a rate obstruction at polynomial width.

[Unary.lean](Unary.lean) proves the power bound through `price` from the record, source, colour and parity assumptions. For the exact formal scope, prior comparisons and replay, see [verification](evidence.md).

## Consequence for the investigation

The full unary promise is a different domain. The [affine-term comparison](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/unary.md) studies a single representation on **all** promised descriptions as a function of $N$. Its injection and permutation choices may be coupled across records. A lower bound on that domain does not price a single entire literal face in terms of its own optimal parity list. Conversely our upper bound is per image and supplies no common list for a union. Every literal product is also an affine test, so the upper bound carries over in that direction with $s$ still measured in **literal** products. The lower bounds need their specific dictionary.

The block family has linear Boolean gate cost in its visible bits. Its superpolynomial literal cost in $s$ is also superpolynomial in $N$ on the chosen sequence since $`N\le s^{O(1)}`$. Thus an efficient Boolean computation on such a face need not flatten to polynomial literal mass. This leaves the unrestricted separator question open. A separate test for the remaining rate gap would bound the number of marked drops more tightly for functions coming from the two successive mutuality tests. The block lower bound must survive any proposed improvement.
