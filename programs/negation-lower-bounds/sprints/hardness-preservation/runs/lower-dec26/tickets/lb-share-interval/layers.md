# Exact transfer without individual tree pins

Use the [fixed K3 family](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). Write $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`A=\lfloor Q/2\rfloor`$, $`B=Q-A`$, $m$ for the common prime seed size, $`j=\lfloor\log_2(Q/m)\rfloor`$, $`r=2m(2^j-1)`$. Then $`Q-2m\le r\le2Q`$. Use zero sets and rejection throughout, so the answer is increasing. The tree zero weight is $h$. Of the missing edges let $i$ be in the first class and $l$ in the second, with $`s=i+l`$ and total $`v=h+s`$ on the active cube. In this note $`v\le100w`$. All estimates hold for sufficiently large lengths, and logarithms in estimates are natural.

Let $`p_s`$ be the fraction of graphs on which HALF-CLIQUE rejects with exactly $s$ edges missing. Write $`U_h,D_h`$ for the numbers of tree words at weight $h$ on which respectively both branches fail or they disagree. Put $`C_h=\binom rh`$, $`u_h=U_h/C_h`$, $`d_h=D_h/C_h`$. The ideal real number of rejecting tree words per graph is $`U_h+D_h p_s`$ after averaging on the graph layer. Within that layer, a named graph bit has the same incidence fraction as any other by vertex transitivity.

## 1. Three integer observations

For a candidate let $`x_{h,i,l}`$ be the number of rejecting tree words for a graph of counts $`i,l`$. At each $v$ define
```math
W_{i,l}=\binom Ai\binom Bl,\qquad
b_{i,l}=W_{i,l}(1,i/A,l/B). \qquad (1)
```
The three required integers are the total rejection count and the two counts of rejections containing a specified missing edge in the respective classes. They are exactly the following equations with the **actual** denominators,
```math
\sum_{h+i+l=v} b_{i,l}\,x_{h,i,l}
=\sum_{h+s=v}\binom Qs(1,s/Q,s/Q)(U_h+D_h p_s). \qquad (2)
```
The second and third coordinates of (1) are integers, for instance $`\binom{A-1}{i-1}\binom Bl`$ in the second coordinate with zero for $`i=0`$. In particular there is no divisibility assumption on the right beyond the labeled target itself. Subtraction from the first coordinate gives the other pin value. Equivalently use totals and graph pivotal counts, since for totals $`M_v`$ and incidences $`Z_v`$ of any edge the pivot count at other weight $v$ is $`Z_{v+1}+Z_v-M_v`$. All comparisons through a total include a pinned zero in that total. The ignored suffix convolves each series with $`(1+z)^{n-r-Q}`$, invertible at every prefix because the constant term is one.

Take lexicographic initial segments of tree sets for every cell, preferring inclusion at the first differing position in a fixed order. An exact criterion is integer sizes between zero and $`C_h`$ satisfying (2), nondecreasing in each graph count at fixed $h$, whose lexicographic families have upper shadows of size at most $`x_{h+1,i,l}`$ when the next rank is in range. Indeed the one-step upper shadow is itself initial. Its membership test removes the last element of the sorted set and tests that earliest subset. The Kruskal–Katona theorem gives necessity by minimizing this shadow (complement and reverse the ground-set order to use colex). Sufficiency uses just the displayed lexicographic choices. Declare all larger active totals rejecting. This is where omitting named tree pins matters. We use only sufficiency below.

## 2. Local integer rounding

The following repair lemma is independent of the tree test. On each total $v$ suppose (2) holds with real entries. Allow rounds in the triangular region $`0\le i+l\le v-H_v`$, leaving the remaining entries already integral, for some integer $`0\le H_v\le v-1`$. A diagonal can instead be completely integral. There is an exact integer rounding changing each allowed entry by at most $`w^{12}`$.

Process the allowed pairs in decreasing $`i+l`$ until only total graph sizes zero and one remain. At each step round down the current value. Pass its fractional part to three nearby smaller pairs so their combined change in the three observations equals what was removed. For $`i,l\ge1`$ take
```math
(i-1,l),\quad (i,l-1),\quad (i-1,l-1).
```
In the unweighted coordinates $`(1,i,l)`$ use multipliers $`1,1,-1`$. For $`i\ge2,l=0`$ take
```math
(i-1,0),\quad (i-2,0),\quad (i-2,1)
```
with multipliers $`2,-1,0`$. Reflect the last case on the other axis. Multiply each nonzero multiplier by the old $W$ divided by the receiving $W$ and by the fractional part. This is exact by (1), with the new tree rank determined by $v$. All receivers are still allowed. These ratios are at most $`Q^2`$ by the adjacent binomial ratios. At most $`(100w+1)^2`$ sends can affect any one entry. Rounding the current value transmits less than one unit of that entry regardless of previous receipts. The accumulated absolute change is therefore below $`w^{12}`$. At the last three cells the observation columns are
```math
(1,0,0),\qquad(A,1,0),\qquad(B,0,1).
```
They have determinant one. Their remaining right side is integral, so the current values are already integers. This proves the lemma. Nonnegativity and order have to be paid for by margins before applying it. Here a rectangular array rounded independently in each cell would give much larger errors in the observations.

## 3. A sufficient shadow bound

