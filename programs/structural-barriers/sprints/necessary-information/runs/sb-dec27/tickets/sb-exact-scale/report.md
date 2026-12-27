# Locating the excess in the observer's report

**Additional control on the [same family](proof.md).** For first budget $`p\ge1`$ write $`r=m2^{-3p/t}`$. The minimum report length at pointwise error $1/3$, with arbitrary redesign and all control charged, satisfies

```math
c(1+r\log_2(r+2))\le q_*(p)\le C(1+r\log_2 m)
\qquad (1)
```

for positive absolute constants. In particular, for $`1\le p\le (t/6)\log_2 m`$ we have $`r\ge\sqrt m`$ and the best report has order $`m2^{-3p/t}\log m`$. Thus **every fixed multiple** of the balanced scale as first budget still requires $`\Omega(m\log m)`$ report bits, with a constant depending on that multiple. At zero first bits the [equality restriction](proof.md#first-alphabet-at-the-two-error-thresholds) rules out any report. The lower estimates below on the matching law hold even at zero.

## A second moment at a random row

Use [the random row](effects.md#a-random-row) with arbitrary $q$. Write

```math
M(D,J)=\max_{d\in\mathcal L}\sum_{j=1}^{m}\delta_{d,J_j}(D)^2.
```

We claim

```math
\mathbb E_{D,J} M(D,J)\le C_0\frac{q+1}{\ln(q+2)}.
\qquad (2)
```

For fixed $D,d$ let $`z_i=\delta_{d,i}(D)^2/4\in[0,1]`$ on the complement of $D$. Its sum is at most $`L(D)/4`$. Condition after each initial segment of sampling without replacement. At least $`n/4-m+1\ge n/8`$ points remain since $`t\ge2`$. For $`s\gt0`$, convexity gives $`e^{s z}\le1+(e^s-1)z`$ on the unit interval. Thus the conditional expectation of $`e^{s z_i}`$ at the next draw is at most $`\exp(2e^s L(D)/n)`$. Iterate, sum over at most $`2^q`$ reports and apply Jensen to get

```math
\frac{s}{4}\,\mathbb E_{J\mid D} M(D,J)
\le q\ln2 + 2e^s m L(D)/n.
```

By (2) of [the effects lemma](effects.md#the-outside-effects), after conditioning on the size restriction $`m\mathbb E L(D)/n=O(\sqrt{q+1})`$ since $`m^2\le n`$. Average and take $`s=(\ln(q+2))/2`$ to prove (2).

## Accounting for the entire first message

For fixed tape, placement $K$, row $u$ and first message $c'$ use $`s_{c',u}(j)`$ from [the proof](proof.md#an-obstruction-for-arbitrary-chains). In that row the choice of decoder $`d=d(V)`$ may use $`K,u,c',V`$. We have

```math
s_{c',u}(j)=
\mathbb E_V[V_j b_d(D)]+\mathbb E_V[V_j\delta_{d,J_j}(D)].
```

The first terms have sum of squares at most one by orthogonality of the $`V_j`$, since the same bounded function $`b_{d(V)}(D)`$ occurs for all $j$. For the second terms Jensen gives sum of squares at most $`M(D,J)`$. Consequently for every $c'$,

```math
\frac1{tm}\sum_{u,j} s_{c',u}(j)^2
\le W(K):=\frac2m\left(1+\frac1t\sum_u M(D,\phi(u,\cdot))\right).
\qquad (3)
```

The right side is independent of the first message. Only the marginal row law was used in (2), so independence between rows of the injection is unnecessary.

Apply the [earlier exponential comparison](https://github.com/amcnamara/research-complexity/blob/eae10f8adb525e4a6c5db91cc6b6092ec32c4153/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-chain/tradeoff.md#converse-with-the-actual-conditional-index) directly to the independent word entries. Put $`g_{c',u}(j)=|s_{c',u}(j)|`$. For $`0\le g\le1`$ and $`h\gt0`$, convexity gives

```math
e^{hg}\le(1-g+ge^{h/2})^2\le2+2e^h g^2 .
```

Conditional on tape and placement, the actual correlation is at most the mean over $X$ of $`\max_{c'}\sum_u g_{c',u}(X_u)/t`$. For each choice the exponential moment of the sum factors over $u$. The arithmetic-geometric mean inequality on these factors and (3) give an upper bound of $`(2+2e^h W(K))^t`$. Sum over the $`2^p`$ choices before taking logarithms. Averaging over placements and tapes and applying Jensen again, success at least $2/3$ implies

```math
h/3\le p(\ln2)/t + \ln\big(2+2e^h\mathbb E W(K)\big).
```

Take $`h=3(p(\ln2)/t+\ln4)`$. Then $`\mathbb E W(K)\ge e^{-h}=r/(64m)`$. From (2) and (3), $`r\le C_1(q+1)/\ln(q+2)`$. In particular $`r=O(q+1)`$ and $`\ln(r+2)=O(\ln(q+2))`$, proving the lower bound of (1) since $`q\ge1`$ by varying the table at one question.

## Attaining the scale while the residual is polynomial

At $`p=1`$ use the balanced placement test with the independent thinning from the [proof](proof.md#first-alphabet-at-the-two-error-thresholds) and send all positive positions if the test accepts. This costs $`O(m\log m)`$ and $`r\ge2^{-3/2}m`$ there.

At $`p\ge2`$ use the two-bit color test. On unequal colors report constant negative. On equal colors use a public cyclic interval of $`k=\min\{t,\lceil t/3\rceil+1\}`$ rows. A shift within $`1/(2t)`$ total variation of uniform suffices to cover each fixed row with probability at least $1/3$. For these rows the supplier always includes the first $`l=\min\{a,\lfloor(p-2)/k\rfloor\}`$ bits of their zero-based column numbers. The interval and prefix lengths are fixed independently of the color comparison. The supplier knows neither the comparison outcome nor the target row.

For an uncovered target row report an independent fair sign. For a covered row send just the positive positions with the prescribed prefix, as in (3) of the proof. If $`l=a`$, send the answer bit directly. The format flag and all lists fit fixed maxima. On matches the error is at most $1/3$, and on mismatches a mistake requires a color collision.

For $`l\lt a`$ we have $`3p/t-l\le 1+6/t+(3k-t)a/t`$ by $`(p-2)/k\lt a`$. This is absolutely bounded since $`3k-t\le6`$ and $`t=am`$. Thus at most $`m2^{-l}=O(r)`$ names are needed and each costs $`O(\log m)`$ bits. This proves (1). It also gives a one-bit report at $`p\ge2+ka`$. The bounds can differ when the residual grows subpolynomially. This comparison on one family gives no universal upper bound.
