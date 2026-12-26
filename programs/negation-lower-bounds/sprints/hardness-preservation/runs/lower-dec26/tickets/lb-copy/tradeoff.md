# Width versus size with shared multislice gates

**Stronger bound for the same seed.** Use the [model of multislice gates](gates.md#statement), counting gates once and allowing any finite number of input occurrences. Write $d$ for maximum width, with no restriction on nesting. For the K3 Harnik–Raz bit $`h_m`$, if the exponent below diverges then size is at least

```math
2^{\,\Omega\left(\min\left\{\frac{\sqrt m}{\log m},\frac{m}{d+1}\right\}\right)} .
\qquad (12)
```

We may additionally allow gates of width $`\delta m`$ on projections of the raw variables as in item 2 there, for a sufficiently small fixed $`\delta\gt0`$. The bound includes finite input-independent mixtures with success probability at least $`2/3`$ at each point and per-draw caps. It applies in particular to arbitrary increasing gates of fan-in at most $d$ alongside unrestricted threshold gates. Here the lower bound concerns a DAG.

## Implication for K3

With $`x=\log_2 n`$ and the fixed $`\varepsilon=1`$, the benchmark has $`m=\Theta(x^2(\log x)^3)`$ and $`\sqrt m/\log m=\omega(x)`$. For size at most $`n^a`$ with $a$ fixed, (12) forces $`d+1=\Omega_a(m/x)`$, since otherwise some subsequence has exponent $`\omega(x)`$. Consequently a universal extraction of the seed using polynomially many positive gates and nested comparisons of the ordered transcript score must, on the [weight rank](copies.md#a-wider-test-than-constant-transcripts), obey

```math
d=\lfloor n/2^q\rfloor,\qquad
q\le \log n-\log\log n-3\log\log\log n+O_a(1).
\qquad (13)
```

This strengthens [the initial nested comparison](gates.md#why-this-tests-overlap). With only raw projections on the comparisons, the stronger ceiling $`j+O(1)`$ still applies. Neither is an upper bound on the number of negations at which K3 could be hard.

## Two different lengths of witnesses

Keep the [sampling parameters](sampling.md#parameters) and take $H$ large enough that $`m^{c_0}(2p)^{k/2}\le2^{-k}`$. Draw independent product sets $`N_1,N_2`$ of density $p$. Use $`N=N_1\cup N_2`$ in the circuit comparison, so $`\Pr[h_m(N)=1]\le2^{-k}`$. Use **one** density-$`p`$ set for the closure test and for the two hitting estimates of the earlier argument.

Choose any integer $`v\to\infty`$ with $`v\le w`$. Use $v$ as the limit for shortened terms. Define

```math
D_v=2^{16}v/p,\qquad
u=\left\lfloor\frac{B}{4Hv}\right\rfloor,\qquad M=uB .
```

Eventually $`u\ge1`$ and $`uv\le L/2`$. We show that width at most $`M/32`$ precludes size at most $`2^{v/8}`$. Choose sufficiently small constant $`c\gt0`$ and take

```math
v=\min\left\{w,\left\lfloor c B^2/(d+1)\right\rfloor\right\}.
```

Indeed $`u\ge B/(8Hv)`$ eventually, so $`M/32\ge B^2/(256Hv)\ge d`$ for $`c\le1/(256H)`$. As $`B=\Theta(\sqrt m)`$ this proves (12) once the claim is established.

## First added conjunction

Close $g$ as in [the original construction](sampling.md#closing-and-shortening-a-label) with promotion sets of size at most $`2v`$ and trigger probability of failure at most $`2^{-64v}`$ at $`N_2\cup A`$. Shorten to size $v$. A union bound over all promotion sets is too costly at this precision. Instead, fix the entire sequence of promotions. On the event that $`g(N)=0`$ and the closed bit at $N$ is one, choose the **first** promoted set $A$ contained in $N$. Conditional on $N$, with probability at least $`2^{-2v}`$ it lies in $`N_1`$, since each element present in the union is in the first set with probability $`1/(2-p)`$ independently. Then $A$ is also the first promoted set contained in $`N_1`$.

In the reverse order of conditioning, $`N_1`$ alone selects this first index when one exists. At that index the preceding function is zero on $N$ on the event just described. It must be zero on $`N_2\cup A\subseteq N`$. The trigger at the chosen index bounds this last event by $`2^{-64v}`$ given $`N_1`$, since $`N_2`$ is independent. The total false positive probability on $N$ is therefore at most $`2^{-62v}`$. This adapts the selection by two independent masks in [Nunley, §3, (7)](https://hexagonmath.org/pdf/2612.04373v1#page=6) to an iterated closure with a changing preceding function.

## Extension costs

The [product sampling proof](sampling.md#product-sampling) for terms of size at most $v$ works with $`512v`$ masks of density $`p/(1024v)`$ and spread parameter $`D_v`$. The failure estimate is $`4^v2^{-512v}`$, smaller than the trigger. Thus the minimal extension count for a shortened label at any base of size at most $`v/4`$ is at most $`(2D_v)^j`$ for size $`j\le v`$ by exactly the earlier counting proof. This use of the sampling estimate is distinct from the estimate for longer terms below.

Suppose the local miss probability on $Y$ exceeds $`2^{-v/4}`$. Choose $S$ and $`\mu`$ by [the original maximization](sampling.md#conditioning-on-missed-positives) with this threshold, giving $`|S|\lt v/4`$ and (6) still through $`512w`$, since $`v\le w`$. We still have the first consequence there for witnesses of size $L$, with error $`2^{-128B}`$ on a single density-$`p`$ set. This contradicts closure whenever such a witness exists on a fraction at least $`1/32`$ of the conditioned positives. The second consequence now gives, for each incoming label zero at $S$,

```math
\mathbb E_\mu e_i(Y)\le
\sum_{j=1}^{v}j(4D_v\tau)^j
\le\frac{v}{256HB},
\qquad (14)
```

because $`D_v/D=v/B`$. This factor permits charging many more incoming positions than in (10).

Use $`I(X)`$ and $t$ from [the gate proof](gates.md#approximation-rule). For **every** set $J$ of at most $M$ positions,

```math
\Pr_\mu[|I(Y)\setminus J|\lt u]\le1/16.
\qquad (15)
```

By (14) the expected total cost on $J$ is at most $`uv/(256H)`$. By Markov's inequality the probability of cost above $`L/2`$ is at most $`1/(256H)`$ since $`uv\le L/2`$. On the event in (15) fewer than $u$ further positions suffice, each at cost at most $v$. Unless the cost on $J$ was high, the union gives a witness of size at most $L$ over $S$. This has probability below $`1/32`$ as just proved. This establishes (15).

## Miss probabilities

A good subset $J$ still means it hits $`I(Y)`$ on at least a quarter of $`\mu`$. For every such $J$, (11) still holds with $`N_2`$ in place of $N$, using an extension of size at most $`v\le L`$ and (5) at the original parameters. For any fixed $A$ of size at most $`t+d`$ we again want a good subset missing $A$ with probability at least $`2^{-B}`$.

* If $`t\le M/32`$, omit each position independently with probability $`2^{-1/u}`$. For $B$ successive independent positive draws the moment in [the previous proof](gates.md#sampling-input-positions) becomes $`\mathbb E\,2^{-|U_B|/u}`$. While the union has size below $M$, by (15) it grows by at least $u$ except with probability at most $`1/16`$, giving the same factor $`17/32`$. From size $M$ on the contribution is at most $`2^{-B}`$. The bound $`2(17/24)^B`$ on bad choices is unchanged, as is the lower bound $`2^{-B/16}`$ on missing $A$ since $`t+d\le M/16`$.
* If $`t\gt M/32`$, use the earlier second moment with omission probability $`2^{-1/t}`$. Equation (14) implies the previous marginal bound, and $`t+d\le2t`$.

As in that proof the chance of rejection at $`N_2\cup S`$ and a good miss exceeds $`2^{-64v-B}`$ by closure, and is at most $`2^{-128B}`$ by fixing the subset first. This contradiction proves the local miss estimate. The extra raw gates use (6) and witnesses of size $L$ unchanged. The binomial lower tail for the set-aside variables is at least as favorable at density $`2p-p^2`$ as at density $p$. Summing the two local errors over at most $`2^{v/8}`$ gates and using (14) at the empty base gives the asserted separation by the [final comparison](gates.md#final-separation).
