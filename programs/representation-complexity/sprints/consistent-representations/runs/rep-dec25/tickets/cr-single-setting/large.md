# Large thresholds lose access to the fast decay

MIX · cr-single-setting · [partition](../../../../../../OBLIGATIONS.md) · candidate hand proof

Take [the physical experiment](../cr-fixed-sensor/README.md#exact-comparison) at `601ed49db6e15160d7b17e94aabb261c13238d3d`, now imposing the threshold on **every** shot. For $`d=10`$, $`T=\lfloor\sqrt n\rfloor`$ and fixed $`0\lt\varepsilon\le1/4096`$, let $W$ be worst expected **total** duration. For sufficiently large $n$ and a sufficiently large absolute $`C_0`$,

```math
                  h\ge C_0\log n\quad\Longrightarrow\quad
                  W\gtrsim n^{3/2} h^2.                             \qquad (2)
```

In this argument the balanced partition can be known from the start and the efficiency fixed and known at $`1/2`$. Both pools can even use arbitrary different, adaptive thresholds **at least** $h$, selected before each observation. Allow arbitrary feedback and stopping. The crucial constraint is on the output of every short exposure, even in the blind stage.

## Two laws on fixed physical inputs

Put $`b=\lfloor n/80\rfloor`$. Use ten fixed cells with $b$ blocks of eight active positions each, padded with zeros to balanced sizes. This fits since $`8b\le\lfloor n/10\rfloor`$. Group the cells into five pairs. With a common fair sign choose the order $AB$ or $BA$ within **all** pairs. A cell of type $A$ has independent blocks drawn according to law $A$ in [the mixture calculation](blocks.md), and likewise for $B$. All blocks are independently permuted given the sign. Choose these parameters once per input before drawing any experimental coins.

At each active position write $v$ for its coordinate in the block. For one common positive $r$ to be chosen below, set

```math
 x_v=\frac34+r-\frac v8,\qquad
 R_v=r+\frac1{x_v},\qquad
 \gamma_v=r+R_v,\qquad
 p_v(r)=\sin^2\!\left(\frac12\sqrt{r R_v}\right).
```

For $`0\lt r\lt1/4`$, $`x_v\in[1/2+r,1+r]`$. Hence $`R_v\ge r+1/(1+r)\ge1`$ and $`1\le\gamma_v\le2r+1/(1/2+r)\le2`$. The arcsine is on its principal branch, so the two rates of the oscillator are exactly $`r,R_v`$, with **the same slow rate** $r$ across all active sites. On zeros use damping one.

Write $`S_A,S_B`$ for the two block mass sums. As $`r\downarrow0`$ the first-order mass coefficients follow from $`p_v(r)=(r/4)/(3/4-v/8)+O(r^2)`$.

| Type | Values of $v$ | Sum of $`1/(3/4-v/8)`$ |
|---|---|---|
| $A$ | one $`2`$, one $`-2`$, six zeros | $`2+1+6(4/3)=11`$ |
| $B$ | four $`1`$, four $`-1`$ | $`4(8/5)+4(8/7)=384/35`$ |

Consequently $`5b(S_A+S_B)=769br/28+O(br^2)`$. By continuity we can fix $r$ between half and twice $`r_0=28/(769b)`$ to make this quantity **exactly one**, using the values at those endpoints for sufficiently large $b$. Every such choice has $`r/r_0=1+O(1/b)`$. The active masses are comparable to $`1/n`$ and respect $`p_i\le n^{-1/2}`$. Every exchange of two oppositely typed blocks preserves the normalization. The union of the first cells of all five pairs changes under the sign flip by

```math
             \Delta_n=5b(S_A-S_B)=\frac1{769}+O(1/n)
                      \gt 2\varepsilon .                             \qquad (3)
```

Thus a successful joint report tests the sign. Its two transcript laws must have total variation at least $`1/3`$.

## What a shot can resolve

The response of a site is $`q_{v,t}=(1-Z_v(t))/4`$ with $`Z_v(t)=(R_v e^{-rt}-r e^{-R_v t})/(R_v-r)`$. Substitution gives the exact decomposition

```math
 \begin{aligned}
 q_{v,t}&=u_t+\beta_t v +\frac{r x_v}{4} e^{-R_v t},\\[0pt]
 u_t&=\frac14\left[1-\left(1+r(3/4+r)\right)e^{-rt}\right],\qquad
 \beta_t=\frac r{32}e^{-rt}.                                      \qquad (4)
 \end{aligned}
```

The fast term is the only part nonlinear in $v$. For all $`1\le t\le T`$, $`q_{v,t}\asymp t/n`$. To see this, $`1\ge Z_v(s)\ge e^{-rs}\ge c`$ for $`s\le T`$ by the formula and monotonicity. Integrating the oscillator equation gives $`q_{v,t}=(rR_v/4)\int_0^t(1-e^{-\gamma_v(t-s)})Z_v(s)\,ds/\gamma_v`$. Use the lower bound on $`[0,t/2]`$ and $`rR_v\asymp1/n`$.

Cap a policy at total duration $D$, aborting before a shot would exceed that amount. Fix a small absolute $`\delta\gt0`$. For each pool separately with $k$ active sites call it weak if $`kt/n\lt\delta h`$. This decision uses only time, the mask and the common active positions. Choose $`\delta`$ so its mean is at most $`h/4`$. A one has probability at most $`\exp(-c h)`$ by Poisson Chernoff, including for any threshold above $h$. This covers **both** pools whenever $`t\lt\delta h`$, even if one contains every active site.

Modify a shot by returning zero on weak pools. On every other pool drop just the last term of (4) at each active position. Such a pool has $`t\ge\delta h`$. The removed total is at most $`Ckr e^{-t}\le C'e^{-\delta h}`$. For large $n$ each remaining site mean is still comparable to $`t/n`$, and the remaining pool mean is at least $`\kappa h`$ with some absolute $`\kappa\gt0`$. The Poisson counts at the true and modified means can be coupled by adding an independent Poisson count of the removed mean. This changes the bit with probability at most that mean. Following the same policy on common histories until the first discrepancy gives, at each endpoint, a total variation cost at most

```math
                              C D e^{-c_1 h}.                       \qquad (5)
```

There are at most $D$ shots and two outputs per shot. The simulated zero bits, including runs of them, can affect all later choices. The coupling accounts for that dependence.

## Dominating an adaptive comparison by fixed observations

Move from one sign to the other by exchanging the two blocks at the same ordinal position in one cell pair at a time, $`5b`$ exchanges in all. Every intermediate law is a mixture of admissible inputs. For **one exchange** condition on every other block, which has the same distribution on the two sides. We can supply these other site parameters to a simulator. It needs to work without knowing which way the two blocks to be exchanged were drawn.

Supply it with two independent eight-stream experiments as in (1), one per block. Choose

```math
          \lambda=\kappa h/32,\qquad \alpha=r/32,\qquad
          m=\lfloor D/(\delta h)\rfloor .
```

These are valid positive means for large $n$, with $`\lambda\gt2\alpha`$. Keep each latent vector fixed throughout. A shot of the modified policy with a nonweak pool uses one fresh row of the two experiments, and other shots require no rows. There are at most $m$ such rows since each of those shots costs at least $`\delta h`$. At a common history proceed as follows.

1. Draw all policy choices as prescribed. For a weak pool return zero. For a nonweak pool take the stream count of each of its sites belonging to the two exchanged blocks and retain each arrival independently with probability $`e^{-rt}`$. The resulting mean at such a position is $`\lambda e^{-rt}+\beta_t v`$. The two pools are disjoint, so even when both are nonweak no stream entry is used twice.
2. For a pool containing $`l\le16`$ such positions let $`M_0`$ be its affine mean with just the unknown coordinates $v$ set to zero. Add an independent Poisson count of mean $`M_0-l\lambda e^{-rt}`$. This is known given the other blocks and design. Also $`M_0\ge\kappa h`$, since it is the average over the independent permutations at this fixed mask and the same bound holds for every realization. Thus $`l\lambda e^{-rt}\le\kappa h/2`$ and the addition is legal. This use of an **algebraic** average presumes no uniform posterior at the adaptive history.
3. Sum the thinned and added counts and apply the policy's threshold. Conditional on the latent vectors these are exactly the two fresh modified pool laws, by Poisson thinning and addition. By induction the full transcript, including actions, disclosure and stopping, has the right distribution on each side of the exchange.

This is a common randomized map for the two sides, even though their distributions of histories can differ. The independent auxiliary counts are used to **upper bound information** in a comparison. They are not a free physical resource. We do not try to supply such observations for every block simultaneously.

The parameter in (1) is $`\rho=m\alpha^2/\lambda\le C D/(n^2 h^2)`$. By contraction of total variation and the product inequality the cost of one exchange is at most $`C\rho^2`$. Average over the other blocks and sum by the triangle inequality. Restoring the two original endpoint experiments by (5), the distance between their capped records is at most

```math
              C\left(D e^{-c_1h}+\frac{D^2}{n^3 h^4}\right).         \qquad (6)
```

## Expected duration

Take $`D=c_2 n^{3/2} h^2`$ for a small enough absolute $`c_2`$. The second contribution in (6) is then at most $`1/16`$. For sufficiently large $`C_0`$ the first is at most $`1/16`$ uniformly for $`h\ge C_0\log n`$, since $`h^2 e^{-c_1h}`$ eventually decreases. The proof includes $`m=0`$ when no nonweak observation is possible. Uncapping costs at most $`W/D`$ in total variation at each endpoint by Markov and coupling. Thus

```math
                    \frac13\le \frac18+2W/D ,
```

which gives (2). In particular no favorable stopping branch or choice of background sites escapes the charge. This argument required neither knowledge of a blind stopping rule nor a lower bound for a prescribed set of masks.
