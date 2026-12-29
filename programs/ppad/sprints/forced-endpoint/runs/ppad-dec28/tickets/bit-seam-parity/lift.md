# A binary polynomial in the actual signed indicators

Use the [Pascal rectangle](pascal.md) for $`X,Y\ge0`$, $`m=X+Y+1`$ and $`J=J(X,Y)`$. Suppose the available Boolean coordinates $`b_j`$ on an arbitrary domain give an **integer** statistic

```math
 D=c+\sum_j \sigma_j b_j,\qquad \sigma_j\in\{-1,1\}.
```

The offset $c$ is known. On inputs with $`-X\le D\le Y+1`$, there is a polynomial of degree at most $J$ over $`\mathbb F_2`$ in those very coordinates giving $`[D\gt0]`$. All other values are free. This costs no auxiliary variable, evaluation of an externally supplied count, division in the binary field or assumption that the number of nonzero indicators is constant.

## Lifting the binomial basis

For integer $z$ and nonnegative $i$, let $`C_i(z)`$ be the coefficient of $`u^i`$ in $`(1+u)^z`$ over the binary field as a formal power series. For $`z\ge0`$ it is $`\binom{z}{i}`$ modulo two, and for $`z\lt0`$ it is $`\binom{-z+i-1}{i}`$ modulo two. The latter follows by taking the product of $`-z`$ copies of $`1+u+u^2+\cdots`$, or directly by Pascal's rule. In particular $`C_0(z)=1`$.

For a Boolean coordinate $b$ and $`i\ge1`$, Pascal's rule gives

```math
 \begin{aligned}
 C_i(z+b)&=C_i(z)+bC_{i-1}(z),\\[0pt]
 C_i(z-b)&=C_i(z)+bC_{i-1}(z-1).
 \end{aligned}
```

For $`b=0`$ nothing changes. For $`b=1`$ the second identity uses the first at $`z-1`$, with subtraction equal to addition in the field. Induct on the list of observations, allowing an arbitrary integer shift, to express $`C_i(D+X)`$ in degree at most $i$. In the last term the degree allowance drops by one before multiplying by the coordinate. This is why opposite signs can be handled even though the argument $D$ must be kept over the integers.

## Exact extension on an interval

At integer $`0\le z\le m`$, the threshold $`[z\gt X]`$ is given over the binary field by

```math
 \sum_{i=1}^{m}\binom{i-1}{X} C_i(z).
```

Indeed, in the multilinear expansion on the $m$-vote cube, all monomials of size $i$ have the [same coefficient](pascal.md#from-one-face-to-a-symmetric-signed-test), reduced modulo two. At a word of weight $z$ exactly $`\binom{z}{i}`$ such monomials equal one. Any surviving coefficient gives a live cell $`(X,i-1-X)`$, so $`i\le J`$. Substituting $`z=D+X`$ gives the claimed polynomial. The argument only requires the interval bound on the promised inputs. The formula still defines a polynomial where the interval bound fails.

This does more than observing cancellation in the top coefficient. For example with $`n=4`$ positive faces allowed, the unobserved right sum ranges from $`-3`$ to $4$. Its threshold equals $`C_4(D+3)`$. Knowing only $`D\bmod 2`$ would conflate zero and two. The binomial polynomial recovers the higher bit using the individual indicators.

Over the reals the same binomial expansion has the alternating signs in the coefficient formula, or one can interpolate directly on the $`m+1`$ consecutive integers. This gives degree at most $m$ after substitution. On any common observation transcript supporting a complete vote cube of width $m$ with $`D=|v|-X`$ and all coordinates constants or literals in single votes, **both** upper bounds are tight by pullback. No polynomial on another transcript can change that test.

## What Lean checks

[Lift.lean](Lift.lean) is an independent file in the pinned Mathlib environment. Its polynomial predicate `Poly` allows constants, linear combinations, multiplication by a coordinate and enlargement of the degree budget. Every multilinear polynomial can be built by adding its monomials this way. Repetition can only reduce the degree after multilinearization on Boolean inputs.

* `thresholdCoeff` and `interpolate` prove the binary coefficient and Newton interpolation identities via forward differences.
* `binomial` and `lift` produce a polynomial in the named coordinates for every signed sum, assuming the indicated bound on odd entries of the rectangle. In `lift` the integer shift $X$ is already included in the score.
* `lowerBound` accepts any map from subsets of a finite vote set to inputs, with exact answers on that cube. Each indicator must be unchanged when adding any bit outside a set of size at most one. A polynomial of degree below the number of votes then sums to zero on the cube, even with input-dependent coordinates meeting this hypothesis. The theorem uses a nonzero top coefficient. At the binary degree $J$, freeze all votes outside a chosen $J$-set to zero and use the first oddness assertion in [Cells.lean](Cells.lean).

The five printed declarations use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The geometric hypotheses, contributions of supplied faces and comparison to real degree are applied by hand.
