# The extra condition before summing the pair bound

LIFT · necessary condition for [actual main labels](integral.md)

At leading equality discard another $o(n)$ main labels if needed. Uniformly for every retained label and its high set $S$,

```math
 |S|=(1+o(1))N,\qquad
 \|u-h\mathbf1_S\|_1=o(hN).
 \qquad (9)
```

The estimate in sum norm in the proof of (5) was a sum of per-label errors tending to zero, so Markov gives (9). Discarding these extra sets changes the union by $o(m)$ words.

Take two independent uniform points in $S$. Let $G$ be their disagreement, an even set in each block. For an allowed mask $g$ write $`x^g`$ for simultaneous sign reversal there. Let

```math
 A_g=\{x:x,x^g\in S\},\quad
 D_g=\prod_{a=1}^2 B_{d_a},\quad
 E_g=\prod_{a=1}^2 B_{n-d_a},\quad W_g=D_gE_g ,
```

where $d_a$ are the two mask sizes. View $A_g$ as a subset of the product of the coordinates on $g$ and those off $g$.

**Claim.** The law of $G$ has TV distance $o(1)$ from uniform on the $m$ allowed masks. For a fraction $`1-o(1)`$ of those masks, there are sets $`I_g,J_g`$ on the two sides satisfying

```math
 \begin{aligned}
 &|A_g\mathbin{\triangle}(I_g\times J_g)|=o(W_g),\\[0pt]
 &|I_g|=(1+o(1))D_g,\qquad |J_g|=(1+o(1))E_g .
 \end{aligned}
 \qquad (10)
```

Each side set is contained in a single parity cell on its two subblocks. Their cells match since $`S\subseteq C`$. Moreover each side admits a normalized visible quadratic law or limit at sum distance $o(1)$ from uniform on that side set. Thus the condition can be iterated for any **fixed** number of levels, with typical subblock lengths growing. It does not assert a particular count representation for any high set.

## The disagreement law

Use the individual masked estimates from [the receiving induction](https://github.com/amcnamara/research-complexity/blob/f58f52fcf891c10e613f490d27153018a5a28f02/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-pairing/induction.md#paired-words). For all proper nonempty allowed masks,

```math
 \sum_{x\in C}\min(u_x,h)\min(u_{x^g},h)
 \le h^2W_g+\sum_{x\notin C}u_xu_{x^g}.
 \qquad (11)
```

The last terms sum to at most $`u(C^c)^2=o(h^2N^2)`$. The left sides, divided by $`h^2`$, differ from $`|A_g|`$ by a total absolute error $`o(N^2)`$ since (9) controls the sum distance between the two product weights by a telescoping difference. At most two omitted masks have $`|A_g|\le |S|`$. The total budget is $`\sum_g W_g=N^2`$ by counting pairs of central subsets with given difference in each block. As $`\sum_g|A_g|=|S|^2`$, we have

```math
 \sum_g\big||A_g|-W_g\big|=o(N^2).
```

For uniform allowed masks, both sizes are $`n/2+o(n)`$ with probability tending to one, for example within $`n^{2/3}`$ by Chebyshev and parity conditioning. There $`W_g=(1+o(1))N^2/m`$ by Stirling. The budget outside this region is $`o(N^2)`$ by subtraction. This proves the assertion about $G$ since $`\Pr(G=g)=|A_g|/|S|^2`$.

## An approximate rectangle with sharp side sizes

The essential extra premise is algebraic. For any fixed $g$ the weight $`u_xu_{x^g}`$ is an outer product across the two sides. For a finite exponential the mixed terms across this cut cancel, leaving separate quadratic exponents. Limits preserve the identity. When the sum is positive its normalization is a product of normalized quadratic laws or limits, by taking marginals along the approximating sequence.

By (9) we also have

```math
 \sum_g\sum_x\big|u_xu_{x^g}/h^2-\mathbf1_{A_g}(x)\big|=o(N^2).
 \qquad (12)
```

Here $x$ ranges over the **whole** cube. Apply Markov to both error estimates, using $`W_g\sim N^2/m`$ on typical masks. Apart from a fraction $o(1)$ of masks, $`|A_g|\sim W_g`$ and normalization of the actual product in (12) gives a product law $`p\otimes q`$ within $o(1)$ in sum norm of uniform on $A_g$. Such choices and estimates are uniform for the retained masks by taking tolerances tending to zero sufficiently slowly.

Under independent $`V\sim p`$, $`W\sim q`$ the products of the two subblock parities on each side must match with probability $`1-o(1)`$. Indeed the event holds on $A_g$. Hence for some cell $c$ on the two subblocks of each side, $`p(c),q(c)=1-o(1)`$. The probability of a match is at most the largest cell mass on either side, and different maximizing cells would give probability $o(1)$.

Write $`M=|A_g|`$. The variable $`M p(V)q(W)`$ is $`1+o(1)`$ in probability. This first follows by Markov under the uniform law on $A_g$ from the sum error, then by TV. Thus for some $`\eta=o(1)`$ the event $`|\log(Mp(V)q(W))|\le\eta`$ has probability $`1-o(1)`$. Fix a value $w$ on which this holds with conditional probability $`1-o(1)`$, and set $`s=1/(M q(w))`$. Then $`|\log(p(V)/s)|\le\eta`$ with probability $`1-o(1)`$. Combining the two events gives $`|\log(Ms q(W))|\le2\eta`$ with probability $`1-o(1)`$. Take the two resulting sets inside $c$ as $`I_g,J_g`$. They have sizes asymptotic to $`1/s,Ms`$ respectively and the two laws are close to uniform there. Their product size is asymptotic to $M$. The two uniform laws on $A_g$ and on the rectangle have vanishing distance, proving the symmetric difference in (10).

Apply the receiving price to $p$ on its two blocks with cap $`e^\eta s`$. The hit mass after clipping is at least $`p(I_g)=1-o(1)`$, with miss mass $o(1)$. Thus $`|I_g|\le(1+o(1))D_g`$. Similarly $`|J_g|\le(1+o(1))E_g`$. Since their product is asymptotic to $W_g$, both sizes are sharp. For iteration use each side law and cap equal to the reciprocal of its set size in (9)–(12), with the corresponding subblock lengths. Only growth of both lengths, a single prescribed cell and the sum error in (9) are needed there. A fixed number of iterations permits a union bound.

## A falsification test

Choose two independent uniform members of $A_g$. Exchange their coordinates on $g$. For a typical mask the resulting first point must still belong to $A_g$ with probability $`1-o(1)`$, since the product law is unchanged by this exchange and the sum error tends to zero. Directly, for $`R=I_g\times J_g`$ the TV distance between uniforms on $A_g,R$ is at most $`|A_g\mathbin{\triangle}R|/|A_g|`$. Replacing two draws and charging the final failure on $R$ costs at most three times this bound up to a factor $`1+o(1)`$. The operation keeps a single label fixed throughout. A budget for the number of pairs at each disagreement does not impose this test.
