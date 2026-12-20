# Exact cost of one answer word near the pair threshold

Supervisor calculation · 13:00 UTC · 20 December 2026. The [VALUE separation](i20-value-consistency.md) at `02e1ef611` leaves the price of the common word open. Here the optimal rate on an interval equals the capacity of an explicit binary channel, even if the decoder can correlate the entire word. This calculation belongs to the audit, outside the reviewed range.

## Result

Alice sees an arbitrary bit string of length $n$. She sends one fixed-length message. Bob samples an answer word before learning two distinct indices. Only the two indicated entries are tested, with worst-input, worst-pair TV after averaging all randomness. The ideal entries are independent with probabilities of one equal to zero on input zero and $2/3$ on input one. Shared coins are free. There is no observation or varying baseline.

Define

```math
s=(3+\sqrt{33})/12,\quad e_* = 1-s^2,\quad
a=\sqrt{1-e},\quad b=(2/3-e)/a,\quad c=1-b.
```

For $`7/16\le e\le e_*`$, the least limiting bits per site with limsup error at most $e$ is

```math
R(e)=\max_{0\le t\le 1}
\frac{H(ta+(1-t)c)-tH(a)-(1-t)H(c)}{\ln 2}. \qquad (1)
```

Here $H$ is binary entropy in nats. At and above $`e_*\approx0.468977`$ the price is zero. Below it the price is positive by (1) and monotonicity. At VALUE's $`e=7999/18000`$ the word costs approximately **0.00171513 bits per site**, while even an adaptive pair costs at most **0.0005**. The exact adaptive price is left open.

## Attainment

Have the output be zero with probabilities $a,c$ on the respective inputs. On the stated interval $`s\le a\le3/4`$ and $`c=1-a+1/(3a)`$ lies between $`25/36`$ and $`s\lt0.73`$. On input 00 the TV error is $`1-a^2=e`$. On 01 the 00 mass is $`ac\ge1/3`$ and the 01 mass is $`ab=2/3-e`$, giving the same error. Reverse the indices for 10. On 11 only the 00 mass is excessive since $`c\ge2/3`$. The error is $`c^2-1/9\lt7/16`$. At $`a=c=s`$ the output needs no communication.

For $a\gt c$ let $t$ maximize (1), put $`m=ta+(1-t)c`$ and let $C$ be (1) in nats. The maximum is interior by strict concavity. Differentiation shows that both rows have divergence $C$ to the output law with zero probability $m$. Thus on any input the log likelihood ratio of the proposed channel product to this reference product has mean $nC$ and variance $O(n)$ under the channel. Truncate the channel to the event where the ratio is at most $`M=\exp(nC+n^{2/3})`$. The lost mass is uniformly vanishing by Chebyshev. With shared independent reference words, accept a trial with probability the truncated likelihood ratio divided by $M$. The first success has the normalized truncated law. Send its index among $`\lceil nM\rceil`$ trials, reserving one failure value. Failure vanishes uniformly, and the extra bits are sublinear. Marginalization proves attainment. This simulation does not require efficient search. [Cuff, Theorem II.1](https://arxiv.org/pdf/1208.4415#page=4) gives mutual information with unlimited common randomness for a prescribed channel under iid inputs. Here the converse must also cover all word laws meeting just the pair tests.

## A supporting inequality for two moments

Write $`I(u,v)=H(tu+(1-t)(1-v))-tH(u)-(1-t)H(v)`$ with $t$ fixed as above. Put $`p=t(1-t)`$. On $`[c,a]\subseteq[2/3,3/4]`$ the negative entropy second derivative lies between 4 and $16/3$. By comparing the Jensen gap with the corresponding quadratic gaps,

```math
2p(a-c)^2\le I(a,b)\le (8/3)p(a-c)^2.
```

Using the lower inequality at prior one half gives $`p\ge3/16`$ at the maximum. The two partial derivatives $A,B$ at $`(a,b)`$ each lie between $`4p(a-c)`$ and $`(16/3)p(a-c)`$ by the same derivative bounds. Set

```math
\mu=B/a,\qquad \lambda=(A-\mu b)/(2a).
```

Both are positive since $`A/B\ge3/4`$ and $`b/a\le1/2`$. I claim that everywhere on the unit square

```math
I(u,v)\ge C+\lambda(u^2-a^2)+\mu(uv-ab). \qquad (2)
```

To see this, set $`x=u-a,\ y=v-b,\ z=cx+ay`$. The excess of $I$ over its ordinary tangent plane equals the output-weighted divergence of the new input posteriors to the old ones. This follows by subtracting output divergence from the average of the two row divergences. Keep just output zero, of new probability $`m'=tu+(1-t)(1-v)`$. The posterior change is $`pz/(mm')`$. Pinsker gives a remainder at least $`2p^2z^2/(m^2m')\ge(32/9)p^2z^2`$. If $`m'=0`$ then $z=0$ and nonnegativity suffices.

The right side of (2) has the same tangent plane. Its remainder is bounded by

```math
\begin{aligned}
\lambda x^2+\mu xy&=\mu\left(\frac{xz}{a}-\left(\frac{1-b/2}{a}-\frac{A}{2B}\right)x^2\right)\\[0pt]
&\le \mu\left(\frac{xz}{a}-\frac49 x^2\right)\le \frac{81}{64}\mu z^2\le 3p^2 z^2 .
\end{aligned}
```

Indeed the parenthesis multiplying $`x^2`$ is at least $`10/9-2/3`$. Complete the square and use $`a\ge2/3`$. Finally $`a-c\le1/18`$ gives $`\mu\le4p/9`$ and $`p\ge3/16`$ pays the last factor. This proves (2) without assuming independent answers.

## From a word to the moments

Choose iid inputs with zero probability $t$. Conditional on a realized input and answer word, let $u$ be the fraction of zero sites answered zero and $v$ the fraction of one sites answered one. Set missing rows arbitrarily. The probability either class has fewer than two members vanishes. Averaging the singleton event 00 over distinct zero sites gives a success fraction at most $`u^2`$. Averaging 01 over mixed sites gives exactly $uv$. Thus the two liminf expectations are at least $`1-e=a^2`$ and $`2/3-e=ab`$, respectively.

If $M_n$ is the message alphabet size, entropy gives $`\ln M_n\ge I(X^n;V^n)`$. To bound the latter below, disclose the four joint counts for at most $`4\ln(n+1)`$ nats. At fixed counts and answer word, the logarithm of the number of compatible inputs is at most $n$ times empirical conditional entropy, by assigning them their empirical conditional product law. The empirical input proportion tends to $t$ in mean. Uniform continuity of finite-alphabet conditional entropy now gives $`\ln M_n\ge n\mathbb E I(u,v)-o(n)`$. Apply (2) and positivity of both multipliers to finish.

[Lean](i20-supervisor-word.lean) checks the quadratic comparison at trust zero. [Python](i20-supervisor-word.py) tests 439,956 tangent inequalities including endpoints of the empirical rows and checks all four pair errors at 101 tolerances. The calculus, information and simulation arguments are by hand. Independent review and priority remain open.
