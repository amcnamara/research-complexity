# Charging the remaining trials after fixing a prescribed set

## Finite transfer at one degree

At each large order $V$ let $`N=\binom V2`$, $`h=\lfloor\log_2 N\rfloor`$ and $`R=(\log_2 N)^{3/2}`$. Target the presence of a $`\lceil V/2\rceil`$-clique on labelled vertices. A finite external law independent of the input chooses a cap $`q\in\{0,1,h\}`$ and a single-output circuit using at most $q$ NOTs. At every earlier NOT prefix the next guard has a positive depth-two unbounded fan-in description, even at unreachable prefixes. A fixed complete transcript leaves an unrestricted positive continuation. Charge all binary AND and OR gates, all NOTs including at inputs, and additionally the total descriptions of all frozen guards. Constants, wires, sharing and fan-out are free. Require polynomial **mean** cost. No independence of these costs, answers and budgets is assumed.

For each word of weight in $`[N/3,2N/3]`$ assume probability of success at least $`(1+\gamma)/2`$ under this **whole** law, $`\gamma\ge N^{-D_0}`$ for some fixed $`D_0`$. An atom means an actual deterministic choice, including any private randomness already resolved. Fix $`0\lt\delta\lt1`$. Designate any set $H$ of at most $`N^{1-\delta}`$ atoms. In particular $H$ may be empty. Write $`p_i`$ for the mass of any atom $i$ and define

```math
g(0)=0,\qquad g(1)=1,\qquad g(h)=R,\qquad
A=\sum_{i\notin H} p_i g(q_i).
\qquad (4)
```

**Candidate transfer.** There are a fixed positive $`c_0`$ and a sufficiently large integer $J$, depending only on the cost, margin and $`\delta`$ parameters, with the following property. At order $`v=\lfloor V^{1/J}\rfloor`$, $`n=\binom v2`$, every band of $d$ consecutive weights has one exact positive answer of polynomial binary size if

```math
1\le d\le n+1,\qquad (d-1)A\le c_0 N\gamma .
\qquad (5)
```

The same transfer works at any larger **fixed** $J$. Use $`V=v^J`$ to reach every target order. The polynomial exponent at the data length is independent of the start, law, designated set and length once the bounds and $J$ are fixed. No ordinary-size assumption is used. Among a given list of atomic descriptions one may omit the largest $`p_i g(q_i)`$ first. The designated circuits still cast votes. It is only their **charge for weight variation** that vanishes.

