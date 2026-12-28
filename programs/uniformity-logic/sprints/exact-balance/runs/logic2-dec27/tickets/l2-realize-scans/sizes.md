# Two scales of the fixed universal clock

Use the [select-or-skip layout](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans) with its fixed timer exponent $`d=6+C_0`$, $`C_0\ge1`$. Write
```math
 S(q)=2q+4+(q+2)^d
```
for the scheduled side at guess $q$, and $`s=S(j)`$ for the side under test. We first choose a shorter accepted schedule, then build the **unchanged digit fields** for two ways of joining the rows. There is no assumption here that the word at $j$ is accepted.

## Shorter schedule with a prescribed near return

Fix any positive integer $B$. For **every sufficiently large** $j$ there is a guess $g$ satisfying all of
```math
 \begin{aligned}
 &j/16\lt g\lt j/2,\qquad g\equiv j\pmod B,\qquad
 t=S(g),\quad H=s-t,\quad s/16^d\le t\le s/2,\\[0pt]
 &\left\|H\log_6 2\right\|_{\mathbb R/\mathbb Z}\lt 1/1000,
 \qquad \text{the scan at }g\text{ accepts}.
 \end{aligned}
```
Thus $H$ is a multiple of $B$. Below, $B$ can be the factorial of the number of physical control states.

Use the [actual binary grammar](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language), with $`f(u)=1^{|u|}0u`$. Take the fixed inner table $e$ with one state, one tape, three symbols and zero rows. It accepts initially. Use numerals
```math
 1f(e)f(x)
```
with arbitrary $`a`$-bit data $x$ and empty unary suffix. The inner deadline is one, and initial acceptance is tested. For each $a$ these numerals give a consecutive interval of $`2^a`$ integers. Choose $a$ to make their bit length two or three less than that of $j$. This is possible for large $j$ since the lengths form an arithmetic progression with step two. The interval is contained in $`(j/16,j/2)`$, and $a$ tends to infinity. The size estimates now follow from monotonicity, $`g+2\gt(j+2)/16`$ and the fixed degree $`d\ge2`$. In particular $`S(j/2)/S(j)\to2^{-d}\lt1/2`$.

Keep just the terms of this interval congruent to $j$ modulo $B$. Write them as $`g_0+Bz`$ for consecutive $`z=0,\ldots,N-1`$, where $N$ still tends to infinity. Put $`\theta=\log_6 2`$, irrational by unique factorization. The polynomial
```math
 \big(S(j)-S(g_0+Bz)\big)\theta
```
in $z$ has fixed irrational leading coefficient $`-B^d\theta`$. Its remaining coefficients may depend on the interval.

For clarity, the uniformity needed here follows by ordinary Weyl differencing. For any nonzero integer $l$, the mean of $`\exp(2\pi i l P(z))`$ tends to zero uniformly over lower coefficients of polynomials $P$ with this fixed degree and leading coefficient. For degree one sum a geometric progression. For the induction step replace the sequence by its average over shifts $`0,\ldots,D-1`$, changing the mean by at most $`2D/N`$. Bound the squared modulus of the new mean by the mean squared modulus. In the expansion the diagonal gives $`1/D`$. Each off-diagonal term tends uniformly to zero by induction, since differencing at distinct fixed shifts lowers degree by one with fixed irrational leading coefficient. Take the limit superior at fixed $D$, then let $D$ grow.

For a direct hitting test use the nonnegative polynomial
```math
 K_u(x)=\frac1u\left|\sum_{l=0}^{u-1}\exp(2\pi i l x)\right|^2 .
```
Its mean tends uniformly to one for fixed $u$. At circle distance at least $`1/1000`$ from zero its value is at most $`1/(u\sin^2(\pi/1000))`$ by the geometric series. Choose $u$ making this less than one half. This proves the required hit, even though the lower coefficients move. Compare [Tao, 254B Notes 1, Proposition 1 and Corollary 6](https://terrytao.wordpress.com/2010/03/28/254b-notes-1-equidistribution-of-polynomial-sequences-in-torii/) for the classical criteria. The derivation uses no conjecture about the binary digits of a logarithm.

## Legal fields periodic in height on a finite width

The [local digit rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#no-unmarked-finite-orbit) requires the row multiplier to be $`(p,q)=(2,1)`$ or $`(1,3)`$, digits between one and six, and carries in $`\{-1,0,1,2\}`$. Across an uncut horizontal step the right carry is the next left carry. Across an uncut vertical step the upper digit times $p$ minus the next digit times $q$ equals right carry minus left carry.

Take $r$ nearest to $`H\theta`$. At every integer height $y$ set
```math
 z_y=\{yr/H\},\qquad \alpha_y=6^{z_y},\qquad
 \varepsilon=(r/H-\theta)\log 6 .
```
For large enough $H$ we have $`0\lt r/H\lt1`$. Choose doubling when $`z_y+r/H\lt1`$ and division otherwise. With these actual multiplier pairs,
```math
 q_y\alpha_{y+1}=p_y\alpha_y e^{\varepsilon}.
```
The slopes belong to $`[1,6)`$. All these data repeat after $H$ steps. For $`0\le i\le s`$ use
```math
 F_{y,i}=\lfloor i\alpha_y\rfloor,\qquad
 C_{y,i}=p_y F_{y,i}-q_y F_{y+1,i} .
```
The error $`e_{y,i}=i(p_y\alpha_y-q_y\alpha_{y+1})`$ has one weak sign over the whole strip. Its absolute value is less than one. Indeed $`|\varepsilon|\lt2/(1000H)`$, $`|e^\varepsilon-1|\le2|\varepsilon|`$ for this small error, $`p_y\alpha_y\le12`$ and $`s\le2H`$.

Floor errors give $`-p_y+e_{y,i}\lt C_{y,i}\lt q_y+e_{y,i}`$. Shift **both** carries on a row by the same integer as follows. In the zero-error case either convention works.

| Error | Pair | Possible raw values | Shift |
|---|---|---|---|
| Nonpositive | $`(2,1)`$ | $`-2,-1,0`$ | $1$ |
| Nonpositive | $`(1,3)`$ | $`-1,0,1,2`$ | $0$ |
| Nonnegative | $`(2,1)`$ | $`-1,0,1`$ | $0$ |
| Nonnegative | $`(1,3)`$ | $`0,1,2,3`$ | $-1$ |

With shift $`b_y`$ the digit and carries at column $`0\le i\lt s`$ are
```math
 D_{y,i}=F_{y,i+1}-F_{y,i},\qquad
 A_{y,i}=C_{y,i}+b_y,\qquad B_{y,i}=C_{y,i+1}+b_y .
```
Digits and carries are in range, the horizontal matches are exact and taking differences proves the required vertical equation with **no** approximation. The rule checks only the finite tables. It does not require the particular real slopes from the original existence proof.

This gives period $H$ on the entire width $s$, with an actual cut entering column zero. We use the edges from $y$ to $`y+1`$ and, when the rows are rearranged, to other rows congruent to $`y+1`$ modulo $H$. No multiplier equation is imposed across the cut entering row zero. This construction would not give a cut-free horizontal period, in accord with [horizontal propagation](strip.md).
