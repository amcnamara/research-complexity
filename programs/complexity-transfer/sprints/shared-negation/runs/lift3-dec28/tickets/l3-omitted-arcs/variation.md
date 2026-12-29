# A matching of missing direct dependencies costs more than its size

**Candidate · circuit.** On any increasing chain of raw inputs to a Boolean circuit with $k$ NOTs, let $S$ consist of the distinct words of actual NOT **inputs**, in a fixed allowed topological order. Call $`i\to j`$ missing if $`i\lt j`$ and there is no path from the output of NOT $i$ to the input of NOT $j$ whose internal gates are all positive. A wire counts as a path. Suppose there are $r$ missing pairs with $2r$ distinct endpoints. Then for an absolute $C$

```math
                         |S|\le C\frac{2^k}{(1+r)^{5/4}} .             \qquad (1)
```

This rules out $`\Omega(2^k/(1+r))`$ as $r$ tends to infinity, including arbitrary invertible recodings, intervening gates and interleaved pairs. It makes no demand that the words are consecutive. The circuit can have any size and shared producers. The argument needs only a restriction on pairs of words.

## The restriction and many usable pairs

A word cannot decrease lexicographically along the chain. At the first differing coordinate all earlier NOT outputs agree, so only increasing raw inputs can affect the decision there. Moreover no $`x,y\in S`$ with $x$ earlier and $y$ later can have

```math
       x_j=1,\quad y_j=0,\qquad
       \{h\lt j:x_h=0,\ y_h=1\}=\{i\}                                \qquad (2)
```

for a missing $`i\to j`$. Cut the circuit at all previous NOT outputs. The positive computation of input $j$ has no port for output $i$ among its ancestors. Every other available complement either stays fixed or rises. This includes **any number of intervening losses**, and all raw bypasses increase. Thus (2) is impossible.

List the missing pairs by strictly increasing first endpoint, $`i_a\to j_a`$ for $`1\le a\le r`$. Write $A$ for the first $`\lfloor r/2\rfloor`$ indices and $B$ for the rest. We prove (1) for large $r$. At a word $`w\in S`$ call index $a$ usable if $`w_{i_a}=w_{j_a}=1`$ and some word $`v\in S`$ has

```math
              v_{\lt j_a}=w_{\lt j_a},\qquad v_{j_a}=0 .                    \qquad (3)
```

Here the subscript $`\lt j_a`$ denotes all strictly earlier positions. We never require that this alternative have the same suffix.

All but $`2^k\exp(-\Omega(r))`$ words of $S$ have at least $r/64$ usable indices in **each** half. Indeed under the uniform law on the whole cube, the count $N$ of pairs with two ones in either prescribed half is binomial with at least $r/3$ trials of probability $1/4$. Thus

```math
          \Pr[N\lt r/32]\le 2^{r/32}(7/8)^{r/3}.
```

In the binary prefix tree of $S$, let $u(w)$ count nodes with only one possible next bit on the path to $w$. Choosing uniformly at each branch and taking the only child elsewhere gives $`\sum_{w\in S}2^{u(w)-k}=1`$ for nonempty $S$. At most $`2^{k-r/64}`$ words have $`u(w)\ge r/64`$. Each pair of ones failing (3) uses a distinct such node. These estimates are additive counts on the entire cube, so no assumption about the distribution inside $S$ is used.

## A label that decreases under inclusion

For a word $z$ let $`E_a(z)`$ mean that $`z_{i_a}=0`$ and $`w=z+e_{i_a}\in S`$ with $a$ usable at $w$. There is at most one such $a$ at $z$. More generally, let $`z\le z'`$ differ only on first endpoints in $B$. Then

```math
        a,a'\in A,\quad E_a(z),\quad E_{a'}(z')
                  \quad\Longrightarrow\quad a\ge a'.                 \qquad (4)
```

To prove both claims, suppose $`a\lt a'`$. In the uniqueness claim take $z'=z$ and allow either half for either index. Use as $x$ the word $`z'+e_{i_{a'}}`$ and as $y$ the alternative in (3) for $`z+e_{i_a}`$. The earliest gain is at $`i_a`$. All differences due to the varying background lie later because all starts in $B$ follow all starts in $A$, or the backgrounds coincide. Before $`j_a`$ no other coordinate increases. At $`j_a`$ the word $x$ has bit one by disjointness of the endpoints and $y$ has bit zero. This is exactly (2). In particular no order on the **second** endpoints was used.

On every subcube varying just the coordinates $`i_b`$ for $`b\in B`$, define

```math
   F(z)=\max\big(\{a\in A:\exists z'\ge z\text{ in the subcube with }E_a(z')\}
                         \cup\{0\}\big).
```

This function is decreasing, takes values from zero to $`|A|`$, and $F(z)=a$ whenever $`E_a(z)`$ with $`a\in A`$, by (4). It is an analytic extension with no physical gate charge.

## Removing two starts and charging the variation

For each base word $z$ count the choices $`(a,b)\in A\times B`$ such that $`z_{i_a}=z_{i_b}=0`$ and

```math
             w=z+e_{i_a}+e_{i_b}\in S
                      \quad\text{has both }a,b\text{ usable}.
```

Write $t(z)$ for their count. No two choices share $b$ by uniqueness at $`z+e_{i_b}`$ and no two share $a$ by uniqueness at $`z+e_{i_a}`$. Each chosen neighbor $`z+e_{i_b}`$ has $F$ value $a$, so the $t(z)$ values are **distinct integers** at most $F(z)$. Consequently

```math
      \binom{t(z)}2\le
      \sum_{b\in B:z_{i_b}=0} \big(F(z)-F(z+e_{i_b})\big).           \qquad (5)
```

For uniform $z$ on the whole cube the expected right side equals

```math
      \mathbb E\left[F(z)\sum_{b\in B}(1-2z_{i_b})\right]
                         \le |A|\sqrt{|B|}.
```

The identity pairs edge endpoints. The bound is Cauchy–Schwarz and independence of the fair bits. Thus $`\mathbb E t\le 1+\sqrt{2|A|\sqrt{|B|}}=O(r^{3/4})`$ by convexity. Conversely each word good in both halves gives at least $`(r/64)^2`$ counted choices by deleting one usable start per half. The triple $(z,a,b)$ reconstructs $w$, so

```math
      \mathbb E t\ge (r/64)^2\big(|S|2^{-k}-\exp(-\Omega(r))\big).
```

This proves (1) after enlarging the constant for bounded $r$. The first obstruction beyond a single deletion count is (5). A dense family would require many different values of an ordered index on the neighbors of a typical point.
