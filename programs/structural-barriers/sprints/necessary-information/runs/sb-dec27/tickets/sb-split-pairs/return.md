# Knowing which ladders will be paired beats learning the pairs in order

**Jointly chosen labels strictly improve the optimal leading read coefficient.** They can do this while disclosing exactly the same pairs by the second decision. In the direct code the first message identifies the partners of one quarter of the ladders. In an optimal code the first message identifies the full half of the ladders that will have visible partners at selection. This lets the observer buy the cheaper first design on every one of them.

| Information before first design | Leading read coefficient | Fraction of the full visible saving |
|---|---:|---:|
| Best joint channel | $`4.13605477205\ldots`$ | $`1/2`$ |
| Direct first pairs, even with an optimized late label | $`4.14423570960\ldots`$ | $`1-\sqrt{3/8}`$ |

The gap lies strictly between $`0.0081809375501`$ and $`0.0081809375506`$. The [frozen strict prediction and both numerical intervals](prediction.md) survive. The rival equality fails. This is an author candidate for the prediction obligation.

## Experiment

Let $`8\mid n`$, $`0\lt\eta\le1/20`$, $`B=\lceil1/\eta\rceil`$, $`m=2nB`$ and $`L=\log_3(1/\eta)`$. Place an arbitrary word on $n$ disjoint open two-row ladders of width $B$. A read of any adjacent parity or upper left bit costs one and is independently correct with probability $`3/4`$, including repeats. Side observations, descriptions and work are free.

An independent uniform perfect matching assigns one hidden flip of probability $`p=\eta^{1/10}/2`$ to each pair, independently across pairs and of the word, paid noise and protocol coins. The observer alone receives two labels drawn jointly from the matching alone with independent randomness. Each has at most $`C=2^{\lfloor(n/8)\log_2 n\rfloor}`$ possible values.

1. The first label and tape determine the first list. The tape **alone** fixes a menu of at most $`2^{\lfloor m\sqrt\eta\rfloor}`$ second lists including stops.
2. With the first replies the observer sees the second label and each top endpoint XOR corrupted by its pair's flip. Only after committing to a menu entry does it receive the entire matching, both exact row endpoint XORs on every ladder and the second replies.
3. The reader gets public coins, a single fixed report of at most $`\lfloor m(1-H_2(1/3)+\eta)\rfloor`$ bits including control, and a late site. It gets no matching side information. Error is at most $`1/3`$ for every word and site fixed before all randomness.

Let $T$ minimize the maximum total paid reads over paths. Compare arbitrary joint channels and direct disclosure of the first $`n/8`$ pairs in least-unmatched order followed by the next $`n/8`$. Direct means exactly those observations at their respective times. At $`n=24`$ the first direct record requires $9177$ values and only $8192$ are allowed. Direct disclosure is undefined at this exceptional size. Both schemes fit for every admissible $`n\ge32`$.

Use the [visible and independent price constants](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/scale.md#two-score-levels) $`v=a_V/2`$ and $`i=a_I/2`$. For each row of the table, [equation (18)](construction.md#pointwise-error-and-precision) gives

```math
\lim_{\eta\downarrow0}\liminf_{\substack{n\to\infty\\[0pt]8\mid n}}\frac T{mL}
=\lim_{\eta\downarrow0}\limsup_{\substack{n\to\infty\\[0pt]8\mid n}}\frac T{mL}
=\begin{cases}
(v+i)/2 & \text{joint},\\[0pt]
v+\sqrt{3/8}\,(i-v) & \text{direct}.
\end{cases}
```

The error in $`T/m`$ relative to the corresponding leading term is bounded in absolute value by $`O(\log L)`$ for sufficiently large $n$ at each sufficiently small slack. This does not require convergence at fixed slack or assert a simultaneous growth regime.

## Proof guide

1. [Fit both floors, (1)–(5)](labels.md). Group direct records by their endpoint set. Partition each class into groups of at most $C$ records. Send a global group number early and a position within the group late. Counting the rounding loss in every class shows that the number of groups is at most $C$ from $`n=32`$ onward. The two messages together and the direct record determine each other. A bound on joint range alone would have been insufficient.
2. [Bound any joint code, (6)–(7)](converse.md#any-two-labels). Moving the second label to the start only enlarges the choices. The earlier combined-budget converse caps the saving at one half even with both labels available then.
3. [Price direct first information, (8)–(13)](converse.md#fix-only-the-first-label-to-be-direct). Conditional on the initial pairs, $`q=3n/4`$ vertices still have a uniform matching. A general late label admits a refinement identifying at most $`q/6`$ residual pairs up to arbitrarily small fractional excess in expectation. Replay keeps the first design, buys the whole chosen second list and couples the remaining data only after commitment. One report forces a penalty for skimping on first counts where a partner fails to be identified. For a predetermined residual set of fraction $s$ the expected incident count is at least $`q(s-s^2/2)`$. The resulting net saving is bounded by the smaller root $`\gamma`$ of $`s-s^2/2=1/6`$ within that population. The global fraction is $`1/4+3\gamma/4`$.
4. [Attain both bounds, (14)–(18)](construction.md). For direct disclosure, supplement the first endpoints with a residual prefix just below fraction $`\gamma`$. For the joint code use the exact final endpoint set. At selection cancel each disclosed pair's common flip and use the single-ladder rule elsewhere. The universal menu and hard path cap include surplus votes, failed coverage and overflowing requests. A single shifted covering index satisfies the pointwise error target.

**Boundary of the direct control.** [Equations (19)–(21)](timing.md) test using spare early values to carry extra matching information. Sublinear extra bits conditional on the direct first pairs leave the direct coefficient unchanged. Any positive linear allowance permits an improvement, even retaining both direct disclosures. This differs from uninformative padding. With the [site available before the reads](timing.md#giving-the-readers-site-to-the-observer-first), either rule instead costs $`B\log_3 B`$ total to leading order.

## Evidence and receiving decision

The supervisor provisionally accepted the equality and rejected the numerical forecast in the [previous one-label comparison](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/return.md). They asked for a test of early membership information and correlated labels without stating a winner. The new prediction is at `bd059b14ed0722ca46c1c78295c822a57d8b362e`, the coding proof at `2184c5896b58ef9e6fcf1e386d2c209142c600be` and the matching upper and lower bounds at `44d37df5eb5f6219c485b66f8c0dcbccb14c25d7`.

[Verification](verification.md) at `821d82bafb8e97e41ced810f4ad1c004de7e00e7` includes rational price bounds, exact small enumerations, informative padding tests and six Lean lemmas. The probabilistic and asymptotic arguments remain hand proofs. [Primary comparisons](sources.md) separate the result from enumerative coding, successive refinement and action-dependent observation. Priority and independent review are open. No unrestricted complexity class conclusion follows.

**Recommendation to the receiving supervisor.** Retain the strict comparison provisionally and request independent tests of conditional replay in (9)–(10) and first-design independence in (11)–(13). A distinct next decision would ask how many early bits are necessary to attain the joint price when only the total description size stays fixed and the early part can be much shorter. The supervisor's decision on this return is pending.
