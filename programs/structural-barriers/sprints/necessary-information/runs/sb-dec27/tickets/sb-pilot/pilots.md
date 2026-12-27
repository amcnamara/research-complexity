# A test with rare uninformative pilots

[Prediction](prediction.md) · [Timing, report inequality and cost bound](https://github.com/amcnamara/research-complexity/blob/3685cc770a1d2a788af6a72f8407f0309ffcac66/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-thresholds/bounds.md)

## Experiment

Use the contract and order of limits in the prediction. The order sign $`F_i`$ is $+1$ for $a$ first, $-1$ for $b$ first, with default $+1$ if neither vote gap reaches $`\lfloor L-\sqrt L\rfloor`$. It is the actual high-threshold order. It must be determined by the history just before local pair read number $`k+1`$, or at termination if there is no such read. This allows the analyst to record a decision by replaying the tree. All statements allow arbitrary interleaving unless specified.

Test a uniform independent physical word. Let $W$ include all independent algorithmic coins, including tapes to answer every hypothetical question. Let $B$ be the one report. Write $`Y=(\widehat a,\widehat b,\widehat c)`$ in a group for the inverse transform of the three answers from $`B,W`$. Use the following variables, suppressing group indices.

```math
\begin{aligned}
x&=(a,b),\quad w=c\oplus\widehat c,\quad D=(\widehat a\oplus\widehat c,\widehat b),\quad
J=D\oplus(c,0),\quad s=x\oplus J,\\[0pt]
\tau(t)&=\mathbf 1_{\{t=10\}}-\mathbf 1_{\{t=01\}},\quad
\chi_b=(-1)^b,\quad \tau(t)=(\chi_{t_2}-\chi_{t_1})/2 .
\end{aligned}
```

All divergences here are in nats. Under $`P^\circ`$, keep the true marginal of $`B,W`$, generate the word by adding independent answer errors of probability $1/3$ and inverting, then run the observation experiment ignoring the supplied report. The [parent report inequality](../sb-thresholds/bounds.md#what-one-depth-supplies) gives

```math
D_{\rm KL}(P\Vert P^\circ)\le n\gamma,\qquad
\gamma=(3\eta+1/n)\ln2 .
\qquad (1)
```

This includes all the simulation variables below. Generate them from the word using the same kernels in both experiments, imposing consistency with the actual report only under $P$. In the joint likelihood ratio the observation kernels cancel. The one extra bit in the bound covers varying lengths up to the cap.

Write $`\mathbb E`$ for actual expectation with a uniform group when indices are omitted. The backward probabilities of $`(s,w)`$ are $`(8,1)/27`$ at $00$ and $`(2,4)/27`$ at each other $s$, with entries ordered by $w$. The probability of a relevant group $`s\in\{10,01\}`$ is $`4/9+o(1)`$ by (1). Define

```math
A=\mathbb E F\tau(s),\qquad q=P(F\tau(s)=-1),\qquad
\rho=\frac{T}{3nL}.
```

Here $T$ is maximum reads. By [the high-depth charge](../sb-thresholds/bounds.md#a-cost-for-switching), dropping the switch term,

```math
A=4/9-2q+o(1),\qquad
\rho\ge \frac23(7/3+q)-o(1)=\frac{46}{27}-\frac A3-o(1).
\qquad (2)
```

Thus a fixed saving requires positive advantage bounded away from zero.

## Hide a random subset from the pilot

For each of $a,b$ generate its first $k$ replies, used or unused, from a single sign of error $`\delta=(1+3^k)^{-1}`$ and independent randomization. Indeed if $`p_b(z)`$ is the usual probability of the length-$k$ string $z$ given bit $b$, use the following distribution given sign $b$.

```math
K_b(z)=\frac{(1-\delta)p_b(z)-\delta p_{1-b}(z)}{1-2\delta}.
```

For $`k\ge1`$ the likelihood ratios lie between $`3^{-k}`$ and $`3^k`$, giving nonnegative probabilities. Each row sums to one and mixing the rows with error $`\delta`$ recovers exactly the original law. Use independent correctness signs for later replies of each bit and for all third-bit replies. No sign or extra randomization is supplied to the observer. The observer sees the usual replies. This is an analyst's simulation.

Let $o$ be the pair of preliminary signs. Independently mark groups with probability $`r=4\delta^2`$. On a marked group generate $o$ uniformly independently of the word. On every other group use the ordinary conditional sign law minus $`r/4`$ at each atom, divided by $`1-r`$. The minimum ordinary mass is $`\delta^2`$, so this gives the right mixture. Marking only a thinner fraction works as well. The useful separation for the stated $r$ is

```math
r=\eta^{o(1)},\qquad \gamma/r=o(1).
```

Write $S$ for the marked set. Define $`\mathbb E_* U=(nr)^{-1}\mathbb E\sum_{i\in S}U_i`$, the mean for a uniform index conditional on its mark. Under $P$, the unconditioned pilot sign pair is uniform and agrees with $x$ with probability $`(1-\delta)^2`$. Given agreement, the sign, truth and all other randomness affecting the tree and report have the same joint law whether or not we condition on this index being marked. The mark on this index is unused except to generate its signs. Thus

```math
\left|A-4\mathbb E_*\mathbf 1_{\{x=o\}}F\tau(s)\right|
\le 2(1-(1-\delta)^2).
\qquad (3)
```

In particular we do not estimate an ordinary expectation just by conditioning on a rare event that could change the report.

## Replay in the actual decision order

Give an analyst the initial data $H$ consisting of $W$, the marks, all preliminary signs and their simulation seeds, the other independent noise signs, and all truths outside $S$. Use only finite streams as long as needed for the capped tree and the extra pilots. Also give the analyst all marked third bits $`C=(c_i)_{i\in S}`$. Initially under $P$ the hidden marked pairs are independent uniform even given $`H,C`$.

Simulate to the first request for a local pair read past $k$ on any as-yet-hidden group. Record its sign $F$ and reveal its true pair to the analyst. Resume and repeat. At termination append any remaining marked indices in index order recording the known signs before revealing the pairs. Under $P$ the next pair is still uniform. Under $`P^\circ`$ given also $B$, each such pair has conditional law

```math
P^\circ(x=z\mid H,C,B,\text{past})=
\frac{1-d_w}{4}+d_w\mathbf 1_{\{z=J\}},
\qquad (d_0,d_1)=(3/7,-3/13).
\qquad (4)
```

This follows by normalizing the two columns of the table at fixed $w$. Neither the next index nor the sign uses the next pair. Even if only a subset of histories is reached with the actual supplied report, the simulation uses the tree on all histories ignoring that extra report.

The conditional chain rule in this order costs at most $`n\gamma`$ in (1). Hence substituting (4) for the next actual conditional law given the report in any test of absolute value at most one costs at most $`\sqrt{2\gamma/r}`$ in marked mean, by Pinsker and Cauchy–Schwarz over all reveals. Use first $`F\tau(o\oplus x)`$, whose actual mean vanishes without the report, and then the test in (3). Put $`v=o\oplus J`$. Since $`\mathbf 1_{\{v=00\}}\tau(v)=0`$, these give

```math
\mathbb E_* Fd_w\tau(v)=o(1),\qquad
A=\mathbb E_* F(1-d_w)\tau(v)+o(1).
```

Now $`d_w=(9+30\chi_w)/91`$. The resulting pair of tests is

```math
\boxed{\mathbb E_*F\tau(v)=A+o(1),\qquad
\mathbb E_*F\chi_w\tau(v)=-\tfrac3{10}A+o(1).}
\qquad (5)
```

The tests use one final reconstruction. They remain sensitive when the pilot error tends to zero. The marked signs are independent of the marked truth initially, yet the sign of the order can still depend on a great deal of other data. In particular (4) alone has a cancellation between its two possible weights. A further constraint is needed to infer that $A$ vanishes.
