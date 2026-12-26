# When can both stages save an order?

Under the [model and notation](lower.md#model-and-notation), let $E$ be the early optimum $`Y(0)`$. Compare expected duration before disclosure to the blind scale $B$ and additional duration to $E$. Both use the same joint accuracy requirement. By [the two obstructions](lower.md) and [one common prefix](upper.md), for an absolute $`c\gt0`$,

```math
 E\asymp \max(H,L),\qquad
 Y(x)\asymp\max\{L,H^2/(H+x)\}\qquad(0\le x\le cB). \qquad (12)
```

Here $`B=dn^3/(T^2\varepsilon^3)`$, $`z=\varepsilon T/n`$, $`r=d/n`$, $`H=Bz`$ and $`L=Br`$. For $`x\ge C B`$ a blind solution has $`Y(x)=0`$ by the [blind verdict](../cr-late/review.md) at `e5bcd2f8108c159c16ca6eefec19f525bdfbf503`. Thus the feasible region up to absolute factors in **both** budgets is the union of

```math
 \{x\ge B,\ y\ge0\}
 \quad\text{and}\quad
 \{x\ge0,\ y\ge L,\ y(H+x)\ge H^2\}.
```

More precisely, multiplying both coordinates of any point in that union by a sufficiently large absolute factor suffices. Conversely multiplying both coordinates of any feasible pair by a sufficiently large absolute factor puts it in the union. For sufficiency use the construction up to $B$ and the blind protocol thereafter. For necessity split at $`cB`$. The exact transition when the prefix alone is within constant factors of the optimal blind budget remains open.

## Joint criterion

For a specified $`x=o(B)`$,

```math
 Y(x)=o(E)
 \quad\Longleftrightarrow\quad
 d=o(T\varepsilon)\quad\text{and}\quad H=o(x). \qquad (13)
```

Indeed $`L=o(E)`$ forces $`L=o(H)`$ by (12), and the second term of (12) must then be little-oh of $H$. These implications reverse. Such a prefix exists exactly when $`z\to0`$ and $`r=o(z)`$. For shrinking tolerance the former is automatic. The latter requires the cell count to be small on the scale $`T\varepsilon`$. This can fail even when early disclosure already saves an order against blind acquisition.

The best common fraction of the two endpoint costs is also determined. Put $`a=L/H=d/(T\varepsilon)`$. Then

```math
 \inf_{x\ge0}\max\{x/B,Y(x)/E\}
 \asymp\min\{1,\max(\sqrt z,a)\}. \qquad (14)
```

For the upper bound one may take $`x=\sqrt{BH}`$ using (11), or wait until disclosure. For the lower bound a prefix of at least $`cB`$ suffices to force a constant fraction in the maximum. Otherwise (12) forces a constant if $`a\ge1`$. When $`a\le1`$ the additional cost fraction is at least a constant times $a$, and also at least a constant times $`z/(z+x/B)`$. If $`x/B\lt\sqrt z`$, this last quantity is at least $`\sqrt z/2`$.

Both savings refer to the **two resources separately**. When both hold, total duration is little-oh of $B$ but exceeds $E$ by a diverging factor because $`H=o(x)`$ and $`E\asymp H`$. Even without our bounds, an early policy can simulate any two-stage policy by ignoring the partition until the latter would request it. No total cost below the early optimum is possible.

### Changing the cap

Take $`d=10`$ and $`\varepsilon=n^{-1/4}`$, eventually in range. With $`x=\sqrt{BH}`$ the entries below are duration orders, rounding the shorter cap up.

| Cap | Blind | Early | Prefix | Additional |
|---|---|---|---|---|
| $`n`$ | $`n^{7/4}`$ | $`n^{3/2}`$ | $`n^{13/8}`$ | $`n^{11/8}`$ |
| $`\sqrt n`$ | $`n^{11/4}`$ | $`n^2`$ | $`n^{19/8}`$ | $`n^{7/4}`$ |

The second example reaches the floor $L$. Now change to $`\varepsilon=n^{-1/2}`$ with the same two caps. At $`T=n`$ both savings are still possible. At $`T=\lceil\sqrt n\rceil`$ the product $`T\varepsilon`$ stays bounded. Early acquisition still saves an order over blind, yet no $`o(B)`$ prefix leaves $`o(E)`$ additional cost. In the opposite direction, at $`T=n`$ with fixed positive tolerance even the first row's joint saving disappears because $z$ stays positive.

## Calibrated controls

Keep the counts and timing but give direct independent Bernoulli responses of mean $`p_i`$ at unit cost. Alternatively keep the oscillator and supply all site damping and efficiencies before measurement. In both controls put $`B_c=nd/\varepsilon^2`$ and $`E_c=d^2/\varepsilon^2`$. For some absolute $`c_0\gt0`$,

```math
 Y_c(x)\asymp E_c\quad (0\le x\le c_0B_c).
```

The [calibrated constructions](../cr-tolerance/calibrated.md) at `99afeba443294d34dc34bfcc07d6c536cbbfe5c1` give upper bounds by waiting for disclosure and give zero additional cost at a sufficient multiple of $`B_c`$. For necessity use the [paired-site prior](../cr-tolerance/calibrated.md#lower-bounds-with-calibration-available) with the independent physical swaps in place throughout. There are $`h=\lfloor n/(2d)\rfloor`$ pairs of sites per pair of cells, masses $`(1\pm64\varepsilon)/(dh)`$, fixed damping $`3/2`$ and efficiency $`1/2`$, padded with zeros. Each swap affects at most two probabilities of order $`t/n`$ by $`O(\varepsilon t/n)`$, with $`t=1`$ in the direct experiment.

Use the [blind information calculation](lower.md#blind-charge) on this prior with singleton orientations. The pool cost is $`O(\varepsilon^2 t/(nk))`$ per affected orientation, hence mean prefix squared Hellinger distance is $`O(x/B_c)`$. After disclosure flipping cell sign $j$ costs $`O(\varepsilon^2 t k_j^2/(nk))`$ per pool. Sum and average over $j$ using $`k_j\le2h`$. The additional distance contribution is $`O(y/E_c)`$ by the same affinity argument. The sign test forces their sum above a positive constant since TV per Hamming fraction is $`64\varepsilon`$. Thus only the unknown-parameter comparison admits simultaneous savings in these examples.

## What the record reveals

Use the [observation comparison](../../../../observation-loss.md) on exactly the priors used for the converse. Let $A$ denote the record including the tape and partition at disclosure or at completion, and $R$ any report based on the corresponding record with available decoding side information. For $`Z=A,R`$ let $`D_Z(t)`$ be the chance two independent posterior draws disagree by more than $t$ on some union. Below the lower budgets in the respective tests, mean sign error is at least $`7/16`$ even for the best predictor. This holds already at disclosure when the prefix is below the blind bound. At posterior sign probability $v$, two draws disagree with probability $`2v(1-v)\ge\min(v,1-v)`$. Therefore for $`b=4096\varepsilon/99`$ in the physical prior and $`b=64\varepsilon`$ in the controls,

```math
 D_Z(2\varepsilon)\ge\frac{7/16-2\varepsilon/b}{1-2\varepsilon/b}.
```

The nearest-list test gives the actual one-third impossibility. Half this disagreement lower bound alone would be too weak. At suitable constant multiples of the constructive budgets, tune the joint accuracy to half tolerance and failure at most $`1/12`$. This only changes absolute constants in the estimates. Given the same report both draws are then within half tolerance of its answers except with probability at most $`1/6`$ together. Hence $`D_R(\varepsilon)\le1/6`$ at completion. The same coupling works from the full record without supposing disagreement is monotone under compression.

In either prior the midpoint vector already gives squared Euclidean risk $`b^2/d`$ given only the partition, small even when simultaneous answers fail. Keeping the complete record makes the compression term in the squared-loss decomposition zero. With exact knowledge followed by a constant report, all that midpoint risk instead comes from compression. A disclosed partition permits the [rounded final histogram](upper.md#fitting-the-two-budgets) at the same duration orders. This separates storage from measurement. Local real operations and temporary storage are free. A union takes at most $d$ additions from the vector and listing every answer requires $`2^d`$ entries. No numerical complexity bound for the inverse charts is claimed.
