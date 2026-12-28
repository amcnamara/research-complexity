# What the supplier must pay

The [upper bound](proof.md) uses $`O(n/t)`$ deletion bits after the parties synchronize the signs. There are two different lower-bound questions. The first charges arbitrary chains at the balanced scale. The second charges the set of surviving tiles under a prescribed rule. They have very different controls.

## Both lengths at the balanced scale

Write $`B(w)=\sqrt{w\log_2(w+2)}`$. For every fixed $`C\ge1`$ there is a family under the hypotheses of the upper bound on which

```math
\max(p,q)\le C B(w)
\quad\Longrightarrow\quad
\min(p,q)\ge c_C B(w)
\qquad (1)
```

for some $`c_C\gt0`$ at all sufficiently large sizes. The claim allows all redesigns at pointwise error $1/3$. Take $C$ at least the absolute constant in the upper bound to ensure attainability. The family can depend on $C$. Each of its members admits a chain with a two-bit first message if the constant in the report budget can instead depend on the chosen family.

**Construction.** Change only the aspect ratio of the [placement family](https://github.com/amcnamara/research-complexity/blob/e6c00dea45b7aeeb1b3a686f4c10ca4665133210/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-exact-scale/proof.md) at `e6c00dea45b7aeeb1b3a686f4c10ca4665133210`. For fixed $`D\ge1`$ take

```math
m=2^a,\qquad h=\lceil am/D\rceil,\qquad n=4hm.
```

A placement maps an $`h\times m`$ array injectively outside a padding set $`F\subseteq[n]`$ with $`|F|\le3n/4`$. The supplier selects one point per row by a word $`X\in[m]^h`$. Its predicate asks that the reader's subset meet these selections. The observer has its own placement, row $u$ and sign table $V$ of length $m$. Its predicate requires exactly one point of that row and otherwise just padding from its own set. Both predicates together specify the entire domain. Matching placements give output $`V_{X_u}`$, mismatches give $-1$.

The two-bit color comparison at error $1/4$ and the one-bit exact answer still apply. The list of positive row positions after a successful comparison costs $`O(m\log m)`$ bits. Single-point rectangles cover the supplier predicate. All cyclic intervals of $h$ selected points occur with empty padding, and pairing each with the singleton of its start gives $n$ witnesses that are pairwise incompatible in one rectangle since $`2h\le n`$. Thus $`w=n`$.

**The lower bound with this row count.** We use the argument of [the report estimate](https://github.com/amcnamara/research-complexity/blob/e6c00dea45b7aeeb1b3a686f4c10ca4665133210/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-exact-scale/report.md) and check its dependence on $h$. It implies the following inequality with an absolute $`c\gt0`$ whenever $`h\ge m`$, which holds eventually for each fixed $D$.

```math
\frac{q+1}{\ln(q+2)}\ \ge\ c m\,2^{-3p/h}.
\qquad (2)
```

Use the common placement law of the earlier proof, with a fair padding set conditioned on its size limit, uniform injection outside it and independent uniform word, row and table. The reader gets the selected point in that row and a uniform subset $T$ of the padding. This law is legal. It is fixed before the tape.

For a fixed tape let the report decoders be $d$ in a fixed family of at most $`2^q`$ functions. For $`i\notin F`$ set

```math
b_d=\mathbb E_T d(T),\qquad
\delta_{d,i}=\mathbb E_T d(T\cup\{i\})-b_d,\qquad
L=\max_d\sum_{i\notin F}\delta_{d,i}^2 .
```

Equation (2) of [the outside effects estimate](https://github.com/amcnamara/research-complexity/blob/e6c00dea45b7aeeb1b3a686f4c10ca4665133210/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-exact-scale/effects.md#the-outside-effects) bounds $`\mathbb E L`$ by $`12+48\sqrt{2nq\ln 2}`$ after the size conditioning, which costs a factor of at most three. This step uses the earlier [Lean lemma](https://github.com/amcnamara/research-complexity/blob/e6c00dea45b7aeeb1b3a686f4c10ca4665133210/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-exact-scale/Outside.lean) for the unconditioned estimate. For a uniform row $`J=(J_1,\ldots,J_m)`$ outside $F$ put $`M=\max_d\sum_j\delta_{d,J_j}^2`$. At each draw at least $`n/4-m+1\ge n/8`$ candidates remain for $`h\ge2`$. Conditional on the previous draws and $F$, convexity on $`[0,1]`$ gives for fixed $d$ and $`s\gt0`$

```math
\mathbb E\exp(s\delta_{d,J_j}^2/4)\le\exp(2e^s L/n).
```

Iterate, sum over decoders and apply Jensen. Since $`m^2\le n`$, taking $`s=\tfrac12\ln(q+2)`$ gives

```math
\frac{s}{4}\mathbb E M\le q\ln2+2e^s m\mathbb E L/n=O(q+1).
```

For a fixed placement and first message $l$, at row $u$ the observer selects a decoder $`d=d(l,u,V)`$ without the column or padding sample. Let $`s_{l,u}(j)=\mathbb E_V[V_j(b_d+\delta_{d,J_j})]`$. The common term contributes squared norm at most one by orthogonality of the signs $`V_j`$. The other term contributes squared norm at most the row's $`M_u`$ by Jensen. Thus uniformly in $l$,

```math
\frac1{hm}\sum_{u,j}s_{l,u}(j)^2\le W=
\frac2m\left(1+\frac1h\sum_u M_u\right),\qquad
\mathbb E W=O\left(\frac{q+1}{m\ln(q+2)}\right).
```

Only the marginal law of a row enters. The correlation is bounded by the expectation of $`\max_l\sum_u |s_{l,u}(X_u)|/h`$. For each $l$ the exponential moment factors over independent word entries. Using $`e^{\lambda x}\le(1-x+xe^{\lambda/2})^2\le 2+2e^\lambda x^2`$ for $`0\le x\le1`$, the arithmetic-geometric mean bound on the factors gives at most $`(2+2e^\lambda W)^h`$ for the moment of the sum. Sum over $`2^p`$ messages and use Jensen over placements and tapes. Correlation at least $1/3$ implies

```math
\lambda/3\le p(\ln2)/h+\ln(2+2e^\lambda\mathbb E W).
```

Choosing $`\lambda=3(p(\ln2)/h+\ln4)`$ gives $`\mathbb E W\ge 2^{-3p/h}/64`$, proving (2). Every constant in (2) is independent of $D$.

**Forcing the first cost.** Now $`B(w)/(am)\to\sqrt{8/D}`$. The function $`(q+1)/\ln(q+2)`$ is increasing on $`q\ge0`$ since $`\ln u\gt1-1/u`$ for $`u\gt1`$. At $`q=C B(w)`$ the left side of (2) divided by $m$ tends to $`C\sqrt{8/D}/\ln2`$. Choose $D$ so this limit is below $`c/4`$. Then for every $`q\le C B(w)`$ and all sufficiently large $a$, (2) forces $`p\ge h/3`$. This is $`\Omega_C(B(w))`$.

If also $`p\le C B(w)`$, then $`p/h`$ is bounded in terms of $C$ because $`B(w)/h\to\sqrt{8D}`$. Equation (2) first gives $`q+1=\Omega_C(m)`$ and hence $`q=\Omega_C(m\log m)`$. This proves (1) on the **same** family. The choice of $D$ before taking the limit is essential. At a fixed aspect ratio, a sufficiently generous report budget permits the two-bit first message above.

## A control for deletion bits alone

Fix $`t,r\ge1`$. Use $`n=8tr`$ tiles in $r$ disjoint groups. Each group has one block per sign, each of size $`4t`$. A word $`x\in\{-1,1\}^r`$ selects the entire block of sign $`x_k`$ in group $k$ for each $k$. Take observer $`(k,b)`$ with $`b\in\{-1,1\}`$. Activate just group $k$ and label each tile of sign $s$ by $`bs`$. Give both parties the same table for free. It admits the margin conditions with identical scalar unit estimates and directions equal to the labels.

Suppose a forward description allows the observer to retain tiles with at most $t$ on the smaller side at its group, always. Require only that **each fixed true tile** there survive with probability at least $2/3$. Even with public coins this description needs $`\Omega(r)=\Omega(n/t)`$ bits.

Indeed fix $`b=1`$. The expected loss from the selected block is at most $`4t/3`$. With probability at least $`1-4/9=5/9`$ more than $t$ of that block remain, by Markov at loss $`3t`$. The larger side therefore predicts $`x_k`$ with probability at least $5/9$. For a uniform independent word, at fixed tape each of $`2^p`$ messages can predict one sign vector across all groups. The [finite choice bound](https://github.com/amcnamara/research-complexity/blob/e6c00dea45b7aeeb1b3a686f4c10ca4665133210/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-exact-scale/effects.md#a-bound-for-finite-choices) gives expected normalized correlation at most $`\sqrt{2p\ln2/r}`$ even with the best choice for each word. Averaging tapes forces $`p\ge r/(162\ln2)`$. The one-bit rule of [the upper bound](proof.md#one-bit-for-a-large-deletion) uses at most $r$ bits here. With exact survival, distinct words require distinct messages. That exact version works also with blocks of size $`t+1`$.

For contrast, make the reader's question the tile itself, the supplier predicate selection and the observer predicate activation. Add singleton suppliers selecting just one tile, making the fractional weight exactly $n$ by singleton witnesses. The answer on a legal triple is the label $`bs`$. The first separate cost is zero. The exact second sender knows the selected sign in the addressed group on legal inputs and can send $`bs`$. One bit is necessary by varying $b$. Yet the chain can send just $b$ as the report with **no** first bits, since the reader knows $s$. Thus even the pointwise survival lower bound charges a particular representation. Equation (1) uses a separate argument against arbitrary protocols.
