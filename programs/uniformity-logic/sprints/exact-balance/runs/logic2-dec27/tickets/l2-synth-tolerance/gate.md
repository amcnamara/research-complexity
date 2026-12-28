# Separating two arbitrary marginals almost half the time

SYNTH · [Decision](../../../../../../OBLIGATIONS.md) · [Algebra](Gate.lean) · [Tests](gate.py)

## One finite calculation

Let two Boolean strings on the same finite space have relative Hamming distance $`1/16\le d\le1/2`$. Draw independent uniform coordinates with replacement, always reading the two bits at the **same** coordinate. For every integer $`k\ge3`$, one gate from the following list gives disagreement probability strictly greater than

```math
 \frac12-3(31/32)^k .
 \qquad (1)
```

Use all $`1\le m\le32^k`$. Take the OR of $m$ ANDs on disjoint groups of $k$ draws each, or the AND of $m$ ORs of that width. This is the [tribes construction and its dual](https://www.cs.cmu.edu/~odonnell/papers/monotone.pdf#page=13) with a choice of group count. Both versions use positive thresholds only. Disjointness refers to the draw indices. Repeated sampled positions are allowed.

**Orientation.** Sort the two one-densities as $`x\le y`$. We may complement both strings and interchange them in the *analysis*, since complementing inputs and output exchanges the two listed gates and preserves disagreement. Choose the smaller of $y$ and $`1-x`$ as the new larger density. Write $`x,y`$ for the ordered densities after this choice and $z$ for the joint one-density. Then

```math
 \frac1{32}\le y\le\frac34,\qquad
 y-z\ge\frac1{32},\qquad
 z\le\frac{31}{32}y .
 \qquad (2)
```

Indeed the original two candidate larger densities sum to at most $`1+d`$. In the chosen orientation $`y-z`$ is at least half of $`d=x+y-2z`$, and $`y\le1`$. No complemented leaf is ever evaluated by the table.

**Calibrate just the larger marginal.** Put $`u=x^k`$, $`v=y^k`$, $`t=z^k`$, $`e=(31/32)^k`$. These are the probabilities of a hit by the first AND, the second AND and both, followed by the error parameter. In particular $`v\le e`$, $`t\le ve`$, and $`0\lt v\lt 1/2`$. Choose the largest integer $m$ with $`(1-v)^m\ge1/2`$. This is a positive finite integer, and

```math
 mv\le1,\qquad m\le32^k,\qquad
 \frac12\le B=(1-v)^m\lt \frac12+v .
 \qquad (3)
```

For the first inequality use $`(1+mv)(1-v)^m\le1`$, by induction or Bernoulli's inequality for the reciprocal. For the last inequality one further group reduces the probability by $`Bv\le v`$. No procedure needs to know this choice of $m$.

Let $`A=(1-u)^m`$ be the other probability of no hit. The probability $C$ of no hit on either string obeys

```math
 C=(1-u-v+t)^m
 \le ((1-u)(1-v))^m+mt
 \le AB+e.
 \qquad (4)
```

The two bases being compared lie in $`[0,1]`$ and the first minus the second is at most $t$. Telescope their powers. The estimate uses the joint hit probability, with no independence assumed inside a pair. Since $`B\ge1/2`$ and $`A\le1`$,

```math
 \Pr[\text{different outputs}]
 =A+B-2C\ge1-B-2e\gt \tfrac12-3e .
```

This proves (1).

## Two adverse pairs

* For nested one-sets oriented as above, $`z=x`$ and $`y-x=d`$. A common hit can be as likely as a hit on the smaller side. The bound in (4) uses $`mt\le(z/y)^k`$ even in this case. If $`x=0`$ it reduces to the exact distance $`1-B`$.
* For two densities $`1/2`$ and distance $`1/16`$, $`z=15/32`$. The joint hit costs at most $`(15/16)^k`$ after multiplying by $m$. In contrast, one ordinary majority on a large odd number of independent draws has limiting disagreement $`\arccos(7/8)/\pi`$. Its two normalized sums converge by the bivariate central limit theorem to standard Gaussians of correlation $`1-2d=7/8`$. The axes have limiting mass zero, so [Sheppard's formula](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf#page=120) applies. This is a useful single-step check on the threshold proposal. The proof of (1) needs no normal approximation and no uniform central limit estimate.

[Gate.lean](Gate.lean) checks the orientation inequalities, reciprocal and median estimates, the power comparison and the final disagreement bound over rationals. The sampling interpretation and gate selection are by hand.

[gate.py](gate.py) directly tested the two wirings on 286,720 draw tuples with four addresses, including collisions. It then enclosed the powers by outward-rounded dyadic intervals on 8,672 combinations of joint counts and widths. Of these 576 have equal densities, 2,240 are nested and 4,208 use the dual. The lower bounds in millionths, minimized over the tested inputs at each width, were

| Width | Population sizes | Lowest certified millionths |
|---|---|---|
| 3 | 16, 32 | 122652 |
| 9 | 16, 32 | 263410 |
| 32 | 16 | 490384 |
| 256 | 16 | 499999 |

The first run with $`5k+128`$ fractional bits could not certify a median comparison. The recorded run uses $`10k+128`$ bits and checks both sides of every median, refusing an ambiguous interval. This precision is a test expense. The uniform algorithm lists every allowed gate, so it performs no numerical calibration.
