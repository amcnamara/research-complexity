# Limits of the construction and the direct comparison

## A single ordered triple comparison would already predict the seed

Consider any lifted total increasing one-NOT answer with positive cofactors $`A',D'`$ and guard $`G'`$. Suppose two projections $`\lambda(x),\mu(x)`$ satisfy $`\lambda(x)\le\mu(x)`$ on seed pivots. On low seed pivots require the first image to be a low pivot, and on high seed pivots require the second to be a high pivot. We do not require either property on the other kind of seed.

Suppose the first triple is absent at $`\lambda`$, the second present at $`\mu`$, with at least two raw positions in common, at each seed pivot. Suppose on a low seed pivot inserting any two first endpoints forces the guard to one. On that seed the change using the common pair lies below $`\mu`$, so $`G'(\mu)=1`$. The lifted answer was one at $`\lambda`$ and is increasing. Hence

```math
A'(\mu(x))=1\quad\text{on low seed pivots}.
```

On high seed pivots the same signal is zero by the second pivot requirement. Thus a positive computation of $`\mu`$ and the lifted continuation, frozen at zero, directly yields one seed predictor. An analogous argument using the two deletions gives $`D'(\lambda(x))`$ if the high-side forcing condition is imposed instead.

With positive projection price $v$, lifted continuation price $`h'`$ and seed continuation price $h$, the first comparison alone gives $`S_0(f)\le v+h'+h`$. If both images had to be same-guard pivots at every seed pivot as in the [pair lift](https://github.com/amcnamara/research-complexity/blob/b94c8dde58a4333e0ce430f9dbae0533cf80c0b6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/projections.md#pivots-and-pair-changes), the common double insertion would contradict that requirement at any low pivot. This explains the use of just **one** common endpoint in [the alternative transfer](transfer.md). It rules out treating the proposed order as free. It does not rule out a different proof of deletion.

## A tight family for the two ordered replies

Use $`m\ge4`$ tags $v$ and two more raw bits $u,w$, so $`N=m+2`$. Write $`P_j=[|v|\ge j]`$. Set

```math
\begin{aligned}
A&=uw\lor uP_4\lor wP_{m-1},\\[0pt]
D&=uw\lor uP_2\lor wP_{m-3},\\[0pt]
G&=uP_2\lor wP_{m-1},\qquad H(z)=A\lor Dz .
\end{aligned}
\qquad (9)
```

Juxtaposition denotes AND. The cofactors are $A,D$ since $`A\le D`$. Splitting on the two controls gives the increasing answer $`uw\lor uP_4\lor wP_{m-3}`$. All thresholds jointly cost at most $`m(m+1)`$ binary gates by prefix counts, and at most 20 more binary gates suffice for the source or the positive redesign. The source has one additional NOT.

For each triple $E$ of tags use the following two tests.

* **High test.** Set $`u=1,w=0,v=E`$. This is a high pivot. Every tested bit outside the chosen ordered pair is deleted by (2) since removing one leaves weight two. If the two chosen positions are not both in $E$, at most one bit remains and $G$ falls. With both in $E$ both are retained, which suffices. Rule (3) always succeeds.
* **Low test.** Set $`u=0,w=1,v=R\setminus E`$, where $R$ is the tag universe. This is a low pivot. Every tested bit outside the chosen pair is inserted by (3) since adding one gives weight $`m-2`$. Two such changes activate $G$. With both chosen bits in $E$, both stay absent and the guard remains zero. Rule (2) always succeeds.

For the uniform law on the full $N$ positions these tests attain (1) exactly. Even choosing arbitrary probabilities on the two rules and the ordered pair **after seeing this source** cannot ensure better than

```math
\frac12+\frac{3}{m(m-1)}
```

on every triple. Indeed average over a uniform tag triple and a fair test sign. For each fixed signed draw, one test succeeds surely. The other requires both chosen positions in the triple, with probability at most $`6/(m(m-1))`$. Averaging the same bound over the draw law proves the claim. This only bounds mixtures of (2) and (3). Broadcasting the displayed positive answer gives perfect success on all triples, including those testing controls.

## Larger fixed sets

The construction extends to a tested set of size $`k\ge2`$ when $`N\ge2(k-1)`$. Pick an ordered list of $`k-1`$ distinct positions uniformly. At position $i$ in the list let $`S_i`$ be the prefix through $i$ and use

```math
T_i=A(x\cup S_i)\land D(x-i).
```

Use $`D(x-i)`$ elsewhere. On a low pivot every insertion lies in the list and the last one has $`A(x\cup S_i)=0`$ because it was absent and $`D(x-i)=1`$. This upper pivot protects the whole set. Every single deletion is safe on a high pivot by the second factor. If $`r\ge1`$ tested bits are present, it suffices that the first $`r-1`$ selected positions belong to those bits. They are retained since all preceding bits were present. The event has probability $`r/\binom N{r-1}`$, at least $`k/\binom N{k-1}`$ since successive ratios are $`(r+1)/(N-r+1)\le1`$ for $`r\le k-1`$. With no tested bits present success is automatic.

Mix with the dual as before. Success is at least $`1/2+k/(2\binom N{k-1})`$ at joint price at most $`(N+k-1)h+k-1`$ and list size at most $`2N^{k-1}`$. This is a polynomial support guarantee for each **fixed** $k$. For triples [the simpler version](ordered.md) saves the clipping gates and copies.
