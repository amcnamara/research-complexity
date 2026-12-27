# A positive decision with arbitrary real probabilities

Let the seed be one increasing bit $`f(x)=H(x,\neg G(x))`$ on the full $n$-cube, with positive $H,G$ of joint binary size $B$. Set $`A(x)=H(x,0)`$, $`D(x)=H(x,1)`$, and call $`A=0,D=1`$ a seed pivot. Its required answer is $`\neg G(x)`$.

## One source for all the tests

We use exactly [the construction in the counted-input result](https://github.com/amcnamara/research-complexity/blob/b94c8dde58a4333e0ce430f9dbae0533cf80c0b6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/projections.md). Here are the needed properties, including its size and the order of choices.

* Choose $N$ raw positions, label length $`\ell`$, square side $`h=16384\ell`$ and $`r=\lceil8\ell^2(\ell+2)\ln N\rceil`$ separating sets. Require $`1280\le\ell\le N/3`$, $`(n+2r)h^2\le N`$ and $`(\ell-1)(\ell+N/h)/(N-3)+\ell/(h-2)\le1/2048`$. The latter bounds the conditional failure of the comparisons in [the block argument](block.md).
* One decodes $n$ variables and two groups of $r$ marker bits by ORs of row ANDs on disjoint squares. These same cells are among the tested positions. The markers and raw bits give the positive signals $K,L$ of [equation (3)](https://github.com/amcnamara/research-complexity/blob/b94c8dde58a4333e0ce430f9dbae0533cf80c0b6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/projections.md#source). With $x$ denoting the decoded data, the guard, continuation and total output are

```math
\begin{aligned}
G'&=K\lor(G(x)\land L),\\[0pt]
H'(z)&=A(x)\lor K\lor(D(x)\land L\land z),\\[0pt]
H'(\neg G')&=A(x)\lor K\lor(f(x)\land L).
\end{aligned}
\qquad (7)
```

The output is increasing on every raw word, with one NOT and $`B'\le 2B+N+2\binom N2(r+2)+6`$ binary gates. Charge every gate once in the joint DAG.

* Each sampled projection uses only constants and copies of seed variables. At all seed pivots the projected word is a pivot of (7) with $`K=0,L=1`$. For the positive sign the pair is absent and double insertion forces $`G'=1`$. For the negative sign it is present and double deletion forces $`G'=0`$. These statements allow changes to the decoded values inside the test.

Suppose one input-independent law on $t$ positive vectors $`T^1,\ldots,T^t`$ for this fixed source has real probabilities $`w_j\ge0`$ and pointwise success strictly above $`b_N`$ on every pivot and raw pair. Here $`b_N=1/2+\lfloor N^2/4\rfloor/(N(N-1))`$. The pair image uses zero indicators of the two endpoint signals, keeping all other raw bits unchanged. In a draw of the block sample all projections independently of the vector law. The **same** sampled projection of each signed pair is used for all atoms. The law is given before choosing the block.

## An AND of pair tests

For each pair $`e=\{i,k\}`$ denote its sampled positive and negative projections by $`\lambda_e,\mu_e`$. Use the positive bit and the analytic indicator

```math
\begin{aligned}
U_{ej}(x)&=T^j_i(\lambda_e(x))\lor T^j_k(\lambda_e(x)),\\[0pt]
W_{ej}(x)&=\neg T^j_i(\mu_e(x))\lor\neg T^j_k(\mu_e(x)).
\end{aligned}
\qquad (8)
```

They are exactly the two coverage indicators in [equation (6)](block.md#summing-the-signed-pairs). Only $U$ enters the decision circuit. Write $`Q=\binom N2`$. Take

```math
R(x)=\bigwedge_e\left[\sum_{j=1}^t w_j U_{ej}(x)\gt b_N\right].
\qquad (9)
```

**At a low seed pivot** $`G(x)=0`$. Every atom with $`U_{ej}=0`$ fails that particular positive test. Thus the sum in (9) strictly exceeds $`b_N`$ for each pair by the hypothesis at the projected word. The block always accepts, even when (6) fails.

**At a high seed pivot** $`G(x)=1`$. Every atom with $`W_{ej}=0`$ fails the corresponding negative test. For each pair, $`\sum_j w_j W_{ej}(x)\gt b_N`$. On the event (6), summing over the same atoms with the same nonnegative weights gives

```math
\sum_e\sum_j w_j U_{ej}(x)
\le 2Qb_N-\sum_e\sum_j w_j W_{ej}(x)
\lt Qb_N.
\qquad (10)
```

At least one pair fails the strict comparison in (9), so the block rejects. In this proof it would even suffice for the retained weights to sum to at most one, provided the two required strict coverage inequalities remain true.

By (6) the false acceptance probability at each high seed pivot is at most

```math
\varepsilon=2tN^2 e^{-\ell/256}.
\qquad (11)
```

The success excess can be much smaller than $`\varepsilon`$. We have taken a Boolean decision using the actual weights before handling the exceptional blocks. Approximating the weights by sampling an atom in each test would lose this property.


## Joint cost and fixing the blocks

Let $`V_j`$ be the binary gate price of the entire vector on draw $j$ and $`V=\max_j V_j`$. At each pair, substitute raw inputs by the fixed projection wires for free and use at most $`V_j+1`$ gates for its OR in (8). The [positive weighted threshold](threshold.md) uses at most $`C(t)=O(t^2\log^3(2t))`$ ordinary binary gates per pair, regardless of the sizes or arithmetic nature of the weights. No real arithmetic gate or weight oracle remains. The block AND uses $`Q-1`$ gates.

For $`\varepsilon\le1/4`$ take $`J=n+1`$ independent blocks, using their AND. Every low pivot always passes. At a fixed high pivot, false acceptance in all blocks has probability at most $`4^{-J}`$. Since $`2^n4^{-J}\lt1`$, fix choices correct on every seed pivot at once. In particular blocks need not individually satisfy (6) for every $x$. Discard the negative projections, which were only used in the proof. Feed the AND once to every use of the complemented wire in $H$. Off the pivot set either bit works. If the exposed continuation has $s$ binary gates, this gives

```math
\begin{aligned}
S_0(f)
&\le s+JQ\left(\sum_{j=1}^t V_j+t+C(t)+1\right)\\[0pt]
&\le s+JQ\big(t(V+1)+C(t)+1\big).
\end{aligned}
\qquad (12)
```

This includes the final conjunction. Full redesign of the given vectors is allowed. No sharing between copies at different projections is required.

## Universal parameters

Assume one fixed polynomial bounds both support and maximum price in the supplied length plus binary size plus one. Let $d$ be an integer large enough that the support bound is at most $`N^d`$ for large $N$ whenever $`B'\le N^3`$. Choose

```math
\ell=\lceil256(d+5)\ln N\rceil,\qquad
N=\max\{N_0,(n+B+1)^2\}.
```

Here $`N_0`$ is a sufficiently large constant. Indeed $`n,B\le\sqrt N`$, $`h=O_d(\log N)`$, $`r=O_d(\log^4 N)`$, so (7) has $`B'\le N^3`$ eventually. The square budget holds since $`(n+2r)h^2=o(N)`$. The conditional comparison bound holds by $`2\ell^2/N+4\ell/h\le1/2048`$ for large $N$. The choice of $d$ thus precedes the choice of label length. All constants are independent of the seed. Equation (11) gives $`\varepsilon\le2N^{-3}\le1/4`$. Taking $`N_0`$ also above the hypothesized starting length proves polynomial exact deletion by (12).

Conversely broadcast a positive circuit for the increasing answer to all coordinates. At low guard pivots only deletions can occur, and at high guard pivots only insertions can occur. Positivity of the guard gives perfect success. This uses one atom, and $`b_N\lt1`$ at the sufficiently large lengths in question.

A second parameter choice makes the distinction between the union bounds explicit. Take $`N=\max\{N_0,(n+B+1)^8\}`$, $`\ell=\lceil N^{1/6}\rceil`$. Then $`(n+2r)h^2=O(N^{1/8+1/3}+N^{5/6}\log N)=o(N)`$ and again $`B'\le N^3`$. Now $`2^n\varepsilon\lt1`$ for any fixed polynomial support bound, so a single block can be fixed simultaneously for every seed word. The first choice keeps the length smaller.
