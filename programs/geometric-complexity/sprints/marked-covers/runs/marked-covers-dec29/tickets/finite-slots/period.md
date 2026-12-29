# Two six-strand families force the exact period

For $`r\ge2`$ the least positive multiple of $60$ that works universally for **abstract** $`H_1(-;\mathbb Z/r)`$ is

```math
P(r)=\frac{60r}{\gcd(r,30)}=2\,\mathrm{lcm}(30,r)
```

in half-twists. Require connected five-sheeted covers matched by the based top tuple on preferred $1/15$ fillings of knot plats. The same minimum works for equality of the relation submodule in fixed top coordinates. For entrywise equality of the [standard lifted matrices](upper.md#which-presentation) the least such multiple is

```math
P_{\mathrm{entry}}(r)=\frac{60r}{\gcd(r,15)}.
```

The two periods coincide at odd $r$. At even $r$ the second is twice the first. In each case the successful increments are exactly the multiples of the stated period. [The upper argument](upper.md) proves sufficiency, including for independent simultaneous changes. Here we prove necessity for a **single** change of the proposed size.

## A fixed tuple and two signs

Read from the top with adjacent caps, first port down and the right strand passing over the left at a positive index. As in [the earlier six-plat](../ring-period/obstruction.md) use the odd-port tuple $`(21435,42513,15432)`$ in one-line notation and inverse entries at the even ports. Let

```math
U=(-4,-3,-3),\qquad J=(-1,2,1,-3,4,3)^5.
```

Write $J(k)$ for $J$ with the **sixteenth** letter replaced by generator three of signed exponent $-1+60k$. For $`\sigma=\pm1`$ prepend a conjugate of four crossings to obtain the word

```math
U\,2^{4\sigma}\,U^{-1}\,J(k).
```

Powers on indices are signed repetitions, with the negative word inverse taken by reversing and negating. The sign stays fixed when changing $k$ to $k+s$. All exponents are literal. The input and output have $`39+\lvert60k-1\rvert`$ and $`39+\lvert60(k+s)-1\rvert`$ crossings respectively. The action uses three permutation indices or $21$ bits in the [witness encoding](../planted-orbit/applications.md).

Both prefixes have identity strand permutation. The original top names reach the bottom in order $`5,2,1,4,3,6`$. Travel is $`1,4,3,6,5,2`$, so these are knots. The writhe is $`10-4\sigma-60k`$. The two entering permutations at the prefixed generator two are $21435$ and $34125$, commuting distinct double transpositions. The prefix preserves the arc permutations. At $k=0$, the literal check also verifies all bottom products and the preferred longitude permutation $21435$. The $60$ dictionary extends this to every $k$. The generating edges $`a_1,a_3,y_1,y_3`$ connect the five sheets in a tree, with $a,y$ the first two cap generators. Thus all these are connected filled actions. The circle in the variable slot has permutation $42513$.

## Exact integral elementary divisors

Write $`C_m=\mathbb Z/m`$ for $m\ge1$. On these matched covers the integral groups are

```math
\begin{array}{c|l}
\sigma & H_1(-;\mathbb Z)\\[0pt]\hline
-1 & C_6\oplus C_{30\lvert122299k-2968\rvert}\\[0pt]
+1 & C_2\oplus C_{6\lvert50792-2073045k\rvert}.
\end{array}
```

Neither family has a free summand. The argument certifying these formulas follows below. The earlier [primary examples](../integral-slots/primary.md) distinguish whole primary subgroups. For finite coefficients we need the factor sizes at the point of truncation. In particular the constant $6$ in the first line matters.

Let $`p^e\mid r`$ be a full prime power in $r$. By the universal coefficient theorem the $p$-part after coefficient reduction replaces each $C_m$ by $`C_{\gcd(m,p^e)}`$. Suppose $`r\nmid30s`$. Choose $p$ with $`v_p(30s)\lt e`$. The slopes $122299$ and $-2073045$ are coprime. Use a line whose **inner** slope is a unit modulo $p$, writing the variable order as $`c\lvert f(k)\rvert`$ where $c$ is $30$ or $6$ and $f$ is affine. In particular $`v_p(cs)\le v_p(30s)\lt e`$. Choose $`0\le k\lt p^e`$ with $`f(k)\equiv0\pmod{p^e}`$. Then

```math
v_p(c f(k+s))=v_p(cs)\lt e\le v_p(c f(k)).
```

Thus one factor shrinks after reduction and the other is constant. The $p$-parts already have different orders. This proves failure even for abstract groups. It also bounds the required starting diagram by $O(r)$ crossings, with another $O(s)$ for the increment. For example $r=8$, $s=2$, $k=0$ in the negative family give binary parts $`C_2\oplus C_8`$ and $`C_2\oplus C_4`$.

For **entrywise** necessity, row one in its last retained column is $`-1+15k`$ in both matrices. Thus $`r\mid15s`$ is necessary, even before tree contraction since that column survives unchanged. The same conclusion holds for any common tree choice if one asks for all entries. A cycle supported on a tree is zero over any coefficient ring, so two distinct lifted rows cannot become identical by tree contraction. Dividing the two divisibility conditions by the respective greatest common divisors gives the stated minima.

## Certificate for all integer parameters

The [integer replay](certify.py) uses the [block walk](../integral-slots/walk.py), the [single-letter walk](../ring-period/witness.py), the [row dependencies](../integral-slots/primary.py) and [fraction-free determinant](../integral-slots/reflected.py) at `9b8e796d04fff4a70aee806d6f8d74b2f134db36`. Only the two signs and finitely many arithmetic identities are needed. Here is the reduction from arbitrary $k$.

1. Contract the four tree columns $1,3,6,8$ numbered from one, in generator and then sheet order. There are $20$ rows on $11$ columns, with the three bottom products and the preferred relation lifted in that order from all five starts. Every entry is **affine** in $k$. Indeed at the single varied slot the extra $30k$ full twists act by the powers in [the transport formula](upper.md#one-block-of-full-twists). The factors at $k=1$ return to each starting sheet, so their vectors scale by $k$. The old signed letter and every later word operation are linear on chains with known endpoint permutations. The changed writhe acts on the constant initial meridian. Thus the matrices at $k=0,1$ determine the full family.
2. Retain rows $`1,2,3,4,5,6,9,10,16,18,20`$ in this order. The nine signed sums `ZERO[0]` from the cited row dependencies still vanish for **both** prefixes. The replay checks them at $0,1$ and checks that each solves for one distinct omitted row with coefficient one, using only retained rows. Hence the square matrix $A(k)$ gives the full presentation over the integers.
3. The determinant has degree at most eleven. Direct evaluation at $0$ through $11$ verifies the signed identities
```math
\det A_-(k)=180(122299k-2968),\qquad
\det A_+(k)=12(50792-2073045k).
```
Neither expression vanishes at an integer. The gcd $D$ of the order-ten minors at any given $k$ divides both the determinant and its derivative at $k$, by cofactor expansion and differentiation in the entries. Their gcd is $180$ in the negative family and $12$ in the positive family.
4. The following small checks determine $D$. Minor labels specify a deleted row and column in the **square** matrix. The indicated values hold at every residue of $k$ modulo the displayed modulus, so they hold for all integers.

| Test | Negative family | Positive family |
|---|---:|---:|
| Rank modulo $2$ | 9 | 9 |
| Rank modulo $3$ | 9 | 10 |
| Rank modulo $5$ | 10 | 11 |
| Delete $(3,2)$ modulo $4$ | 2 | 2 |
| Delete $(2,8)$ modulo $9$ | 3 | unused |

The ranks tell precisely which candidate primes divide every order-ten minor. The two minor tests exclude squares of those primes. Hence $D=6,2$ respectively. Since $D$ is squarefree and the invariant factors divide their successors, the first nine are units and the tenth is $D$. The final factor is the absolute determinant divided by $D$. This proves both integral formulas. The separate Smith reductions at additional parameters are cross-checks only.

## Replay

Run from the root with Python 3.12 or later.

```sh
t=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets
d="$t/finite-slots"
rev=9b8e796d04fff4a70aee806d6f8d74b2f134db36
git diff --exit-code "$rev" -- "$t/integral-slots" "$t/ring-period" "$t/one-filling/filling.py" "$t/planted-orbit/transport.py" "$t/planted-orbit/trace_check.py"
PYTHONPATH="$t/integral-slots:$t/ring-period:$t/one-filling:$t/planted-orbit" python3 -B "$d/certify.py"
```

The determinant, rank and minor tests here use exact Python integers. The universal mathematical argument and its application to the oriented diagrams await independent review.
