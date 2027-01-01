# An exact threshold for the paired test on a small lift

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author adverse.** On the same $`m=r-1`$ test as [paired](paired.md), the two simultaneous chains can occur with **linear length** in $r$ at lift cost $`O(d)`$, where $`d=\binom {3r}2`$. For each disjoint pair $`B,V`$ with $`|V|\ge4`$, the support inclusion in [paired, (4)](paired.md#2-a-strict-difference-inside-all-the-tested-faces) holds in **every** cell through $B$ fixing at most $`|V|-4`$ indicator bits. There is a failing cell at $`|V|-3`$. With the restricted positive sum used below, the signed matrix in the whole cell has rank exactly $`|V|+1`$. The mean size of $V$ over disjoint pairs is $`m/3`$ by the three choices per position.

The vertices are genuine strict open winners near the designated price pairs. The input is a restricted control. We do not charge it with the full-simplex list of open winners. All word translations and all inner vertices are included at its contacts.

## 1. Place the pure test at the actual facet

Let $`r\ge5`$, $`k=3r`$, and $A$ be the pure anchor with pin $a$. Index the labels of $`A\setminus\{a\}`$ by $`p_j`$ for $`j\in[m]`$, the outside data pairs by $`(b_j,c_j)`$ and the reserved pair by $`(b_*,c_*)`$. Here $`p_j`$ denotes a filler **label**. Use $`P_i(w)`$ for the singleton reading at a label $i$. Use the allowed padding

```math
      A_B=\{c_*\}\cup\{b_j:j\in B\}\cup\{p_j:j\notin B\},\qquad
      v_B=w_{A_B}.
```

The mode $01$ word for $V$ uses $`a,b_*`$, the $`b_j`$ on $V$ and $`c_j`$ otherwise. The counts at $`w_A,v_B`$ are one and $`|B\cap V|`$. Put

```math
       f(w)=w_{a,p_1}-w_{a,c_1},\qquad
       \pi(w)=w-f(w)w_A,\qquad e_*=\{a,b_*\}.
```

We have $`f(w_A)=1`$, $`f(v_B)=f(\mu)=0`$ at every row and the uniform price $`\mu`$. Write $`m(w)`$ for mass, distinct from the integer $m$.

Start with the two uncompleted zonotopes $`P_0,Q_0`$ from [translations, (1)](translations.md#1-the-two-bodies). In particular $`Q_0`$ has just the $k$ symmetric generators for $`2P_i-m(w)`$. Write $g$ for their support gap, which vanishes exactly on the pure rays. With

```math
 t_e(w)=\frac{P_i(w)+P_j(w)-2w_{ij}}
                 {P_i(\mu)+P_j(\mu)-2\mu_{ij}}\quad(e=\{i,j\}),\qquad
 t=\min_e t_e ,
```

choose the open pair $`\widehat P,\widehat Q`$ of [tangents, section 5](tangents.md#5-open-sets-approaching-all-the-contacts). Here $`\widehat P`$ denotes the **convex hull** of the two images there. Its gap over $`\widehat Q`$ is $`\max(0,g(w-t(w)\mu)-\eta t(w))`$. Choose $`\eta\gt0`$ sufficiently small so all its contacts lie in $W$. The proof there needs only the gap and interior ball. It works before basis completion.

Take the pair

```math
          P=\pi^\top\widehat P+[0,-f],\qquad Q=\pi^\top\widehat Q,       \qquad (1)
```

identifying the form $f$ with its coefficient vector. The new support gap is the old one at $`\pi(w)`$ plus $`(-f(w))_+`$. Thus every contact belongs to $W$, by adding $`f(w)w_A`$ back. At $`w_A`$ the segment endpoint is zero and the entire first summand ties. This contact and the pure gap at $`\pi(v_B)`$ give support agreement over the anchor face at every $`v_B`$. The pair is full dimensional on the outer side after adjoining the segment. Indeed the contact set lies in the pointed cone $W$, so a proper affine hull of $P$ would give a line of contacts. Facet comparison gives a common dilation for all word translations. The [tight slope span](anchor.md#1-there-is-always-a-facet) gives a facet $`F=P^{w_A}=\pi^\top\widehat P`$. We describe lifts before the common dilation. Rescaling the physical image changes none of the supports in the test.

## 2. Open winners and both sets of slacks

For $X$ equal to $`P_0`$ or $`Q_0`$ let $`a_X`$ be its center and $`g_{Xl}`$ its generators. In the lift of $F$ take two weights $`\theta_X\ge0`$ summing to one. For each branch use

```math
 \begin{aligned}
       |z_{Xl}|&\le\theta_X,\qquad u_X=\theta_X a_X+\sum_l z_{Xl}g_{Xl},\\[0pt]
       \lambda_{Xe}&\ge0,\qquad
       \sum_e\lambda_{Xe}=\mu^\top u_X+C_X\theta_X .
 \end{aligned}                                                        \qquad (2)
```

The constants satisfy $`C_{P_0}-C_{Q_0}=\eta`$ and are large enough for strictly positive totals in each positive-weight branch. Project by $`\pi^\top`$ the sum of $`u_X-\sum_e\lambda_{Xe}t_e`$. This is exactly the homogenized pair of images. Take the segment separately to lift $P$ and fix its zero endpoint on $F$.

At $`v_B`$ we have $`t=0`$. The branch supports agree. One certificate $`y_B`$ uses the positive and negative parts of $`v_B^\top g_{Xl}`$ on the two box inequalities, $`t_e(v_B)`$ on the nonnegative coordinates and zero on the weight constraints. Summing against their slacks gives exactly the supporting slack. **Each multiplier depends on at most two membership bits of $B$**, since every pair and singleton does. The fixed generators for the pair terms include the individual pair readings.

Set $`\theta_{Q_0}=1`$. At each $B$ set $`z_{Q_0,i}=2\mathbf1_{i\in A_B}-1`$, and put the whole total $`C=C_{Q_0}+r/3`$ at $`e_*`$. Indeed at $`\mu`$ the generator readings are $`-1/3`$ and the signs sum to $`-r`$. Call the resulting physical point $`z_B`$. At

```math
                    w=w_A+\alpha v_B+\beta\mu ,
                    \qquad \alpha,\beta\gt0 ,
```

the $`Q_0`$ branch wins strictly since $`t(\pi(w))=\beta`$ and $`\pi(w)-\beta\mu=\alpha v_B`$. All its box signs are strict. Both endpoints of $`e_*`$ are absent from $`A_B`$. Perturb $w$ by a sufficiently small positive multiple of the pair unit at $`e_*`$. This keeps $f$ fixed and makes $`e_*`$ the unique minimum. Its own numerator changes at rate $`2/(r-1)-2\lt0`$, while every other rate is nonnegative. The strict conditions persist and $w$ was interior in $W$. Hence $`z_B`$ really is a strict winner on an open patch of actual normalized mixtures arbitrarily close to the indicated ray and ultimately to $`w_A`$.

**A small indicator lift.** Allow the $`Q_0`$ branch alone in (2), with all $`z_{Q_0,i}\in[-1,1]`$ summing to $`-r`$, and the simplex of $`\lambda_{Q_0,e}`$ with total $C$. Map these coordinates to indicators by taking the two box slacks divided by two, the nonnegative coordinates divided by $C$, and the fixed indicators on the other constraints. They lie in the unit box. Every positive support agrees with the support of the corresponding outer slacks. At the listed vertices this mapping gives the true binary indicators. Its whole projection avoids every forbidden face, since the corresponding points belong to $Q$ and the common dilation pays the translations parallel to $F$. This also covers any choice of minimizing pair in place of $`e_*`$ at a vertex. The lift costs $`O(d)`$.

Use this domain in the [coupling](paired.md#1-the-two-cones-and-the-contacts). At the listed preimages every slack in the resulting homogeneous vector $`x_B`$ depends on at most **one** bit of $B$. This includes all the indicator lift slacks, both coupling bounds per coordinate and the mass. The choice of the common minimizing pair and the fixed total are important here. Any extra box bounds on indicators have the same property.

## 3. Matching upper and lower thresholds

Fix a disjoint pair $`B,V`$ with $`|V|\ge4`$. Take a cell through $B$ fixing up to $`|V|-4`$ indicator bits. Among the single hits consider only $`B_j=B\cup\{j\}`$ for $`j\in V`$ that stay in the cell, and write $J$ for their indices. Each fixed bit can exclude at most one, so $`|J|\ge4`$. At any positive entry of $`T_B=y_B x_B^\top`$ at most three membership bits matter in all. Thus for at least one $`j\in J`$ the **same entry value** occurs in $`T_{B_j}`$. In fact

```math
                 \sum_{j\in J} T_{B_j}-\epsilon T_B\ge0
                            \qquad (0\lt\epsilon\lt1) .                \qquad (3)
```

The inequality is entrywise and the positive sum loses no support. The two readings are zero and $`-\epsilon`$ by [paired, (2)](paired.md#1-the-two-cones-and-the-contacts), after using unscaled physical directions or scaling the step consistently. For every $`j\in J`$, the new label $`b_j`$ gives a singleton multiplier positive only at that hit among these indices and the miss, and a box slack on the inner side positive only at the same hit. Both lists of vectors are independent including the nonzero miss. Thus (3) has rank $`|J|+1`$. The drop proof in [paired, section 3](paired.md#3-a-simultaneous-drop-on-both-sides) applies on this restricted positive list through $`\lfloor(|V|-4)/2\rfloor`$ simultaneous stages, with the same cones throughout.

For failure fix to absence all indices of $V$ except three distinct $`i,j,l`$, using one box indicator at each fixed label. Take the outer multiplier for the positive pair reading at $`\{p_i,p_j\}`$ and the inner box slack positive when $`b_l`$ is absent. Their product is positive at the miss. For it to be positive elsewhere in this cell, both filler labels must still be present and $`b_l`$ absent. This rules out **every** single hit in the cell, including those changing labels outside $V$. This gives the asserted threshold.

**Limit.** The rate test covers the whole mixture simplex, whereas (1) allows a support gap there. For example on a normalized mixture with $`f\lt0`$ the last segment alone gives a strict gap. The paired obstruction can coexist with $`O(d)`$ lift sizes on the listed vertices even when its full rectangular lower argument applies. Its use for the uniform problem would have to exploit further contacts in a common projection. This hand argument uses only the [same direct scope](incidence.md#scope-and-comparison). No priority claim.
