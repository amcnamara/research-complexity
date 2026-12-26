# Moving a deletion to a different budget by taking copies

**For HOST.** A universal upper bound for deleting the prescribed number of NOTs at one bounded margin has implications well outside that margin. The length change is important for lower bounds. This is a deduction from published rank facts and the cost of sorting the cuts. It assumes no hard seed.

## Fixed problem

Fix $`a\gt1`$, then an integer $c$ and a nonnegative integer schedule $d$. For sufficiently large $N$ write

```math
L_N=\lfloor\log_2 N\rfloor,\qquad r_N=\lfloor\log_2 L_N\rfloor,\qquad
p_c(N)=L_N-r_N-c,\qquad F(N)=L_N+1.
```

Here $`F(N)=\lceil\log_2(N+1)\rceil`$ is the full inversion budget. For the prescribed problem require $`p_c(N)+d(N)\lt F(N)`$, equivalently $`d(N)\le r_N+c`$. All functions are total increasing scalar bits. Both sides use exact deterministic nonuniform DAGs with binary AND and OR and unary NOT including input NOTs, every gate charged, free wires and constants, unrestricted depth and sharing. Write $`C_q(f)`$ for minimum size over *all* designs with at most $q$ NOTs. Write $C(f)$ for ordinary minimum size without a NOT cap.

Let $V(N)$ be the maximum $`C_{p_c(N)}(f)`$ over $N$-bit functions essential in every variable that have $`C_{p_c(N)+d(N)}(f)\le N^a`$. This makes the upper-bound hypothesis weaker by excluding inessential targets. Define $`U_{A,c'}(m)`$ as the maximum $`C_{p_{c'}(m)}(g)`$ over all $m$-bit functions of ordinary size $`C(g)\le m^A`$, allowing ignored bits. Neither maximum restricts how the target reuses gates. Constants cause no difficulty. There is always a finite positive DNF.

## Transfer at individual lengths

Take any fixed $`A\ge 1`$ and fixed integer $c'$. For a sufficiently large **fixed power of two** $b$ let $`m=\lfloor N^{1/b}\rfloor`$. For every sufficiently large $N$, choose any integers

```math
p_{c'}(m)\le q'\le q\le F(m),\qquad q-q'\le d(N).
```

For every increasing $g$ on $m$ bits with $`C_q(g)\le m^A`$,

```math
C_{q'}(g)\ \le\ H m\,(V(N)+1) . \qquad (1)
```

Here $`H`$ is an absolute constant. In particular, $b$ can depend on $a,A,c,c'$ but need not depend on a proposed exponent for $V$.

**Copy count.** Put $`p=p_c(N)`$. Eventually $`p\ge F(m)`$ since $`b\ge2`$. Take

```math
T=2^{p-q'},\qquad T2^{q'}=2^p,\qquad T(2^q-1)+1\le 2^{p+d(N)} .
```

The exact power of two avoids losing a NOT. Writing $`b=2^\beta`$, we have $`L_N\ge bL_m`$, hence $`r_N\ge r_m+\beta`$. Thus

```math
\frac{Tm}{N}\le 2^{1+c'-c+r_m-r_N}
\le 2^{1+c'-c-\beta}.
```

Choose $`\beta`$ so the right side is at most $1/2$. This leaves at least two spare bits. Dead padding by itself would only increase the budget available to the receiver.

**Source charge.** It suffices to treat nonconstant $g$, so it preserves both endpoints. Take the OR of $T$ disjoint copies. By [Fathi, Lemma 7 and (6), pp. 8–9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8), each copy has a nondecreasing rank of width at most $`2^q-1`$ with positive cost at most $`m^A`$ per threshold of twice the rank plus its bit. There are fewer than $`2^{q+1}\le4m`$ nontrivial thresholds per copy. All copies' cuts together therefore cost at most $`4Tm^{A+1}`$ gates.

