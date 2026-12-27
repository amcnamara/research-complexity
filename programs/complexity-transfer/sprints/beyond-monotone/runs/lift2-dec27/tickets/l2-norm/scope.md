# Distinguishing the truncation results

## An absolute tail alone gives back sparsity

The [first absolute-tail and power bounds](tails.md) have a simpler explanation for Boolean row functions. This qualification matters in assessing their scope. [Gopalan, O'Donnell, Servedio, Shpilka and Wimmer, Theorem 8.1](https://www.cs.columbia.edu/~rocco/Public/4-27-2011-gossw.pdf#page=21) give exact granularity for sign functions. For a nonzero zero-one function $f$ with $K$ nonzero Walsh coefficients this implies

```math
|\widehat f(a)|\ge 1/K\qquad\text{whenever }\widehat f(a)\ne0.
```

Indeed $`1-2f`$ has support size $`S\le K`$ since $f$ has nonzero constant coefficient. For $`S\gt1`$ the theorem gives coefficients of the sign function in multiples of $`2^{1-\lfloor\log_2 S\rfloor}`$. Transforming back gives the displayed bound, including the constant coefficient. A single sign character gives a constant or a parity indicator, which also works.

Thus a discarded absolute mass $`u\lt1`$ outside $k$ frequencies implies $`K\le k/(1-u)`$. Also $`\sum_a|\widehat f(a)|^q\ge K^{1-q}`$ for $`0\lt q\lt1`$. So, up to constants and powers, the earlier [exact sparsity theorem](../l2-mass/spectrum.md) at `84b18df185282c0c292a9ef0d58d37215e8b0882` already implies the rejection conclusions from those two premises. The parts that go further are the per-coset estimates, [local parity mixtures](local.md) and [target projections](project.md), which may ignore an entire norm-one spectrum at some wires.

## A dense case requiring a nonzero error for the indicated replacement

Modify the [dense circuit](dense.md) at `c42b07074ff4971d8c4aa26a3a2b3e74337c17a8`. Keep its space $W$ of dimension $h$, its test $G$, all tuple branches, markers and shared gates. Obtain $`X_{e,b}`$ by OR over **both endpoints** of all ports with that edge address. Each is still an ordinary bit indicator on rows. Both indicators are one on every sampled column. For inactive edges the address is unrestricted. Each active edge has at least one endpoint of active degree at least two by spanning connectivity and $`v\gt2`$.

Use the $h$ basis parity computations of $F$. In addition to AND of their zero bits, form $J$ as a sequential OR of their one bits in basis order. On rows $`J=1-F`$. On sampled columns $`J=F=1`$. Replace only the last use of $G$, retaining its uses in the selectors, to output

```math
(G\land J)\lor\bigvee_w R_w.
```

The answer on every sampled column, including the unique marked term, is unchanged. All rows are still accepted. Now deleting all the $R$ branches loses **every row in** $`W^\perp`$, a fraction $`2^{-h}`$. The earlier obstruction to signed scores survives unchanged because it already occurs in the tuple branches. The physical gate cost stays quadratic and the maximum spectral norm stays bounded. Each running OR on rows is one minus the indicator of the first $j$ independent equations. It has norm at most two and, for $`1\le j\le h`$, precisely $`2^j`$ nonzero coefficients. Away from zero they have magnitude $`2^{-j}`$. Thus there is no empty interval of exponential scales below the rank $h$, and no common truncation gap as in (18) at sufficiently small fixed exponents.

Here is a direct application of (16) with **one nonzero error at a retained target**. Choose an integer $L$ with $`1\le L\lt h`$. Retain the exact computations of $G$, the address bits and every basis parity, and keep the running ORs up to length $L$. Give every longer running OR the constant-one approximation. Use one also at $`G\land J`$ and at the final output. Use zero at the gates specific to aggregating $F$, computing the markers and selectors, and computing all the tuple branches and their final OR. Shared wires needed by retained computations keep their already specified exact values. Every approximation is Boolean. All targets of positive support satisfy their gate relations except at the first replaced running OR. There the target has one frequency and the squared error is $`2^{-(L+1)}`$ by independence of the basis equations. The union of all frequencies has size at most $`O_\Delta(P+s)+2^L`$ since the exact prefixes are nested in the first $L$ basis span. The estimate is therefore

```math
p\le\big(O_\Delta(P+s)+2^L\big)^4 e^{-\gamma v}
       + O_\Delta(2^{-L}).
```

Choose $`L=\lfloor\theta v\rfloor`$ with fixed $`0\lt\theta\lt\gamma/(4\log 2)`$ small enough that $`L\lt h`$. This proves exponential decay here even though the unprojected proof has a constant error floor and deleting all the tuple branches violates row acceptance. The approximations are internal to the proof. No change in the required behavior on a single row or on either closure is permitted.
