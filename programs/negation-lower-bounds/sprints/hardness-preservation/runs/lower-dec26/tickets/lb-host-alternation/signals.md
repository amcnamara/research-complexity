# A narrower rank from independent choices and masked counts

**HOST · family · conditional construction.** In the extra layer of [the requested model](https://github.com/amcnamara/research-complexity/blob/e642dad1b6411e67b512f135e548d5fa10ac57af/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/result.md#boundary-of-the-result), polynomially many conjunctions can be listed, with each requirement inside a conjunction an OR of the former mixed branches. A mixed branch is an AND of clauses. We need only the following two kinds of clause from [the precise earlier definition](https://github.com/amcnamara/research-complexity/blob/0ea64814656fbc378e1ccecc730281f30c638f5c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/schedule.md#precise-scope).

* An OR of raw positive variables.
* A positive function only of clipped inputs. For the conditional construction **all supplied inputs of this kind are pure counts**, the length-zero case. Each counts the ones after deleting at most $`m/\ell^\lambda`$ coordinates, for any fixed $`\lambda\gt3/2`$.

There is a final OR over the conjunctions, so just one conjunction is needed in a proof. All signals are positive, all addresses together have one polynomial price, and every output is exact on the whole cube. Use the [fixed seed and length convention](https://github.com/amcnamara/research-complexity/blob/e642dad1b6411e67b512f135e548d5fa10ac57af/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/result.md#same-target-and-accounting). Assume the ordinary binary circuit size $`C(h)`$ of the seed is polynomial in the ambient $n$ on the lengths considered. Then the following **one** rank has the required representation.

```math
\begin{aligned}
L&=\log_2 n,\qquad\ell=\log_2 L,\qquad
D=\left\lfloor\sqrt{L/\ell^{\lambda+1}}\right\rfloor,\\[0pt]
r(X)&=\left\lfloor |X|/(D+1)\right\rfloor,\qquad
u=\lfloor m/(D+1)\rfloor=o(m).
\end{aligned}
```

There is also a version needing only masked counts and **single-weight** seed clips as supplied inputs, with no ordinary circuit required inside the decoder. In a gate bound one must pay to implement those clips.

This gives a genuine growing interval, charging the extra disjunctions, and distinguishes the construction from a tautological guard added to a single-weight answer. The allowed small deletions matter. The earlier unmasked linear-width conclusion at bounded input length has no such deletions. The earlier masked bound is only $`\Omega(m\log_2\ell/L)`$ here. **Our width is larger** than that bound and larger than $`O(m/L)`$.

## Counts within each requirement

Use [the profile construction](profiles.md#buckets) with new parameters. Set $`a=12D`$ rows and take a prime $q$ between $`20D\ell^\lambda`$ and $`40D\ell^\lambda`$. Assign the $m$ positions distinct polynomials of degree at most five over the field of size $q$, varying the constant first and the slope second. We have $`q\ge a`$ and $`q^6\gt m`$ eventually. Use just $a$ distinct evaluation points. In each row the $q$ buckets $U$ partition the positions and have size at most $`\lceil m/q\rceil`$. Every pair of positions agrees in at most five rows.

Fix the low weight $p$. List all nonnegative integer bucket quotas $`b_U\le |U|`$ summing to $p$ in each row. For each list entry impose the guard

```math
A_b(Y)=\bigwedge_U [|Y\cap U|\ge b_U].
```

Each bracket is an OR of raw CNFs at cost $`2^{O(\sqrt{|U|}\log_2(|U|+2))}=n^{o(1)}`$, using [the block quotas](profiles.md#one-disjunction-per-bucket) because $`m/q=O(L^{3/2}\ell^{7/2})`$. These are the extra alternatives selected independently for different requirements. A small bucket count here would require a large deletion if it were simply supplied as a masked input. It is actually computed from raw bits.

At a word of weight $p$ the unique passing array consists of the actual counts. A passing array at weight $`p+r`$ need not come from any word of weight $p$. In the rest of the proof $r$ without an argument denotes this nonnegative excess. We only need $`0\le r\le D`$. Denote the surplus in bucket $U$ by $`e_U=|Y\cap U|-b_U`$. It is nonnegative, with sum $r$ in each row.

## Exact negative signals from small deletions

For each position $v$ use the positive signal

```math
N_v(Y)=
\bigwedge_{\substack{W\text{ union of at most }D\text{ buckets in one row}\\[0pt]
                     v\notin W}}
\left[|Y\setminus(W\cup\{v\})|\ge p-b(W)\right],
\qquad b(W)=\sum_{U\text{ chosen in that row}} b_U .
\qquad (1)
```

Count each choice in its row. The empty union is included. The deletion size is at most $`D\lceil m/q\rceil+1\le m/\ell^\lambda`$ eventually. We will use no information on a signed wire in evaluating (1). It is an AND of allowed pure count signals.

Call a bucket with $`e_U=0`$ tight. Define $F$ to consist of the positions present in $Y$ that belong to at least one tight bucket. Write $`C=Y\setminus F`$. Then

```math
N_v(Y)=[v\notin F]. \qquad (2)
```

Indeed subtracting the quota in (1) from the available weight gives $`r-\sum_{U\text{ chosen}}e_U-[v\in Y]`$. It is nonnegative for an absent $v$, and also when every bucket through a present $v$ has positive surplus. In the latter case a positive surplus is omitted in every row. If $v$ is present in a tight bucket, take all positive-surplus buckets in that row. There are at most $`r\le D`$ of them and their union omits $v$. This test fails.

### Few present positions are left undecided

In each row all of $C$ occupies at most $D$ buckets. If it contained $2D$ positions, then in every row these selected positions would produce at least $D$ colliding pairs, since a bucket containing $`t\ge1`$ of them contributes $`\binom t2\ge t-1`$. Counting pairs over rows gives

```math
12D^2=aD\le5\binom{2D}{2}\lt10D^2,
```

a contradiction. Thus $`|C|\lt2D`$. For **each** position $v$ there is a bucket through $v$ missing $`C\setminus\{v\}`$, since coincidences with these other positions cover fewer than $10D$ rows. For that bucket

```math
|F\cap U|=|Y\cap U|-[v\in C]\ge b_U . \qquad (3)
```

When $`v\in C`$ the subtraction is covered by positive surplus. The bucket can depend on both the input and $v$. The circuit need not choose it.

## Positive signals with no inconsistency

Compute using only (1)

```math
P_v(Y)=\bigwedge_{U\ni v}
\left[\sum_{z\in U\setminus\{v\}}N_z(Y)\ge |U|-b_U\right].
\qquad (4)
```

If $`N_v=1`$, choose the bucket in (3). There are at most $`|U|-b_U`$ negative signals in the whole bucket, including $v$ itself. The test without $v$ fails. Hence, at every passing array in the indicated weight range,

```math
P\subseteq F\subseteq Y,\qquad N=\overline F. \qquad (5)
```

At $`r=0`$ the first inclusion is equality. Every bucket is tight and $`F=Y`$. Omitting any present position from the negative sum leaves exactly $`|U|-b_U`$ negative signals in each incident bucket. Nothing requires equality in (5) at higher weights.

Take an ordinary circuit for $h$ and propagate both signs by De Morgan duality. This gives a positive function $H$ of the two lists of signals with $`H(Z,\overline Z)=h(Z)`$ using at most two positive gates per source gate. Use

```math
B_p(Y)=\bigvee_b\big(A_b(Y)\land H(P(Y),N(Y))\big), \qquad (6)
```

where the signals inside depend on $b$. The entire $`H(P,N)`$ term is **one allowed positive function only of the small-deletion counts**. It never reads the raw guard, its intermediate wires or a negated input. Add it as one more requirement with a single alternative and clause. This separation is why computing the raw thresholds in $`A_b`$ by independent disjunctions helps.

The guard rejects below $p$. At $p$, (6) equals $h$ by the unique array and exact signs. For each enabled term at weights $p$ through $`p+D`$ the answer is at most

```math
H(F,\overline F)=h(F)\le h(Y).
```

The first comparison uses positivity and (5). It does not assume the ordinary circuit is correct on inconsistent inputs. Unrealized arrays are included in this proof.

### Alternative using single-weight clips

For $W$ of size at most $2D$, let $`C_{p,W}`$ be zero below weight $p$ on $`Y\setminus W`$, equal to $`h(Y\setminus W)`$ at $p$ and one above. Instead of $`H(P,N)`$ in (6) one can use the following positive computation on clips alone.

```math
\left[\sum_v N_v\ge m-p\right]
\land
\bigwedge_{|W|\le2D}
\left(C_{p,W}\lor\bigvee_{v\in W}P_v\right).
\qquad (7)
```

At a true word of weight $p$, each $W$ either misses it or hits a present position. The first case passes by the clip and the second by its positive signal. At a false word of weight at most $`p+D`$ passing the guard, the count forces $`|F|\le p`$ if it passes. Choose $`W=C`$ in the conjunction. All its $`P_v`$ are zero and the remaining word is $F$, false by monotonicity and too small to trigger automatic acceptance. Thus (7) rejects. Every such deletion has size below the allowed limit. This argument only selects an already wired test for the proof of rejection.

## Assembly and one price

For any start $s$ use

```math
[|Y|\ge s+D+1]\lor
\bigvee_{p=s}^{\min(m,s+D)} B_p(Y).
```

It vanishes below the interval. Within the interval the term for the actual weight works at a true word, and all terms reject at a false word by the preceding inequalities. It is one above. At $`s=i(D+1)`$ this gives exactly the odd cut $`[2r(Y)+h(Y)\ge2i+1]`$. All even cuts are ordinary counts. Constants handle boundaries.

There are at most $`(m+1)^{aq}=2^{O(D^2\ell^{\lambda+1})}=n^{O(1)}`$ profiles per weight. Only $12D$ rows were used. The number of bucket unions per row is at most $`(q+1)^D`$, and even all the masks in (7) number at most $`(m+1)^{2D}`$. These are $`n^{o(1)}`$. Binary positive threshold tables on $m$ signals use $`O(m^2)`$ gates via prefix counts. Include the raw guards, all small-deletion counters, (4), the dual computation or (7), and all OR and AND wiring. All starts, weights and addresses together therefore cost at most

```math
(C(h)+1) 2^{O(D^2\ell^{\lambda+1})+o(L)} .
```

For (7), each supplied seed clip can be paid by the [single-weight construction](profiles.md#putting-the-failure-on-the-actual-comparisons) after pinning the deleted coordinates to zero. The $`o(L)`$ term includes the positive expansions of the bucket requirements. Arbitrary reuse and fan-out are allowed. Counting an independent copy for each use already gives the asserted bound.

For comparison, [BAND's pinning construction](https://github.com/amcnamara/research-complexity/blob/876c7027c52d003a1984936c3c4e0ca2482ce41f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-separator/pins.md#one-sided-use-of-the-ordinary-circuit) handles complete signal pairs by a list of sets fixed to one. In (5) some pairs can be missing both signs. On the high side we use domination by the consistent signs of a subset. [ROOT's ordinary construction](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) reaches longer intervals in the unrestricted basis. The new construction implements the indicated formulas with the additional alternation and only length-zero clipped inputs, or length one in (7).

## Checks

[Signals.lean](Signals.lean) checks the surplus subtraction, the exclusion and exactness inequalities, the list bound from the two collision counts, and the signed transfer using pointwise domination. The largest axiom set is `propext`, `Classical.choice` and `Quot.sound`. Row construction, the translation into the scalar inequalities, list pricing and circuit assembly are hand arguments.

Run `python3 -B signals.py`. [The control](signals.py) uses smaller affine families for both the labels and the seed. It enumerates all enabled profiles in the seven-bit case with three rows and $`D=1`$, giving 2055 cases and 1024 whole-interval evaluations. In eleven bits it samples 240 words with five rows and $`D=2`$, testing 4072 enabled cases. It tests literal mask unions, (5), both output rules and a positive extension that also accepts any contradiction between signs. The two runs include 5230 cases of unrealized arrays and 5242 cases with $`P\ne F`$. A separate six-position example has $`|C|=6`$ at surplus five. Conflating the two counts would lose this case. These affine controls use pair collision at most one and more than $2D$ rows. They test the logic at finite parameters, independently of the asymptotic cost bounds.
