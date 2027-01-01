# Common positive rows across mutually excluding endpoint choices

**Candidate under [faces](../../../../../../OBLIGATIONS.md).** In one redesigned pair of polynomial total cost, the same original positive row indices must be active and independent across exponentially many different edge choices. Every such edge still has factorially many charged target facets. At these facets both endpoints of every other marked edge strictly lose. No subexponential list of negative points can witness the retained tests even at just one of the edges.

## What can be chosen first

Fix the [model and two-part layout](rows.md#a-single-face-with-two-families-of-tests) in the join at any initially prescribed edge $e$. Within the first ordinary mode, for every subset $`S\subseteq[m-1]`$ of size $`\lfloor(m-1)/2\rfloor`$ mark the edge $`e_S`$ between payload words $S$ and $`S\cup\{m\}`$. These are actual target edges, since pinning all other bits exposes just these two words. The base and all other labels including the mode are fixed in those words. There are

```math
            M=\binom{m-1}{\lfloor(m-1)/2\rfloor}=2^{\Theta(n)}
```

marked edges. They are auxiliary edges, distinct from $e$. For $`e_S`$ fix the first selector order to put $S$ first in increasing order, then label $m$, then the remaining labels in increasing order. Allow all $`N'=(m!)^{t-1}`$ choices of the other orders $`\pi'`$ and all $`H=\binom{k}{k/3}`$ sets $A$ of the second part. Every corresponding facet contains the initial edge $e$ and both endpoints of $`e_S`$. In the first mode its unique winning payloads of the two marked sizes are those endpoints. Thus **neither** endpoint of any other marked edge belongs to it.

Fix a single pair and the two lifts as in [the rank argument](rows.md#exact-model), with $`b\le n^p`$ for fixed $`p\gt2`$. Use any one of the allowed prices per test $`(S,\pi',A)`$, in particular actual ambient facet prices. For each edge use any common list $`V_S`$ meeting its negative winning faces. This can be all negative vertices or just one arbitrary chosen negative vertex per test, with repetitions suppressed. Choose the positive preimage table on $`X\times V_S`$ once for this edge. Even separate tables on different edges are allowed. In particular the assertion holds for the single full table of the assignment. Choose the positive certificates arbitrarily and, for each, fix **any** paying circuit on $`G(X,V_S)`$ inside it as in [the first restriction](rows.md#first-restriction-giving-a-facet).

## Assertion

There are disjoint sets of positive indices $J,L$, **the same sets** for $`2^{\Omega(n)}`$ of the marked edges, with

```math
 \begin{aligned}
    |J|&=\Omega_p(n/\log n),\\[0pt]
    |L|&=\Omega_p(n/\log n)
      \quad\text{and one can take }|L|=\Omega_{C_1}(n)
                  \text{ if } b\le C_1D\log D .
 \end{aligned}                                                       \qquad (9)
```

At every retained edge these sets lie in the chosen paying circuits on a subfamily with $`2^{\Omega(D\log D)}`$ distinct choices of $`\pi'`$. For **each** of those order choices, the subfamily includes $`2^{\Omega(n)}`$ choices of $A$ for which every negative witness list has size $`2^{\Omega(n)}`$ or greater. These are lower bounds on counts. No assertion of disjointness among negative winning faces is needed.

The common indices have the following ranks **at each retained edge**. Let $`X_P`$ denote the entire prefix part $`d=0`$ of $X$, while $`X_2`$ uses the disjointness columns of the other part.

* $J$ gives independent rows on $`W(X_2,V_S)`$. Moreover at every retained test its rows occur together inside one positive circuit on this mixed space contributing to a disjoint entry.
* $L$ gives independent rows on $`G(X_P,V_S)`$ even modulo the span of the rows of $J$ restricted there. They occur together in a positive circuit for that prefix space paying target slack.
* Consequently $`J\cup L`$ is independent on $`G(X,V_S)`$. A dependence would first lose the $L$ coefficients by restriction to the prefix space and then the $J$ coefficients on the mixed space.

These are properties of fixed physical inequalities. The two smaller circuits need not be equal or have disjoint supports. Positive coefficients, bases and preimages can change between tests as allowed above. Independence is on the stated lists, with no claim that trimming those lists to the retained subfamily preserves it.

## Proof

**Availability on one edge.** The proof of [equations (6)–(7)](rows.md#proof-by-two-successive-restrictions) applies with $`N'`$ choices of orders, still with log of order $`D\log D`$. In fact apply (6) to the prefix space $`G(X_P,V_S)`$ alone. The prefix part of a paying parent circuit gives a positive multiple of (2), up to a term in the negative column that is zero at every winning translate. The parent belongs to the smaller space's annihilating cone. Decompose it there and keep a circuit paying at a losing prefix-mode word. Such a circuit determines the orders by the facet argument. Thus for all except the fraction $`B(b,K)/N'`$ of order choices the retained circuit has rank at least $K$ on this prefix space, uniformly in $A$, price and parent choice.

Independently, (7) ensures a paying circuit of rank at least $l$ on the mixed space inside that same parent for all but an exponentially small fraction of $A$, uniformly in the orders. Here $`l=\Omega_p(n/\log n)`$, $`K=\Omega_p(D)`$ or $`K=\Omega_{C_1}(D\log D)`$ as appropriate. Choose the constants as in [the substitution](rows.md#substitution-and-sampling-convention), using $`N'`$ throughout. At least half the $`N'H`$ tests on **each** edge satisfy both requirements for all large $n$.

**Many choices on each test.** Choose positive integers $`j\le l/2`$ and $`h\le(K-j)/2`$. From an independent set of $l$ rows of the mixed circuit choose any $j$ as $J$. On the prefix space, quotient by the restrictions of $J$. The rank of the retained prefix circuit drops by at most $j$, leaving at least $`K-j`$ independent rows in the quotient. None of their indices is in $J$. Choose any $h$ of these as $L$. Thus each good test admits at least $`\binom lj\binom{K-j}h`$ distinct pairs. There are at most $`\binom bj\binom bh`$ pairs overall.

Fix a sufficiently small constant $`\eta\gt0`$ so that for all large $n$,

```math
        4\eta n\le\log M,\qquad
        4\eta n\le k\log(3/2).
```

Take $`j=\lfloor c n/\log n\rfloor`$ and $`h=\lfloor c n/\log n\rfloor`$ in the polynomial case, or $`h=\lfloor c n\rfloor`$ at counting cost. For sufficiently small constant $`c\gt0`$ these satisfy the size restrictions and

```math
     \frac{\binom lj\binom{K-j}h}{\binom bj\binom bh}
         \ \ge\space
      \left(\frac{l}{2b}\right)^j
      \left(\frac{K-j}{2b}\right)^h
         \ \ge\ 2^{-\eta n}.                                      \qquad (10)
```

The first inequality uses the falling-factorial products. The first base loses $`O_p(\log n)`$ bits per index. The second loses $`O_p(\log n)`$ bits per index in general and only a constant at counting cost. This proves (10) after shrinking $c$.

**Simultaneous choices.** Count incidences of tests with these pairs. A single pair occurs on at least a fraction $`\delta=2^{-\eta n}/2`$ of all tests. At least $`\delta M/2`$ edges have density at least $`\delta/2`$ for this pair. On each such edge at least $`\delta N'/4`$ order choices have density at least $`\delta/4`$ among the sets $A$. Both statements follow by bounding density by one on the retained part and by the threshold outside it. This gives the asserted numbers of edges and orders.

**Cost of changing the negative witness.** Fix one retained edge and order choice. A single arbitrary point $`q\in Q`$ can win on at most $`b\,2^{k/3}`$ of the tested sets $A$. For all sets where it wins, choose preimages once over the columns $`x(B)+q`$ of the second part. The positive support inequalities on these columns have slacks equal to positive multiples of (4). Each of the $b$ original rows gives a nonnegative rank-one term by (3). Its positive entries form a rectangle avoiding singleton hits. By the [valid-set bound](https://arxiv.org/pdf/1307.3543v6#page=3), that rectangle covers at most $`2^k`$ disjoint pairs. There are $`2^{2k/3}`$ disjoint columns per tested set. This proves the point bound, even when the point is not a vertex and was never on the preimage lists.

It follows that a list hitting the retained negative faces for this edge and order needs at least

```math
                  \frac{\delta H}{4b\,2^{k/3}}
             \ \ge\ \frac{\delta(3/2)^k}{4b(k+1)}
             \ =\ 2^{\Omega(n)}
```

points. In particular choosing one negative endpoint per retained test after seeing the active supports still requires exponentially many different endpoints.

## Scope

The [common-zero-column estimates](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-zero-columns/result.md) at `73f31f4dfa139370a07ddc454445ca644e714b5d` price many selector and length pairs with heavy coordinates on grids of target words. Their mixed differences vary two **target** labels. Here the four corners vary the target and the negative translate. The index subsets in (9) are simultaneous independent subsets inside actual supporting certificates across mutually excluding endpoint choices. They are selected by counting after the certificates are given. They need not work unchanged for a different choice. The argument supplies a lower bound on required reuse. An upper bound on that reuse remains open.
