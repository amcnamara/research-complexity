# Independent challenges miss a word's missing links

Use [the parameters (9)](laws.md) and [the original paid layout (1)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/reserve.md) at old order $v$. Set $`k=\lceil v/2\rceil`$. For $`a=r-m`$, the **entire weight** consists of true words, since deleting one endpoint of each missing edge leaves a clique of size at least $`v-m\ge k`$ eventually. Denote the missing links by $`D_x=[r]\setminus x`$. They have exactly the allowed challenge size $m$. No encoding into extra bits or graph promise is needed.

## A pool at one uniform price

Apply each test to the physical signed rails. Let $`H_i`$ require at least $`d+1`$ positive bits in data group $i$, and $`Z_i`$ at least $d$ negative bits there. Begin every entry with the conjunct $`G=[\sum_i H_i\ge a]`$. It implies a clique on **every genuine layout** by the endpoint deletion argument, so all entries have the required soundness at $q$. There are genuine false layouts at $q$, for example all data groups at $d$ highs, all dummies high and $g$ reserve highs.

Set $`j=\lceil m/2\rceil`$ and $`t=\lceil m/4\rceil`$. The permitted circuits are a base and one alternative for each set $`K\subseteq[r]`$ of size at most $m$,

```math
 B=G\wedge\left[\sum_i Z_i\ge j\right],\qquad
 B_K=G\wedge\left[\sum_{i\notin K}H_i\ge a-|K|+t\right].
 \qquad (19)
```

Each costs $`O(r(2d)^2+r^2)`$ binary and unary gates by prefix thresholds including input negations. A threshold above the possible maximum gives zero. The same [paid positive count interface](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/decoder.md#substitute-without-changing-proof-prices) can be added once. The pool can have many members. **Selecting one after the law** incurs only its own cost. Implementing a list together charges every copy and OR.

Use [the guards and marks of (24)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/product.md#the-test-for-a-given-erasure). A compatible guess has $`c\in x`$ and $`J\subseteq D_x`$. Then $H$ gives exactly $x$. A high group has too few negatives to pass $`Z_i`$, even before marks. A low group has exactly $d$ negatives, losing one if its live position is suppressed outside the fixed set $J$. Thus for every compatible guess, deterministically for each full erasure $E$ and all placements,

```math
 B=[|D_x\setminus(E\setminus J)|\ge j],
 \qquad B_K=[|K\cap D_x|\ge t].
 \qquad (20)
```

Incompatible guesses fail the guards. In particular these are actual Boolean decisions. The high marks cannot cause a false low test to become true.

## Every independent pair of laws

For an arbitrary word law $`\mu`$, if some $K$ has $`\Pr_\mu[|K\cap D_x|\ge t]\ge1/2`$, use that $`B_K`$. Otherwise use $B$. In both cases take the $r$ guesses $`(c,\varnothing)`$ uniformly. On a product draw, in the second case the chance of $`|I\cap D_x|\lt t`$ is at least one half, by averaging over $I$ independently of $x$. On this event at least $`m-t+1\ge j`$ low tests remain before fresh suppressions. The probability of missing all of $`D_x`$ with the fresh mask is at least $`1-m\alpha`$. For either entry the overall mean is at least

```math
 \frac{a}{2r}(1-m\alpha)\ge 1/8
 \qquad (21)
```

eventually. In fact the response can be chosen from the word law alone. This includes point masses on words and challenges.

## One joint law defeats every polynomial list

Take $x$ uniform on the weight and $`I(x)=D_x`$. Even the choice of challenge is deterministic given the word. For the base, a compatible guess can succeed only if $`|J|\ge j`$ and $`J\subseteq D_x`$. For fixed $J$ of size at least $j$ this has probability at most $`(m/r)^j`$ by testing any $j$ of its elements without replacement. For $`B_K`$ a union bound on $t$-subsets gives probability at most $`\binom mt(m/r)^t`$.

For any polynomial list with $L$ entries and a union of $P$ guesses fixed before the draw, **even allowing every guess for every entry**, the probability of any possible success on this challenge is bounded by

```math
 P(m/r)^j + L\binom mt(m/r)^t=N^{-\omega(1)} .
 \qquad (22)
```

Here $`\log r=\Theta_p(\log N)`$ and $`m=\Theta(g)\to\infty`$. This also bounds the mass of words having even one successful placement on **all** challenges, allowing a different placement per challenge. No inverse-polynomial common population can survive. Fresh suppressions can only hurt. The bound includes ORs of the supplied entries, arbitrarily reselected polynomial guess menus and random choices among such fixed lists in expectation.

The restriction is essential. Rewiring the entry to output $G$ alone gives an immediate positive decision, rejecting all genuine false upper layouts. There is no lower bound for arbitrary redesign, no claim about a fixed-order unrestricted implication at an isolated size, and no conflict with [the family reduction](projection.md). The example uses an easy old weight so the entire separation is attributable to the restriction.

## Cost of replacing a random challenge by one set

Here is a separate control on [the loss (16)](laws.md#reducing-a-challenge-distribution-to-one-set). Restrict **both** entries and menus. Take $`l=\lfloor1/\alpha\rfloor`$ with $`m\ll l=o(v)`$ and weight $`a=r-l`$. Again all words are true, so use the same $G$ with this new start. Fix a word $`x_0`$ and its $l$ missing links $`D_0`$. Use the menu of all $`(c,\varnothing)`$. For each $m$-subset $K$ of $`D_0`$ offer

```math
 A_K=G\wedge\left(\bigvee_{i\in D_0}H_i\ \vee\ \bigwedge_{i\in D_0\setminus K}Z_i\right).
 \qquad (23)
```

These signs, thresholds, ANDs and ORs fit the price of (19). For every deterministic map $`x\mapsto I(x)`$ choose $K$ containing $`I(x_0)\cap D_0`$. On every other word some edge of $`D_0`$ is present. On $`x_0`$, success given compatibility is $`(1-\alpha)^{l-m}`$, bounded below by a positive constant. Thus one entry works at constant mean against every word law with that map.

Now take $`x=x_0`$ surely and $I$ uniform on the $m$-subsets of $`D_0`$. For $`A_K`$ one must have $`I=K`$. The largest single-entry success probability is

```math
 \frac{a}{r}\frac{(1-\alpha)^{l-m}}{\binom lm},
 \qquad \log_2\binom lm=Agm+O(m\log m).
 \qquad (24)
```

Use $`(l/m)^m\le\binom lm\le l^m`$. This is still inverse polynomial at the specified parameters, with the leading logarithmic cost of (16) at constant starting mean. Allowing a new guess $`J=D_0`$ for this point mass or paying for a polynomial list can remove this particular loss. The stronger separation in (22) allows new menus.

[Exact count checks](pool.py)
