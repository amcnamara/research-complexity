# Integer patterns in a smooth window

This lemma applies **after** obtaining a common rounded value on each weight layer in a restriction. It does not assume symmetry of the unrounded function. Its error assumption is pointwise. An average of numbers all within $e$ of the same integer remains within $e$ of it.

## Statement

Fix $`0\le e\lt1/4`$. Take a positive integer $H$ with $`4e+1/(H+1)\lt1`$ and let $T$ be a positive common multiple of $`1,\ldots,H`$. For $`e=1/8+o(1)`$ one can use $`H=T=2`$ throughout, by using a fixed upper bound $`e\lt1/6`$ for all sufficiently large sizes.

Consider a sequence of real polynomials $p$ on intervals $I$ of consecutive integers containing zero. Suppose the distance from zero to each end tends to infinity and the supremum of $`|p'''|`$ on the real interval tends to zero. Let $z$ be integer valued with $`z(0)=0`$ and $`|z-p|\le e`$ on $I$. For sufficiently large sizes there are integers $`A,B`$ and $`C_0,\ldots,C_{T-1}`$ with

```math
 2Tz(w)=A w^2 + B w + C_{w\bmod T},
 \qquad C_0=0,\quad |C_i|\lt T,\quad (A,B)\ne (T,0).
 \qquad (1)
```

Moreover $`AT=z(T)+z(-T)`$ and $`B=z(T)-z(-T)`$. Thus a bound on just the two values at distance $T$ controls the coefficient list. The conclusion is uniform whenever the bounds on interval size and third derivative are uniform.

## Sliding across the window

Write $`u_i=p(i+1)-p(i)`$ and $`v_i=z(i+1)-z(i)`$. Then $`|u_i-v_i|\le 2e`$. Take any consecutive $`T+2`$ terms of these sequences, reindexing them from zero within the window. For $`\beta=u_1-u_0`$,

```math
 |u_{i+t}-u_i-t\beta|=o(1)\qquad (i\ge 0,\ 1\le t\le H,\ i+t\le T+1).
```

Indeed the second differences of $u$ are third differences of $p$ and bounded by the supremum of its third derivative by integration. Telescope at most $`O(T^2)`$ such errors.

Among $`0,\beta,\ldots,H\beta`$ modulo one, two consecutive points in circular order have distance at most $`1/(H+1)`$, including the case of coincident points. Hence for some $`1\le t\le H`$ there is an integer $b$ with $`|t\beta-b|\le1/(H+1)`$. For **every** available start in this same window,

```math
 |v_{i+t}-v_i-b|\le 4e+o(1)+1/(H+1)\lt1 .
```

Thus the increment in $v$ over $t$ steps is exactly $b$. Since $t$ divides $T$, sum those increments starting at zero and at one. This gives $`v_{T+1}-v_1=v_T-v_0`$. The local $t$ and $b$ may change with the window. Sliding the identity by one index shows $`v_{i+T}-v_i=A`$ for a single integer $A$ on the whole interval of definition.

It follows by taking first differences that $`z(i+T)-z(i)-Ai`$ is constant, say $U$. Put $`B=2U-AT`$. Subtraction of the two quadratics shows that $`2Tz(i)-Ai^2-Bi`$ has period $T$ wherever the two indices occur. Its value at zero vanishes. This proves the equality in (1) and the two formulas using $`z(\pm T)`$.

## Why the remainder is unique

Set $`L(w)=(A w^2+B w)/(2T)`$. We have $`z=L`$ on multiples of $T$. Take a large fixed multiple $D$ of $T$. For each $`0\le i\lt T`$, use quadratic interpolation at $`-D,0,D`$ to estimate $`p(i)`$. At $`x=i/D`$ the weights are $`x(x-1)/2,1-x^2,x(x+1)/2`$. Their absolute sum is $`1+x-x^2\le1+T/D`$. The interpolation error is bounded by $`O(D^3\sup |p'''|)=o(1)`$ for this choice of $D$. The same interpolation is exact on $L$. Therefore

```math
 |z(i)-L(i)|\le e+(1+T/D)e+o(1)\lt1/2,
```

choosing $D$ first so that $`(2+T/D)e\lt1/2`$. This is the required remainder bound. In particular, given $`A,B`$ and $w$ there is at most one possible value of $`z(w)`$. If $`A=T,B=0`$, evaluation at $`w=1`$ would place an integer strictly within $`1/2`$ of $`1/2`$, impossible. This includes $`T=1`$ by the identity on multiples of $T$.

## Tests and sources

[Pattern.lean](Pattern.lean) checks the passage from the uniform local affine estimate and the rounding errors to the sliding identity, using [Mathlib 4.19.0, Dirichlet approximation](https://github.com/leanprover-community/mathlib4/blob/v4.19.0/Mathlib/NumberTheory/DiophantineApproximation/Basic.lean#L132). It also verifies the one-step jump calculation, the remainder identity and exclusion of the pair $`(T,0)`$. The four printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. Telescoping the analytic errors, passing along whole intervals and bounding remainders by interpolation are hand proofs.

[pattern.py](pattern.py) checks rational examples, both local stride choices at the requested tolerance, nonconstant remainders at a larger tolerance, and the interpolation inequality. Run from the root with the built sibling Mathlib checkout.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-rounding
python3 -B "$ticket/pattern.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --threads=1 "../$ticket/Pattern.lean"
)
```

The earlier [symmetric rounding test](https://github.com/amcnamara/research-complexity/blob/8cdbbe99133ebc7d736d61f34342f3916386b4b8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-grid-slack/slack.md#a-stronger-test-if-the-rounding-is-symmetric) used a fixed six-unit difference below $`1/6`$ and the full interval from red to blue. Here a local interval gives a list and the argument permits every fixed $`e\lt1/4`$. The list alone gives no contradiction without a further transfer to blue. Priority and independent review remain open.
