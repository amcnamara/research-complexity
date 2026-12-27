# One spare unit at the quarter cutoff

Take $b$ successful first points among $`n\ge1`$ vertices. The disagreement test in this ticket is

```math
 8b(n-b)\ge n^2.
```

Equivalently $`(4-2\sqrt2)b\le n\le(4+2\sqrt2)b`$. In particular the lower boundary for $`b/n`$ is irrational. For example, replicating a constant group with an enabled fraction strictly inside the interval gives linearly growing room for missed tests. The [previous padded construction](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/result.md#two-ways-to-recover-this-count) can actually pass with only column checks succeeding. Rounding the quotient of a count cannot distinguish zero from a positive remainder if only an existence bit is supplied.

## Exact numerical test

Use nonnegative integer populations $`x,y`$ and a fixed integer $`M\ge1`$. Put

```math
 X=x+M,\qquad Y=y+M,\qquad
 U=M^2+M(x+y)+z,\qquad 0\le z\le xy .
```

In the [graph construction](layout.md) there are $`x,y`$ certified groups and $z$ certified pairs. The integer $`e\ge0`$ counts all excess vertices after reserving the necessary positions. The accounting required of every parsed graph is

```math
 n=4(X^2+2Y^2+4U)-1+e,\qquad b=4U.
```

In particular $`n\gt 4b`$, so the reflected boundary cannot contribute separately. The exact identity is

```math
 n-(4+2\sqrt2)b
 =4(X-\sqrt2 Y)^2+8\sqrt2(xy-z)+e-1 .
```

A single missing pair exceeds the allowance of one. Even a **single** excess point makes this expression positive because $`X^2\ne2Y^2`$ for positive integers. Consequently the test passes exactly when

```math
 e=0,\qquad z=xy,\qquad |X-\sqrt2Y|\lt 1/2.
```

There is no tie at a half integer. A rational comparison for the last condition is $`X^2-X\lt 2Y^2\le X^2+X`$. In particular **every** positive $Y$ admits precisely one $X$, the nearest integer to $`\sqrt2Y`$. It lies between $Y$ and $2Y$, so $`y\ge1`$ gives $`x\ge1`$. The input $y$ is free to be the exact size of a source model.

### Spacing and the one-point error

Two notions of gap matter. A construction asking for $`|X-\sqrt2Y|\lt 1/Y`$ would have unbounded gaps between eligible $Y$. There are infinitely many such pairs, starting with $`(1,1)`$ and replacing $`(X,Y)`$ by $`(X+2Y,X+Y)`$, which negates $`X^2-2Y^2`$. If arbitrarily large qualifying $Y$ had a qualifying successor within a fixed number of steps, some fixed positive step $j$ would recur with $`\sqrt2 j`$ arbitrarily close to integers. That is impossible. Our tolerance is fixed at half a unit. On those same near-equalities, adding one point gives exactly

```math
 (n+1)^2-8b(n+1-b)=16(X^2-2Y^2)^2=16.
```

Thus finite-precision comparisons on normalized probabilities could obscure a real failure.

The actual graph size function, with $X$ chosen as above, is

```math
 N(y)=4(X^2+4XY+2Y^2)-1.
```

It is strictly increasing, quadratic in $`y+M`$ and computable by scanning integers with the displayed square test. Consecutive $X$ values increase by one or two. The gaps between **graph sizes** do grow without bound, already from the $`8Y^2`$ term. No intervening size can satisfy the accounting. An inclusive horizon is translated using the forward map or by taking the last image below or equal to it. One must test image membership separately for an exact-size query.

## Other fixed rational thresholds

The same argument works for any fixed rational $`0\lt\lambda\lt1/2`$, with a sentence depending on the comparison. Use positive integers $`h,c,d`$ with $`c\gt2h`$, $`h/c=\lambda`$ and $`c^2-4d=2ch`$. For $`\lambda=a/q`$ take $`h=2a`$, $`c=2q`$, $`d=q(q-2a)`$. For the quarter case use the smaller $`h=1,c=4,d=2`$.

Use $`\sigma=0`$ for a weak comparison with square $d$ and $`\sigma=1`$ otherwise. Keep $`X,Y,U`$ as above, and take

```math
 n=4(X^2+dY^2+cU)-\sigma+e,\qquad b=4hU .
```

As $`n\gt cb/h`$, the relevant upper endpoint of the probability test is $`n\le(c+2\sqrt d)b/h`$, strict for the strict test. The two roots $`(c\pm2\sqrt d)/h`$ for $`n/b`$ follow by expanding $`hn^2-2cb(n-b)`$ using $`c^2-4d=2ch`$. Subtraction now gives

```math
 n-(c+2\sqrt d)b/h
 =4(X-\sqrt dY)^2+8\sqrt d(xy-z)+e-\sigma.
```

Again a missing pair fails. When $`\sigma=1`$, an excess point also fails, either by irrationality or strictness. With $`\sigma=0`$ equality is necessary, hence $`e=0`$ and $`X=\sqrt dY`$. This handles a genuine exception. At $`4/9`$ with $`d=9`$ a weak comparison using the minus-one size would still pass with one excess point when $`X=3Y`$. For the corrected conventions all cases select the unique nearest integer to $`\sqrt dY`$ and require zero excess and all pairs. Use $`X^2-X\lt dY^2\le X^2+X`$. The corresponding size $`N(y)=4(X^2+cXY+dY^2)-\sigma`$ remains strictly increasing and quadratic for fixed constants.

## Checks

[Quarter.lean](Quarter.lean) proves the quarter test over natural numbers. `audit` assumes the displayed accounting with $`0\le U\le XY`$ and $`Y\gt0`$, and gives the exact equivalence with zero excess, $`U=XY`$ and the integer interval. `noTie` uses infinite descent. `existsNear` and `uniqueNear` prove existence within $`[Y,2Y]`$ and uniqueness. This does not formalize the graph premises or the general rational extension.

[arithmetic.py](arithmetic.py) compares the original probability test to the predicted acceptance criterion using integer operations, including missing pairs, large and unit excess, both comparisons, square exceptions and the spacing controls. [Verification details](evidence.md).
