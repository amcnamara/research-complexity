# Logarithmic physical probes with shared parities

Here is an alternative to [polynomial evaluation](compression.md). Local work in a communication model is free, but counting every bit read from both inputs distinguishes the constructions. We give the polynomial, field-independent list and the same directed exponents with logarithmically many physical input probes per test. This version has polynomial public advice. It also separates the moment calculation from a requirement of independent local **words**.

Use $N,r,m,D,B,F$ and the $g$ groups from the explicit construction. Each group now gets

```math
 w=80r,\qquad n=64wN,\qquad L=3gn=15360gm
\qquad (11)
```

where $n$ counts binary Index coordinates. In each coordinate Alice has one address and Bob has two table bits. All input pairs are allowed. Take the parity of the selected entries at a public set $`A_j`$ of $w$ positions in the appropriate group for logical bit $j$. For a set of logical positions $T$ write $AT$ for the symmetric difference of their sets, using separate physical indices across groups.

## Existence and resource count

We can choose the sets so that

```math
 |AT|\ge w|T|/2\qquad (1\le |T|\le N).
\qquad (12)
```

Use the [earlier parity substitution](../ge-lift-fields/condensation.md) at `5bc9b9779e659aaba87e049424b8e22fbc74686d` with new dimensions. This is the XOR recycling operation of [Berkholz and Nordström, Definition 2.2](https://arxiv.org/pdf/1612.07162v1#page=6) following [Razborov](https://doi.org/10.1145/2858790). First choose one common list of $B$ independent uniform $w$-subsets of $[n]$. For any $t$ of them, if their union contains at least $s=3wt/4$ coordinates, at least $`2s-wt=wt/2`$ occur exactly once. If the union is smaller, all $t$ sets land in some $s$-subset. For $`t\le N`$ the probability of this is bounded by

```math
 \binom ns(s/n)^{wt}
 \le (e^3s/n)^{wt/4}
 \le (3e^3/256)^{wt/4}
 \lt 2^{-wt/2}.
```

The first bound uses sampling without replacement within each set. Summing over all choices gives at most $`\sum_{t=1}^N(N^5 2^{-w/2})^t=\sum_{t=1}^N N^{-35t}\lt1`$. Fix a successful list. Moving the indices of each group to its own copy of $[n]$ maintains (12) by applying it separately in each group and adding.

The choice precedes the inputs. It takes $`O(Bw\log n)`$ public bits in addition to the group rule. We count all $n$ coordinates per group even if some are unused. A logical bit touches at most $3w$ input bits across both parties. A test touches at most $9w$ and costs at most $6w$ communication. A physical bit can participate in many tests.

For comparison, if a group contains $`b=\Omega(N^2)`$ logical positions, any binary linear map from $n$ selected bits that is onto on each $N$ of the $b$ positions needs

```math
 n\ge\log_2\binom b{\lfloor N/2\rfloor}=\Omega(N\log N).
```

Indeed all symmetric differences indexed by sets of size $`\lfloor N/2\rfloor`$ must be distinct, else a nonempty set of at most $N$ coordinates has fixed parity. Thus the per-group scale here is sharp under this local surjectivity requirement. The argument does not bound general nonlinear encodings or the number of physical probes required for arbitrary directed separations.

## Spectral estimate with overlapping words

Under uniform inputs the selected bits form an independent fair string $u$. Condition (12) implies linear independence of any $N$ or fewer masks. Thus on these positions the decoded bits are jointly fair, every local pattern is attained, and the test $H$ from [the lower bound](compression.md) has mean one.

The address and table words used for different logical positions can overlap. Projecting them as if they were independent would be invalid. Instead, for any $`t=|T|\le D+3`$,

```math
 \chi_T(z)=\chi_{AT}(u),\qquad
 \left|\mathbb E M\chi_T(z)\right|
 \le 2^{-|AT|/2}\|M\|_{\max}
 \le N^{-20t}\|M\|_{\max}.
```

The middle step is the binary Index sign calculation on the **surviving** coordinates of $AT$. One may fix all unused physical coordinates on each side first since the factors of $M$ are arbitrary. This proves (8) with the same constants. The coefficients of $ha$ in (9) were taken on the logical cube and the sum was bounded term by term, so no identification of physical frequencies is needed. This gives (10) for the entire relation, with the same labels as before. No exceptional field or characteristic enters the argument.

The [upper protocols and rectangle list](costs.md) apply with $w$ in place of $k$. When fixing an address transcript, use only distinct addresses, and discard inconsistent assignments to repeated positions. Thus the local tests have small physical support even though the global distribution of the logical word is restricted.
