# A bounded completion needs growing degree in the endpoint indicators

**Yes, already at locality two.** Put $`n=\lfloor m/2\rfloor`$ for $`m\ge4`$. Any real polynomial of the labelled source and sink indicators that gives the exact common bit on agreement and a Boolean value on every source-valid input has degree

```math
d\ \ge\ \sqrt{n/2}.
```

The same conclusion holds for the larger class allowing the full interval $`[0,1]`$ on mixed inputs. In the [two-name encoding](matching.md) of length $`N=\Theta(m\log m)`$, this is $`\Omega(\sqrt{N/\log N})`$. The bound concerns the degree of the answer **as a function of endpoint indicators**. A single printed table bit suffices on the witnessing family.

The **signature** records which nonzero vertices are sources and which are sinks. The argument compares two distributions of signatures that use the same source names. Each sink-dependent term then vanishes at a formal zero-sink point. At one sink the comparison must already change by one.

## Model and tradeoff

Use the [exact model](https://github.com/amcnamara/research-complexity/blob/859628ee8495bbc88271a49909d0d9dbc79f85e8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-model/proof.md). For every nonzero vertex $v$ let $`u_v`$ indicate a genuine source and $`w_v`$ a genuine sink. An isolated vertex, loop or internal vertex gives two zeros. The distinguished blue source at zero is omitted. At each fixed width one multilinear polynomial $`F(u,w)`$ is chosen before the description. Coefficients may depend arbitrarily on the vertex names, with arbitrary signs, support and real precision. There are no wire bits, partner names, auxiliary variables or randomness. Degree counts the largest number of distinct indicators in a monomial after multilinearization.

Require exact agreement when every nonzero endpoint has the same first bit. Suppose the values on mixed graphs are in $`[-B,1+B]`$ for some $`B\ge0`$. No conditions on malformed or invalid-source inputs, or on unrealizable assignments of indicators, are used. Then

```math
n\le 2(1+B)d^2. \qquad (1)
```

In fact this uses only matchings with at most $n$ sinks. [A converse](range.md) gives degree at most $`\lceil\sqrt{4n-2}\rceil`$ for interval answers on **all** source-valid graphs with at most $n$ sinks. It also matches the tradeoff in (1) up to constants in $`1+B`$ on this restricted domain. The interval upper bound does not assert Booleanity.

## Two averages on actual graphs

Fix either colour $`\sigma`$ for the nonzero sources. For each $`1\le k\le n`$ choose independently and uniformly

* a subset $A$ of $`k-1`$ out of the $`n-1`$ source names $`p_i^\sigma`$,
* a subset $T$ of $k$ out of $n$ sink indices.

Evaluate $F$ twice using the same $A,T$, once with sink names $`q_j^1`$ for $`j\in T`$ and once with $`q_j^0`$. Let $`Q(k)`$ be the expected first value minus the expected second value. The [sorted matching construction](matching.md) realizes each row by tables of locality two, including all auxiliary states. Matching zero to the first selected sink leaves no fixed winning name in these indicators. The probability distributions are proof devices.

For $`k=1`$ both rows are promised, so $`Q(1)=1`$. For every $k$, one row is promised. If $`\sigma=0`$ the second value is zero. If $`\sigma=1`$ the first is one. In both cases

```math
-B\le Q(k)\le1+B.
```

In particular no symmetry of the chosen completion or its coefficients has been assumed. For Boolean answers the average may be fractional.

## The missing grid point

Write $`(x)_{\underline j}=\prod_{i=0}^{j-1}(x-i)`$, with empty product one. Compare a single monomial on the two rows. Terms involving any unavailable indicator in both rows vanish. A term with no sink indicators cancels. A term asking for sinks in both colour pools vanishes on both rows. Every remaining term specifies $h$ distinct nonzero sources and $`j\ge1`$ distinct sinks of one colour, with $`h+j\le d`$. Its contribution, apart from its coefficient and the sign for the chosen sink colour, is

```math
\frac{(k-1)_{\underline h}}{(n-1)_{\underline h}}
\frac{(k)_{\underline j}}{(n)_{\underline j}}.
```

These are the inclusion probabilities for those particular names. They follow by counting subsets containing them, and are zero when too few names are chosen. The denominators are positive. Independence is essential here. Tying the two lists together could reveal a distinguished sink from the absent matching source.

Consequently $Q$ extends to a real polynomial of degree at most $d$ with **$`Q(0)=0`$**. The zero comes from the sink factor in every surviving term. This is a polynomial evaluation only. There is no need for a graph with a negative number of sources, or for a constraint at any such point. The unit jump from zero to one has been obtained despite having only nonempty lists of sinks.

## Quantitative bound

Use the classical Markov inequality as in [Nisan and Szegedy, 1994, Theorems 3.3 and 3.4](https://web.vu.lt/mif/s.jukna/boolean/Nisan-Szegedy.pdf#page=8). For $`H=2Q-1`$, let $M$ be its maximum absolute value and $D$ its maximum absolute derivative over the **real** interval $`[0,n]`$. The jump gives $`D\ge2`$. At every integer in this interval $`\lvert H\rvert\le1+2B`$. Every real point is within one half of such an integer, whence $`M\le1+2B+D/2`$. Markov after scaling the interval gives

```math
nD\le2d^2M\le d^2(2+4B+D)\le 2d^2(1+B)D.
```

Division gives (1). Thus even an arbitrary, position-dependent choice between the two legal Boolean answers on **each** mixed signature cannot restore constant degree. The proof uses a range constraint at precisely the step bounding $M$.

## What changes with the requirement?

| Allowed answers on mixed inputs | Consequence |
|---|---|
| Arbitrary real numbers | Degree one is exact on the full promise. Sum red sink indicators minus red source indicators. Both promised colours occur, so constants fail. |
| Interval $`[0,1]`$ | Degree at least $`\sqrt{n/2}`$ on the full domain. Order $`\sqrt n`$ suffices under the sink cap. |
| Boolean values over the reals | Same lower bound. Under the cap, truncating the inclusion-exclusion expansion of “some red sink exists” at degree $n$ suffices. A matching Boolean upper bound is open here. |
| Boolean values in characteristic two | Degree one suffices even without a sink cap. Sum both red indicator types in $`\mathbb F_2`$. The parity is forced on agreement. The real range inequality has no counterpart in this calculation. |

There is a nonconstructive ceiling for the full real Boolean problem as well. If there are $L$ distinct realizable signatures, any Boolean assignment to them has a polynomial of degree at most $`\lfloor\log_2 L\rfloor`$. Otherwise some nonzero signed row weights annihilate every monomial up to that degree. Annihilating through degree $e$ needs support at least $`2^{e+1}`$. For $`e=0`$ this is balance. For larger $e$, choose a bit splitting the support, multiply each test of degree at most $`e-1`$ by that bit or its complement, and apply induction on both sides. This proves the ceiling by finite-dimensional linear algebra. In a fixed-width $N$-bit encoding $`L\le2^N`$. No efficient representation or evaluation follows.

[Comparisons, verification and scope](checks.md) · [Explicit tables](matching.md) · [Range construction](range.md)
