# A sharp traversal price including long bypasses

CERT · circuit · candidate

[One-extra-NOT implementation](interval.md) · [Finite arrays](delay.py) · [Gate loads](loads.py) · [Lean](Delay.lean)

The fixed schedule in (8) can be tuned to the physical gates. For each binary gate between two of the first $t$ NOTs use the pair $`(i,l)=(i(g),f(g)-1)`$ from (10), so $`1\le i\le l\lt t`$. Let $`w_{il}`$ count these gates and $U$ be their total. For $U$ positive put

```math
 p_i=\frac{\sum_l w_{il}}{U},\qquad
 q_l=\frac{\sum_i w_{il}}{U},\qquad
 \Lambda=\sum_{w_{il}\gt0} w_{il}
 \left[\log_2(1/p_i)+\log_2(1/q_l)-(l-i)\right]_+ .
 \qquad (11)
```

Here $`[x]_+=\max(x,0)`$ and $`q_l` is a frequency, distinct from the weight offset in (7). Use zero charge when $`U=0`$.

* The separator in [the construction](interval.md) can attain at most $`\Lambda+11U`$ temporary gate copies, with **one** extra NOT, the same face and fault guarantees, and (10) using the new parameters. A long separation can absorb both logarithms. The other terms beyond original gates still total $`O(P^2)`$.
* For **fresh traversals** on a full ordered array as defined below, the price is at least $`\Lambda-O(U)`$ for every schedule in the model. This is a limit on this way of reading and settling controls. A fixed separator may admit fewer cells, or a redesign could reuse other values or dispense with the record.

For a load supported on adjacent uses $i=l$, (11) becomes twice the entropy of the layer distribution times $U$. Equal loads then force $`2\log_2 t-O(1)`$ extra copies on average for large $t$, matching the leading coefficient in (10). MERGE's [adaptive upper bound](../l3-residual-cost/adaptive.md) at `acf529ece95e11a3517bed55bf9ba7502ae81766` uses one marginal and four extra NOTs to recover two tasks. Its [array lower bound](../l3-residual-cost/grid.md) at `4abba5912cd6e738068a143de5c015ee8b1746b6` gives the logarithmic order using the cost of reading ahead. Here the second charge comes from the delay until permanent recovery. The two marginal distributions and the distance together account for bypasses.

## Upper bound on the actual implementation

Take lengths $`D_l=4+\lceil\log_2(1/q_l)\rceil`$ and $`E_i=4+\lceil\log_2(1/p_i)\rceil`$, with infinity at zero mass, including $`E_t`$. Each sum of inverse powers of two is at most $`1/16`$. Set

```math
 \begin{aligned}
 v_i &=1+\min_{i\le r\le t}(E_r+r-i),\qquad
 j_i=\min(h,i+v_i+1),\\[0pt]
 a_j &=\min\big(\{t\}\cup\{1\le l\lt t:j\le l-D_l\}\big),\qquad
 b_j=\#\{i:j_i\le j\}.
 \end{aligned}\qquad (12)
```

Here $`h=t+1`$ as before. Infinite lengths mean zero coefficient, no associated early read constraint or final settlement at $h$ as appropriate. Both $`i+v_i`$ and $`a_j`$ are nondecreasing. Through the last query $`b_j\le j\le a_j`$. Summing $`2^{i-r-1-E_r}`$ over $`i\le r`$ and then $r$ shows $`\sum_i2^{-v_i}\le1/16`$.

Replace the coefficient of $`\lfloor x/2^{t-i}\rfloor`$ in (7) by $`\lfloor 2^{t-i-v_i}\rfloor`$. The range and truncation proofs still work by the preceding sum. Retain the calibration, asymmetric search (8), full history comparisons and physical gates. Each nonzero scaled error $`2^{j+1}e_j`$ with $`a_j=l\lt t`$ is smaller than $`4N\,2^{j-l}`$. Summing over $`0\le j\le l-D_l`$ and then $l$ costs less than $`8N\sum_l 2^{-D_l}\le N/2`$ if there is any error, and zero otherwise. Thus again $`2^jW_j\lt2N`$. Before final settlement, $`2^{t-i-v_i}=2N/2^{j_i}\gt W_{j_i}`$, so the jump test works. All thresholds, flags and recovery arguments are unchanged.

Let $`r_l`$ be the first zero-based round with $`a_j\gt l`$. It satisfies $`r_l\ge l-D_l+1`$ on positive mass. For a gate of type $`(i,l)` the number of temporary copies is

```math
 [j_i-r_l]_+\le [E_i+D_l+1-(l-i)]_+,
 \qquad (13)
```

since $`v_i\le E_i+1`$. This gives (11) plus $`11U`$. A binary gate bypassing many stages can cost zero even if both its last dependency and its first use are rare. The sufficient cap test uses the actual sum in (10), or this bound in its place.

## Model for the converse

Use $`N=2^t`$ consecutive old words $x$, $`M=\Theta(N)`$ consecutive ranks $y$, and $`h=t+O(1)`$ answers giving $`R=2^h`$ possible histories. Assume the complete code $`T(x,y)\in[0,R)`$ is **strictly increasing in each coordinate**. Let $`a_0,\ldots,a_{h-1}`$ be nondecreasing, with the first $`j+1`$ code bits determined by $y$ and the first $`a_j`$ old bits. Let $`j_i`$ be the number of answers at settlement of digit $i$, nondecreasing through $`j_t\le h`$. At every adjacent old-word boundary split at bit $i$, for each fixed rank the codes already differ within the first $`j_i`$ bits. This last requirement follows if the leading old bits are recovered from the history and rank. It also follows if earlier complementary controls have to be correct on comparable representatives of every horizontal edge, since equal histories leave only positive gates between the representatives and the required complement falls.