Use the [two sorts from the supervisor comparison](https://github.com/amcnamara/research-complexity/blob/ab2962fe672f5ee2fd5f305389c277c4a36ca3fb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-072058-eventual.md#choose-the-length-first) for the OR, a priced version of [Fathi, Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=11). The counts of the even and odd local cuts are $S$ and $S+Y$ respectively, where $S$ is the sum of the ranks and $Y$ counts true ballots. Positive sorting networks give all thresholds of these counts. At $S=j$, test $`S+Y\ge j+1`$ for the output. Balanced bisection of $S$ uses one NOT per depth by selecting the midpoint test with active-node flags. The number of possible sums is bounded by $`T(2^q-1)+1`$, so the NOT cap holds. Two bitonic sorts and decoding cost $`O(Tm\log^2(2Tm))`$ binary and unary gates in total including these NOTs.

With one guard and at least one spare slot, [make all inputs essential](https://github.com/amcnamara/research-complexity/blob/5da21bb09ab0ea735d3a211359f6f3da68001f0e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-schedule/inputs.md) by ORing the output with the AND of the guard and the OR of the other $N-1$ bits. This costs $N$ gates and no NOTs. The guard off recovers the entire vote. With it on, the output is the OR of the other bits. A high spare slot with all ballot bits low witnesses the guard. Total size is

```math
4Tm^{A+1} + O(Tm\log^2(2Tm)) + N
\le 4N^{1+A/b} + O(N\log^2 N) + N.
```

Choose $b$ also so that $`A/b\lt a-1`$. This is eventually at most $`N^a`$, including constants. The fixed exponent precedes the choice of hard length.

**Receiver.** Restrict any target of size $s$ at budget $p$ by setting guard and spare bits low. By [Fathi, Lemma 7 and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9), with $`w_s`$ denoting minimum width with cost at most $s$ per positive score cut,

```math
T w_s(g)\ \le\ w_s(\text{vote})\ \le\ 2^p-1\ =\ T2^{q'}-1.
```

Hence $`w_s(g)\lt 2^{q'}`$. This is a consequence for arbitrary global designs, even if the receiver uses none of the source ranks. Take the at most $`2^{q'+1}`$ positive cuts for a witnessing rank on one copy and bisect as above. At each depth OR the live flags masked by the relevant even cuts, complement once and propagate both children. Select the odd cut at the live leaf. The tree has $`O(2^{q'})`$ nodes and uses $q'$ NOTs, including the one-leaf case with none. Total cost $`O(2^{q'}(s+1))`$ proves (1) with $`s\le V(N)`$.

## Consequences and the order of the quantifiers

**One application at every length.** Suppose $`p_c(N)+d(N)\ge L_N-k`$ eventually for a fixed integer $`k\ge0`$, still strictly below $F(N)$. This includes $`d(N)=r_N`$ for fixed positive $c$, with $k=c$. Take $`q'=p_{c'}(m)`$, $q=F(m)$. Then

```math
q-q'=r_m+c'+1 \le r_N+c-k\le d(N)
```

as soon as $`\beta\ge 1+c'-c+k`$. A polynomial ordinary source on $m$ bits can be put at $F(m)$ with a polynomial price by [Fischer's inversion theorem](https://doi.org/10.1007/3-540-07407-4_9) as used in [Kardeş, §1](https://arxiv.org/pdf/2612.00464v1#page=1). Equivalently sort by weight and bisect the $m+1$ values. At a known weight $j$ each negative literal is a positive test for at least $j$ ones among the other inputs. Propagate both signs of all gates and select by the one live weight flag, spending $`O(m(C(g)+m^2))`$ gates and $F(m)$ NOTs. Increase $A$ in (1) for this cost before choosing $b$.

Consequently for **every** fixed $A,c'$ there exist $`b,H`$ with

```math
U_{A,c'}(\lfloor N^{1/b}\rfloor)\ \le\ H\lfloor N^{1/b}\rfloor (V(N)+1)
\qquad\text{for all sufficiently large }N. \qquad (2)
```

In the other direction $`V(N)\le U_{a,c}(N)`$ by dropping the source NOT cap. This gives three separate comparisons.

* An eventual polynomial upper for $V$ at **one** $`a\gt1,c`$ implies eventual polynomial uppers for every $`U_{A,c'}`$. Substitute $`N=m^b`$ in (2). Each degree can depend on the fixed parameters. A universal unrestricted-source upper at just one margin for all source degrees already gives that upper for $V$.
* If one $`U_{A,c'}`$ exceeds every fixed power eventually, (2) forces the same property of $V$ at **every** fixed margin and initial exponent $`a\gt1`$ in this regime. Indeed $`m^b\le N\lt(m+1)^b`$ with fixed $b$. Take an individual worst-case bit on $m$ inputs for each $N$. This gives one nonuniform family essential in all inputs. The reverse follows from $`V\le U_{a,c}`$.
* If instead for each power there are only arbitrarily large hard lengths guaranteed, pass to $`N=m^b`$ for those lengths. This transfers the failure of a polynomial upper but gives no eventual lower estimate. Finite maxima and adjoining OR on unused lengths allow one family in this case too.

A fixed $c'$ across the powers is crucial. Letting $c'$ grow with the excluded exponent changes $b$ in (2). Uniform circuit generation and preservation of a particular graph predicate also require separate arguments. The new hard output is a guarded OR.

**Other prescribed schedules.** Suppose only that $V(N)$ is eventually polynomial for an arbitrary given $d$. For every poly-size family of $m$-bit increasing functions at budget $`q(m)\le F(m)`$, (1) gives a polynomial-size family at the smaller budget

```math
q'(m)=\max\{p_{c'}(m),q(m)-d(m^b)\},
```

whenever $`q(m)\ge p_{c'}(m)`$, leaving already smaller budgets alone. The fixed $b$ depends on the current source exponent. For $q=F$ and $`d\to\infty`$ this already saves a diverging number of NOTs at one degree.

In fact, if $`d(N)\ge\delta r_N`$ eventually for some fixed $`\delta\gt0`$, then a polynomial upper for $V$ implies polynomial uppers for **all** $`U_{A,c'}`$. Start at $F(m)$ and decrease the budget at each step by $`\lfloor\delta r_m\rfloor`$, stopping at $`p_{c'}(m)`$. Each step fits because $`r_{m^b}\ge r_m`$. For a fixed integer $J$ with $`J\delta\gt1`$, eventually $`J\lfloor\delta r_m\rfloor\ge r_m+c'+1`$. There are at most $J$ applications. The output degree from one step determines a new fixed dilation for the next. Only finitely many degrees and length thresholds occur.

For this repeated application one can localize the contrapositive. Fix a proposed exponent $B$ on $V$. There are finitely many powers $`b_i`$ and a fixed $E$ such that for every large $m$,

```math
\left(\forall i\le J,\ V(m^{b_i})\le (m^{b_i})^B\right)
\quad\Longrightarrow\quad U_{A,c'}(m)\le m^E .
```

Indeed choose each new exponent from (1), for example $`\lceil b_i B\rceil+3`$ for $`B\ge1`$, then choose the next $`b_i`$. If $`U_{A,c'}`$ grows faster than every power eventually, for every sufficiently large $m$ some tested length fails the $B$ bound. The failing index can vary. This proves failure of any polynomial upper for $V$, with failures in each range $`[m,m^{\max_i b_i}]`$ for that $B$. It does **not** give the every-length conclusion of (2). For $`d=o(r_N)`$, a fixed number of such dilations saves $`o(r_m)`$ starting from full inversion. Iterating an unbounded number of times would require additional control on the degrees.

**Where this changes the test.** At the prescribed loss $`d=r_N`$ and positive $c$, HOST may first seek a lower bound for unrestricted polynomial sources at one constant margin, including unused inputs. Equation (2) then restores the exact source cap, full support and every-length quantifier. The difficulty remains forcing a lower bound against every rank of the permitted size. Repeating disjoint copies here *transfers* such a bound. Charging just one unit of width for each expensive disjoint seed cannot originate it at this scale.
