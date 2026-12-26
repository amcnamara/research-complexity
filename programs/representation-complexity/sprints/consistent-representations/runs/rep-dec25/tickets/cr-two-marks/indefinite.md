# Two-count quadratics with either sign of curvature

DEPEND · `cr-two-marks`. Hand proof extending [the convex argument](counts.md) at `332d02e3e0857b3c96ee097344009e6690e6cab2`.

Let $`i,j`$ be counts on independent fair sign blocks of lengths $r,s$, where $`\alpha n\le r,s\le n`$ for fixed $`\alpha\gt0`$. Write $w$ for their product binomial mass. For one prescribed class $E$ of the two count parities and **any** real bivariate quadratic $p$, set $`S=\{z:p(z)\gt0\}`$. We show

```math
 w(S\cap E)\le 1.1\,w(S\setminus E)+O_\alpha(1/n). \qquad (4)
```

Consequently the list price at whole-word TV $`1/100`$ is $`\Theta_\alpha(n)`$ whenever each label admits a restriction as follows. Retain some $r,s$ spins from the two blocks as above and fix all others. For every fixing, the score on the retained spins must be a quadratic in their two counts, allowing arbitrary spin flips before taking the counts. The subsets may depend on the label, the signs on the fixing. In particular a fully dense count interaction of either sign and arbitrary strength is allowed. The original conclusion for unrestricted quadratics would need a further argument.

Indeed, use the test with value one on the original even-even event and $`-1.1`$ elsewhere. Under every fixing this just prescribes the corresponding two parities. Average (4) over the fair reference and apply the [one-sided clipping proof](counts.md#an-imbalance-test). The margin on the left becomes

```math
 (9-1.1\cdot7)/16-2.2/100\gt0.
```

The density cap remains $`9/4`$. This needs only one error bound for the list. The two-count construction supplies the upper bound.

## Shortest direction of positive curvature

Write $Q$ for the homogeneous degree-two part of $p$. Let $L$ be the shortest infinity norm of an integer vector $h$ with $`Q(h)\gt0`$, or infinity if none exists. In the finite case fix a minimizing vector. It is primitive, in particular nonzero modulo two.

Partition the integer count domain into boxes by consecutive intervals of $L$ integers on each axis, truncating the final intervals. Use one box if $L$ is infinite. Within any box, the difference of two points has nonpositive $Q$. On the segment between them $p$ is concave. Therefore in any subrectangle of a box the number of points of $`S\cap E`$ exceeds the number of points of $`S\setminus E`$ by at most one. Apply the [lexicographic segment proof](counts.md#convex-superlevel-sets-in-the-two-counts) to the accepted points of prescribed parity. Integrate binomial superlevel rectangles inside the box $B$ to obtain

```math
 w(B\cap S\cap E)\le w(B\cap(S\setminus E))+\max_{z\in B}w(z). \qquad (5)
```

For short $h$ there is a second way to pay for a point $z$ of $`S\cap E`$. Send it to $`z+h`$ if $`\nabla p(z)\cdot h\ge0`$, otherwise to $`z-h`$. Both the chosen sign of the linear increment and the strictly positive quadratic increment ensure acceptance. The image is outside $E$. The map on these points is injective, since a collision would require a nonnegative derivative at $z$ and a negative derivative at $`z+2h`$, whereas the derivative increases by $`4Q(h)`$. We use this rule only where the translated point is in the count domain.

## Controlling the binomial weights

Let $`d(z)=\lVert z-(r/2,s/2)\rVert_\infty`$ and fix $`a=\alpha/10^4`$. We use

```math
 w(z)\le \frac{C_\alpha}{n}\exp(-c\,d(z)^2/n).
```

This follows from the central binomial bound and the ratio of consecutive binomial masses. For example, starting at the upper mode $`j_0=\lceil r/2\rceil`$, step $`t\ge1`$ has ratio $`(r-j_0-t+1)/(j_0+t)\le \exp(-(2t-1)/r)`$. Reflect for the other tail.

If $`L\ge a\sqrt n`$, the sum of all box peaks in (5) is $`O_\alpha(1/n)`$. In detail the number of boxes with minimum distance at most $`(k+1)\sqrt n`$ is at most $`C(1+(k+1)\sqrt n/L)^2`$. Sum in shells $`k\sqrt n\le\min_B d\lt(k+1)\sqrt n`$ for integers $`k\ge0`$, with the peak bound above. This proves (4) in this case.

Suppose now $`L\lt a\sqrt n`$. Set $`R=a n/L`$ and $`\beta(z)=\min(1,\max(0,2-d(z)/R))`$. Use the injective rule for a fraction $`\beta(z)`$ of the charge at $z$. Within each box apply (5) with multiplier $`1-\min_B\beta`$ for the remainder. The oscillation of $`\beta`$ in a box or over one translation is at most $`L/R\lt a`$.

Any translation used starts within $`2R`$ and ends within $`3R`$ of the center, hence stays inside the domain since $`3R\le3a n`$. At each unit coordinate step, the ratio of the old to new mass is at most $`(m/2+3R+1)/(m/2-3R)`$ in a block of size $m$. Here $`R\gt\sqrt n`$, and $`m\ge\alpha n`$. The log ratio over at most $`2L`$ steps is at most $`40LR/(\alpha n)=40a/\alpha`$, so the mass ratio is below $`1.02`$. Consequently a receiving point $y$ outside $E$ pays at most

```math
 \big[1.02(\beta(y)+a)+1-\beta(y)+a\big]w(y)\le 1.1w(y).
```

Only boxes with $`\min_B d\ge R-L`$ can incur a peak charge, as every other box has $`\beta=1`$ throughout. For $`u=\sqrt n/L\gt1/a`$ the shell sum for these boxes is bounded by

```math
 \frac{C_\alpha}{n}\sum_{k\ge0:\ k+1\ge au-1/u}
 (1+(k+1)u)^2 e^{-ck^2}=O_\alpha(1/n).
```

Indeed on the indicated range $`u\le(k+2)/a`$. This proves (4). The argument never conditions the target error on a count window, which is important when the spin flips differ across labels.
