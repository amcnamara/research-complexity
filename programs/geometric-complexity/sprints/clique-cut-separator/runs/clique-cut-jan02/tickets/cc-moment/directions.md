# Even separate conditional paths for different masks can be expensive

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** Drop the [joint extension requirement](resets.md) entirely. A branch may now choose its own set of masks and may prove one mask sign at a time, with different transitions and different auxiliary states for every mask. I obtain a superpolynomial obstruction for a specified fraction of mask directions per lifted component. The rate here is **compatible** with quasipolynomial size. The distinction matters because the exponential obstruction to joint extension used much more than separate signs.

## A density statement

Use the large forbidden layer from [the reset proof](resets.md#the-input-and-a-large-projection) at `09b0a4227a2bfc475a302c1f45e366632a769972`. Write $`s=\lfloor r/3\rfloor`$. Take the $`2^s`$ actual violating words that select the anchor and one label per named data pair. Identify them by the pattern on the first members. Put $`m=\lfloor (\log_2 s)/4\rfloor`$. For each $m$-subset $I$ of the first members, let $`A_I`$ be that set completed to size $r$ with the same $`r-m`$ filler labels. None of these fillers is on in the tested words. On word moments let $`q_I=P(g(J_{A_I}))`$ denote the affine reading of the mask loss. In particular on a true tested word of pattern $x$ it is $`g(|I\cap x|)`$, identifying $x$ with its support.

Use the arbitrary lifted components of [the reset proof](resets.md#decision), now on all first and distinct second word moments. Suppose they cover every tested evaluation exactly. A direction is **good for a component** if $`q_I\ge-2^{-12}`$ on every point of that component. If each component has at least an $`s^{-1/4}`$ fraction of the directions good, then

```math
              \sum_j(1+p_j)\ge \exp(\Omega((\log s)^{3/2})).           \qquad (1)
```

Here $`p_j`$ is total PSD order, including scalar inequalities. The families of directions can differ arbitrarily. More precisely **each** component covering at least a $`2^{-\sqrt[3]s}`$ fraction of the tested evaluations and having at least this fraction $`s^{-1/4}`$ of good directions already costs the stated order. In a polynomial-size list covering the evaluations, some component therefore allows readings strictly below $`-2^{-12}`$ in almost every direction. These readings can be different points of that component. There is no claim that one point fails many tests.

For example, suppose for each good direction there are subsequent state sets, separately for that direction, all with deficit $`d_I=\max(0,-q_I)`$ at most $`1/8`$ by square positivity. From **each** point with $`d_I\gt2^{-12}`$ suppose some next point increases its squared deficit by a factor at least $`1+1/k`$. The point or the choice of transition can depend on the direction. Within $`20k`$ such steps the squared deficit would exceed $`1/64`$ since $`(1+1/k)^k\ge2`$. Thus the initial direction really is good. This includes the [conditional gain](conditioning.md#a-common-test-for-a-proposed-reset) at `8583a812ad3bfce43489aa6e6434b71a9de77b76` via a child attaining at least the average. No common extension of the starting state to a probability law on the queried bits has been used.

## Finding the columns and rows together

Fix a component as in the stronger assertion and let $`\mathcal U`$ be its covered patterns. Let $`\mathcal G`$ be its good directions of density $`\rho\ge s^{-1/4}`$. The number of coordinate sets shattered by $`\mathcal U`$ is at least $`|\mathcal U|`$ by the induction in [the projection proof](resets.md#the-input-and-a-large-projection).

Choose a uniform subset $R$ of the $s$ first members. Except with probability $`\exp(-\Omega(s))`$, its size $l$ lies between $`s/3`$ and $`2s/3`$. Given any such size, the fraction of good $m$-subsets in $R$ has mean $`\rho`$. Exchanging one coordinate changes this fraction by at most $`m/l`$, the proportion of subsets using the exchanged position. By the [transposition bound](layer.md#what-is-counted), the probability the fraction is below $`\rho/2`$ is at most

```math
      \exp\left(-\rho^2 l/(8m^2)\right)
           \le \exp\left(-\sqrt s/(24m^2)\right).
```

Together these failures have probability below $`2^{-\sqrt[3]s}`$ eventually. So there is a shattered $R$ of the specified size retaining at least a fraction $`\rho/2`$ of good rows. For each pattern on $R$ take one covered completion and one lift of that completion, fixed for all the rows.

## The quantitative rank estimate

The [earlier PRICE theorem](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/responses.md#an-input-from-positive-semidefinite-rank) at `dc3053537e3b9fa9f1fbb69f0c77b9aa9b346976` gives the $`(\log s)^{3/2}`$ exponent on a full pattern table for shift at most $`10^{-5}`$. Here only a vanishing fraction of the rows need be good, the columns are obtained at the same time, and the shift is $`2^{-12}`$. I give the signed test explicitly to control these losses.

Take $`t=\lfloor\sqrt{m/2048}\rfloor`$ and $`\eta=1/512`$. On $m$ bits use the layer weights

```math
          w_0=-\eta,\quad w_1=w_2=1/2,\quad
          w_{j_i}=\eta/j_i^3,\qquad j_i=2048i^2,\quad 1\le i\le t .
```

Normalize by the sum $Z$ and distribute each weight uniformly on its layer. We have $`1-\eta\le Z\le1`$. As in [the signed interpolation](stability.md#a-block-with-a-small-negative-loss), the layer mean of a Boolean polynomial of degree at most $`t+1`$ interpolates from the positive layers. The coefficients at zero satisfy $`|\ell_1|,|\ell_2|\le4`$ since $`\prod_i(1-2/j_i)\ge1-\sum_i 2/j_i\ge1-1/512`$. For the other coefficients $`|\ell_{j_i}|\le16/j_i^2`$ by the factorial identity there. Thus

```math
       \eta\sum_{j\gt0}\ell_j^2/w_j
        \le 64\eta+256\sum_i 1/j_i\le3/8 .
```

Cauchy–Schwarz using weights $`w_j`$ proves nonnegativity on those squares, since the squared layer mean is bounded by the layer mean square. Also $`g(j_i)\le j_i^2/2`$ and $`\sum_i 1/j_i\le1/1024`$. In uniform density notation the resulting $D$ has mean one, degree $`d_*=2(t+1)`$ in the pseudo-density convention, $`\|D\|_\infty\le 2^{m+1}`$ and

```math
                  \mathbb E D(x)(g(|x|)+2^{-12})\le-1/1024 .          \qquad (2)
```

For each retained good row, $`q_I+2^{-12}`$ is nonnegative on the component. Evaluate on the chosen completions and divide by $`m^2`$. By the [conic factorization step](resets.md#paying-for-exact-numerical-columns) this matrix has PSD rank at most $`p_j+1`$. No error correction is needed. Insert zero rows on all remaining $m$-subsets of $R$. Denote the new matrix by $N$. It still has that upper bound and satisfies $`0\le N\le1`$. Its mean is at least $`\rho/32`$ eventually, since on retained rows the unscaled mean is $`1-m/2+m(m-1)/8+2^{-12}`$. Its functional $`\mathbb E_{I,x}D(x_I)N_{Ix}`$ is at most $`-\rho/(2048m^2)`$ by (2).

Use [Lee, Raghavendra and Steurer, v1, Theorem 3.1](https://arxiv.org/pdf/1411.6317v1#page=17) with $`\epsilon=\rho/(4096m^2)`$. The same bound as in [resets](resets.md#established-lower-bound) now has base $`c\epsilon l/(d_*m^2\|D\|_\infty\log l)`$. This is at least $`s^{1/3}`$ eventually since $`\rho\ge s^{-1/4}`$ and $`2^m\le s^{1/4}`$. The exponent $`d_*/4`$ is of order $`\sqrt{\log s}`$, and the remaining factors lose only a polynomial. This proves the component estimate. Either the list has at least $`2^{\sqrt[3]s}`$ components or one has the required coverage. This proves (1).

## Which quantifier is still available?

The masks tested here need not occur in any hidden law for the input. The input is forbidden. A method requiring sign progress for every low-reading mask on every branch would have to explain this example. A method proving progress **only for the actual residual on genuine inputs** could evade it. On that side the [stability proof](stability.md) needs a relative margin and the [storage proof](conditioning.md) needs a specific summary guarantee. A proof using a smaller observable family of tight inequalities without any of those requirements remains possible.

This is a derivation using the established quantitative rank theorem, the PRICE comparison above and the elementary layer, concentration and shattering arguments. The source coverage and priority limitations are those in [resets](resets.md#verification-and-priority) and [stability](stability.md#verification-and-comparison). No comparison with arbitrary grid separators follows.

[Exact tests](directions.py) check 141 interpolation moments at seven parameters, the signed leverage, normalization and shifted loss, and 122,052 one-coordinate exchanges for three small row systems. Run `python3 -B directions.py` here. The [Lean](Stability.lean) variation lemma covers the signed domination step with this leverage. The density and rank arguments have no formal or independent verdict.
