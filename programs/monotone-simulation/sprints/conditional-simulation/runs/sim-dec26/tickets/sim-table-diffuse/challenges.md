# A repeated test distinguishes the two proof orders

For the fixed circuit of [(1)](threshold.md), the common-law value has a second interpretation. On each of $t$ rounds present a low true graph. After seeing it and the whole preceding history the responder chooses **any** probability law on its proofs, disclosing the marginal vector $`q_j`$ of distinct requests. Pay the average frequency on the least requested $m$ positions,

```math
A_m(\bar q),\qquad \bar q=\frac1t\sum_{j=1}^t q_j.
```

A pure response is allowed. This is a structural test of a DAG, with no assumptions of efficient play and no extra gates. The challenger may depend on all the earlier vectors but must present the next graph before seeing its proof.

## Value and finite length

Write $`\rho=D_m(H)`$. For $`0\lt\eta\lt1`$ the challenger can guarantee

```math
A_m(\bar q)\ge(1-\eta)
   \left(\rho-\frac{\log(N/m)}{\eta t}\right).
\qquad (17)
```

Conversely one fixed pure proof policy keeps this value at most $`\rho`$ for **every** sequence, by choosing cheap proofs for one optimal law. Indeed the smallest average is at most the average under that law. Thus the limiting value is exactly $`D_m`$, with pure or mixed responses. For $`\rho\gt0`$ take $`\eta=1/2`$ and $`t=\max(1,\lceil4\log(N/m)/\rho\rceil)`$ to obtain at least $`\rho/4`$. In particular all but at most $`m-1`$ labels individually have average frequency at least $`\rho/4`$. This last consequence is weaker than the bound on the smallest average.

Here is a proof using a capped variant of multiplicative weights. Start with the uniform law $p$. At each round some graph forces every proof to have $p$-price at least $`\rho`$, by (1). Present one such graph. Its response $q$ satisfies $`\langle p,q\rangle\ge\rho`$. Write

```math
Z=\sum_i p_i(1-\eta q_i),\quad z_i=p_i(1-\eta q_i)/Z,\quad
p'_i=\min(1/m,a z_i),\qquad \sum_i p'_i=1.
```

The scale $`a\ge1`$ exists by continuity and strict positivity of $z$. Use $`p'`$ at the next round. For every competitor law $v$ with the same cap,

```math
\sum_i v_i\log(z_i/p'_i)\le0.
\qquad (18)
```

Indeed the ratio is at least $`1/a`$, and wherever it is larger, $`v_i\le p'_i=1/m`$. Thus the $v$-average of the ratio minus $`1/a`$ is at most its $`p'`$-average. Adding back $`1/a`$ gives a bound of one. Use $`\log x\le x-1`$. [Lean verifies (18)](Clip.lean) for arbitrary finite competitors.

Take $v$ uniform on any $m$ positions. The potential $`\Phi(p)=-\sum_i v_i\log(m p_i)`$ is nonnegative under the cap and starts at $`\log(N/m)`$. Equation (18) implies

```math
\Phi(p')-\Phi(p)
 \le \log Z-\sum_i v_i\log(1-\eta q_i)
 \le -\eta\rho+\frac{\eta}{1-\eta}\langle v,q\rangle .
```

Use $`Z\le1-\eta\rho`$ and $`-\log(1-u)\le u/(1-u)`$. Sum and minimize over the same competitor set across the whole history to obtain (17). The proof works with any positive lower bound on $`D_m`$ in place of $`\rho`$. The projection is classical, as in [Hsu, Roth and Ullman, Definition 2.11 and Algorithm 2](https://arxiv.org/pdf/1211.0877#page=9). Here the next discount is applied to the **projected** law and the estimate is for arbitrary realized marginal vectors.

## Why a fixed list can fail

With a list announced in advance, denote its empirical graph law by $`\nu`$. The responder minimizes first over the final set of $m$ labels and then chooses a least-cost proof for that set on each graph. The resulting value is exactly the inner minimum in [equation (9)](mixed.md#the-order-that-can-fail). The maximum over fixed lists is bounded by $`W_m`$ and approaches it by rational approximation on the finite graph simplex. On the veto example, choose a block least often forbidden. It can be exempted everywhere except at most a $`1/l`$ fraction of rounds. This works even with pure responses. Yet (17) forces a constant average with adaptive graphs on that very DAG. A single list independent of the responses cannot replace the decision at each round in general.

If the responder's policy was fixed in advance, (17) gives a short list **depending on that policy** with the indicated frequency bound. For the opposite quantifiers, the construction above requires observing marginals or actual pure replies. Observing only the graph or one expected scalar cost was not assumed sufficient.
