# A stronger budget from the same corner promises

**Separate derivation for the review.** Keep the [registered test](../../../../MODEL.md#the-registered-test), with $w$ bits per unsigned field, $`d=\binom{k}{2}`$ and $`N=2dw`$. Fix a lift with $s$ inequalities as in [the assigned statement](../cc-adversary/slots.md#statement). For each forbidden word choose any affine reading nonnegative on the projected polytope and strictly negative at that word. Write $a$ for the ordinary rank of their differences on equivalent required words.

For sufficiently large integers $m$ with $`4m\le r`$, the following stronger implication holds by the argument below.

```math
    a\,m^2(\log_2 m)^2\le 2^{-26}N
    \quad\Longrightarrow\quad s+1\ge 2^{m/512}. \qquad (1)
```

For any fixed polynomial cost this implies # A stronger budget from the same corner promises

**Separate derivation for the review.** Keep the [registered test](../../../../MODEL.md#the-registered-test), with $w$ bits per unsigned field, $`d=\binom{k}{2}`$ and $`N=2dw`$. Fix a lift with $s$ inequalities as in [the assigned statement](../cc-adversary/slots.md#statement). For each forbidden word choose any affine reading nonnegative on the projected polytope and strictly negative at that word. Write $a$ for the ordinary rank of their differences on equivalent required words.

For sufficiently large integers $m$ with $`4m\le r`$, the following stronger implication holds by the argument below.

```math
    a\,m^2(\log_2 m)^2\le 2^{-26}N
    \quad\Longrightarrow\quad s+1\ge 2^{m/512}. \qquad (1)
```

a=\Omega(N/((\log_2 k)^2(\log_2\log_2 k)^2))`$ by taking # A stronger budget from the same corner promises

**Separate derivation for the review.** Keep the [registered test](../../../../MODEL.md#the-registered-test), with $w$ bits per unsigned field, $`d=\binom{k}{2}`$ and $`N=2dw`$. Fix a lift with $s$ inequalities as in [the assigned statement](../cc-adversary/slots.md#statement). For each forbidden word choose any affine reading nonnegative on the projected polytope and strictly negative at that word. Write $a$ for the ordinary rank of their differences on equivalent required words.

For sufficiently large integers $m$ with $`4m\le r`$, the following stronger implication holds by the argument below.

```math
    a\,m^2(\log_2 m)^2\le 2^{-26}N
    \quad\Longrightarrow\quad s+1\ge 2^{m/512}. \qquad (1)
```

m=\lceil C\log_2 k\rceil`$ with # A stronger budget from the same corner promises

**Separate derivation for the review.** Keep the [registered test](../../../../MODEL.md#the-registered-test), with $w$ bits per unsigned field, $`d=\binom{k}{2}`$ and $`N=2dw`$. Fix a lift with $s$ inequalities as in [the assigned statement](../cc-adversary/slots.md#statement). For each forbidden word choose any affine reading nonnegative on the projected polytope and strictly negative at that word. Write $a$ for the ordinary rank of their differences on equivalent required words.

For sufficiently large integers $m$ with $`4m\le r`$, the following stronger implication holds by the argument below.

```math
    a\,m^2(\log_2 m)^2\le 2^{-26}N
    \quad\Longrightarrow\quad s+1\ge 2^{m/512}. \qquad (1)
```

C/512`$ greater than the degree and using # A stronger budget from the same corner promises

**Separate derivation for the review.** Keep the [registered test](../../../../MODEL.md#the-registered-test), with $w$ bits per unsigned field, $`d=\binom{k}{2}`$ and $`N=2dw`$. Fix a lift with $s$ inequalities as in [the assigned statement](../cc-adversary/slots.md#statement). For each forbidden word choose any affine reading nonnegative on the projected polytope and strictly negative at that word. Write $a$ for the ordinary rank of their differences on equivalent required words.

For sufficiently large integers $m$ with $`4m\le r`$, the following stronger implication holds by the argument below.

```math
    a\,m^2(\log_2 m)^2\le 2^{-26}N
    \quad\Longrightarrow\quad s+1\ge 2^{m/512}. \qquad (1)
```

n=\Theta(k)`$. The exponent and constant are convenient choices. The changes from [the parent proof](../cc-adversary/slots.md) are scheduling by the first use of an edge, controlling the price of a single signed digit and using a different list of tight masks to bound the number of relevant digits. The background and compensation use the parent's construction. The list and table estimate adapt [the earlier dimension check](../cc-check-dimension/table.md). This strengthening has no separate independent verdict.

## Pay for a fixed set of digit positions

Round the variable size down to $`M=2^\ell`$, $`\ell=\lfloor\log_2 m\rfloor\ge24`$. Use

```math
 b=3\ell,\quad t=10\ell,\quad W=12\ell,\quad
 B=\lfloor w/W\rfloor,\quad T=2^{t-b}=M^7,\quad L=256M^2.
```

Take $B$ disjoint aligned blocks of $W$ bits in each field. A position consists of both fields of one edge in one block. At such a position denote the columns of the linear parts of **all** readings by $`P_h,Q_h`$ for positive and negative local bit $h$. Use the list

```math
 E_h=P_h+Q_h,\qquad D_h=P_{h+1}+Q_h-P_h,\qquad b\le h\lt t .
```

These vectors lie in the response space of dimension $a$ by the [kernel calculation](kernel.md), or directly by using a clique of weight one in that block with the indicated edge encoded by the endpoints below at $u=1$. For every integer $`0\lt u\lt 2^b`$, the two realizations of each change are

```math
 \begin{aligned}
 E_h&:\quad (u,0)\ \longrightarrow\ (u+2^h,2^h),\\[0pt]
 D_h&:\quad (2^h,2^h-u)\ \longrightarrow\ (2^{h+1},2^{h+1}-u).
 \end{aligned}
```

Both endpoint pairs decode to $u$. In the second change the negative field adds exactly the previously clear bit $h$. This requires $u$ positive.

Use the [scheduling lemma](schedule.md) with $`v=4M-1`$, $`g=\binom v2`$ and $`J=16\cdot7\cdot24=2688`$ jobs per selected position. Its hypothesis holds. Indeed $`w\ge d\ge 2W`$ for large $m$, so $`1/(dB)\le4W/N`$. Also $`g\lt8M^2`$, $`R=4g(J+1)\lt 2^{17}M^2`$ and $`H_R\le 1+\ln R\le3\ell`$. Hence

```math
 (J+1)g\frac{aH_R}{dB}
 \le 2689\cdot 8\cdot 3\cdot48\,\frac{aM^2\ell^2}N
 \lt \frac14
```

under (1)'s hypothesis. The sentinel term costs less than another quarter. We obtain one block and $v$ labels with disjoint families outside their selected positions.

At each selected position consider the errors from replacing an actual digit price by its decoded value at the positive top-bit price,

```math
 A_h=P_h-2^{h-t}P_t,\qquad C_h=Q_h+2^{h-t}P_t.
```

In any one assigned family both errors on levels from $b$ up to but excluding $t$ have expansions with coefficients of absolute value at most two. In fact $`A_t=0`$ and

```math
 A_h=(E_h-D_h+A_{h+1})/2,\qquad
 C_h=(E_h+D_h-A_{h+1})/2.
```

The coefficient bound follows downwards since both switches have coefficient bound one in that same family. This controls even prices growing faster than any fixed geometric sequence. It makes no assumption about sizes of decoded linear terms.

Reserve only for the following levels at each selected position,

```math
 \mathcal H=\{b+j\ell+i:0\le j\le6,\ 0\le i\lt24\}
              \subseteq [b,t).
```

For each level use eight jobs for $`A_h`$ and eight for $`C_h`$, four per sign of half the vector, using the [orientation rule](schedule.md#from-families-to-a-common-choice-of-endpoints). These are exactly $J$ jobs. From the same fixed start the available reduction on each row $y$ is at least $`2w_y`$, where

```math
 w_y=\sum_{\text{selected positions}}\sum_{h\in\mathcal H}
          \left(|(A_h)_y|+|(C_h)_y|\right).
```

Both signs are prepared before any row is chosen. The jobs use distinct positions. Even if all switches vanish the reasoning applies, using empty families.

## One starting word and common columns

For a cut $S$ use the homogeneous loss on decoded edge arrays

```math
 \mathcal L_S(x)=\frac{\sum_{i\lt j}x_{ij}}{\binom r2}
 -\frac{\sum_{i\in S}\sum_{j\ne i} x_{ij}}{r-1}
 +\sum_{\substack{i\lt j\\[0pt] i,j\in S}}x_{ij}.
```

Its sign on a nonnegative nonzero array is the registered sign. On a clique with $j$ hits it equals $`(j-1)(j-2)/2`$. Call loss zero tight. Among the selected labels take $`3M`$ variables arranged as $M$ pairs and $M$ neutrals, a marker $p$ and $`M-2`$ helpers $I$. Take $`r-M`$ further labels $P$ outside the selected labels. Each row cut consists of $p$ and one member of every pair. Let $G$ include all edges between variables and all edges from a variable to a helper or the marker.

A positive common background $K$ tight on every cut is needed to realize the switches. Split all labels outside the pairs and marker into at most twelve groups of size at most $`\lfloor(r-3)/2\rfloor`$. This is possible since there are at most $`3r`$ such fillers. Use these cliques, always completing to size $r$ with fillers.

* Include the marker and each choice of one or two groups.
* Include the marker, a paired label and a group for each such choice.
* For each two paired labels include both and, if from different pairs, include the mate of the first. Omit the marker.

There are enough fillers since $`3r-2M-1\ge r`$. Every clique has one or two hits, and their sum covers every edge, including marker edges. Thus $`1\le K_e\le78+24M+\binom{2M}{2}\lt 2^b`$, independent of $r$. Encode $`u=K_e`$ in every block using the prescribed starting endpoints and otherwise $`(u,0)`$. The upper unused bits are zero. The decoded sum over blocks is a positive sum of tight cliques, since each block contributes a positive power of two times $K$.

For each $M$-subset $D$ of the variables let $`U_D`$ be the sum of the indicators of these $`2M+1`$ cliques,

```math
 P\cup D,\qquad P\cup I\cup\{p,i\}
                  \quad(i\text{ a variable outside }D).
```

The latter cliques have one or two hits. Thus the loss depends only on $`|D\cap S|`$ by the same quadratic formula. The entries of $`U_D`$ on $G$ are binary pair products on variable edges and complementary membership bits on the other edges. Every variable occurs exactly once, so all variable-to-padding multiplicities are one. Padding pairs have multiplicity $`2M+1`$, pairs within the helpers and marker or between those and the padding have multiplicity $`2M`$. All remaining edges off $G$ have zero multiplicity.

Add $`2^t U_D`$ in the selected block to get a common required column $`z_D`$. On $G$ this sets a positive top bit when required, with no reserved change present. Elsewhere the multiplicity $j$ is fixed. Put $`z=j\bmod 2`$ and add $`(j+z)2^t`$ to the positive field and $`z2^t`$ to the negative field. The first addition starts above $t$ since $`j+z`$ is even. The second uses at most bit $t$, previously clear. Even the highest carry fits since $`j+z\le2M+2`$ and $`W-t=2\ell`$. The same is true after any reserved changes. This preserves the decoded array at every choice of endpoints.

Fix an anchor $`D_0`$ consisting of one complete variable pair and $`M-2`$ neutrals. It has one hit on all rows. Every discounted version of $`z_{D_0}`$ is required. In particular $`H_y(z_{D_0})\ge2w_y`$ for every row. No such discounted version will be used as a column in the lift.

## A tight list with a fixed set of possible digits

Fix two neutrals $f,h$ for the whole table. Given $S$, choose distinct variable hits $u,v$. For any disjoint $D$ containing $f,h$, use swaps $`f\to u`$ and $`h\to v`$ numbered one and two. The mixed difference is independent of the remaining labels,

```math
 \Delta=U_D-U_{D_1}-U_{D_2}+U_{D_{12}}
       =e_{fh}+e_{uv}-e_{fv}-e_{hu},\qquad
 \mathcal L_S(\Delta)=1.
```

The compensation terms are affine and cancel. For each hit count $`\lambda=1,2`$ choose a reference variable mask of that count. List all masks of the same size and hit count within two swaps of it, including the reference. Append two more masks, allowing repeats. From all neutrals, perform both swaps for the first. For the second replace a third neutral by $u$. They cover both positive edges of $`\Delta`$. Every listed mask is tight. The length satisfies

```math
 q\le 2\left(1+2M^2+\binom M2\binom{2M}2\right)+2\le4M^4,
 \qquad T\ge4(q+1)L .
```

In the selected block the payload, in units of bit $b$, will be

```math
 Y=(T-qL)U_{D_0}+L\sum_{D\ \mathrm{listed}} U_D-\Delta. \qquad (2)
```

Off $G$ this is the same fixed addition as for the common columns. On $G$ it lies in $`[0,T+1]`$ since the two extra masks cover the positive trade. Its loss is minus one. It remains to encode it using the reserved levels.

For a reference mask and its variable hit set, divide the variables by reference membership and hit status, in order inside-hit, inside-miss, outside-hit, outside-miss. The four sizes are $`\lambda,M-\lambda,M-\lambda,M+\lambda`$. Require inclusion of at most two specified variables, with class counts $`n_1,n_2,n_3,n_4`$. For the list around this reference the count satisfying these inclusions is

```math
 \sum_{\substack{i,j\ge0\\[0pt]i+j\le2}}
 \binom{\lambda-n_1}{i}\binom{M-\lambda-n_2}{j}
 \binom{M-\lambda-n_3}{i-n_3}\binom{M+\lambda-n_4}{j-n_4}. \qquad (3)
```

Delete $i$ hits and $j$ misses while protecting the required inside labels. Insert as many of each kind including the required outside labels. Negative lower indices contribute zero. Empty requirements count the list. Two required labels count the pair entry, and subtracting a one-label count from the list size gives a complementary bit count.

Each nonzero summand in (3) is a polynomial in $M$ of degree at most four, with denominator dividing $`2^4`$. It is a product of at most four constant or linear factors before division, each with sum of absolute coefficients at most six. Thus the sum of absolute coefficients is at most $`6\cdot6^4`$ for one reference. Including both references and the extras gives the bound $`B_*=12\cdot6^4+2`$ for $q$ or a membership count, and $`2B_*`$ suffices for a complementary count. These bounds apply separately to each choice of the discrete classes and extra-mask indicators, regardless of how they depend on the row.

Consequently every entry on $G$ in (2) has the form

```math
             Y_e=\chi M^7+\sum_{j=0}^6 c_j M^j,
 \qquad \chi=(U_{D_0})_e,\quad c_j\in\mathbb Z,\quad
 |c_j|\le 3\cdot256B_*+1\lt2^{24}.
```

Indeed the lower terms come from $`256M^2`$ times a listed count minus $`256M^2q\chi`$ and the signed trade. Put $`\chi`$ in positive bit $t$. Put the magnitude of each $`c_j`$ in the field determined by its sign, starting at $`b+j\ell`$. Since $`\ell\ge24`$ there is no overlap, no carry between groups and no overlap with the low background. These digits use only $`\mathcal H`$ below $t$. Cancellations are legal even at a zero entry. The resulting word $y$ decodes to a nonnegative nonzero array of strictly negative loss, including the background, so it is forbidden.

## From a forbidden word to the lower bound

Write $`s_D=H_y(z_D)\ge0`$. This is affine in $`U_D|_G`$ with linear part $F$ given by the row's positive top prices. The anchor bound and strict separation give

```math
 \begin{aligned}
 0&\gt \frac{(T-qL)s_{D_0}+L\sum_{D\ \mathrm{listed}}s_D-F(\Delta)}{T}+\xi,
                   \qquad |\xi|\le w_y,\\[0pt]
 (T/2-qL)s_{D_0}+L\sum_{D\ \mathrm{listed}}s_D&\lt F(\Delta).
 \end{aligned}
```

For the first line all bits outside the selected block and its changing edges are identical, the affine weights sum to one, the top price has zero error and each lower signed digit costs its corresponding error at most once. The second line uses $`\xi\ge-s_{D_0}/2`$. In particular $`F(\Delta)\gt0`$. Divide every reading in the row by this quantity, retaining notation for the normalized readings. Each listed reading is now below $`1/L`$.

For any other one-hit or two-hit mask, match the differing labels to those of the reference within each hit class. Applying any subset of these disjoint swaps preserves the hit count. The reading is a quadratic $R$ in the swap bits since products of two memberships and individual complements have degree at most two. For $`j\ge2`$ swaps,

```math
 R(\mathbf1)=\sum_{i\lt i'}R(e_i+e_{i'})
 -(j-2)\sum_i R(e_i)+\binom{j-1}2 R(0).
```

Check on the constant, singles and pairs. Dropping the nonpositive term bounds this by $`(j-1)^2/L`$. With at most one swap use the list directly. Hence every one-hit and two-hit reading is at most $`1/256`$. For every disjoint $D$ containing $f,h$, the common mixed difference gives

```math
 s_D=1+s_{D_1}+s_{D_2}-s_{D_{12}}\ \in\ [255/256,258/256].
```

Take $`l=M/4`$. Rows indexed by $l$-subsets of the first $`4l-1`$ pairs choose first labels on their subset and second labels everywhere else, together with the marker. A column uses the first labels of its $l$-subset padded by a fixed set of $`M-l`$ neutrals including $f,h$. Hits count exactly the intersection size. Fix **one lift preimage per column** $`z_D`$. By affine Farkas on the nonempty lift the normalized readings on this common table are a sum of at most $`s+1`$ nonnegative products, one for each inequality slack and one for the nonnegative constant. The equation residuals vanish. This step allows unbounded fibers.

Use the [elementary product estimate, equation (1)](../cc-check-dimension/table.md#an-elementary-check-of-the-exponential-estimate) with $l$ as above. Each product is bounded by two on disjoint pairs. Summing the estimate gives

```math
 \frac{255-18}{256}\le8(s+1)(2l+1)2^{-l/32}.
```

Since $`l\ge m/8`$, this proves (1) for all sufficiently large $m$. It uses one choice of readings made **before** the positions, columns and forbidden words are selected. The table estimate is also implied with different constants by [Braun, Fiorini, Pokutta and Steurer, Lemma 4, equation (5)](https://arxiv.org/pdf/1204.0957v3#page=10).

## Separate verification limits

[Digits.lean](Digits.lean) proves the two signed expansion bounds for a common linear combination map given the unit bounds on both kinds of switches. Local level zero in that file is physical level $b$ of the block. [Schedule.lean](Schedule.lean) handles simultaneous assignment given the reciprocal charge bound. [Kernel.lean](Kernel.lean) handles the inclusions described in [the rank calculation](kernel.md). All seven checked theorems report only `propext`, `Classical.choice` and `Quot.sound`. The geometric construction, counts, transfer and asymptotics are hand arguments.

[verify.py](verify.py) compares (3) with direct enumeration in 760 cases at $`M=4,8`$, including empty and one-label requirements. It interpolates $256$ times each count on five points using exact rational arithmetic, tests further evaluations and checks 1,680 distinct signed types over four scales, including combinations of type data that need not occur together. It checks 5,790 endpoint pairs with padding, 1,020 exact expansions including rapidly growing prices and 4,357 schedules satisfying the reciprocal test, 2,055 with repeated deadlines. These finite tests do not establish asymptotic bounds.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-check-equivalent
python3 -B "$d/verify.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && for f in Kernel Schedule Digits; do "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1; done)
```
