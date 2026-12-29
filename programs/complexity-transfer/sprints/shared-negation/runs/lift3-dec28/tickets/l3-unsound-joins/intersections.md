# Intersections with a different cut per certificate

**PRIOR · compare · candidate.** Even allowing each check to divide its **successful** inputs among certificates on unrelated balanced partitions, an AND of polynomially many such checks needs either many certificates or many different numbers of simultaneous certificates. The number demanded is the number of distinct multiplicities on actual positives. No condition on multiplicities at negative inputs is needed.

## Partial coverage

Use [one layered distribution](layers.md#the-correlation-bound) with parameters $`b,D=72b,n,\delta`$. Take any finite bank of checks. Every required positive must pass each check. A negative need fail only one. On the support of this distribution suppose check $j$ has $`s_j`$ accepting rectangles, each independently choosing the partition of the raw ports, balanced as in that test. Each rectangle must certify the check's acceptance on the test. They must cover all tested positives. The rectangles may also cover actual failures of **other** checks. Write $`C_j`$ for their sum of indicators. On the tested positives require the number of different values of $`C_j`$ to be at most $b$. The values themselves may be arbitrarily large.

Write $`\beta_j`$ for the **conditional** fraction of the tested negatives rejected by check $j$. Then

```math
 \beta_j\le\frac{2\delta}{1-\delta}(1+s_j)^{2b}.
 \qquad (1)
```

For a single check write $S$ for the set of positive multiplicities on the positive inputs and form

```math
 Q=\prod_{u\in S}(1-C_j/u)^2 .
```

On tested positives this vanishes. On negatives it is nonnegative even if the multiplicities are outside $S$. At rejection it is one. Consequently $`\mathbb E_\nu[\chi Q]\ge \nu[F=0]\beta_j`$, with $`\chi=(-1)^F`$. Expand $Q$ by choosing a constant or one rectangle from each factor. The sum of absolute coefficients is at most $`\prod_{u\in S}(1+s_j/u)^2\le(1+s_j)^{2b}`$. Every term is a product of at most $`2b`$ rectangles, allowing repetitions and different partitions. Apply the common correlation bound and $`\nu[F=0]\ge(1-\delta)/2`$. This proves (1). The square is important for a partial cover, since the check can accept negatives at unconstrained counts.

The same argument applies to nonnegative weighted rectangle sums, replacing $`s_j`$ in the coarse bound by the sum of the weights divided by the smallest positive level. More generally it suffices to have a polynomial in the rectangle indicators of degree at most $`2b`$ vanishing on positives, nonnegative on negatives and at least one on the rejected inputs. Its absolute coefficient sum replaces the power in (1).

### Growing scales

Correctness requires $`\sum_j\beta_j\ge1`$. Thus a polynomial number of checks needs some

```math
 2b\log(1+s_j)\ \ge\ \Omega(n/16^D)-O(\ell),
 \qquad n=\Theta(P/(D\ell^2)).
```

At constant $b$ this needs $`\log(1+s_j)=\Omega(P/\ell^2)`$. Take instead $`b=\lfloor\ell/576\rfloor`$ at sufficiently large orders. Then $`16^D\le\sqrt P`$. Even allowing $`\log(1+s_j)=o(\sqrt P/\ell^4)`$ for every check, the bank can reject only an exponentially small fraction in $`\sqrt P/\ell^3`$. In particular with polynomial-sized certificate families somebody needs **more than** $`\lfloor\ell/576\rfloor`$ different multiplicities on positive inputs. The test instance is the same for every member of the bank at the chosen scale.

If $`s_j`$ counts all possible successful transcripts of $`c_j`$ bits, one may use $`s_j\le2^{c_j}`$ for a binary protocol tree of height $`c_j`$, including its output when necessary. Disjoint accepting histories give $`b=1`$. A bounded number of raw labels per check, shared local processing, unlimited local information and variable message lengths are permitted if the rectangle accounting is justified. The checks can have arbitrarily complicated local functions. A cut chosen based on the input must still give a valid rectangle for each certificate, accounting for the selection itself. Neither selective naming of a cut nor an informal estimate of the number of descriptions implies this property.

## Information on successful inputs alone

Here use the stronger hypothesis that at most $b$ certificates cover each tested positive, with no restriction on the negative side. There need be **no bound at all** on the number of available certificates. Conditional on a positive sample, choose any one valid certificate $T_j$ for each check, even randomly or jointly. For any set of at most $t$ labels,

```math
 \Pr[T_j\text{ outside the set}\mid F=1]
 \ \ge\ \frac{\nu[F=0]}{\nu[F=1]}\beta_j
         -\frac{\delta(1+t)^{2b}}{\nu[F=1]} .                 \qquad (2)
```

Indeed count only the rectangles with labels in the set. Use the squared polynomial with roots $`1,\ldots,b`$ on this truncated count. On positives it is the indicator of no such rectangle, which forces any choice to be outside. On negatives its contribution is still at least the rejection indicator. Its signed expectation is at most $`\delta(1+t)^{2b}`$. This proves (2).

Let $`A=\kappa n/16^D`$ so $`\delta=e^{-A}`$. For $`1\le b\le\lfloor\ell/576\rfloor`$ take $`t=\lfloor e^{A/(8b)}\rfloor`$. The error in (2) is at most $`e^{-A/2}`$ eventually, since $`b=o(A)`$. Use the set of labels of conditional probability greater than $`1/t`$. Each other outcome contributes at least $`\log_2 t`$ bits of surprise. For a correct polynomial bank this gives

```math
 \sum_j H(T_j\mid F=1)\ge \Omega\left(\frac{n}{b16^D}\right).
 \qquad (3)
```

In particular at $`b=1`$ this is $`\Omega(P/\ell^2)`$ on **one distribution of successful words**, allowing any division of the failed inputs. Equation (2) charges each check according to its actual rejected fraction. A small bound per check cannot be substituted for a bound on the sum. Nor is (3) a lower bound on joint entropy when information can be repeated. In (2) one can alternatively take the union of heavy-label lists obtained after conditioning on a finite common advice value. The total number of distinct labels used in that union is what counts, and they must all still define rectangles under the original test.

### Physical interpretation

The number of distinct physical check outputs in a circuit of size $S$ is at most $`P+S+2`$. Arbitrary sharing of gates between their computations is allowed. For deterministic protocols the rectangle requirement holds for actual transcript records, not merely for a chosen set of internal gates whose behavior may depend on further messages. The counts above are restrictions on successful descriptions. There is no inference that the total lengths or separate entropies of many records must be bounded by the number of distinct physical gates. A single shared computation can serve many tests. The estimates hold already at one interior weight. Consequently they hold for any growing interval containing it, at any fixed gate exponent, and on subsequences, without a new NOT-count lower bound for unrestricted circuits.
