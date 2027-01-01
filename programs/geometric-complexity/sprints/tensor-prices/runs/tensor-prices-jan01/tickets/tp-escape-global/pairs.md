# Polynomial collective cost on the original locally expensive input

ESCAPE · [slack](../../../../../../OBLIGATIONS.md). On the **exact earlier uniform layer**, with no changes of size, extra labels or divisibility hypotheses, a single collectively sound cover has $`O(k^4)`$ intervals and **just the constant square base**. This supersedes the cost in [the short-word test](profile.md#uniform-layer-with-and-without-divisibility) for this particular law. The earlier [local lower bound](../tp-escape-plane/limits.md) at `66f3a57a3075df36c7b4fb34349ea95e4537115b` on exactly this required input is $`\exp(\Omega(r^{1/3}\log r))`$. The [two-label ray](ray.md) additionally identifies the pair array uniquely up to scale on a different example. Here a quadratic lower estimate on the admitted pair entries suffices.

## Statement and costs

Take $`k=3r`$, $`l=\lfloor r^{2/3}\rfloor`$, $`N=2r+l`$. Fix $`r-l`$ core labels and put $E$ equal to the remaining $N$ labels. The prescribed law uses the core together with a uniform $l$-subset of $E$. Write

```math
                   p=l/N,\qquad b=p(l-1)/(N-1).
```

Its data singles equal $p$ and its distinct data pairs equal $b$. In particular $`p\to0`$, $`lp\to\infty`$ and $`b/p^2\to1`$. Every grid encoding of this pair ray is admitted, including zero. At any simultaneously feasible nonnegative grid input **all** word readings are nonnegative. The following arguments also work for any sequence of uniform layers satisfying those limits.

Use the tests at zero allowance, with independent moments for each. At a positive mass input divide readings by its mass, writing $u$ for singleton readings and $Y$ for pairs with diagonal $u$. All required moment witnesses below are specified in these units and then multiplied by the actual scaled mass to respect the original grid budgets and box. Zero uses zero moments.

Include the full interval with cap $r$ to cover all words. Use the [constant count tests](counts.md#an-identity-on-every-column) for $E$ and every core singleton. These use $`O(k^2)`$ systems and can use just the constant square and constant cap base. At any admitted input,

```math
       u(E)=l,\qquad Y\mathbf1_E=lu,\qquad
       u_i=1,\quad Y_{ij}=u_j\quad(i\text{ in the core}).
```

Any word selecting a core label has nonnegative loss. In mode $`(0,1)`$ that singleton cancels the mass and its incident pairs cancel the other subtractions. The three other modes follow by nonnegativity throughout. We only need selections inside $E$.

## Upper bounds on triples of singleton readings

Put $`d_0=\lfloor1/p\rfloor`$. For each triple $`T\subset E`$ use scalar cap-one tests with empty mandatory set on $T$ joined to every cyclic window of $`d_0-3`$ positions in $`E\setminus T`$, in any fixed order. These lengths are legal at large sizes. On the intended input the singleton sum is $`d_0 p\le1`$, so all these tests pass by taking the singleton demands exactly and higher moments zero. The constant moment is one in normalized units.

For an admitted array, averaging over rotations gives

```math
 u(T)+\frac{d_0-3}{N-3}(l-u(T))\le1,\qquad
 u(T)\le\frac{(N-3)-(d_0-3)l}{N-d_0}\le\frac{4l}{N-d_0} .
```

The last step uses $`d_0\ge1/p-1`$. As $`d_0/N\le1/l\to0`$, the final bound is at most $`4.05 p`$ eventually. Thus $`u_i+u_j\le4.05p`$ for every data pair. By averaging triples inside a set $`W\subseteq E`$ of size $`w\ge3`$,

```math
                             u(W)\le1.35 p w .                        \qquad (1)
```

There are at most $`N\binom N3`$ tests in this step.

## Lower bounds on every pair

Use each mandatory pair $`U=\{i,j\}\subset E`$. On the intended input, normalized mass allowance and each remaining data demand are respectively

```math
              F=1-2p+b,\qquad a=p-2b.
```

Both are strictly positive at large sizes. Put

```math
                 s=\lfloor l/2\rfloor,\qquad d=\lfloor sF/a\rfloor .
```

Here $`d/N\to1/2`$, so $`1\le d\le N-2`$. Use all cyclic windows of length $d$ on the remaining $`N-2`$ data labels as optional sets with cap $s$. The intended input passes with constant moment $F$, data singleton moments $a$ on the window and all other moments zero. Indeed $`da\le sF`$. The box holds since on a genuine input the actual scaled mass and word readings are at most one. This assignment uses only the constant square base. A square system checking genuine moments of order two would impose extra conditions.

On any admitted input write $`P=u_i+u_j`$, $`y=Y_{ij}`$. Summing the singleton demands on all remaining data labels gives exactly

```math
 (l-P)-((l-1)u_i-y)-((l-1)u_j-y)=l(1-P)+2y .
```

A negative individual demand causes no problem, since each singleton moment dominates its signed demand. Averaging the cap inequalities and writing $`x=d/(s(N-2))`$ gives

```math
 x\,[l(1-P)+2y]\le1-P+y,\qquad
                   y\ge\frac{lx-1}{1-2x}(1-P).                       \qquad (2)
```

The denominator is positive eventually because $`x\sim1/l`$. To check the rounding direction put $`x_* = F/(a(N-2))`$, so $`0\le x_*-x\lt1/(s(N-2))`$. At the intended input the unrounded equation is exact, by $`(N-2)a=l(1-2p)+2b`$. Consequently

```math
 \frac{lx_*-1}{1-2x_*}=\frac{b}{1-2p},\qquad
 \frac{lx_*-1}{1-2x_*}-\frac{lx-1}{1-2x}
    =\frac{(l-2)(x_*-x)}{(1-2x_*)(1-2x)}
    =O(1/N)=o(p^2).
```

This uses $`s\sim l/2`$ and $`Np^2=lp\to\infty`$. The coefficient in (2) is therefore $`(1+o(1))p^2`$. Since $`P\le4.05p`$ we get $`Y_{ij}\ge0.96p^2`$ simultaneously for every distinct data pair at all sufficiently large sizes. This takes at most $`N\binom N2`$ further systems.

## Collective sign

Selections of size at most two cost at least $`1-4.05p`$ in mode $`(0,1)`$ for large sizes. For $`w\ge3`$ put $`t=pw`$. By (1) and (2),

```math
 F_W\ge 1-1.35t+0.48(t^2-pt)
     \ge 1-1.36t+0.48t^2\gt0
```

eventually, since $`1.36^2\lt4\cdot0.48`$. For the finitely many smaller sizes use all words as mandatory sets with no optional labels. Such tests require a nonnegative constant moment bounded by each word's loss. They also need only the constant monomial.

The model charges one unit per interval and the largest expanded list. The above count is $`O(k^4)`$. Here the pair step recovers lower bounds through **integer caps on optional data after two mandatory hits**. The margin $`1/N=o(p^2)`$ is important. Similar tests need not give useful relative information when $`p\ll N^{-1/2}`$, or when the data count varies. The [earlier neighborhood argument](../tp-price-flags/neighborhood.md) also uses quadratic domination, with direct access to the input readings in its test. Here the only tests are the specified scalar interval systems. The design is one fixed cover for the designated profile. Listing all core choices can already multiply the cost by $`\binom{3r}{r-l}`$. These conclusions give no improved bound for the unrestricted joint price.