Let $b$ be the minimum number of zeros defeating a seed, $`t=jb`$ the minimum defeating one branch, and $`L=t\ln w`$. These numbers are polylogarithmic in $w$, and $`b=\Omega(\sqrt m)`$ by disjoint translates of the identity witness. For each fixed graph pair suppose the normalized integer fractions $`a_h=x_{h,i,l}/C_h`$ satisfy the following conditions through the ranks being used.

* If $`h\lt2t`$ they vanish.
* At $`h\ge2t`$ they are within relative $`w^{-3}`$ of
```math
u_h+d_h f_h ,\qquad
f_h=0\ \text{or}\ w^{-C}\le f_h\le1, \qquad (3)
```
where $C$ is any fixed constant and $`f_h`$ is nondecreasing in $h$.

Then the upper shadow criterion of section 1 holds. A zero tree rank in the first condition refers to the fraction, so it is harmless if nonzero fractions start only later.

### Growth of the tree probabilities

Use the minimal failure witnesses in [the branch calculation](https://github.com/amcnamara/research-complexity/blob/ea78850c61ca62736a3b668347292a2175d34f32/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order/exclusion.md#2-a-near-minimum-tree-cost). Let $`z_h`$ be the fraction failing a specified branch under the uniform tree layer. Its minimal words have size at least $t$, those of simultaneous failure at least $`2t`$. For each event there are at most $`(K m)^a`$ witnesses of size $a$ for an absolute $K$, by recording the pruned tree choices, positive seed sizes and local selected bits. There are at least $`m^j`$ witnesses at size $t$ for one branch and $`m^{2j}`$ at size $`2t`$ for both. Indeed each of the selected seeds on a minimum path has $m$ distinct cyclic translates of a minimum failure, since $m$ is prime and the failure set is nonempty and proper. The seed has a passing singleton-deletion word by the disjoint witnesses.

For a prescribed set of $a$ bits write $`P_h(a)=\binom{r-a}{h-a}/C_h`$ for its inclusion probability. Uniformly for $`h\le100w`$ and the minimum size $`k=t`$ or $`2t`$ with $`h\ge k`$, the following hold for the fraction $`g_h=z_h`$ or $`u_h`$ respectively,
```math
g_h\ge(1-o(1))m^{k/b}P_h(k),\qquad
g_{h-1}\le\left(1-\frac{k-o(1)}h\right)g_h. \qquad (4)
```

To see this, given any contained minimal witness of size at most $`5t`$, the chance of another selected zero anywhere inside its seed blocks is $`O(tm h/r)`$, by conditioning on inclusion. The chance any other seed fails is at most $`r(2mh/r)^b`$. Outside those exceptional events the witness is unique and each of its positions is indispensable. Indeed the supports of minimal block witnesses are incomparable and each selected block contains just its prescribed minimal zero set. These good events for distinct witnesses are disjoint. This gives the first bound and shows that the union of bad extensions of the short witnesses has probability at most $`o(1/t)g_h`$. For the longer witnesses use $`P_h(a)\le(h/r)^a`$ and sum the geometric series starting beyond $`5t`$. Since $`P_h(k)\ge r^{-k}`$, this too is $`o(1/t)g_h`$. Deleting a uniformly random zero gives the second inequality. These same estimates for one branch include the event that some seed in the other branch fails as exceptional, with superpolynomially small conditional probability. Thus $`u_h/z_h=w^{-\omega(1)}`$ for $`h\ge t`$, and $`d_h=2(z_h-u_h)`$ satisfies (4) with $`k=t`$ as well.

### Cost of the lexicographic shadow

At tree rank $`h-1`$ let an initial segment have fraction $a$ at least $`P_{h-1}(k-4)`$, and let its upper shadow have fraction $c$ at $h$. For the ranks here $`k\to\infty`$. Then
```math
a\ge\left(1-\frac{k-3+o(1)}h\right)c. \qquad (5)
```
Indeed the shadow contains a set exactly when its first $`h-1`$ elements in increasing order precede or equal the last permitted list. Conditional on containment let $R$ be the common prefix length of those lists. Deleting any position past the first differing position retains a permitted subset. In the equality case deleting the final element works. The number of deletions that fail is at most $`R+1`$. On the shadow the probability $`R\ge k-4+l`$ for $`l\ge1`$ is at most $`P_h(k-4+l)/c`$. Also $`c\ge a`$, $`P_h(k-4)/P_{h-1}(k-4)\le k`$ for $`h\ge k`$, and each next inclusion factor is $`O(1/w)`$. Hence $`\mathbb E R\le k-4+o(1)`$. Average over deletions to get (5).

When $`a_{h-1}`$ is positive, choose $`k=2t`$ if $`f_{h-1}=0`$ and $`k=t`$ otherwise. The first bound in (4) guarantees the threshold for (5), because $`m^j`$ exceeds every fixed power of $w$ and decreasing the inclusion size by four costs at most $`r^4`$. By (3) and (4),
```math
a_{h-1}\le\left(1-\frac{k-o(1)}h\right)a_h.
```
Here the $`O(w^{-3})`$ relative changes cost $`o(1/h)`$ and a newly positive $`f_h`$ only helps. Combining with (5) gives $`c\le a_h`$ as claimed. This argument does not assume transitivity of tree positions in the proposed rule.

For later use, $`u_h\ge r^{-2t}\ge e^{-4L}`$ at $`h\ge2t`$. The fractions in (3) are also bounded away from one for large lengths, by the witness upper bound with $`h/r=O(1/w)`$.
