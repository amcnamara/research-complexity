# Which middle-layer improvement changes the negation bound?

**Yes, conditionally.** For a total monotone family of polynomial ordinary size, any width tending to infinity at one polynomial degree would give one polynomial-size circuit family whose saving tends to infinity. The comparison also changes which **lower bounds** would imply $`\mathrm{NP}\not\subseteq\mathrm{P/poly}`$. The allowed constant loss could depend arbitrarily on the degree being ruled out. This is a consequence for monotone targets. The general single-output threshold in Kardeş §6 stays separate.

**Recipient.** The [supervisor's launch record](../../reports/2026-12-26-042058-startup.md) at `f9fb335a2a97c0db8ea73c9602ada39cc3391952` relays BAND's 04:22:10 UTC prior. BAND expected $`\log_2 D-O(1)`$ savings and a possible obstruction to shared black-box substitution. The initial test used triply iterated logarithmic width and simultaneous errors. The following test needs no prescribed growth rate and only linear ordinary size.

## A smaller sufficient test for BAND

Measure length in input bits. Count binary AND and OR gates and unary NOTs, including input NOTs, toward size. Constants and wire copies are free. Use exact deterministic nonuniform DAGs with arbitrary fan-out and depth, one output, and no promise on the target. A simulator is one monotone DAG per target and length with agreement simultaneously on all requested layers. Outside them its answer is free.

For $N=4m$, let $M(d,N)$ be the largest minimum simulator size over total monotone targets with ordinary size at most $N$. Request $d$ layers starting at weight $2m$, clipping $d$ to $m$. Take cost zero at other lengths. This finite maximum is nondecreasing in $d$. The following two requirements are equivalent.

1. For some $`D(m)\to\infty`$ with $`D(m)=o(\log m)`$, for each fixed $`A\ge1`$ there is $`B_A`$ bounding simulator size by $`N^{B_A}`$ for every ordinary size at most $`N^A`$ and all sufficiently large $m$.
2. There is a single degree $B$ and for each fixed $d$ a finite number $`C_d`$ such that

```math
M(d,N)\le C_d(N+1)^B \quad\text{for every }N. \qquad (1)
```

**Proof.** Take $A=1$ in the first condition. For any fixed width, eventually the available interval contains it. The finitely many remaining lengths fit into $`C_d`$. In reverse, at each fixed width the factor is eventually at most $N+1$, so one extra degree suffices. For each $d$ choose a strictly increasing threshold $`T_d\ge d`$ past which that bound holds on every length. At $m$ use the largest $d$ with $`T_d\le m`$, capped by a nondecreasing divergent sublogarithmic schedule such as $`\lfloor\log_2\log_2 m\rfloor`$ for large $m$. This gives a nondecreasing divergent width, with finite exceptions harmless.

To cover ordinary size $`s\le N^A`$, enlarge $m$ to $`t=\max(m,s)`$ and ignore the added inputs. The source now has linear size. Fix half the $4(t-m)$ extra bits to one and half to zero, preserving the offset from the center. The width at $t$ covers that at $m$ and cost is at most $`(4t+1)^{B+1}`$. This works for every fixed $A$ with the same schedule. No circuit-finding algorithm or computable modulus of growth is required.

**Rate matters for the external question.** On this central normalization, coverage of $`\Omega(\log N)`$ layers is equivalent to (1) with $`C_d\le 2^{O(d)}`$, allowing a different fixed degree. Such a factor suffices by substitution. Conversely, pad to $`t=\max(m,\lceil 2^{Kd}\rceil,t_0)`$ for a large enough constant $K$ and onset $`t_0`$ so that logarithmic coverage includes $d$. The same restriction costs at most $`(4t+1)^{O(1)}`$. For arbitrary ordinary size include $s$ in the maximum, giving cost polynomial in $N+s$ times the same exponential dependence on width. Agreement gives the confined function by AND with the lower weight threshold and OR with the strict upper threshold, at $`O(N^2)`$ overhead. Conversely clip the source first. [Fathi, p. 240](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=240) asks for the logarithmic regime. An arbitrary finite factor need not meet that rate, or even certify the specific triple-log schedule.

**Concrete rejection test.** For any proposed integral $`B\ge1`$, test just $d=4B+2$ layers on sources of size at most $N$. Assuming [BAND's signed-call bound (2)](https://github.com/amcnamara/research-complexity/blob/4ea374e7852e83c010466d04f5c8ce75a1f64b42/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band/barrier.md), even an arbitrary $`C_d`$ fails for those fixed templates. Indeed on $u$ original bits (multiples of four) their witnesses have ordinary size $`O(u^2)`$. Enlarge to a common $`N=\Theta(u^2)`$ divisible by four and large enough to fit them all. The additional inputs are unused. Freezing the balanced padding in a template independent of the target and discarding unused literal ports yields a template on $u$ bits with no more calls. A bound of $`C_d(N+1)^B`$ calls gives $`O_d(u^{2B})`$, whereas BAND's inequality requires $`\Omega_d(u^{\lceil(d-1)/2\rceil})=\Omega_d(u^{2B+1})`$ for exact answers. For example, degree two fails already at ten layers. This conditional corollary charges distinct calls under BAND's interface. It leaves (1) for target-dependent DAGs open. Test redesign using internal gates against (1) before optimizing the growth rate.

## What would change at the class threshold?

Write $`h(n)=\lceil\log_2 n\rceil`$, $`F(n)=\lceil\log_2(n+1)\rceil`$. Let $`L_q(f)`$ denote minimum total size using **at most** $q$ NOTs. Kardeş [Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) give, for each fixed $`c\ge1`$, eventual budget $h(n)-c$ for every monotone P/poly family. The degree can depend on $c$. The stated recursion on $`2^c`$ layers costs $`n^{2^c+O(1)}(s+1)`$ including polynomially many blocks. The numerical profile $`n^{2^c}`$ for fixed $c$ already illustrates why this estimate alone cannot supply one polynomial degree. This is a countermodel to a quantifier interchange, with no claim about actual circuit minima.

Use the [sprint translation](../../../../SPRINT.md) as confirmed by [CHECK](../../results/neg-check.json) at `6daf13496888901b8adc74453c460763d0e28755`. This comparison takes the statement as an input. Its budget $`q(n)=\lceil\log_2\lceil n/D(n)\rceil\rceil`$ is the least integer $`q\ge0`$ with $`D(n)2^q\ge n`$. Thus

```math
\lfloor\log_2 D(n)\rfloor\le h(n)-q(n)\le\lceil\log_2 D(n)\rceil.
```

For $D=3$ and $n=7,8,9$ the budget is two throughout. Savings from $h$ are $1,1,2$ and from $F$ are $1,2,2$. The step between the baselines occurs exactly at powers of two. Every diverging width gives a saving tending to infinity at **one** degree. For a prescribed width, a superpolynomial lower bound at $q(n)$ for one monotone NP family would therefore imply noncontainment.

**Without specifying a rate**, consider this test on a single total monotone NP family $f$. All variables in the display are positive integers.

```math
\forall b\ \exists c_b\ \forall n_0\ \exists n\ge n_0:
\quad h(n)\ge c_b,\qquad L_{h(n)-c_b}(f_n)\gt n^b. \qquad (2)
```

Under (1) and the sprint translation, existence of such a family is equivalent to $`\mathrm{NP}\not\subseteq\mathrm{P/poly}`$. Indeed, containment would give $f$ ordinary polynomial size. Choose $b$ covering its single translated size polynomial and only then take $`c_b`$. Eventually the translated budget is at most $`h(n)-c_b`$, contradicting (2). Conversely, under noncontainment, take the monotone NP-complete family in [Kardeş, Theorem 3.2](https://arxiv.org/pdf/2612.00464v1). Even unrestricted sizes exceed each polynomial at arbitrarily large lengths. Take $`c_b=1`$ throughout. Finite costs at nonnegative budgets follow from monotone DNF. No almost-everywhere lower bound is required.

**Control using §5 alone.** [Nunley, “Why the last term matters”](https://hexagonmath.org/pdf/2612.04373v1) singles out the degree-dependent case. Some such losses already suffice. If the witnesses in (2) satisfy $`\sup_b(b-2^{c_b})=\infty`$, §5 alone contradicts ordinary size $`n^A`$. Choose $b$ with $`b\gt 2^{c_b}+A+K`$ for the absolute polynomial overhead $K$ in the recursion and apply it at that fixed $`c_b`$. For example $`c_b=\max(1,\lfloor\log_2 b\rfloor)`$ suffices by taking $`b=2^j-1`$. With $`c_b=1+\lceil\log_2 b\rceil`$ this comparison gives no contradiction. The conditional result handles this latter profile as well as arbitrary larger fixed losses per degree. A loss growing with $n$ for each fixed $b$ has different quantifiers.

## Testing the degree dependence with weight-only inversions

There is a quantitative version of the [supervisor's padding comparison](../../reports/2026-12-26-padding.md) at `a3dc1120fc45d0b1c140fe2a3bb5a6209db12462`. This is a deduction using its weight-dependent case, outside CHECK's pin. Restrict every NOT input to be a function of the total Hamming weight. Let $W(c,n)$ be the worst minimum size on **linear-size** ordinary sources (monotone targets of ordinary size at most $n$) with this restriction and budget $`\max(0,h(n)-c)`$.

* Condition (1) is equivalent to $`W(c,n)\le K_c(n+1)^b`$ with one $b$ and arbitrary finite $`K_c`$ for all integers $`c\ge1`$ and all $`n\ge1`$.
* Exponential width dependence $`C_d\le 2^{O(d)}`$ is equivalent to being able to take $`K_c\le 2^{O(2^c)}`$. Both comparisons allow changing the common degree by a fixed amount.

For the forward implication use $`d=2^c`$ at $`n\ge d`$. The supervisor's block construction uses at most $n$ central simulators on $4n$ bits, each on a linear-size source, plus a fixed polynomial in $n$ for all thresholds, their joint inverter and recombination. The NOT inputs see only weight. The budget is $h(n)-c$. For $`n\lt 2^c`$ use monotone DNF with at most $`O(n2^n)`$ gates, absorbed into the stated factor and polynomial.

For the reverse take $`c=\lceil\log_2(4d)\rceil`$ and apply the restricted implementation to the linear-size target on $N$ bits ignoring another $N$ inputs. If $`h(2N)\lt c`$ it is already monotone. Otherwise the number of attained words is at most $`2^{h(2N)-c}\lt 4N/2^c\le N/d`$. The supervisor's constant-run argument with $N$ padding bits gives the required interval by freezing one padding setting and its NOT outputs. The size is at most $`K_c(2N+1)^b`$, and $`2^c\lt 8d`$. This also covers clipped intervals.

**One-family falsifier.** Failure of (1) is thus equivalent to a single monotone family with ordinary size at most $n$ satisfying (2) for **weight-restricted** circuits. Indeed, if no common degree works, for each $b$ some fixed $`c_b`$ violates the bound $`W(c_b,n)\le(n+1)^b`$ at arbitrarily large lengths. Otherwise finitely many exceptions per $c$ fit into $`K_c`$. Visit each $b$ infinitely often, each time taking a fresh larger violating length with $`h(n)\ge c_b`$ and a maximizing target there. Fill other lengths by zero. Conversely any common degree, increased to absorb the fixed factor eventually, precludes such a family. This diagonal family need not be uniform. Its lower bound would diagnose failure of the middle-layer approach alone. Dropping the weight condition from the reverse implication remains open.


## Limits and verification

* [Kardeş, Theorem 6.1 and its construction](https://arxiv.org/pdf/2612.00464v1#page=11) give the nonmonotone $F-2$ example at large $`n=2^p-1`$. Page 12 sets other lengths to zero. The introduction's Theorem 1.4(i) states an all-large-length result. The displayed family itself cannot witness that wording, since on arbitrarily large powers of two the minimum is zero. No padding repair is assumed. [Theorem 6.3 and Corollary 6.4](https://arxiv.org/pdf/2612.00464v1#page=13) concern $F-1$. The equivalence asks for one NP family feasible at **every** length with no polynomial bound there. At $`2^p-1`$ an alternating maximal chain starting at one has $`2^{p-1}`$ falls, exceeding the $p-1$ gate capacity by one. For the monotone targets in (2) there are zero falls. A lower bound at a smaller budget does not itself lower-bound size at $F-1$.
* [Degree.lean](Degree.lean) checks the abstract equivalence of a common degree, an arbitrary finite width factor and some growing request under any divergent cap, for nondecreasing costs. It checks the negation of the common-degree test and a counterexample to swapping quantifiers. Run from this directory with `~/.elan/bin/lean +leanprover/lean4:v4.19.0 Degree.lean`. The five `#print axioms` checks use at most `propext`, `Classical.choice` and `Quot.sound`. Padding, circuit estimates, (2) as a complexity implication and source comparisons are hand arguments. No simulator, unconditional new negation bound or class separation follows here.
* [Source checks](sources.md) detail coverage. Priority remains open. The [supervisor review](../../reports/2026-12-26-043345-review.md) at `b2351874428c26d41a8586ed9b855e50f096544d` records the changed test queued to BAND. Recipient uptake is pending. The proposed change is to ask for (1) on linear-size sources with access to internal gates, reserving quantitative growth estimates for a second test.
