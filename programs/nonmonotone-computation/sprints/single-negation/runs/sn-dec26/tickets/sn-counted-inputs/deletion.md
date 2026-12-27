# From any fixed inverse power to exact deletion

**Claim.** Let $`c\gt0`$ and $`k\ge2`$ be fixed. Suppose that for every sufficiently long $N$-input source of the stated kind there is a law with mean joint binary cost at most one fixed polynomial in $`N+B'+1`$ and success at least

```math
P=b_N+cN^{-k},\qquad b_N=\frac12+\frac{\lfloor N^2/4\rfloor}{N(N-1)}
\qquad (11)
```

at each pivot and pair. Then a fixed polynomial in $`n+B+1`$ bounds $`S_0(f)`$ for every increasing one-output seed $`f(x)=H(x,\neg G(x))`$ on $n$ inputs and $B$ joint binary gates. The converse holds even with success one and polynomial maximum cost per vector.

In both source and target, count binary AND and OR gates of unrestricted nonuniform DAGs, free constants, raw inputs, wires, sharing and fan-out. Count one additional NOT in a source and none in a positive circuit. For the vector law every gate for any signal counts once. The whole vector is sampled independently of the input and tested pair. At each pivot the tested pair alone is replaced by the indicators that its corresponding signals are zero. Success is agreement of the supplied guard before and after that replacement. No joint event over different tests is required. The proof applies to arbitrary positive redesign and unrestricted support.

## Predicting on the original input

Apply the hypothesis to (4) in [the projection construction](projections.md), for parameters satisfying [the coverage bound](coverage.md). Draw a vector and independently a fair sign, a uniform pair, a uniform label and the projection coins for that request. Fixing these choices yields a positive circuit on the seed inputs.

* On the positive sign feed the projection $`\lambda`$ to the vector and output the OR of the two signals.
* On the negative sign feed $`\mu`$ to the vector and output their AND.

Each raw input is a wire from a seed bit or a constant, so projecting is free. The new output costs at most one gate. No selector, encoder circuit, choice of label or oracle remains inside the drawn circuit.

Fix one seed pivot $x$. For a fixed vector let $`R_+,R_-`$ be the coverage probabilities of (7), where a positive mark is a one signal and a negative mark a zero signal. With expectations over the vector, the probability this predictor is one equals

```math
\frac{1+\mathbb E R_+-\mathbb E R_-}{2}.
```

If $`G(x)=0`$, every uncovered positive test inserts both endpoints and forces the guard to one by (3). Thus $`\mathbb E R_+\ge P`$ by pointwise success, and the desired bit $`f(x)`$ is one. If $`G(x)=1`$, every uncovered negative test deletes both endpoints and forces the guard to zero, so $`\mathbb E R_-\ge P`$ and the desired bit is zero. Either way, subtracting $`\mathbb E[(R_++R_-)/2]`$ from the relevant expected coverage gives the advantage. By (7) this is at least

```math
\gamma=P-b_N-\frac{N}{N-1}e^{-\ell/256}.
\qquad (12)
```

The sign and pair choices are independent of the seed. Both $R$ values in (7) use the same deterministic vector before averaging, even though a prediction evaluates only one projection.

## Choosing all parameters

Use

```math
\ell=\lceil256(k+2)\ln N\rceil,\qquad h=16384\ell,
\qquad t=\lceil8\ell^2(\ell+2)\ln N\rceil .
\qquad (13)
```

For all sufficiently large $N$, $`1280\le\ell\le N-2`$. In (6), $`\rho\le2\ell^2/N+4\ell/h\le1/2048`$ for large $N$. The markers require $`2th^2=O_k(\log^6 N)=o(N)`$ cells. The data require $`nh^2=O_k(n\log^2 N)`$. To meet (2), for example take

```math
N=\max\left\{N_0,\ \left\lceil C_k(n+1)\ln^2(n+2)\right\rceil\right\}
\qquad (14)
```

with $`C_k`$ sufficiently large and then $`N_0`$ sufficiently large. Indeed before the fixed floor $`N_0`$, $`\ln N/\ln(n+2)\to1`$ for fixed $`C_k`$, so one may make the data cost below half the available cells for all large $n$. Increase $`N_0`$ past the asymptotic requirements, the starting length in the hypothesis and the lengths needed for the finitely many remaining $n$. This uses no exempt coordinates. By (5) the source has $`B'\le2B+O_k(N^2\log^4 N)`$ binary gates. The seed gate count $B$ need not be bounded in terms of $n$.

Since $`e^{-\ell/256}\le N^{-k-2}`$, take $`N_0`$ also large enough that (12) is at least $`c/(2N^k)`$. The exponent of the success margin is fixed. This choice works for every such exponent.


## One shared wire

Let $H$ have size $s$ with the complemented wire exposed as a leaf. Let $u$ be a mean bound on the lifted vector price, or $V$ a maximum bound. Put

```math
J=\left\lceil\frac{4(n+1)N^{2k}}{c^2}\right\rceil,\qquad
a=\lceil\log_2 J\rceil,\qquad D(J)=2^a a(a+1)/2 .
```

The resulting prices are

```math
\begin{aligned}
S_0(f)&\le s+2J(u+1)+D(J)&&\text{from a mean bound},\\[0pt]
S_0(f)&\le s+J(V+1)+D(J)&&\text{from a maximum bound}.
\end{aligned}
\qquad (15)
```

Indeed draw $J$ independent predictions. By [Hoeffding, Theorem 1](https://doi.org/10.1080/01621459.1963.10500830) and a union bound over at most $`2^n`$ seed pivots, the probability that any pivot has at least half wrong is bounded by $`2^n\exp(-2(n+1))\lt1/2`$. In the mean case the probability of price above $`2J(u+1)`$ is at most half by Markov. In the maximum case every list costs at most $`J(V+1)`$. Fix a list satisfying both requirements. A [bitonic sort](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/transfer.md#exact-extraction-at-vanishing-excess) of length $`2^a`$ uses $`a(a+1)/2`$ layers of disjoint comparators, each comparator costing one AND and one OR. Pad with zeros and read the rank for strict majority among the original $J$ bits. Feed that bit once to all uses of the original NOT output in $H$. It is right on every pivot and either bit suffices everywhere else. This gives one exact output on the original full cube. All parameters in (15) are polynomial in $`n+B+1`$ under the hypothesis.

Conversely, broadcast a positive circuit computing the answer on every signal. At a low guard pivot it is one and the pair image can only go down. At a high guard pivot it is zero and the image can only go up. Positivity of the guard proves perfect success. A single polynomial bound for exact deletion thus supplies both price guarantees, since (11) is below one for all sufficiently large $N$.
