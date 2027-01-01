# Paying the exact rank on two thirds of the labels

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · improved upper bound for the fixed [comparison body](../om-switch-local/local.md). Use $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, and the [direct losses and comparison premise](prefixes.md#1-what-must-be-certified-on-a-prefix) at `e9ff5e8c031554319fbde7f3814c1784cfe371fa`. In particular V4 is assumed for those zero-function signals. Use $`R_m`$ for the nonnegative rank on **all subset pairs** on $m$ positions of $`g(|A\cap W|)`$, where $`g(j)=1-j+\binom j2`$.

There is a polytope $`Z\subseteq Q\subseteq H`$ retaining **every** open winner and satisfying $`\gamma q-a_x\in\gamma H`$ for a common finite $`\gamma\ge1`$, every point $`q\in Q`$ and every direct word, with

```math
 \mathrm{xc}(Q)\le n^{O(1)}R_{2r}
       \le\varphi^{2r}\exp(O(\log^2(r+2))),\qquad
       \varphi=(1+\sqrt5)/2 .                                       \qquad (1)
```

The second inequality uses the supervisor's [bounded overlap and exact rank estimate (6)](../../reports/2027-01-01-colours.md) at `53178ddbd07edbe012f32e643edf872675ee3cc9` as an author premise. The first inequality does not require it. The supervisor already has this exponential rate for $B(n)$ on a different negative body, independently of V4. Here the exponential price is paid by $Q$ and the common width remains polynomial. The [earlier estimate](blocks.md) for $Q$ had base $`7^{2/3}`$ in $r$. The polynomial decision remains open.

## 1. A cover using lower estimates of the frequencies

Adapt [the deletion and threshold argument](../../reports/2027-01-01-thresholds.md#2-a-fixed-polynomial-list-of-threshold-vectors) at `18c5ee4c42549440eb9ad71603465ca2408e01bf`. In this application we know only lower estimates $`j_i/k`$, and the arrays tested at later prefixes may differ from the row used to choose these estimates.

Put $`m=\min(k,2r+5)`$. Fix integer bins $`0\le j_i\le k-1`$ with $`\sum_i j_i\ge k(r-3)`$. A set $S$ is eligible when $`\sum_{i\in S}j_i\le2k`$. There is one list of $`O(k^5\log k)`$ vectors $`u\in[k]^k`$ working for every such bin pattern. Each eligible $S$ lies in some set

```math
                         T=\{i:u_i\gt j_i\},\qquad |T|\le m .          \qquad (2)
```

Take independent uniform entries. For any eligible $S$ the probability of inclusion is at least

```math
            \prod_{i\in S}(1-j_i/k)
                \ge k^{-\sum_{i\in S}j_i/(k-1)}\ge k^{-3} .
```

The first inequality is the chord bound for $`\log(1-j/k)`$ on $`[0,k-1]`$. Conditioned on inclusion, the mean size is $`k-\sum j_i/k+\sum_{i\in S}j_i/k\le2r+5`$. If the cap is less than $k$, the integer tail bound gives probability at least $`1/(m+1)\ge1/k`$ of meeting it. Otherwise the cap always holds. Thus the success probability is at least $`k^{-4}`$. A list of $`\lceil k^4(1+k\log(2k))\rceil`$ draws misses fewer than one of the at most $`(2k)^k`$ cases in expectation, using natural logarithms. Fix a successful list. All applications are deterministic.

## 2. Enforcing the lower estimates

Use the [prefix cone transfer](cone.md#1-a-cone-of-valid-signs-can-be-used-at-every-residual-scale), with its terminal zero and all bit and guard conditions. Keep the meanings of $`M,P_i,F_S`$ from [the full-list proof](all.md#1-inputs-and-charging-a-test). Require $`M(v_1)\gt0`$ on the integer first digit vector by imposing that the sum of its coordinates be at least one. Use

```math
    j_i=\min\big(k-1,\max(0,\lfloor k P_i(v_1)/M(v_1)\rfloor-1)\big).
```

For each $`1\le l\le k-1`$ its lower test $`j_i\ge l`$ uses the sign of $`kP_i(v_1)-(l+1)M(v_1)`$. Use the [two boxes after clearing denominators](cone.md#3-paying-for-the-label-split). At any touching face the first bits are binary, hence these flags are forced. Impose the sum bound of section 1.

At a successful strict exposure $w$ with $`p_i=P_i(w)`$, the scaled first array $`\widehat w=A_1v_1/q_1`$ differs from $w$ by at most $1/C$ in infinity norm. Thus $`|P_i(\widehat w)-p_i|\le4/C`$ and $`|M(\widehat w)-1|\le12/C`$. In particular $`M(v_1)\gt0`$. The ratio after multiplication by $k$ differs from $`kp_i`$ by at most $`16k/(C-12)\lt1`$. The conservative shift and the caps give

```math
                           j_i\le kp_i\le j_i+3 .
```

Thus $`\sum j_i\ge k(r-3)`$, including exposures on a threshold.

For the array $y$ serving as $`z_h`$ at **each prefix** in the transfer impose

```math
             y\ge0,\qquad j_i M(y)\le kP_i(y)\le kM(y)
                       \quad(i\in[k]).                              \qquad (3)
```

The lower bound uses the sum of the corresponding bit products with bounded nonnegative mass, exact on the live prefix. Every scaled copy of $w$ satisfies (3).

## 3. A single table in each retained set

For each list vector use the first $m$ labels of its $T$ in natural order, or all of $T$ and dummy empty positions if shorter. Require that the vector of all $`F_S(y)`$ for the subsets of those positions be a nonnegative linear combination of the factor rows of the exact table on $m$ positions. Each actual mask contributes the row indexed by its intersection with the ordered positions. This proves acceptance at $w$ and on its nonnegative multiples. It also shows why the partial table in [the colour argument](../../reports/2027-01-01-colours.md#1-three-numerical-requirements-on-a-partial-table) would not suffice.

The cost per vector and prefix is $`R_m`$ inequalities for nonnegative weights plus polynomially many for position flags and coefficients. Use the cumulative counts and the coefficient expansion of [the shared table](blocks.md#4-one-nonnegative-representation-per-active-slot), with the active selection empty. A dummy position has zero membership for every label. The coefficient of each singleton and pair of positions is shared across every equation for subsets. The equations are free. All cutoffs, ranks and products are forced on a live prefix. One more position costs at most $`2R_m+\binom m2`$ in total rank for size $m+1$, using two rectangles for no extra hit, and $`g(j+1)=\binom j2`$ when both new bits are present. Thus $`R_{2r+5}\le32R_{2r}+O(r^2)`$. Restricting positions cannot increase rank.

To check soundness, the mass-zero case of (3) gives $y=0$. Otherwise write $`\mu(S)=\sum_{i\in S}P_i(y)`$. If $`\mu(S)\le2M(y)`$, (3) makes $S$ eligible, so one untruncated list entry proves $`F_S(y)\ge0`$. This includes every set of size at most two. For a larger set use the supervisor's deletion identity, homogenized here,

```math
          \sum_{i\in S}F_{S\setminus\{i\}}(y)
                   =(|S|-2)F_S(y)+2M(y)-\mu(S).
```

Indeed each singleton occurs $`|S|-1`$ times and each pair $`|S|-2`$ times. If the mass exceeds twice $M(y)$, the identity and induction give the desired sign. All other modes follow by pair nonnegativity.

This gives all the cones required in the transfer. Finitely many chosen strict witnesses give common finite caps. Taking the hull over copies and lengths costs their summed prices plus polynomially many weights. Every open winner survives. At a contact every live prefix has the required signs, so no marked facet touches. The [facet argument](gates.md) gives a common dilation and [the support identity](prefixes.md#what-the-lift-retains) pays all deficits, including those at ties and extra points. This proves the first bound in (1).

## Checks and limits

[Exact controls](grid.py) check both ends of the first-digit error interval, the chord estimate and 96 threshold-count distributions including overflow, and 13,824 direct word entries with the deletion identity. [Lean](Grid.lean) checks lower bin rounding, eligibility, induction at large mass and the one-position hit identity. Four trust-zero reports used only `propext`, `Classical.choice` and `Quot.sound`. The cover, geometry and transfer remain hand proofs. The rank estimate belongs to [the supervisor report](../../reports/2027-01-01-colours.md#3-related-results-and-verification). [The independent review](../om-check-clearance/review.md) covers only the earlier $`2^{2r}n^{O(1)}`$ result under its stated cone premises. No new independent verdict or priority conclusion is claimed.

The last unrestricted table is charged at its actual rank. [The comparison obstruction](after.md) explains one difficulty in replacing it by polynomially many cones selected by final prefix signs. It does not exclude a new intermediate lift.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/grid.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Grid.lean")
```
