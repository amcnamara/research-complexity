# The price of recovering cycles from fixed rank queries on a band

There are two ways to supply cycle information in the [matching simulation](interface.md). An arbitrary positive signal determined by the list of simple cycles can compute membership of an edge in that list cheaply by raw reachability. Now allow **only** positive computation from individual restricted-nullity thresholds on fixed sets, threshold bits of total edge count, and matching-site pass bits as in the [feedback model](hall.md#resources-and-statement). The sites see raw edges conjoined with their filters. The decoder does **not** see these retained edges directly. Its outputs have to be functions of the stated signals. Charge at least one query for each distinct fixed restriction, even granting all its thresholds at that price.

For $`a=\lfloor n^2/8\rfloor`$ and $`0\le w\le\sqrt n`$, the number of restrictions needed on $`a\le d(G)\le a+w`$ is

```math
n^{\Theta(w+1)}
```

for **any one** of the following tasks, with the same order in the exponent for all sufficiently large $n$.

* Output the cycle membership bit $`C_e`$ of one specified edge.
* Output all such bits.
* Output a subgraph $Y$ of the input satisfying $`d(Y)\ge a`$ and preserving the entire set of perfect matchings.

The last task can even require equality of every restricted nullity in the upper bound. The lower bound on it needs only subgraph containment and $`d(Y)\ge a`$, just on matchable graphs with a unique matching. It applies for any diverging span by restriction to a shorter span. More precisely, it gives a superpolynomial number of queries for every such span. The stated exponent comparison is for $`w\le\sqrt n`$. The lower bounds hold in expectation for any input-independent distribution with fixed pointwise error below one half, with joint correctness of the required output on each input. The upper bounds are deterministic.

This separates the two ways of pricing the **intermediate information**. Both inputs in the lower bound have the same matching answer and the same unique matching. It gives no obstruction to some other way of computing that answer.

## Upper bound by deletion

Write $`C(X)`$ for the union of all cycles of $X$ and $d$ for graphic nullity, counting isolates. For a fixed edge $e$ and a vector $v$ indexed by all edges, put $`Z=\{g:v_g=0\}`$. Use the positive circuit with semantics

```math
A_e(X,v)=[d(X)\gt d(Z-e)]
=\bigvee_{t=1}^{n^2} \left([d(X)\ge t]\ \land\ [d(Z-e)\lt t]\right).
```

Only the first set of thresholds queries the given graph. For the second, dualize the ordinary positive nullity circuit on a variable graph with $e$ fixed absent. Exchange AND and OR and exchange the constants. Supplying $v$ to the dual gives exactly the stated second signs, with no NOT gate. As in the [rank cost calculation](interface.md#rules-and-costs), the full set of thresholds costs $`O(n^4)`$ gates. When $`Z=C(X)`$, the answer is exactly $`C_e(X)`$, since removing bridges preserves all restricted ranks.

Use the [adjacent-level deletion argument](https://github.com/amcnamara/research-complexity/blob/380d9dd23831da0885f05810c0ef2e15ead7b0f2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-nullity/nullity.md#extending-by-one-rank) with this new decoder. Let $`L_{a,b}(X)`$ be zero below $a$, equal to $`C_e(X)`$ through $b$ starting at $a$, and one above $b$. Implement it by

```math
[d(X)\ge b+1]\ \lor\ \left([d(X)\ge a]\land A_e(X,v)\right).
```

For the base $`b=a`$, take $`v_g=[d(X-g)\ge a]`$. At $`d(X)=a`$ this gives $`Z=C(X)`$. For $`b>a`$ take $`v_g=L_{a,b-1}(X-g)`$. Assume $`d(X)\in[a,b]`$.

* If $`C_e(X)=1`$, removing an absent edge or a bridge changes neither the rank nor the answer. The shorter clipped query there is one even at the top. Hence $`Z\subseteq C(X)`$, so $`d(Z-e)\le d(X)-1`$.
* If $`C_e(X)=0`$, removing any cyclic $g$ lowers $d$ by one and does not create a cycle through $e$. The shorter query is zero, including below the bottom. Thus $`Z\supseteq C(X)`$ and $`d(Z-e)\ge d(X)`$.

This proves the recursion. With $`N=n^2`$ each target uses at most $`1+N+\cdots+N^w`$ nodes, with $`O(n^4)`$ gates per node besides the queried thresholds. All queried restrictions omit at most $`w+1`$ edges. Precompute their rank tables once over all targets. For $`n\ge2`$ this takes $`O(n^{2w+6})`$ gates including all decoder nodes and all targets. The [one-edge tests](interface.md#the-one-edge-test) add $`O(n^6)`$ to obtain $`Y=P\cup C(X)`$. These gates have arbitrary sharing and binary positive fan-in.

## A paired test even with site feedback

Let $`n\ge128`$, $`r=\lfloor n/8\rfloor-1`$ and $`h=\min(w+1,\lfloor r/8\rfloor)`$. Put a core of side $`r+1`$ on labels $`0,\ldots,r`$ with $e$ joining the zero labels. Relabel if needed. Draw a Hamiltonian cycle through $e$ by starting along $e$ and then visiting

```math
\rho_1,\kappa_1,\rho_2,\kappa_2,\ldots,\rho_r,\kappa_r
```

before returning to the initial row, with independent uniform orders of the nonzero rows and columns. This is the core of $H$. For the core of $T$ remove $e$ to leave a spanning path and add $h$ uniformly sampled distinct chords in the inner grid $`[r]\times[r]`$. The path uses $`2r-1`$ inner cells, leaving $`(r-1)^2`$ choices.

Give every core vertex its own private leaf in both graphs. Put $`s=\lfloor(n-2(r+1))/2\rfloor`$ and use a disjoint tree of side $s$ with $`a-1`$ chords and a private leaf at every vertex as padding. This fits since $`(s-1)^2\ge a-1`$. Pair off any remaining vertices by fixed edges. The two graphs have the same forced perfect matching, and

```math
d(H)=a,\qquad d(T)=a+h-1,\qquad |E(T)|-|E(H)|=h-1.
```

Even arbitrary choices of the local parity schedules cannot help a site distinguish this pair if its filter bits are ordered from $H$ to $T$. A filtered graph passes exactly when all the forced edges are retained. A missing one isolates a leaf, while the matching itself survives all checks on the branch of its true parities. By induction through all feedback, if every queried rank is ordered, every accessible signal is ordered, including the total count thresholds. But $`C_e`$ drops. Also, a decoded subgraph with rank at least $a$ on $H$ must contain $e$, and on $T$ it cannot.

Thus at least one fixed restriction must lose rank. Its intersection with the common pad has the same contribution and all leaf edges are irrelevant. To lose rank it must contain the full drawn cycle, since that is the only core cycle of $H$. In particular it contains the entire spanning path of $T$, so it must omit **all** the new chords.

## Counting the fixed restrictions

Suppose a fixed restriction omits $q$ inner cells. For the cycle to fit, a uniform random permutation of the inner grid, given by $`\rho_i\mapsto\kappa_i`$, must miss those cells. We give the short estimate needed here.

Let $`Z_0`$ count forbidden hits of a uniform permutation and let $`f(x)=\mathbb E[x^{Z_0}]`$. For any particular forbidden cell, force its occurrence by swapping the value at its row with that at the row containing its column. The result is uniform conditioned on that hit since each conditioned permutation has $r$ preimages. Its hit count is at most $`Z_0+2`$. Thus for $`0\lt x\le1`$, summing the derivative contribution from each forbidden cell gives

```math
f'(x)\ \ge\ \frac{q}{r}\,\mathbb E[x^{Z_0+1}]
=\frac{q}{r}x f(x).
```

Indeed the contribution per cell is $`1/r`$ times the conditional expectation of the hit-count power with exponent reduced by one. Integrate the logarithmic derivative up to one and take the lower endpoint down to zero. This gives $`f(0)\le\exp(-q/(2r))`$, also valid when $`f(0)=0`$.

Conditional on the cycle fitting, the probability that the restriction misses every new chord is at most $`(q/(r-1)^2)^h`$ by sampling without replacement. For any fixed restriction the probability of a rank loss is therefore at most

```math
\exp(-q/(2r))\left(\frac{q}{(r-1)^2}\right)^h
\ \le\ \left(\frac{2rh}{\mathrm e(r-1)^2}\right)^h ,
```

where the last expression maximizes the bound over real $`q\ge0`$ at $`q=2rh`$. Take a union bound over the fixed restrictions of a given circuit. For the same draw of the circuit, both answers must be correct with probability at least $`1-2\epsilon`$ on every pair. Averaging over the pair shows that the number $Q$ of distinct restrictions satisfies

```math
\mathbb E Q\ \ge\ (1-2\epsilon)
\left(\frac{\mathrm e(r-1)^2}{2rh}\right)^h .
```

For $`w\le\sqrt n`$ and large $n$, $`h=w+1`$ and the base is at least a constant times $`\sqrt n`$. All queries here refer to fixed sets on the **original input**. Adaptively computing the set to query at unit cost or exposing raw filtered edges to the decoder would change the claim.