Charge a fresh traversal of each intervening layer, so a gate with last dependency $i$ and first use $`l+1`$ is copied whenever $`a_j\gt l`$ and $`j\lt j_i`$. Equivalently charge (13)'s left side. Neither the form of the comparisons nor a numerical interval invariant is imposed.

The formal array with the full unclamped alphabet in (7) satisfies these conditions. Take all $N$ possible virtual words and the $`Q+1`$ possible offsets, using $`A_0=0`$ and $`B=N-1`$. The history is monotone. Equal histories force equal $Y$, proving strict increase in each separate coordinate. The truncation and recovery arguments supply the read and separation properties. This is an array for the simulation, with no assertion that a specific circuit attains all these pairs on the host. When clamping discards many levels or the decision needs only a sparse subset, this converse need not apply.

## Two separate length bounds

**Reading ahead.** Here is the [array calculation](../l3-residual-cost/grid.md#the-ordered-array) for a rectangular grid. Fix $x$. At a step from $y$ to $y+1$ let the first differing bit be $s$, indexed from one. Write $`L_s=2^{t-a_{s-1}}`$, $`L_{h+1}=0`$. All words in the aligned block of $`L_s`$ containing $x$ have the same first $s$ bits at each of these two ranks. Every code on the second row in this block is therefore larger than every code on the first. Walking to the right edge of the first row, crossing, and walking from the left edge of the second row to $x$ proves the vertical jump is at least $`L_s`$.

The number of steps with first difference at most $s$ is at least $`M2^s/R-1`$ by the capacity of each prefix. Summing by differences gives

```math
 R\gt\sum_{s=1}^h(L_s-L_{s+1})(M2^s/R-1)
 \ \ge\ \frac{M}{2R}\sum_{s=1}^h 2^s L_s-L_1 .
```

Use $`L_1\le N`$. For those $l$ with $`r_l=0`$, $`\sum 2^{r_l-l}\le1`$. For $`r_l=s\ge1`$ one has $`l\ge a_{s-1}`$. Summing geometrically for each such $s$ yields

```math
 \sum_{l=1}^{t-1}2^{r_l-l}\ \lt\ 1+\frac{4R(R+N)}{MN}.
 \qquad (14)
```

**Waiting for permanent controls.** Take one boundary between $x$ and $`x+1`$ splitting at digit $i$. At each rank $y$ let $`X_y=T(x,y)`$, $`Y_y=T(x+1,y)`$. Bin the left codes $`X_y`$ by their first $`j_i`$ bits. The final bin cannot be used since every right code must reach a later bin. If a bin contains $m$ ranks then **every one of its $m$ horizontal gaps is at least $m$**.

Indeed for each fixed $y$ in that bin inject the bin's ranks $z$ into the integers in $`[X_y,Y_y)`$. For $`z\ge y`$ use $`X_z`$. For $`z\lt y`$ use $`Y_z`$. Each branch is strictly increasing, all left codes in this bin are smaller than all the corresponding right codes, and both branches lie in the indicated gap. Thus by summing and applying Cauchy–Schwarz,

```math
 M^2\ \le\ (2^{j_i}-1)\sum_y(Y_y-X_y).
 \qquad (15)
```

For example $`X_y=y`$ and $`Y_y=M+y`$ for $`0\le y\lt M`$, $R=2M$ a power of two and $`j_i=1`$ give equality at this boundary. [Lean](Delay.lean) proves the injection and inequality assuming the indicated order and cross-bin conditions.

There are $`2^{i-1}`$ distinct boundaries at digit $i$, and no boundary is charged twice. The total sum of all horizontal jumps over all ranks is less than $MR$. Hence

```math
 \sum_{i=1}^t2^{i-j_i}\ \lt\ 2R/M .
 \qquad (16)
```

## Matching both charges to arbitrary loads

For a probability vector $p$ and lengths $`c_i`$ with $`\sum_i2^{-c_i}\le K`$, the expected positive deficit $`[\log_2(1/p_i)-c_i]_+`$ on its support is at most $`K/\ln 2`$. This follows from $`[\ln z]_+\le z`$ at $`z=2^{-c_i}/p_i`$. No independence is required.

Apply this once to $`q_l` and $`l-r_l`$ using (14), and once to $`p_i` and $`j_i-i`$ using (16). The positive part satisfies $`[u+v]_+\le[u]_++[v]_+`$. Since

```math
 j_i-r_l=(j_i-i)+(l-r_l)-(l-i),
```

the total difference of (11) above the actual fresh traversal cost is at most

```math
 \frac{U}{\ln 2}\left(1+\frac{4R(R+N)}{MN}+\frac{2R}{M}\right)=O(U).
```

This proves the stated two-sided price for this layout. It gives no lower bound on other forms of computation. Even a very large layer depending on a single control besides raw inputs could be simulated by two permanently computed cofactors, violating the fresh traversal premise.

[delay.py](delay.py) checks 1,736 strictly increasing arrays with 2,856 sibling boundaries, including 30 equalities in (15). It checks 44,454 additional cells from (8). [loads.py](loads.py) checks 1,094 small loads across 5,325 groups and 16,192 additional code cells. Its 92 larger loads cover 4,987 groups and 1,104 sampled cells. Four schedules require no temporary copies. These finite controls compute pass counts for the specified traversal and make no inference about which gates a general implementation needs.
