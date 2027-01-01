# The same size suffices up to polynomial overhead

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author proof. This updates the same-size question in [the table reduction](ever.md) at `126bb52e37d2748e6324bfd6c7f5eda8439398a2` and [the deletion test](hull.md) at `c886368ac340aaaa403fbbc04b8fa62933dd536a`. Keep all legal mixtures, all physical vertices, and arbitrary real lifts throughout.

The new ingredient in the run is [PRICE's two-anchor comparison](../tp-price-flags/face.md#from-the-small-word-table-back-to-the-full-lists) at `f07d6d668ddfed9452410fd8eb3082d910ce75d5`. Combined with the face argument it already gives a polynomial transfer at the original size. Below is a **direct continuous proof** with an explicit overhead, using the earlier [threshold list](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-thresholds.md#2-a-fixed-polynomial-list-of-threshold-vectors) at `18c5ee4c42549440eb9ad71603465ca2408e01bf` and [composition of supports](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-rare.md#3-composing-a-physical-support-function-with-the-position-maps) at `6aeaefb62312b59e40f7c6ef1b18e0cc3ee74936`. This derivation does not use the grid, the prescribed flags body or an external comparison premise.

## The bounds

Use $`r=\lfloor n/12\rfloor\ge6`$, $k=3r$, $`d=\binom k2`$. Split the labels into two pins, $l=2r-2$ data positions and $r$ fillers. Let $`\mathcal T`$ consist of zero and every mode $01$ word selecting the two pins and any subset of data positions. In $`B_{\mathcal T}`$ restrict **only** the word list of the exact direct problem. For [the simultaneous comparison](ever.md#first-adverse-test) at every $`\epsilon\gt0`$,

```math
 B_{\mathcal T}(n)\le C_\epsilon(n)\le B(n)
 \le O(k^{11}\log k)\,(1+B_{\mathcal T}(n)).                         \qquad (6)
```

Indeed choose a single pure mask containing both pins and $r-2$ fillers. Every listed word vanishes there. Restrict the actual body to its full maximizing face, adding one equation to the lift. Perturb the mask law in each direction of the probability simplex, with a common sufficiently small positive weight as in [the face proof](ever.md#the-exact-table-inside-a-face). At **every** such row all paired columns on this face are paid exactly because every vertex of the face once won. Divide by the common weight. The result is exactly the full directional joint table for the new word list on this same face, establishing the first inequality. The middle one is immediate.

The upper estimate needs new physical geometry. It does not make the old factors exact on that same body, and it does not establish equality of the two minima. For counting-order comparisons use the constant size change in [equation (1)](ever.md), which incurs no polynomial multiplier. No upper bound for $`V(C_n)`$ follows.

## A polynomial list of continuous price maps

Start with a body $R$ of lift size $a$, and one width $b$ for the restricted exact problem. Work in pair coefficients as in [the projection argument](ever.md#same-size-geometric-criterion). At normalized arrays $y$ write $`p_i`$ for the incident sum divided by $r-1$. Require pair entries and singletons in $[0,1]$ and total pair mass $`\binom r2`$. Consequently $`\sum_i p_i=r`$. Actual mixtures obey these restrictions. To force all words nonnegative on an auxiliary array, only mode $01$ needs work. Its value on labels $S$ is

```math
 F_S(y)=1-\sum_{i\in S}p_i+\sum_{\{i,j\}\subseteq S}y_{ij}.
```

It suffices to force this for sets of singleton sum at most two. These include every set of size at most two, and for larger sets use induction and
$`\sum_{i\in S}F_{S\setminus\{i\}}=(|S|-2)F_S+2-\sum_{i\in S}p_i`$.

Put $m=2r+4$. Use the linked threshold list of $`N=O(k^5\log k)`$ vectors $q$. With $`[x]_0^1`$ denoting clipping to the unit interval, put

```math
 \beta_i=[q_i-kp_i]_0^1,\qquad E_q=\sum_i\min(\beta_i,1-\beta_i).
```

Every set of singleton sum at most two is contained in the ones of some **binary** vector of these flags with at most $m$ ones. To recall the count, box each $`kp_i`$ by adjacent integers with lower endpoint $`j_i=\min(k-1,\lfloor kp_i\rfloor)`$. Draw the $`q_i`$ uniformly and independently from zero through $k+1$. Avoiding $`j_i+1`$ at every label has probability at least a third. Conditionally each flag is constant binary on its box, with probability $`(k-j_i)/(k+1)`$ of one. By the chord bound on $`\log(k-j)`$, inclusion of $S$ has probability at least $`(k/(k+1))^{|S|}k^{-\sum_{i\in S}j_i/(k-1)}\ge1/(3k^3)`$. Given inclusion the expected number of ones is at most $m$, by $`\sum j_i\ge k(r-1)`$ and $`\sum_{i\in S}j_i\le2k`$. Thus meeting the cap has probability at least $1/(m+1)$. A union bound on at most $`(2k)^k`$ box and set pairs supplies the fixed list.

For each vector read the **first** $m$ flagged labels in order into slots, padding with absent bits. To realize this continuously also on fractional flags, take

```math
 \begin{aligned}
 c_i&=\sum_{j\le i}\beta_j,\qquad f_{ia}=\min\{\beta_i,[1-|c_i-a|]_0^1\},\\[0pt]
 P_a&=\sum_i\min(f_{ia},p_i),\\[0pt]
 Z_{ab}&=\sum_j\min\left(f_{jb},\sum_i\min(f_{ia},y_{ij})\right)
       \quad(a\lt b),\qquad y_{ii}=p_i .
 \end{aligned}
```

Here $a,b$ in subscripts index slots. At binary flags each filled slot has precisely one selected label and the others have none. The bound by one on entries guarantees these are exactly the desired singletons and pairs. On true prices and binary flags these are genuine first and second moments even with overflow, since we simply truncate. The inner sums can be shared over $b$. There are $`O(k^3)`$ binary maxima or minima per vector.

For every subset $J$ of $l$ slots make one copy of $R$, indexed by $`\alpha=(q,J)`$. For its price use $`u_\alpha`$ defined by copying the indicated slots in order into the data positions. Set both pins absent. If $j$ of these data bits are one on a pure mask, add $r-j$ uniformly random distinct fillers from the $r$ fillers. This describes an actual mixture in the original model. It is used only to justify the following **affine** map on normalized arrays. Write $`P_i,Z_{ij}`$ now for copied moments on $J$. Keep the data pair entries. Set each data and filler pair incident to $i$, and each distinct filler pair, respectively to

```math
 \frac{(r-1)P_i-\sum_{j\in J\setminus\{i\}} Z_{ij}}r,\qquad
 1-\frac{2\sum_{i\in J}P_i}r+
 \frac{2\sum_{\{i,j\}\subseteq J} Z_{ij}}{r(r-1)}.                     \qquad (7)
```

These follow by averaging $`x_i(r-j)/r`$ and $`(r-j)(r-j-1)/(r(r-1))`$. On **arbitrary** copied arrays the data incident sums equal $`(r-1)P_i`$ and the total pair mass is $`\binom r2`$ by summing (7). Hence every mode $01$ word in the list reads exactly the corresponding slot expression $`F_S`$, including its constant. On fractional flags the map need not be a legal price.

There are $`J_0=N\binom m6`$ physical copies. For subsets of slots larger than $l$ directly impose nonnegativity of the corresponding expressions on the nearby array defined below. At most $`N\sum_{i=0}^5\binom mi`$ such inequalities suffice.

## Paying the physical and joint lifts

Use $`g=O(Nk^3)`$ maxima to generate the signals, writing each as a difference of convex expressions. For example $`\max(A-B,C-D)=\max(A+D,C+B)-B-D`$. Thus each maximum has two affine branches with nonnegative coefficients on previous maximum values. The signals, including $`u_\alpha(y,z)`$, are affine in $y$ and the maximum variables $z$. Write $`z^*(y)`$ for the exact maximum values. Require each $`z_i`$ to dominate both branches. This gives $`z\ge z^*`$ componentwise by induction.

On normalized arrays use one physical support function given by

```math
 H(y)=M\sum_i z_i^*(y)+\sum_\alpha h_R(u_\alpha(y,z^*(y))).
```

Choose $M$ so large that every coefficient of $z$ in
$`M\sum_i z_i+\sum_\alpha v_\alpha^\top u_\alpha(y,z)`$
is at least one for every tuple of points $`v_\alpha\in R`$. This is possible by compactness. As in the [rare-label composition](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-rare.md#3-composing-a-physical-support-function-with-the-position-maps), take one lifted point per copy. Starting with those coefficients, split the weight at each maximum into two nonnegative weights on its branches, adding the resulting contributions to earlier maxima in reverse order. The total available weights depend affinely on points and later splits. Reading the remaining affine coefficients in $y$, absorbing constants by normalized mass, defines a polytope $P$ with $`J_0 a+2g`$ lift inequalities. Its output is bounded by backward induction even with unbounded hidden fibers. Every split gives a reading at most $H$. Choosing each maximizing point at its exact input and routing to attaining branches gives equality. This proves the support claim.

For the width impose the normalized array constraints, the maximum inequalities and

```math
 t_\alpha\ge h_R(u_\alpha(y,z)),\qquad
 t=M\sum_i z_i+\sum_\alpha t_\alpha .
```

The first bound costs at most $a+1$ inequalities per copy by lift duality on $R$. Evaluating at maximizers for the **exact** signals gives
$`t\ge H(y)+\sum_i(z_i-z_i^*(y))+\sum_\alpha(t_\alpha-h_R(u_\alpha(y,z)))`$.
At equality $t=H(y)$ every signal and every individual height is exact.

For each threshold vector use **one** auxiliary slot array $`(\widehat P,\widehat Z)`$, at coordinate distance at most $`K E_q`$ from the signal array. Require $`E_q\ge0`$. Use this auxiliary array for the direct inequalities on larger subsets of slots and as input to (7) for each copy of this vector, giving $`\widehat u_\alpha`$. Use the **original** signals in the physical support and the epigraph above.

Write $`f_{xv}\ge0`$ for the fixed columns of the restricted solution. For each copy require one common $`c_\alpha\ge0`$ of length $b$ and a scalar $`s_\alpha\ge0`$, with

```math
 c_\alpha^\top f_{xv}+s_\alpha
   =\widehat u_\alpha^\top(a_x-v)+t_\alpha+K E_q
 \qquad (x\in\mathcal T,\ v\in\mathrm{vert}(R)).                     \qquad (8)
```

All extra column conditions are equations. One finite $K$ works as follows.

* At any true input take exact signals and heights. Round each vector of flags to nearest endpoints and let its auxiliary array be the moments of the first $m$ rounded labels, with blanks. Their laws are genuine even if the rounded count exceeds the cap. The sum of flag changes is $`E_q`$. The slot formulas are uniformly Lipschitz in these flags by finite composition. So are the heights of (7) because $R$ is compact. Thus the auxiliary bounds hold with one finite constant, and $`h_R(\widehat u_\alpha)\le t_\alpha+K E_q`$. Take the true restricted row at $`\widehat u_\alpha`$ and assign the height excess to $`s_\alpha`$. This lifts the entire actual graph. In particular no assumption on losses at fractional images was needed.
* At any feasible contact $t=H(y)$, take a set of singleton sum at most two. Choose a covering threshold vector with binary flags and count at most $m$. We have $`E_q=0`$ and both slot arrays coincide. For at most $l$ selected positions extend them to a set $J$ of size $l$. At this copy $`t_\alpha=h_R(\widehat u_\alpha)`$. Using any maximizing vertex in (8) forces the required word sign, which is exactly the original sign by (7). Larger sets are covered by the direct inequalities. This argument uses no feasibility of the contact array as a mixture. The deletion identity now forces every word sign.

Cap $z$ and individual heights by finite boxes retaining all true choices. Projection to $(y,t)$ is a bounded polyhedron. For its finitely many vertices, all words $x$ and vertices $v$ of $P$, the gap $`t-y^\top v`$ is nonnegative and at zero the word sign holds. Thus one finite $`L\ge1`$ makes
$`y^\top a_x+L(t-y^\top v)\ge0`$ throughout. Affine duality gives each such form as a nonnegative combination of the lift slacks and a unit, modulo the equations. The common slacks at true graph preimages therefore pay the exact full table of $LP$ on **every** law and every vertex, including all losers. Return to physical space by the negative-pair section.

The combined charge for physical lift and width is

```math
 O\left(J_0(1+a+b)+Nk^3+N\sum_{i=0}^5\binom mi\right)
   =O(k^{11}\log k)(1+a+b).
```

Equations, bit lengths of coefficients and support changes are treated as in [the task model](../../../../TRANSFER.md#1-the-actual-table). This proves (6). It does not use the convex hull of winning vertices as a physical body.

## Scope and replay

The single-face observation already follows from the [earlier small-entry proof](../../reports/2027-01-01-small-entries.md) at `d0d638bf2f7dd839ee9fcb67e9a9e0ef664a0ecb`. The two-pin copy and threshold test are due to PRICE. The previous continuous transfer used a restriction on rare marginals. Here truncation, one nearby slot array per vector and one height excess per copy give a direct physical comparison for **all** laws. The correct same-size conclusion is polynomial overhead after redesign. Whether the original cone or original physical witness admits an inexpensive repair is left open. These are author deductions without independent review or a priority claim.

[Slots.lean](Slots.lean) checks both identities for (7), exactness of every height and signal under the sum bound, the common scalar excess in (8), and the binary contact sign. All four trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound`. The covering, physical composition, geometric and cost arguments are by hand. [The rational test](slots.py) checks blank slots, overflow, sparse lists and a two-mask law where the fractional slot rules give a singleton and pair as large as $3/2$. Interpreting them directly as probabilities would fail. Rounding gives maximum singleton $3/4$. The test compares (7) against averaging over actual filler choices and (8) against a two-endpoint support on selected pair differences. Its large numerical allowance applies just to the fixture.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-ever
python3 -B "$d/slots.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Slots.lean")
```
