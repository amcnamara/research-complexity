# What a polynomial list of alternatives buys

Work at every sufficiently large native order $V$. Write $`N=\binom V2`$, $`K=\lceil V/2\rceil`$, $`N/3\le w\le 2N/3`$ and

```math
g=\lceil\sqrt{\log_2 N}\rceil,\qquad q=w+g.
```

Assume eventual ordinary size $`N^A`$ for labelled HALF-CLIQUE (HC), with all nontriangular lengths zero. The structural question is additional. A signed answer $H$ of size $s$ is a positive binary AND/OR DAG on the two rails $`(x,z)`$, genuine at $`(Y,\bar Y)`$. Charge all gates including input NOTs. Constants, wires and fan-out are free. It must accept every true graph at $w$ and reject **all** false graphs at $q$. We need no answers at intermediate weights.

A proof chooses one true child of each used OR and both at AND. Let $`\mathcal T_Y`$ be the sets of distinct negative labels in individual genuine proofs on a low true graph $Y$. Minimizing a nonnegative price permits the equivalent test $`H(Y,T)=1`$ with $`T\subseteq\bar Y`$. Trace a proof to get back a subset. A policy chooses one proof or one distribution on proofs per such $Y$. It is never wired as a free computation.

## The two orders

Write $`c_E(Y)=\min_{T\in\mathcal T_Y}|T\cap E|/m`$ for $`|E|=m`$, and $`A_m`$ for the average of the $m$ smallest entries. For a policy $`\pi`$ write $`b_Y`$ for its vector of marginal request probabilities. With graph laws $`\nu`$, laws $`\Lambda`$ on sets of exactly $m$ positions and edge laws $`\mu`$, recall [the two games at d3730bf6a, (8)–(9)](https://github.com/amcnamara/research-complexity/blob/d3730bf6a415df00c3e6689e42ae7d09d620f6c4/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-diffuse/mixed.md).

```math
\begin{aligned}
D_m(H)
 &=\min_{\pi}\max_{\nu} A_m(\mathbb E_{\nu} b_Y)
   =\min_{\max_e\mu_e\le1/m}\max_Y\min_{T\in\mathcal T_Y}\mu(T),\\[0pt]
W_m(H)
 &=\max_{\nu}\min_{|E|=m}\mathbb E_\nu c_E(Y)
   =\min_{\Lambda}\max_Y\mathbb E_\Lambda c_E(Y)
   \le D_m(H).
\end{aligned}
\qquad (1)
```

In the first game a **single** policy must handle every graph law. For a fixed policy, apply finite minimax to the graph versus set matrix. Capped edge laws are the convex hull of uniform laws on sets of size $m$, by scaling by $m$ and splitting opposite fractional coordinates until integral. Then minimize over policies and take a least-price proof on each graph. In the second game the policy may be optimized after the graph law, equivalently jointly with the set. Apply minimax **after** minimizing the proof separately in each cell. These are exact finite identities. Randomizing the policy changes neither optimum.

## Sampling and paying

Suppose $`W_m(H)\le\varepsilon`$, $`0\lt\varepsilon\le1`$. There is a fixed list with repetitions of

```math
L=\lceil 4(N+1)/\varepsilon\rceil
\quad\text{sets such that}\quad
\frac1L\sum_{j=1}^L c_{E_j}(Y)\le2\varepsilon
\quad\text{for every low true }Y.
\qquad (2)
```

Sample independently from the last law of (1). For a random cost $`X\in[0,1]`$ of mean at most $`\varepsilon`$ one has $`\mathbb E 2^X\le1+\varepsilon`$. The upper tail above twice the budget has probability at most $`\exp(-(2\log 2-1)L\varepsilon)`$ per graph, using natural logs. Union over at most $`2^N`$ graphs. In the power regime take the announced inverse-power upper bound for $`\varepsilon`$. For zero cost each set in the support works everywhere.

There is a paid signed realization of this list. For each $j$ mask the negative rail to zero on $`E_j`$ except at $`h=\min(m,\lfloor4\varepsilon m\rfloor)`$ allowed requests. To implement this literally OR the copies for every choice of the $h$ exceptions. Each copy uses the same substitution at every occurrence. It rejects on every promised false input by two-rail monotonicity. At least half the set indices have a successful copy on each low yes. The gate price is bounded by

```math
L(s+1)\binom mh. \qquad (3)
```

This gives polynomial price at fixed $h$, including $`4\varepsilon m\lt1`$. In general the mask factor can be superpolynomial. Merely storing or repeating the unmasked answer costs at most $`L(s+1)`$ in gates, and gives no means of enforcing those exceptions inside a copy. The policy in (1) itself costs no gates. Formula (2) also holds if the minimizing alternative for each graph law includes a choice from a finite menu of circuits of bounded price, each complete on all low yes inputs and sound on all upper no inputs. Use columns indexed by pairs of circuit and set. Minimax and the same sampling proof apply. Pay for the actual copies.

An easy sufficient condition for the list is a common intersection $B$ of size $b$. For each $Y$ use the best index for that graph, costing at most $`2m\varepsilon/b`$ on $B$. More generally if all but a fraction $u$ of $B$ lies in each $`E_j`$, the cost is at most $`u+2m\varepsilon/b`$. An inverse-power bound with polynomial $b$ suffices by [the earlier transfer](https://github.com/amcnamara/research-complexity/blob/d3730bf6a415df00c3e6689e42ae7d09d620f6c4/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-diffuse/weighted.md). The main question concerns disparate sets. A list that works on average need not work on one fixed set, even after paying for the different choices.

## In the power regime no exceptions need be purchased

For $`1\le l\le m`$ thin each sampled set $E$ to a uniform $l$-subset $F$. For each $Y,E$ first fix one winning proof. Its expected fraction in $F$ equals its fraction in $E$. Thus

```math
W_l(H)\le W_m(H),\qquad
\Pr[H(Y,\bar Y\setminus F)=0]\le l\varepsilon
\quad\text{for every low true }Y .
\qquad (4)
```

For the probability bound, a failed copy must have lost a negative label of that proof. The expected number lost is at most $`l\varepsilon`$.

If $`m\ge N^\beta`$ and $`\varepsilon\le N^{-\gamma}`$ with fixed positive exponents, take $`l=\lfloor N^\alpha\rfloor`$, $`0\lt\alpha\lt\min(\beta,\gamma)`$. Sample $`\lceil4(N+1)N^{\gamma-\alpha}\rceil`$ thinned sets using the same tail estimate as (2) on the **failure indicator**. For each set pay just one copy with **all** its negative inputs suppressed there. Each is upper sound, each is positive on its specified $l$ positions, and for each low true graph at most a fraction $`2N^{\alpha-\gamma}`$ of copies fail. The gate price is at most the list length times $`s+1`$. The set list and wires are fixed before the input. Individual copies may lose low completeness. Their OR retains it exactly.

Conversely, suppose a fixed polynomial list of upper-sound signed answers has such specified sets of $l$ unused negative labels, and for every low yes the failing fraction is at most $`\delta\lt1`$. Their paid OR has $`W_l\le\delta`$. Sample an index uniformly and use the proof from that copy on success. On failure some other proof exists and has fractional cost at most one. Consequently **existence of the weak power test is equivalent to existence of this polynomial list**. The equivalence gives no witness for the first game in (1) without a further argument.
