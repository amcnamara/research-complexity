# How much local positivity rules out a large price?

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** Polynomially frequent triples give a polynomial ceiling on the numerical method for every polynomial-cost body. Even polynomial frequency of **every two-bit pattern** and exact singleton frequencies still permit exponential regularized price on the cube. All rows in the lower test can have full support. The lower test extends to any body whose winning vertex set depends only on the singleton vector.

## Upper tests on the whole family

Use the [direct model](../../../../../objective-mixtures/MODEL.md) at `4529bbda0f9b89ce95cd552baaf13095d3828b3b` with $`k=3r`$, $`r\ge3`$, and $`g(j)=(j-1)(j-2)/2`$. Keep one arbitrary nonempty real $Q$ of lift cost $a$, with its actual support deficits $T$. Fix any collection of row laws. Triple probabilities may refer to any one mask law realizing each row's moments, chosen before considering columns. These are sufficient conditions on the laws. No extra moments need to be supplied by a factorization.

If each triple occurs in a mask with probability at least $`\beta\gt 0`$ on each row, then

```math
 c_\infty(S)\le c(S)\le a+1+k+\binom k2+6/\beta.                      \qquad (1)
```

For $v$ selected labels and $j$ hits the loss is $`g(j+d)`$ for $`d=s+1-t`$. For $`v\ge3`$ this is at least $`(3/v)\binom j3`$. Therefore every mean lies between $`\beta(v-1)(v-2)/2`$ and $`v(v+1)/2`$. One column-only atom equal to the lower bound (zero elsewhere) at weight $`6/\beta`$ suffices on those columns. For smaller sets use one atom per selected set in mode $01$, carrying its actual mean on every paired column with that set and mode.

For sets of size zero pay the constant in mode $01$. For a singleton $i$ and mode $01$ pay $`1-p_i`$, for a pair $i,j$ pay $`1-p_i-p_j+w_{ij}`$, with singleton and pair frequencies $`p,w`$. For the other modes a singleton or a pair contributes at most three unit terms $`p_i,p_j,w_{ij}`$. On these columns a constant lower bound follows from the triple floor, but may be smaller than the large-set bound used above. Extend the **same** column-only atom by the number of contributing unit terms times $`\beta`$, using zero for no terms. Each present term is between $`\beta`$ and one. Finally add the at most $a$ rank-one terms paying $T$, available by lift duality. Every atom is dominated by $S$.

There is a weaker condition permitting arbitrary exceptional triples. Let $`\mathcal E`$ consist of sets $V$ of size at least three for which some row has **both** avoidance probability $`\Pr(j=0)\lt \beta`$ and probability below $`\beta`$ for every triple contained in $V$. Then

```math
 c(S)\le a+1+2k+2\binom k2+|\mathcal E|+r^2/\beta .                  \qquad (2)
```

Indeed any other large set in mode $01$ pays at least $`\beta`$ because either no hit or at least three hits costs one or more. Use one column-only atom of this height, a dedicated atom per exceptional or small mode $01$ set, and $`k+\binom k2`$ singleton and pair terms paying all the other modes. The latter terms simply switch on where needed. The cap $`r^2`$ on mode $01$ suffices. All these bounds are simultaneous on every paired column. If each row has at most $h$ exceptional triples, each $`V\in\mathcal E`$ satisfies $`\binom{|V|}3\le h`$, even when their identities change with the row. For inverse-polynomial $`\beta`$ and polynomial $a$, exponential growth with linear exponent requires some row with a linear-sized set whose every triple is rare and whose avoidance probability is small. This follows since the number of subsets of size $`o(k)`$ is $`2^{o(k)}`$. None of these covers is required to be exact after summation.

## A contrasting full-support slice

Let $`r\ge4`$ and $`m=r-1`$. Use two pins, $m$ pairs of data labels and $r$ fillers. At a center law give each of the following four selections probability one quarter and fill uniformly to size $r$ from the fillers.

* One uniform pin.
* Both pins.
* One uniform pin and one uniform data label.
* A uniform whole data pair and a uniform label of a different pair.

Each pin has frequency $`1/2`$, each data label $`1/(2m)`$ and each filler $`1-2/r`$. Every prescribed bit pattern on every two distinct labels has probability at least $`1/(16r^2)`$. For two data labels use the fourth selection for both present, the third for exactly one and the first for neither. For a pin and data use the third or first, and for both pins the first, second or fourth. For one filler the required status conditional on the nonfillers has probability at least $`1/r`$ in each selection. For two fillers use the second selection, which omits a uniform pair of fillers.

For a row $`A\subseteq[m]`$ put $`q=|A|`$. Add mass $`0\lt \theta\le1/(16m)`$ to a recipe taking just the first label of each pair in $A$ and filling as above. As in [the two-pin transfer](limit.md), change the first and second masses by $`(q-2)\theta`$ and $`\theta`$ respectively (the first change may be negative), and remove $`\theta`$ in the third from each of the chosen labels, equally across pins. Total mass and all singleton probabilities are unchanged, including at $`q=0`$. Each center recipe outcome retains at least half its mass. For column $B$ take mode $01$, both pins, and the first label in pairs of $B$ and the second elsewhere. All center selections hit once or twice. The added recipe gives exactly $`|A\cap B|`$ hits, so the loss is $`\theta g(|A\cap B|)`$.

Make all laws full-support using one common auxiliary law with the same singletons. It can contain fraction $`1/(2r)`$ of uniform, since the remaining renormalized singleton vector lies in the hypersimplex by the displayed bounds. Mix in this law at fixed fraction $`\epsilon=\theta 2^{-12m}/r^2`$. Every two-bit pattern now has probability at least $`1/(64r^2)`$. On any body with singleton-dependent winning set choose a common winning vertex at all these rows. All its deficits vanish. Scale by $`1/((1-\epsilon)\theta)`$. The selected positive table is between $`g(|A\cap B|)`$ and that quantity plus $`2^{-12m}`$ because the auxiliary loss is at most $`r^2/2`$. Applying [the all-powers bound (2)](power.md#direct-cost-implication) with $`z=1`$ and $`L=m^2`$ gives

```math
 c_\infty(S)\ge\frac{(3/2)^m}{m^2+2^{-m}} .
```

In particular this holds on the brief's cube. Choosing $`\theta`$ sufficiently small allows any prescribed radius around the center. The [earlier singleton-winner estimate](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-thresholds.md#5-why-2r-positions-are-also-necessary-in-rank) at `18c5ee4c42549440eb9ad71603465ca2408e01bf` already treats exact width on a larger unrestricted slice. Here the cost survives all powers after moving to full-support laws with explicit pair margins. No common winner has been proved for arbitrary pair-dependent bodies. For those bodies [the smaller-table comparison](limit.md) still applies.

**Checks.** [Rational replay](patterns.py) tests 4,644 ordered pattern probabilities and 87,360 effective word and mask comparisons, including the zero subset and singleton preservation for $`4\le r\le9`$. Run `python3 -B patterns.py`. The general proofs use the same KW input as [the cube](power.md), with no further external assumptions or independent review.
