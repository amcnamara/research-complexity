# Boolean answers cost linear degree under the sink cap

**Result.** At locality $`K=2`$, write $`n=\lfloor m/2\rfloor`$ for $m$ vertex bits. On the source-valid domain with at most $n$ sinks, the minimum real multilinear degree in the labelled endpoint indicators is

| Allowed answer on mixed graphs | Degree with the cap |
|---|---|
| Any real | $1$ |
| In $`[0,1]`$ | $`\Theta(\sqrt n)`$ |
| In $`\{0,1\}`$ | **$`\Theta(n)`$** |

In every row the answer must be the exact common first bit when all endpoints other than the distinguished source agree. The last lower bound is new relative to [the square-root estimate](https://github.com/amcnamara/research-complexity/blob/d9e8c96b346244a2c02eeb9e41f99de25ce0ff90/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-degree/proof.md). The essential change is to make **quadratically many names available** while realizing only sparse lists. Booleanity is a polynomial identity. It continues to longer lists even when those lists need not occur in a graph.

## Domain and quantifiers

Use [the source convention](https://github.com/amcnamara/research-complexity/blob/859628ee8495bbc88271a49909d0d9dbc79f85e8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-model/proof.md). An edge goes from $x$ to $`S(x)`$ exactly when $`P(S(x))=x`$. Both printed maps have at most two input names per output bit. We require $`P(0)=0`$, $`S(0)\ne0`$ and $`P(S(0))=0`$. Write red for first bit one and blue for zero. The known source zero is omitted. For every nonzero vertex there are separate bits for being a genuine source and a genuine sink. Isolates, loops and internal vertices contribute neither. With $k$ sinks there are $`k-1`$ other sources by degree balance.

One real polynomial $F$ per width must work for every graph in the domain. Its coefficients may depend arbitrarily on individual names. Count the maximum number of distinct indicators in a monomial, with no cost for coefficients or number of terms. There are no partner, wiring or proposal bits among its variables. All restrictions below keep the actual names. We make no assumption of permutation invariance, no choice of a representative answer on mixed rows, and no assumption on the answer outside the specified domain.

The name condition matters. For example, if a matching construction marked each sink name with whether its partner was zero, summing the marked red sink indicators would answer correctly and be Boolean on that family at degree one. A projection that recovers the cell from such a name would preserve answers but lose the degree argument.

## From short lists to all balanced lists

Use the [fixed grid names](grid-names.md) with parameter $`r\ge2`$. Increase their absolute constant $C$ to an integer at least two. Take $`r=\lfloor m/C\rfloor`$, padding with zero outputs. We need only sufficiently large $m$. Thus $`r\le n`$. Set $`M=r^2`$. For each $`1\le k\le r`$ all of the following rows are actual graphs.

* Select any $`k-1`$ of the $`M-1`$ blue sources.
* Independently select any $k$ of the $M$ sinks of colour $b$, for either $`b\in\{0,1\}`$.

Let $`F_b(A,T)`$ denote the restriction to the chosen source set $A$ and sink set $T$ in these names, with all other indicators zero. Assume the Boolean requirement and suppose for contradiction that $`2d\lt r`$ for the degree $d$ of $F$. For the short lists both

```math
F_0=0,\qquad F_1^2-F_1=0 \qquad (1)
```

hold, by agreement on blue rows and Booleanity on red-sink rows. At $`k=1`$ we also have $`F_1=1`$ by agreement.

Each identity in (1) extends pointwise to **every** balanced pair of subsets up to $`k=M`$. Indeed, choose an anchor sink and a bijection from the source pool onto the other sinks. Let a free bit at each source choose that source and its corresponding sink, always including the anchor. Each left-hand side becomes a polynomial of degree at most $`2d`$ on an ordinary cube, after multilinearization. It vanishes at every weight from zero through $`r-1`$. Every coefficient is determined by the values on subsets of its support by inclusion-exclusion, so the polynomial vanishes everywhere. Any balanced row fits such a choice of anchor and bijection. The bijection here only parametrizes a subcube, and its choice need not agree with any graph's edges.

## The long grid

Independently and uniformly sample the two subsets of the required sizes for each $`1\le k\le M`$. Subtract the mean of $`F_0`$ from the mean of $`F_1`$, using the same source names. As in [the earlier moment calculation](https://github.com/amcnamara/research-complexity/blob/d9e8c96b346244a2c02eeb9e41f99de25ce0ff90/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-degree/proof.md#the-missing-grid-point), this gives a polynomial $Q$ of degree at most $d$. Source-only terms cancel. Each remaining term for $h$ specific sources and $`j\ge1`$ specific sinks of a single colour contributes a signed coefficient times

```math
\frac{\binom{k-1}h}{\binom{M-1}h}
\frac{\binom{k}j}{\binom Mj}.
```

Thus $`Q(0)=0`$ formally, $`Q(1)=1`$ on the actual singleton rows, and $`0\le Q(k)\le1`$ for the entire integer grid by (1). The means need not be Boolean.

Equivalently, one can use just three univariate polynomials. The means of $`F_0,F_1,F_1^2`$ have degrees at most $`d,d,2d`$. Equality of the last two and vanishing of the first hold at $r$ consecutive sizes, hence everywhere. At each longer size the second moment is at least the square of the first moment by nonnegative variance. Equality of the two moments therefore puts the first moment in the unit interval. This alternate proof uses Booleanity on individual short rows **before** averaging.

For completeness apply the [classical Markov inequality](https://web.vu.lt/mif/s.jukna/boolean/Nisan-Szegedy.pdf#page=8) on $`[0,M]`$ to $`H=2Q-1`$. Write $D$ for the maximum absolute derivative and $L$ for the maximum absolute value there. The jump gives $`D\ge2`$, and the nearest integer gives $`L\le1+D/2\le D`$. Thus

```math
D\le\frac{2d^2}{M}L\le\frac{2d^2}{M}D,
\qquad r^2=M\le2d^2.
```

This contradicts $`2d\lt r`$. Consequently $`d\ge r/2=\Omega(m)`$. No long list has been assumed realizable, and the polynomial's values at malformed graphs have never been used.

## Matching costs and unrestricted counts

On **all** graphs under the cap, truncate inclusion-exclusion for the existence of a red sink at order $n$. At most $n$ sink indicators can be one, so this gives a Boolean polynomial of degree at most $n$ with the correct promised answers. The signed red sink count minus red source count costs degree one with arbitrary real extension, and both promised bits occur. The [interval upper bound](https://github.com/amcnamara/research-complexity/blob/d9e8c96b346244a2c02eeb9e41f99de25ce0ff90/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-degree/range.md) gives degree at most $`\lceil\sqrt{4n-2}\rceil`$ on the same capped domain. The earlier square-root lower bound applies there. Inequalities on the short grid do not give the polynomial identity in (1).

Without any sink cap the Boolean **lower** bound $`\Omega(m)`$ still holds by restriction. For $`N=\Theta(m\log m)`$ printed bits this is $`\Omega(N/\log N)`$. The [signature-count ceiling](https://github.com/amcnamara/research-complexity/blob/d9e8c96b346244a2c02eeb9e41f99de25ce0ff90/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-degree/proof.md#what-changes-with-the-requirement) gives $`O(m\log m)`$ even for arbitrary Boolean assignments on realizable signatures. The interval lower bound $`\Omega(\sqrt m)`$ also survives, and the same Boolean ceiling is available. The capped upper bounds do not settle either unrestricted optimum. The free real formula still works, as does degree one over the field of two elements by red endpoint parity. The real obstruction uses real polynomial degree. It supplies no unrestricted time or printed-circuit bound.

[Verification, comparisons and smaller families](checks.md) · [Ordinary signed weights, geometric cancellation and exact thresholds](signed.md)
