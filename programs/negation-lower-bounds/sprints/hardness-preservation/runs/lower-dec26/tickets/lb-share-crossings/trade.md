# Moving the first crossing in an ordered table

Use the [K3 notation](first.md). Count zeros and rejections and write $`H=\lfloor .501w\rfloor`$. The graph cutoff $a$ at a tree word means rejection on $`s\ge a`$ missing edges. This uses only the sum of the two permitted counts. All comparisons of data in this note are exact integer comparisons.

**Candidate construction.** At every sufficiently large length there is a single increasing control which matches the K3 counts and every named incidence at all total zero weights through $H$, yet gives zero rejections at the split $`(t,u)`$. For $`r\ge1.99Q`$ it can also match the entire K3 graph pivotal profile, every named graph position and every remaining weight on the same output. There are two versions with identical full pin data **to each other**, assigning different graph weights to the first crossings. No equality to K3 of the remaining pin data above $H$ is claimed.

The length condition for the graph pivotal extension occurs infinitely often. For example, along $`n=2^a`$ take the fractional parts of $`\log_2(a^2(\log_2 a)^3)`$ tending to $`.999`$. The [original subsequence calculation](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/integers.md#the-simultaneous-pin-equations-have-integral-word-assignments) gives $`r/Q\to2^{.999}`$ by the prime number theorem.

## 1. Assign the crossing rows

Let $`P_h`$ be the K3 pivotal count of one graph position with $h$ zeros elsewhere, before padding. It is independent of the chosen position. A cutoff $a$ on one tree word of weight $v$ contributes $`\binom{Q-1}{a-1}`$ to $`P_{v+a-1}`$ and nothing at any other index, for $`1\le a\le Q`$. In particular $`P_{J-1}=uM/Q`$ and all earlier values vanish.

Initially take $`P_h`$ tree words of weight $h$ with cutoff one for each $`h\le H`$. For the global pivotal extension use the [previous crossing allocation (11)–(12)](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/crossings.md#allocate-the-crossings-to-individual-tree-words) for the rest, translated to zeros. The cited allocation has exactly the same initial prescription, and its remaining rows have tree weight above $H$. It uses at most $`\exp(-\omega((\ln w)^2))\binom rh`$ rows of each weight $h$, always with $`h\ge w/3`$ and $`r-h=\Omega(Q)`$. We use the numerical allocation only.

Require the chosen rows to form an antichain. Each row of weight through $H$ must contain a fixed spare terminal block entirely. Every row must avoid all bits of a fixed path of $j$ seeds forcing one branch to pass, disjoint from that block. The latter path takes a fresh seed and a child recursively, then two of the last triple. Even if a single bit anywhere becomes a zero the path still works since $`b\gt1`$. Thus the tree rule from the [repair lemma](repair.md) outside its prescribed event $D$ can never reject on any of these rows.

For the antichain use $`2d`$ additional tree positions as tags with $`d=\lceil 3\log_2(r+2)\rceil`$. Give different ranks distinct patterns of weight $d$. Within one pattern use only its assigned tree weight. Reserve six more patterns of the same weight for section 2. The remaining free length after forcing the spare block, path and tags is $`f=r-O(mj+d)`$. No padding is used. At $`w/3\le h\le H`$ a prescribed pattern and these constraints still leave at least $`\binom rh\exp(-O((mj+d)\ln w))`$ choices by fixing positions successively.

Here are bounds justifying the supply and a later division, also when $`r\lt1.99Q`$ for the initial ranks.

* For $`a\le H+1`$, the number of active-cube inputs at weight $a$ whose graph rejects is at most $`e^{-.5w}\binom ra`$ eventually. Indeed if the graph has $s$ missing edges then $`w/2\le s\le .502w`$. By greedily pairing incident edges, rejection forces a matching of at least $`w-s`$ edges. Each removed pair saves one vertex in a cover and rejection needs cover size at least $`w-\lceil w/2\rceil+1`$. A union bound over the matching positions gives the probability bound
```math
\binom{s}{w-s}\prod_{i=0}^{w-s-1}\frac{\binom{w-2i}2}{Q-i}.
```
Here $`\ln\binom{s}{w-s}\le .004w\ln(e\cdot .502/.004)\lt .024w`$. For $`v=w-s\ge .498w`$ the log product is at most $`2\sum_{i=0}^{v-1}\ln(1-2i/w)+O(1)`$. Stopping at $`\lfloor .498w\rfloor`$ bounds this above by $`(-.996-.004\ln .004)w+o(w)\lt-.96w`$. The unrestricted ratio $`\binom Qs\binom r{a-s}/\binom ra`$ is at most $`\binom as(Q/r)^s\exp(O(1))`$ by expanding falling factorials. Since $`r\ge Q-2m`$ and $`a-s\le .002w`$, its log is below $`.02w`$ eventually. Summing over $s$ proves the estimate with room. It bounds $`P_h`$ at $`a=h+1`$ by marking the specified pivot in the rejecting endpoint, allowing a polynomial loss for the adjacent rank.
* For the global extension the upper ranks also have room for the path constraint. If $`h\le 100w`$, avoiding the path costs only a factor $`\exp(-o(1))`$, but forcing the whole spare block could cost more than the quoted rarity. **For rows above $H$ omit the spare-block requirement**. Keep the path and tags. The omission has no effect through $H$ or on incomparability. Tags cost $`\exp(O((\ln w)^2))`$ at worst. For $`h\gt100w`$ the loss from the path is at most $`\exp(O(mj))`$ since $`r-h=\Omega(Q)`$. At these weights the prior allocation actually uses at most an exponentially small fraction in $w$. For the main interior allocation this follows from the clique union bound $`2^w(1-h/(r+Q-1))^{\binom{\lceil w/2\rceil}2-1}`$ on the pivotal fraction since the total other zeros are at least $h$. The pivotal edge must belong to every new clique when restored, and sampling without replacement only improves the bound. The allocation loses only a polynomial factor at the mode. The interior remainder uses polynomially many words and the outer one-side bound has exponential slack in $Q$ in the cited calculation. This proves the required capacity.

Thus the spare requirement applies to all prescribed rows **through** $H$. For regular quotas at each rank order the remaining fixed-weight words by binary code and take a consecutive segment for each cutoff, using disjoint segments.

## 2. Two different first allocations with all the same pin counts

In the following modification let $`g=2f`$ and $`T=g\binom Q2`$, with $f$ the free length on the initial ranks. Both $`P_{J-1}`$ and $`P_J`$ exceed any fixed polynomial eventually. For the second assertion add one tree zero in the other, entirely passing branch of a first crossing. This preserves disagreement and an unchanged graph pivot. The multiplicity of this deletion inverse is at most $r$.

Reserve three groups of special rows as follows. Entries in the last two columns are cutoffs.

| Tree zeros | Rows | First version | Second version |
|---|---|---|---|
| $`J-2`$ | $g$ | $3$ | $2$ |
| $`J-1`$ | $`(Q-1)g`$ | $1$ | $2$ |
| $J$ | $T$ | $1$ | $0$ |

Charge these rows against the old allocation by taking away $`(Q-1)g`$ ordinary cutoff-one rows at $`J-1`$ and $`(Q-1)^2g`$ at $J$. Indeed the first version adds at these two indices respectively those same numbers of pivots, using
```math
g\binom{Q-1}2+T=(Q-1)^2g.
```
No other pivotal index changes. The released quotas are available since $`J+1\le H`$ eventually.

For each special group use its own two complementary tags, distinct from all other tags. Under each of the two tags use the same union of full cyclic orbits of the $f$ free coordinates at the required weight. All sizes are multiples of $`2f`$. There are enough full orbits since the free weight $v$ is $`w/2+o(w)`$ and short orbits contain at most $`\sum_{l\mid\gcd(f,v),\,l\ge2}\binom{f/l}{v/l}=o(\binom fv)`$ words by the binomial product bounds. Each tree bit has mean incidence per row affine in the tree weight across the three groups. On fixed positions it is constant, on tags it is one half and on free positions it is the free weight divided by $f$.

Switching from the first version to the second changes only total weight $J$. On graph counts $`2,1,0`$ the signed changes are
```math
T,\quad -2T,\quad T .\qquad (12)
```
Their sum and first graph moment vanish. Graph-position symmetry gives zero change on every individual graph incidence. The affine means give zero change on every tree incidence too. Thus the two versions have identical pins at **all ranks**, independently of any common completion off the three groups. The first version puts all the first crossings at one missing edge. The second uses some rows with two missing edges. Neither uses the actual $u$.

## 3. Fill the tree-only contribution

Let $D$ be the family of strict tree supersets of the designated rows of weights at most $H$, including the three special groups. It is an increasing event, disjoint from all prescribed rows and requiring the spare block. On tree weights $`h\le H`$ we need only the following bound,
```math
A_h(D)\le e^{-.3w}\binom rh . \qquad (13)
```
Indeed each participating rank $`v\ge J-2`$ has at most $`e^{-.49w}\binom rv`$ designated rows by section 1, including polynomial changes. Multiply by $`\binom{r-v}{h-v}`$ and use $`\binom hv`$ for the ratio after dividing by $`\binom rh`$. As $`h-v\le .002w`$ the loss is at most $`e^{.02w}`$ per rank. The event is absent before $`J-1`$.

To determine the required tree-only counts use polynomials in $z$ enumerating active total zeros. Let $`M(z)`$ count K3 rejections and $`M_i(z)`$ count those containing tree position $i$. Let $`C,C_i`$ count the same quantities **on the prescribed rows using their specified graph rules** in the first version. Each row $X$ of cutoff $a$ contributes $`z^{|X|}\sum_{s\ge a}\binom Qs z^s`$ to $C$ and contributes this to $`C_i`$ when it includes $i$. Define the required tree polynomials through degree $H$ by
```math
A=(M-C)/(1+z)^Q,\qquad A_i=(M_i-C_i)/(1+z)^Q. \qquad (14)
```
The coefficients are integers by the constant term of the divisor.

The incidence sum has the required tree weight at each coefficient. To see this, take any graph position and let $`Z_h`$ count rejections containing it on rank $h$. Successive pins give
```math
Z_{h+1}+Z_h=M_h+P_h,\qquad Z_0=0 .
```
The same holds for the row contribution with $C$ in place of $M$, with the **same** $`P_h`$ through $`h=H-1`$. Thus the difference in graph incidences is $`z(1+z)^{Q-1}A`$ through degree $H$. Subtract all $Q$ such incidences from the total weights by applying $`z\,d/dz`$ of the count polynomials in (14). This gives $`\sum_i A_i=z A'`$ through that degree.

These tree coefficients differ by at most $`e^{-.2w}\binom rh`$ from the corresponding data of $U$, vanishing in difference below $J$. Before division the K3 excess is bounded by the count of rejecting graphs including all tree choices in section 1. For the prescribed rows the extra graph factor at rank $h$ from rank $v$ costs, relative to $`\binom rh`$,
```math
\binom Q{h-v}\binom rv/\binom rh
\le (2h)^{h-v}/(h-v)!
\lt e^{.02w}
```
for $`h-v\le .002w`$ eventually, by adjacent ratios and $`Q\le2(r-h)`$. The absolute coefficient of $`z^l`$ in the inverse is $`\binom{Q+l-1}l`$. The same bound $`(2h)^l/l!`$ applies to its cost with the tree-layer ratio, since $`Q+l\le2(r-h)`$ in range. All terms start at $J$ or later so $`l\le .002w`$. Polynomial summation losses fit the claimed exponent. This also bounds each individual incidence discrepancy by the same calculation before signed division.

Throughout the relevant range $`J-1\le h\le H`$ the scale (6) is at least
```math
\binom N{h-s_*}\ge e^{-o(w)}\binom rh ,
```
since fixing $p$ specified bits with $`s_*`$ zeros costs at most $`\exp(O(p\ln w))`$ by sequential sampling. Thus (13)–(14) meet the [repair lemma](repair.md). It supplies an ordered tree rule including $D$ which realizes (14) and is zero on all the designated rows by the protected path and incomparability.

## 4. One output

If necessary truncate the tree-only rule to the upward closure of its winners at weights at most $H$. Add all strict supersets of every designated row, at all graph counts. This does not change that rule through $H$, by (13) and its inclusion of $D$. It still vanishes on the designated rows. Finally give those rows their specified graph cutoffs. Equivalently take the OR of the tree rule with each row's upward cone conjoined with the row's graph test. No two rows are comparable. The output is increasing in every bit, with precisely the assigned graph pivots. Its total counts and all tree incidences through $H$ follow from (14), and all graph incidences there follow from the recurrence for $Z$. Equation (12) permits either version on the same background.

Complementing inputs and output yields the increasing answer in the original ones convention. Ignoring the suffix convolves the data with its binomial row, which preserves all the claimed prefix and full equalities, including the pins in the suffix itself. A statement through $H$ refers to **total** zeros including a fixed zero if present. In particular both pin values are covered at every remaining zero weight below $H$.

For a separate comparison one can set all active totals above $H$ to rejection in **both** K3 and the control. They remain increasing and then agree on every named pin at every remaining weight, including after padding. The former still has the actual $M$ words at $`(t,u)`$, the latter none. This comparison changes the later target data. It isolates precisely why the earlier data and order, even on one whole cube, do not by themselves force the entry.
