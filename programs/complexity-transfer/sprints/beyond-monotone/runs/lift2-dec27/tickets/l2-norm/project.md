# Only test errors in the target's cosets

The [dense example](dense.md) at `c42b07074ff4971d8c4aa26a3a2b3e74337c17a8` rules out keeping every signed sum. In particular the score of a very rare affine predicate can be one. Here is a different truncation criterion. A wire may keep no frequencies at all. The price depends on where an error could make a **retained** quantity appear large. There is no loss from unfolding the circuit.

Use the model of [the rounding proof](rounding.md), with the specified conditional uniform odd demands. Write $`f_i`$ for each true row function. Supply **any real row functions** $`g_i`$, called approximations below. They are fixed before sampling and need only be exact on ports, constants and the constant-one output. They are used in the analysis alone. Write $`W_i`$ for the support of $`\widehat g_i`$, $`k_i=|W_i|`$, $`W=\{0\}\cup\bigcup_i W_i`$. Use uniform global addresses in all row norms. Put

```math
M=1+\max_i\|\widehat g_i\|_1,\quad
E_i=g_i-g_i^2,\quad
F_j=g_h-\Phi_j(g_i,g_l)
```

for each gate $j$ with operands $`i,l`$ and output $h$. The AND polynomial is $`\Phi(a,b)=ab`$ and the OR polynomial is $`\Phi(a,b)=a+b-ab`$.

**Theorem.** With $`\gamma=\tau\beta/6`$ as in (4),

```math
p\le |W|^4e^{-\gamma v}
 +1024 M^2\left(\sum_i k_i\|E_i\|_2^2+
                  \sum_{j:\,i,l\to h} k_h\|F_j\|_2^2\right).
\qquad (16)
```

The second sum is over all physical gates with the indices on their wires understood. In particular, no term charges a gate just for taking an input from an often used wire. A zero approximation has zero cost at its own output. A later gate **using** it must still pay its own error.

## Proof

Exclude masks on which any sum of four members of $W$ is a cut with both shores of size at least $`v/6`$. This costs at most the first term by the [star containment estimate](../l2-mass/spectrum.md) at `84b18df185282c0c292a9ef0d58d37215e8b0882`. On every remaining mask choose the common representatives of [the four-sum argument](demands.md) for $`W+W`$, independent of the odd demands. Write $T$ for the signed sums and $`B_i=\|T(g_i)\|_1`$. In particular all failed ports have score zero. For **any** two approximations the signs in the product are consistent within each pair of cosets, so

```math
\|T(g_i g_l)\|_1\le B_i B_l.
```

Let $`\Pi_h`$ retain just the cosets meeting $`W_h`$. Then $`\Pi_hT(g_h)=T(g_h)`$. For any fixed row function $a$, including either local error with target $h$, orthogonality of the distinct shore signs inside each coset, Cauchy–Schwarz and Parseval give

```math
\mathbb E_{r\mid D}\|\Pi_h T(a)\|_1^2
\le k_h \sum_{C:\,C\cap W_h\ne\varnothing}
\sum_{q\in C}|\widehat a(q)|^2
\le k_h\|a\|_2^2.
\qquad (17)
```

Use the convention that the left side is zero for an empty target. The first inequality is valid for every fixed mask. The projection is important. Without it the dimension factor could count all $`2^{m-v+1}`$ cosets, even when the intended target uses one.

Let $`d=1/(32M)`$. By (17) and the union bound the probability any projected absolute error exceeds $d$ is at most the second term of (16), conditional on every good mask. Otherwise projecting the defining identities at the target gives simultaneously

```math
B_i\le B_i^2+d,\quad
B_h\le B_iB_l+d\ \text{at AND},\quad
B_h\le B_i+B_l+B_iB_l+d\ \text{at OR}.
```

Here projection can only decrease the norm of the terms on the right. The small-score argument in [the demand proof](demands.md) now applies to the approximations, using the actual failed gates on the column, including when the approximations are non-Boolean. This proves (16).

No row error was assumed small after restricting to every parity fiber. Uniform demand orthogonality makes a global row mean-square error usable at the price of the target count. For any fixed mask, if attention is further restricted to an event of conditional demand probability $`\theta\gt0`$, divide the error bound by at most $`\theta`$ by nonnegativity. In particular $j$ prescribed demand bits on a proper subset can cost $`2^j`$. One cannot charge only the probability of a failure under the original law and then condition on a particular rejection trace without this accounting.

## A scale gap on the original coefficients suffices

Let $`M_0=1+A`$. Take any actual Fourier truncations with at most $k$ retained coefficients per wire, keeping inputs, constants and output exact. Suppose every discarded coefficient has magnitude at most $u$. Then $`\|g_i-f_i\|_2^2\le Au`$ and $`\|g_i\|_\infty\le A`$. For any two wires, expanding one difference at a time gives

```math
\|g_i g_l-f_i f_l\|_2\le (A+1)\sqrt{Au}.
```

Comparing to the exact Boolean identities, both error types in (16) have norm at most $`(A+4)\sqrt{Au}`$. With $`N_*=P+2s+2`$ this gives

```math
p\le(1+N_* k)^4 e^{-\gamma v}
+1024N_* M_0^2(A+4)^2 A\,k u. \qquad (18)
```

For example, choose any fixed $`0\lt a\lt\gamma/4`$, $`b\gt a`$. The hypothesis of at most $`e^{av}`$ coefficients larger than $`e^{-bv}`$ in absolute value per wire suffices for the requested form with a positive exponent depending also on that choice. For large $v$ the threshold retains all required exact inputs. This permits a discarded absolute mass of one or more. The general inequality (16) permits different scales per wire and uses the actual algebra errors.

If $`\log(P+s+A+1)=o(v)`$ and $`\log(1/p)=o(v)`$, **every** such fixed pair $`a,b`$ must fail the hypothesis for all sufficiently large members. In particular for every fixed $`0\lt a\lt\gamma/4`$ and every fixed $`\delta\gt0`$, some wire has more than $`e^{av}`$ coefficients larger than $`e^{-(a+\delta)v}`$. At most $`A e^{(a-\delta)v}`$ of them can exceed $`e^{-(a-\delta)v}`$. Thus all these exponential scales must be occupied, possibly on different wires. Merely exhibiting a single dense spectrum cannot meet this necessary condition.

## Applying the criterion to the obstruction

In the [example with a transverse space](dense.md), zero out every approximation in the construction specific to $F$, the markers and selector ORs, the $H$ wires, the tuple terms, their aggregations and the aggregation across vertices. Retain the exact computation of the full-mask parity test $G$, its shared input bits, the ports and constants, and the final output. A gate computing $G$ OR a marker aggregation may use the row function one. All targets of positive support then satisfy the exact gate relation and are Boolean. The error price in (16) is zero. Initial star functions use a bounded number of frequencies and the two-state parity recurrence uses at most four per later wire. The bound is exponentially small up to a polynomial factor, although the unprojected method fails on a constant fraction of masks. Here one can also see the simplification directly since $G$ alone accepts all rows. The new bound allows **nonzero** errors when deletion would lose some rows.
