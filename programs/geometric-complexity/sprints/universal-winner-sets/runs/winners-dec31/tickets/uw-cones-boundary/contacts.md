# Let the crossing change on every entry

**Unrestricted necessity with fresh preimages.** Use the prices and two uniform layers in [the numerical test](blocks.md#1-from-projected-edges-to-signed-tables). At **each** tested pair $`(A,X)`$ take a projected crossing of direction $`b_X`$, with arbitrary positive-rise subsegment and arbitrary lifted endpoints. On singleton hits use a crossing in $`H^{z_A}`$, always available by [(3)](boundary.md#1-exact-recovery). There is no joint choice requirement across pairs. Even the optimal dual for $`z_A`$ may change with $X$.

Form the normalized weighted differences of (10). Sum them into $B$ signed entries per pair, allowing an arbitrary regrouping at each pair. The sum on disjoint pairs remains one, and on singleton hits **every** entry is zero by complementary slackness. Thus some entry exceeds $`1/(2B)`$ on each disjoint pair. For $`B\le d^C`$ and $`\ell=\lceil\sqrt{d\ln d}\rceil`$, at least one of the resulting tables has ordinary real rank

```math
                             \Omega_C(\sqrt{d/\ln d}).                  \qquad (20)
```

This holds even for singleton blocks, so it applies directly to an individual physical row if $b$ is polynomial. It is a necessary dependence on the two inputs **together**. It gives no requirement that rows be different at different prices.

## A robust version

Let $`E_j`$ be any proposed events of the form $`[T_j(A,X)\gt\tau_j]`$, with $`\tau_j\gt0`$ and all $`T_j`$ of rank at most $s$. Allow wrong predictions. Write $`P=\mu_0(\bigcup_j E_j)`$ and $`Q=\sum_j\mu_1(E_j)`$. In particular the errors on the singleton layer count with multiplicity. The threshold step **before integration** in [Section 2](blocks.md#2-a-threshold-bound-for-signed-matrices) gives

```math
                         (1-\epsilon)P\le Q+BE.                        \qquad (21)
```

Indeed the step applies to any positive threshold by scaling, and the union bound is needed only on disjoint pairs. Take $`\epsilon=1/4`$, $`c=\epsilon^2/16`$, $`\kappa=c/(100(C+2))`$ for $`C\ge0`$. If $`s\le\kappa\sqrt{d/\ln d}`$, then for sufficiently large $d$

```math
 s\ln(m+1)\le c\ell/4+11\kappa\ell,\qquad
 BE\le d^C\left(\exp(-c\ell/2)+2d^{-c/(4\kappa)}\right)=o(1).
```

Here $m$ is the sample size in that proof. Use $`m+1\le4d/\delta`$ and $`\ell\le2\sqrt{d\ln d}`$. Even $`P\ge3/4`$ and $`Q\le1/4`$ are impossible with this rank cap. Taking the actual entries and the threshold $`1/(2B)`$ gives (20) with $P=1$ and $Q=0$. For $`0\lt\alpha\le1/2`$ the same proof with $`s\le d^{1/2-\alpha}`$ and $`\ell=\lfloor cd/(32s)\rfloor`$ as in [the fixed-gap estimate](blocks.md#3-the-quantitative-obstruction) forces $`B\ge2^{\Omega(d^{2\alpha})}`$ under the two error bounds. For this last implication one would have to derive such small-rank threshold tables with $`B\le\mathrm{poly}(b,d)`$ from geometry. Actual fresh choices alone do not supply that rank cap.

## Four added inequalities can carry arbitrary rank on the disjoint layer

This countertest keeps **actual edge witnesses** throughout. Fix $`2\le\ell\le d/4`$. In the tail coordinates let $g$ have zero singles and one on every pair. Add the horizontal segment $`[0,Mg]`$ to any old $H$. Use two intervals in its lift with lengths $`1/2+ah`$ and $`1/2-ah`$, where $h$ is the old height. Take $`a\gt0`$ small enough to keep both lengths positive and put $`M=1/(a\ell(\ell-1))`$. The output contribution is their two variables added and multiplied by $Mg$. This is (18) with one generator. It costs four extra inequalities in the positive lift. As in [the common addition proof](boundary.md#3-which-costs-survive) it can also be installed on the original tagged pair, adding two bounds in the negative lift and preserving a full sum when present.

For every $X$ there are genuine crossings selecting either end of this segment. To see this, set the singles price to $`1+\binom d2`$ on $X$ and its negative elsewhere. Take the pair coefficients all one, or all minus one. The singles gap against any other word exceeds the absolute perturbation, so $X$ is the unique base winner in both cases. Set the height price to minus its score. By (3) there is a crossing at each price, and the common segment has the required strict sign. In contrast at every $`z_A`$ the segment has price $`-M\ell(\ell-1)`$, so any singleton contact uses its zero endpoint.

Now prescribe **any** binary table $`D'`$ on the disjoint pairs and extend by zero on singleton hits. Choose the crossing with that endpoint bit on disjoint pairs and a true contact on every singleton hit. At the measurement price $`z_A`$, every optimal certificate has multiplier $`M\ell(\ell-1)`$ on each interval's lower bound. The calculation in [the single-price test](payments.md#2-a-single-certificate-price), valid for each $A$, gives the two payment differences

```math
                            D'_{AX},\qquad -D'_{AX}.                   \qquad (22)
```

All preimages on those edges give these values. This uses the freedom of disjoint **edge** choice only. For example take rows and columns from disjoint halves with $`N_0=\binom{\lfloor d/2\rfloor}{\ell}`$ choices per side. Put an identity on the last $`\lfloor N_0/2\rfloor`$ rows and columns. On the other rows display every binary pattern on $`\lfloor\log_2(N_0/2)\rfloor`$ of the first columns. The rank of the added row can therefore exceed every polynomial in $d$ at the first layer size, by the elementary binomial lower bound $`\binom m\ell\ge(m/\ell)^\ell`$.

**Erase it.** Choosing the zero end at every disjoint pair removes both payments without touching a singleton contact. Grouping the two rows cancels them for **every** selection. An independent product presentation also erases their differences. Hence (20) constrains all selections in a hypothetical cheap lift but the rank of one chosen table cannot itself be billed as physical inequalities. Even on numerical data alone, a single table $`(1-|A\cap X|)^2`$ has the exact contact property with polynomial rank. These tests leave the projected direction-only charge open.

**Coverage.** The argument uses the external rectangle input in [(11)](blocks.md#2-a-threshold-bound-for-signed-matrices). It differs from [the earlier payment test](../uw-cones/padding.md) at `daed91481a9abedefc45f6af4e24ad3a5c002c0e` by requiring projected crossings and allowing a new selection at every pair. [Contacts.lean](Contacts.lean) checks the positive threshold witness, aggregation with false positives, strict signs and the opposite normalized payments. Its four printed axiom lists use only `propext`, `Classical.choice` and `Quot.sound`. [contacts.py](contacts.py) verifies 174,720 perturbed price comparisons, 18,872 choices including 3,870 singleton contacts and a block with five shattered columns and a 35 by 35 identity. The asymptotic and geometric clauses remain author arguments. Priority open.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones-boundary
python3 -B "$d/contacts.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Contacts.lean"
)
```
