# Evaluating the copy charge at two thresholds

**Candidate answer for [scale](../../../../../../OBLIGATIONS.md).** Yes for every fixed rational $`0\lt\mu\le1/2`$. For the cubic threshold the same comparison gives a smaller time scale and a smaller budget for choosing a dictionary.

Use exactly [the erased-query model, exposure and definitions of the costs](intervals.md). Let $`Y_e(t)`$ be the raw truth tables in increasing binary address order with at most $`t`$ gates on $`e`$ variables. Binary AND and OR and unary NOT cost one each. Inputs, constants, output choice and fanout are free. At $`N=2^n`$ the full decision set is $`A=Y_n(S)`$. Every submitted length is $`M`$ and the positive set is the actual $`B=Y_{\log M}(s)`$, with $`s=\lfloor M^{1/4}\rfloor`$ and $`h=8sn`$. Write $`H`$ for the scale of available independent row bits, as follows.

| Regime | $`S`$ | $`M`$ | $`H`$ | Time scale $`NH/n`$ |
| --- | --- | --- | --- | --- |
| Fixed power | $`\lfloor N^\mu\rfloor`$ | $`2^{\lfloor2\mu n\rfloor}`$ | $`Sn`$ | $`NS`$ |
| Cubic | $`n^3`$ | $`2^{\lfloor6\log n\rfloor}`$ | $`S\log S`$ | $`3Nn^2\log n`$ |

The cubic row takes the dyadic length at or below $`S^2`$, substituting $`\mu=3\log n/n`$ in the length formula. Logs are binary. At both regimes $`M=\Theta(S^2)`$, $`s=\Theta(\sqrt S)`$ and $`h=o(M)`$.

For each regime there is **one law per length fixed before all machines and collections**. For each globally exact deterministic machine and fixed size exponent $`C`$, there is $`a\gt0`$ sufficiently small, independent of length and collection, such that every collection of at most $`2^{aH}`$ dictionaries as specified satisfies

```math
\Pr[T\lt aNH/n,\ F\lt aN/n]\le 2^{-\Omega(H)} . \qquad (3)
```

This holds for all sufficiently large lengths with the powers fixed. In particular the same constant $`a`$ can be used in the three places in the fixed-power question. The dictionary and each parse can be selected after seeing the whole run. The exceptional event can depend on the machine and collection. The probability counts draws, with multiplicities. It is a joint bound, with no conditioning on a cheap parse.

## Actual cost of the common source