The base case with all caps $h$ and no designated atoms is [LIMIT at 4dfaefff9, (8)–(13)](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/bands.md#statement). The changes are to apply different read weights at the same placement, control their signed sum **inside** the first-contact event, and take errors relative to the remaining mass. Applying the base theorem to each conditional law separately would require unprovided success on every input in each class.

## One experiment for the mixture

Take $a$ large enough that truncating the **sum** of the two costs at $`V^a`$ and outputting zero on larger draws loses probability at most $`N^{-D_0-3}`$, by Markov. No bound conditional on the cap is needed. We can pad missing NOTs with constant tests. Increase $a$ by a fixed amount to cover the padded description sizes and the auxiliary signed circuits of transcript bits used below. The number of prefixes is polynomial. After truncation all estimates are uniform over individual draws.

Choose $`\beta=1/J\lt\delta/4`$ also at most the exponent in [the anchored comparison (1)](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/anchor.md#parameters-and-comparison) for $a$. In particular $`4\beta\lt\lambda`$ for its $`\lambda`$. Take a pool of $`B=\lfloor V/4\rfloor`$ vertices, $`L=\binom B2`$ pool positions. Join $`\lceil V/2\rceil-\lceil v/2\rceil`$ mutually adjacent vertices to the entire pool and isolate the rest. All completions lie in the middle third. Draw the bias $p$ uniformly on $`I=[5/32,7/32]`$, then take the product assignment $X$, product mask $M$ and uniform set $S$ of $v$ vertices of [the restriction lemma](mask.md#statement). Use the same objects across all cap classes. In the final restricted circuit fix all pool positions outside $`E(S)`$ using $X$. The mask is only for analysis and nonuniform selection.

Let $G$ be [the simultaneous event](mask.md#statement) for the designated truncated circuits. Thus $`\Pr(G)=1-o(1)`$. All their restricted transcripts are constant. Also require that the exterior pool clique number is at most $`v/8`$ and every exterior pool vertex has at most $`v/3`$ neighbours in $S$. As in the cited base case, the failure probability of this embedding test is at most

```math
B\exp(-v/72)+B^j4^{-\binom j2},\qquad j=\lfloor v/8\rfloor+1.
```

It is smaller than any fixed inverse power. On success any pool clique using an exterior vertex has size below $`\lceil v/2\rceil`$, so the whole smaller cube has the intended labels. Condition on $G$ first. Delay the embedding test until after the signed estimate, since it can inspect live bits. Both events are determined without drawing a particular atom. In particular, conditioning preserves the original mixture on each retained embedding.

## The signed sum after conditioning

Fix any draw outside $H$ surviving truncation with nonzero cap. Write $T$ for its transcript and $y$ for its output. At fixed $p$ evaluate $T$ by the [ordered query tree (1)](mask.md#width-and-ordinary-tree-size) using just $M$ and the fixed bits outside $M$, **without** inserting $`E(S)`$ into the tree. If a long term survives, read the whole mask. The joint failure bound there and the depth tail give $`\mathbb E_p|Q|=O(q)`$ and $`\Pr_p(|Q|\gt C\log N)=O(N^{-6})`$ for the live queried set $Q$, on the whole interval $`[1/8,1/4]`$. No bit is queried twice. For $`e\in E(S)`$ let

```math
r_e=\frac{\Pr_M(e\in Q\mid X,p,S,G)}{\theta},\qquad
\Delta_e y=y(X^{e=1})-y(X^{e=0}).
\qquad (6)
```

Use zero on null conditioning events. The event $G$ ignores the mask bit of $e$, so $`0\le r_e\le1`$. If flipping $e$ changes $T$ then every mask retaining $e$ must query it and $`r_e=1`$. For cap one **replace** $`r_e`$ by the indicator of this transcript change. That indicator never exceeds the original $`r_e`$.

We claim

```math
\left|\mathbb E\left[\sum_{e\in E(S)}r_e\Delta_e y\ \middle|\ G\right]\right|
\le C_1(n/L)g(q).
\qquad (7)
```

**One NOT.** Drop the conditioning indicator in the absolute upper bound, paying $`1/\Pr(G)`$. Before conditioning each edge has inclusion probability $`n/L`$. Integrate the sum of the pivotal probabilities of the single positive test over $I$. This is at most one before dividing by $`|I|`$. Indeed on adding edges in order of independent uniform arrival times the test changes at most once. Conditioning each arrival on its time gives the integral. This is the integrated transition argument of [LIMIT at dc9018452](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/reached.md).

**Logarithmic cap.** For fixed $p$ first multiply by the conditioning probability. At a read edge, the query indicator does not depend on the setting of that bit. On this event $G$ cannot inspect it either. For each fixed mask and revealed bits put

```math
c_e=\mathbb E_S\big[[e\in E(S)][G]\big],\qquad 0\le c_e\le n/L .
```

These coefficients are fixed **before reading any live value**. They can be different at different edges. The two settings of a live queried bit give

```math
\theta p(1-p)\mathbb E_p\left[[G]\sum_{e\in E(S)} r_e\Delta_e y\right]
=\mathbb E_p\left[y(X)\sum_{e\in Q}c_e(X_e-p)\right].
\qquad (8)
```

Indeed substitute (6) on the left, restoring $`[G][e\in Q]`$ in the expectation. Use $`p(1-p)(y(1)-y(0))=\mathbb E_{X_e}[(X_e-p)y(X_e)]`$ with all other inputs fixed. The query procedure and output use no $S$, so one can average $S$ before bounding the right side. With fresh product bits at successive queries, the centered sum has second moment

```math
p(1-p)\mathbb E_p\sum_{e\in Q}c_e^2
\le p(1-p)(n/L)^2\mathbb E_p|Q|.
```

This follows by conditioning on the query history, with zero increments after stopping. Cauchy–Schwarz, $`1/\theta=O(\log N)`$, integration and division by $`\Pr(G)`$ give (7). Using only the number of queried edges **inside** a given $S$ in the second moment would lose a square root of the inclusion probability. Conditioning on arbitrary success events would also be invalid. For one always queried bit and a constant-one output, retaining only the live value one gives zero difference and positive centered mean.

## Positive implementation and errors

Here are the details for reusing [the continuation estimate at 4dfaefff9, (5)–(7)](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/reads.md#the-continuation-at-a-queried-edge). For each internal edge $e$ let $`A_e`$ indicate variation in the frozen continuation away from $e$ on at least one side of $e$. More precisely set $e$ to zero or one in $X$, freeze the transcript at that completion, pin $e$ on that side and test nonconstancy over $`E(S)\setminus\{e\}`$. Let $`r^0_e`$ denote (6) without conditioning on $G$ and without the one-NOT replacement. Put $`J_0=(n/L)V^{-\lambda}(\log N)^4`$. We have

```math
\mathbb E\left[\sum_{e\in E(S)}r_e A_e\ \middle|\ G\right]
\le\frac{\mathbb E\sum_{e\in E(S)} r^0_e A_e}{\Pr(G)}
= O(J_0).
\qquad (9)
```

For the inequality, restore the indicator of a read as in (8) and drop $`[G]`$ by nonnegativity. The unconditional estimate uses only the exact product queries independent of $S$, the mean and tail bounds above and retention of order $`1/\log N`$. Specifically, the anchored comparison at each of the two settings gives an error $`4V^{-1/2}`$ plus the change of that continuation between independent sparse additions and removals, at bias $`V^{-\lambda}`$. The current query is independent of that bit, so replacing both settings by its actual setting costs at most eight. Allow the sprinkled positions to include that bit by positivity. The change is bounded by the signed output difference plus two transcript changes. Integrating the first term over $I$ costs $`O(V^{-\lambda})`$ by a shift of the two product biases. The last terms cost $`O(V^{-\lambda}q/\theta)`$ by integrating the sum of transcript pivot probabilities bounded by $`\mathbb E_p |Q|/\theta`$. The query tail allows a factor $`O(\log N)`$ for the number of terms. The common prefactor is $`n/(L\theta)`$. This proves the order in (9) with the new mask. In particular $`nJ_0=o(1/N)`$.

The chance that the restricted transcript depends on two or more internal positions is, before conditioning, at most

```math
2V^{-6}+(q V^{1/100})^2(v/U)^3,\qquad U=\lfloor BV^{-1/8}\rfloor .
```

This is [the support estimate (9)](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/bands.md#restrictions) on the actual transcript functions. It first thins vertices to $U$, using the polynomial frozen descriptions, then counts the at least three endpoints of two surviving edges. It costs at most a factor $`1/\Pr(G)`$ after conditioning. Write $`\eta`$ for the resulting bound. We have $`n\eta=o(1/N)`$ by the stated choice of $`\beta`$.

For a designated draw use its positive frozen continuation exactly. For cap zero keep the original positive answer. For each other remaining draw do the following, with $`y_S`$ its restricted function.

1. Discard to zero if its restricted transcript depends on at least two positions, or depends on one while $`y_S`$ depends on at least two. The latter case at position $e$ forces $`r_e=A_e=1`$. Call the discard event $F$. Its conditional probability is at most $`\eta+O(J_0)`$.
2. For a rising literal $`x_e`$ use zero with probability $`r_e`$, keeping the literal otherwise. For a falling literal $`1-x_e`$ use one. In that case $`r_e=1`$ since the fall forces a transcript change. Use the coefficient $z$ equal to $`r_e`$ or $`-1`$ respectively, and zero in all other cases.
3. Keep constants and every remaining frozen positive continuation. When the output depends on at least two positions and survives, its transcript is constant.

This uses only nonuniform decisions on a fixed restricted circuit and auxiliary randomness, all independent of the data. With $`P=\sum_{e\in E(S)} r_e\Delta_e y`$ we have $`|P-z|\le n[F]+\sum_{e\in E(S)}r_e A_e`$. Indeed a constant or undiscarded literal gives equality of $P$ and $z$. For a surviving multivariable function the transcript is constant and on some side of each edge the function still varies off that edge. Thus (7) and (9) give

```math
|\mathbb E[z\mid G]|\le C_2(n/N)g(q),\qquad \Pr(F\mid G)=o(1/N)
```

uniformly for the charged draws. Adding the embedding test preserves these estimates since $`|z|\le1`$. No mask independence of the embedding test is being assumed.

## Separation and one common sample

Apply the independent uniform vertex bijection to $S$ **last**. Every selected position now has mean data value $`|x|/n`$ at a fixed word $x$. Write $Y(x)$ for acceptance of the original untruncated mixture on the conditioned placements. The constructed positive votes have mean

```math
Y(x)-b|x|-e(x),\qquad
|b|\le C_2 A/N,\qquad
0\le e(x)\le N^{-D_0-3}+o(A/N).
\qquad (10)
```

The last term means a uniform $`o(1/N)`$ times $A$, including zero when $`A=0`$. Only charged atoms pay this term and their mass is at most $A$. The initial cost tail has its own absolute bound. The law is unchanged on each acceptable placement before the corrections. Hence $Y$ is at least $`(1+\gamma)/2`$ on yes words and at most $`(1-\gamma)/2`$ on no words. When $`d\ge2`$ choose $`c_0`$ small in (5). The slope loss is then at most $`\gamma/4`$ and the error at most $`\gamma/4`$ eventually. There is mean separation at least $`\gamma/2`$ on the whole band, including if $`A=0`$.

Use $`m=\lceil 2^{10}(n+1)/\gamma^2\rceil`$ independent votes. By Hoeffding and a union bound the failure probability for $`\gamma/8`$ accuracy on all words is at most $`2^{n+1}\exp(-m\gamma^2/32)\lt1`$. Fix one list. Each start can use its own integer threshold between the largest no count and smallest yes count, using a constant for a missing label. One binary counting table for **all** thresholds gives size $`O(m(V^a+1)+m^2)`$. None of the real probabilities or analytic sampling procedures is a circuit input.

For $`d=1`$ even a smaller margin relative to $`A/N`$ is harmless. Fix any good embedding. Sample the truncated uncorrected circuits there, and at the requested weight compute both polarities by positive gates, replacing an input complement at weight $w$ by the test for at least $w$ other ones. The only loss before sampling is $`N^{-D_0-3}`$. Shared omitted-position and full counts, duplicating the two polarities, and all $`n+1`$ layer copies if desired cost at most $`O(n^3+(n+1)m(V^a+1)+(n+1)m^2)`$. This proves the claim without dividing by a possibly zero cap mass. The only larger-order dependence is a fixed power.

## Checks

```sh
python3 -B weighted.py
sourceFile="$PWD/Weighted.lean"
(cd ../../../../../../../../../math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
```

[Integer checks](weighted.py) use all product restrictions on the six edges of four vertices, four planted triangles and an adaptive two-test transcript. They test 768 normalizations, 288 forced reads, 729 conditional second moments and 4,374 signed identities. In 108 revealed states only some plants survive. [Lean](Weighted.lean) checks the interchange and edge bound, the predictable weighted second moment and query count inequality, and the one-bit identity. It extends [the unweighted calculation](https://github.com/amcnamara/research-complexity/blob/28671e5f1665534ec0cc6654c357d9a27845a4c8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-advantage/Bias.lean). All five reports use at most `propext`, `Classical.choice` and `Quot.sound` with the [pinned Mathlib](mask.md#checks). The full probability and circuit arguments remain hand deductions, including the cited support and anchored estimates.
