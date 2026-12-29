# A necessary system on source labels alone

The obstruction here uses pointwise Booleanity **before** taking any mean. It converts a putative completion of real degree $d$ into explicit quadratic equations on every $`2d`$-subset of one source pool. It also produces actual bits over large prime fields, even when the original coefficients are arbitrary reals.

## Realizing all signed tests

Let $`n=\lfloor m/2\rfloor`$. Split the $`n-1`$ nonzero source positions of the [sorted matching](https://github.com/amcnamara/research-complexity/blob/d9e8c96b346244a2c02eeb9e41f99de25ce0ff90/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-degree/matching.md) into an initial blue segment and a final red segment. If $c$ is the first red position, wire the predecessor colour to the address output $`D_c`$, copied directly from its named input or constant. Every surviving tail of selected prefix length $a$ has colour $`[a\ge c]`$. The fixed-address and guard tests are unchanged, and zero stays blue. In particular we can independently choose **any** set of source names and **any** set of one more sink from either uniform-colour sink pool. No auxiliary vertex or matching partner enters a source name.

Write $z$ for the source indicators, $`t=\sum_i z_i`$, and $`P(z)=F(z,0)`$ for the given polynomial evaluated with all sink indicators zero. All equalities of functions below are on the ordinary source cube, with multilinear reduction. For $`n\ge 2d+1`$ we must have

```math
\begin{aligned}
P^2-P&=(t+1)H,\qquad &&\deg H\le2d-1,\\[0pt]
P|_{\rm blue}&=(t+1)U,\qquad &&\deg U\le d-1,\\[0pt]
P|_{\rm red}-1&=(t+1)V,\qquad &&\deg V\le d-1.
\end{aligned} \qquad (1)
```

Here restriction to a colour sets all positions of the other colour to zero. Average $`F^2-F`$ over all $`t+1`$ sinks in one of the pools. This is identically zero. Any term involving $`j\ge1`$ sink names acquires the inclusion probability $`\binom{t+1}j/\binom nj`$, a polynomial with factor $`t+1`$. This yields the first line. On either pure source bank choose the corresponding sink colour and average $F$ minus the forced bit in exactly the same way. The degree of each quotient matters, since $`t+1`$ never actually vanishes.

## The equations

For a set $S$ of size $s$, define $`\lambda_S`$ on monomials $`z_A=\prod_{i\in A}z_i`$ to give zero unless $`A\subseteq S`$, and otherwise to give

```math
\lambda_S(z_A)=\frac{(-1)^{|A|}}{\binom{s}{|A|}}.
```

Equivalently set all variables outside $S$ to zero, take the uniform mean at each integer weight, and evaluate the interpolant at $`-1`$. In particular $`\lambda_S((t+1)Q)=0`$ for degree $`\deg Q\lt s`$. For $`|A|\lt s`$ the monomial check uses $`(t+1)z_A=(|A|+1)z_A+\sum_{i\notin A}z_{A\cup\{i\}}`$.

Let $`b_A=\lambda_A(P)`$ on sets of size $d$. Thus $`b_A=0`$ on blue sets and $`b_A=1`$ on red sets. In calculations up to degree $d$ modulo products of $`t+1`$ with functions of degree below $d$, we may replace $P$ by

```math
B=(-1)^d\sum_{|A|=d} b_A z_A.
```

Indeed a monomial on $a$ names with $`a\lt d`$ equals $`-1/(a+1)`$ times the sum over one-name extensions modulo the allowed products. Iteration gives $`(-1)^{d-a}/\binom da`$ on every superset of size $d$. This proves the displayed replacement directly. Equivalently the normal form is unique, since every $`\lambda_A`$ on a set of size $d$ kills the allowed products and reads one coefficient up to sign.

We can still use the replacement in $`P^2-P`$ at degree $`2d`$ by factoring the difference. Consequently for **every** set $T$ of size $`2d`$ we have

```math
\boxed{
\sum_{\substack{A,C\subseteq T\\ |A|=|C|=d}}
\frac{(-1)^{|A\cap C|} b_A b_C}{\binom{2d}{|A\cap C|}}
=
\frac{1}{\binom{2d}d}\sum_{\substack{A\subseteq T\\ |A|=d}}b_A .
} \qquad (2)
```

The sum on the left uses ordered pairs. This is exactly $`\lambda_T(B^2)=\lambda_T(B)`$. Conversely, for this homogeneous $B$, equation (2) everywhere says that the normal form of $`B^2-B`$ at degree $`2d`$ is zero. The two pure values give the last two identities of (1) in their normal forms. Thus (2) with pure values is equivalent to this **source-only necessary test** when each bank has at least $d$ positions. It does not assert that any solution of the equations lifts to a completion on actual graphs.

## A Boolean consequence modulo primes

Fix an odd prime $`2d+1\lt p\le n`$. There is a polynomial $G$ of degree at most $d$ representing the same normal form as $P$ whose coefficients are rational with denominators prime to $p$. Take the formal sink average of $F$ using just $`d+1`$ sink names. For every source set of size at most $d$ this average uses only actual Boolean answers. Its denominator divides the number of choices of the sink set, which divides $`(d+1)!`$. Inclusion-exclusion on these small inputs gives the coefficient claim. Also $`G-P`$ is $`t+1`$ times a polynomial of degree at most $`d-1`$, by the same monomial calculation as above. This construction of $G$ works simultaneously for all the indicated primes.

Now for any source set $S$ of size $`p-1`$ and every monomial of degree at most $`2d`$, $`\lambda_S`$ reduces modulo $p$ to evaluation at $S$, since $`\binom{p-1}j\equiv(-1)^j\pmod p`$. Apply $`\lambda_S`$ first over the reals to $`G^2-G`$. It vanishes by (1) and the replacement. Reducing the resulting rational equality gives

```math
G(S)\bmod p\ \in\ \{0,1\}.
```

These bits are zero and one on the respective pure sets. They equal the field reductions of $`\lambda_S(P)`$, which can also be read as the mean of the $`b_A`$ over the subsets of $S$ of size $d$. The field assertion does not say a real average is itself Boolean. For instance a single indicator gives $`-1/(p-1)`$ under $`\lambda_S`$ when its name belongs to $S$, reducing to one. This is a control for the idempotence calculation alone.

## An asymmetric check at degree two

Take at least five names of each colour and use the equations with $d=2$. Fix a red name and let $`u,v,w`$ be its three mixed coefficients with any three distinct blue names. The three blue pairs give zero, so (2) reads

```math
u^2+v^2+w^2-u-v-w-3(uv+uw+vw)=0.
```

If two entries in this red row differ, subtract the tests with these two alternatives and any common pair of other entries. The sum of the common pair must be fixed. There are at least three remaining positions, so their entries all coincide. At most one exception is possible, since applying the same argument to an exception and an ordinary entry would leave another exception alongside two ordinary entries. Thus in every row all but at most one entry take a common value. Substitution of three equal values gives zero or $`-1/2`$.

Apply the same argument to $`1-P`$ with the colours interchanged. Its coefficients in the mean convention are $`1-b_A`$. In each blue column all but at most one of the original entries take a common value in $`\{1,3/2\}`$. With at least five rows and columns, some entry is ordinary in both directions, which is impossible. This excludes degree at most two for $`n\ge11`$ by this method alone. The earlier square-root lower bound already excludes it for $`n\ge9`$. This is a test of the equations on unrestricted labels.

## Where label dependence is still needed

If a whole blue block of at least $`2d`$ positions were exchangeable in $P$ and the red bank had at least $`4d+1`$ positions, (1) would be impossible. Restrict to this block and the red bank. Average the block at formal size $`-1`$ minus the red weight. On symmetric polynomials this substitution respects products through total degree $`2d`$. In fact their values are polynomials in the block weight, and there are at least $`2d+1`$ feasible interpolation points for each fixed red input. By the first line of (1) the substituted polynomial on the red cube is Boolean. At the empty red input its value is zero by the second line. Its deficit from one has the factor red weight plus one with quotient degree at most $`d-1`$, by the last line and the averaging factors. The [power-of-two argument](axes.md) makes that deficit zero everywhere, a contradiction. The colours can be exchanged using $`1-P`$.

Thus even coefficients of terms with no sinks, evaluated on assignments outside the actual domain, must evade a large symmetry block. The unresolved issue in (2) is the possibility of arbitrary position-dependent mixed coefficients.