Take the prefix $`0^{3L}`$ with $`L=N/4`$. Use the [row law and matrix cost](../tape-scale-stream/travel.md#source-parameters-and-gate-cost) at `f8d6801feb03ac658231f08659784d708477d615`. Its parameters are row width $`b=2^{\lceil\log n\rceil}`$, $`J=t^2`$ independent uniform field coefficients and distinct row arguments in the binary field of dimension $`b`$. Each row is the coordinate vector of the polynomial value there, with degrees below $`J`$. Interpolation makes any fixed set of at most $`J`$ rows jointly uniform. The circuit needs to compute just a requested bit for each fixed draw. Put $`U=\lfloor S/4\rfloor`$. A tail circuit of at most $`U`$ gates and a selector on the two high address bits costing at most five more give a YES table.

For both costs we use the same external rank premise as the earlier argument, [Ballet et al., v2, Corollary 8.10](https://arxiv.org/pdf/1906.07456v2#page=31), giving binary multiplication rank at most $`8b`$ for sufficiently large $`b`$. With $`e=\lfloor(\log t)/2\rfloor`$, the earlier bound is

```math
128bt^2/e+O(tb^2+b^2). \qquad (4)
```

The main term applies a fixed $`t`$ by $`t`$ binary coefficient matrix to a vector of length $`t`$ for each rank term, grouping the input columns in batches of $`e`$. The other terms include forming powers, applying linear forms, recombining rank outputs, the outer polynomial evaluation and bit selection.

**Fixed power.** Set $`t=\lfloor\sqrt{\mu U/2^{18}}\rfloor`$. The large-exponent assumption in the earlier query setup is unnecessary here. The actual limits used are $`e/n\to\mu/4\gt0`$ and $`n^2/\sqrt S\to0`$. Hence $`b/e\le16/\mu`$ eventually, and (4) is at most $`U/128+o(U)`$. Also $`Jb=\Theta_\mu(Sn)`$. Both the circuit count and the packet comparison only need $`Sn=o(N)`$ on the large side. No middle-cut identity is invoked.

**Cubic.** Retaining $`J=\Theta(S)`$ would require too many independent bits. Instead take

```math
t=\left\lfloor n\sqrt{\log n}/256\right\rfloor .
```

Then $`Jb=\Theta(n^3\log n)`$. In (4) the estimate $`O(tb^2)`$ would allow a factor $`\sqrt{\log n}`$ over budget. Apply the same column grouping also to the **fixed linear maps** around every multiplication. A map on at most $`8b`$ bits with at most $`8b`$ outputs takes $`O(b^2/\log b)`$ gates. Split its input into groups of $`p=\lfloor(\log b)/2\rfloor`$ bits. Precompute the subset XORs within a group in at most $`2^p`$ XORs. Each output combines at most one wire per group. There are at most $`\lceil8b/p\rceil`$ groups and each XOR costs at most four gates.

Each product uses two such input maps, at most $`8b`$ binary ANDs, and one such output map. There are $`O(t)`$ products in forming powers and in the outer evaluation. The extra maps producing the rank coordinates of the powers and recombining each inner value are also $`O(t)`$ maps of these dimensions. The coefficient matrices in the main term are still paid in full. The resulting cost is at most

```math
128bt^2/e+O(tb^2/\log b+b^2)
\le (768/256^2)n^3+o(n^3)\lt U . \qquad (5)
```

Here $`e\ge(\log n)/3`$ eventually and $`n\le b\le2n`$. This uses the exact cubic threshold. There is no hidden constant multiplying the allowed gate budget.

## Substitution into the packet bound

In either case $`K,W,d=\Theta(H)`$ in [the finite comparison (1)–(2)](intervals.md#finite-cost-bound), and $`n=o(H)`$, $`H=o(N)`$. The [gate count](../tape-scale-stream/cut.md#model) at the same revision gives $`\log |A|=O(S\log S)=O(H)`$. On the event of (3), $`D\le T\lt aNH/n\le N^2`$ eventually. Thus

```math
\begin{aligned}
n(V+F)&\le O(n+nD/H+nN/H+nF)=O(aN)+o(N),\\[0pt]
PI&\le (1+L/K)(aH+1)=O(aN)+o(N),\\[0pt]
Rh(1+\lceil\log(M+1)\rceil)
&=O(Tn\log S/S^{3/2})=o(N).
\end{aligned} \qquad (6)
```

The last line uses only the actual append cost $`R\le T/M`$. For fixed power the ratio to $`N`$ is $`O(an^2/\sqrt S)`$. For the cubic time in (3) it is $`O(a(\log S)^2/\sqrt S)`$. Even $`T=O(NS)`$ keeps the certificate fee negligible at $`S=n^3`$ if each position costs $`O(\log M)`$ bits.

Snapshots cost at most $`L/8`$ and the packet slack at most $`L/16+o(L)`$. Choose $`a`$ small enough to put the sum in (2) strictly below $`L`$. This proves (3). The visits are paid by late motion, the certificate count by elapsed time. For example the same argument permits $`D\lt aNH/n`$ together with $`T\le NS`$ in place of the time test of (3).

## Limits at the cubic threshold

For this charge the available uniformity and the visit price both matter. Any source uniform on $`J`$ whole rows of width $`b`$ needs $`Jb\le\log|A|=O(S\log S)`$. With a fee of order $`n`$ per visit and the bound $`V\le1+D/W+L/K`$, the term proportional to $`nD/W`$ can therefore certify motion only up to order $`NS\log S/n`$. The cubic row reaches that scale. This is a limit of this calculation. It leaves open a different way to charge the visits.

Also $`2^{aSn}`$ dictionary choices would already exceed the entire YES count at $`S=n^3`$, for every fixed $`a\gt0`$ eventually. For $`C\ge1`$ one could fix one dictionary for each YES input with $`T=O(NS)`$, containing all its submitted words. Determinism makes this collection fixed in advance, and $`R=O(N/S)=o(N/n)`$ and $`M\le N`$ make one piece per submission legal. No computation of the dictionaries is required. Thus at those parameters the original copy condition would impose no effective restriction on fast YES paths. On the stated uniform row law every nonempty event has mass at least $`2^{-Jb}`$, so a bound $`2^{-\Omega(Sn)}`$ there would require emptiness. None of these observations exhibits a fast exact machine.
