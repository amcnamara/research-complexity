# Reporting a union of question sets

In the [exact binary model](integer.md) write $`C_x=\{z:P(x,z)\}`$ and let $R$ be triangular length. Take **any** distribution $`\theta`$ on unions of the sets $`C_x`$. This includes point suppliers and also the larger sets

```math
H_i=\bigcup_{v\in U_i} C_v
```

from a weighted cover. Given any first partition and a pair $`(F,y)`$ consisting of a nonempty class and observer input, write $`E_0,E_1`$ for the questions admitted somewhere in $F$ and permitted at $y$ that force the respective labels. No supplier anywhere meets both sides. For a supplier $x$ and a set of questions $B$ define

```math
\mathcal I(x,B)=\{H:C_x\subseteq H,\ H\cap B=\varnothing\}.
```

Put $`b(B)=\theta\{H:H\cap B\ne\varnothing\}`$. The relevant candidates are those that contain a whole supplier's questions but stay away from the opposite side. They may include questions of many other suppliers.

## A sufficient condition with a single reader

Fix $`1\le t\le w`$ and $`L\ge0`$. Suppose that for every pair $`(F,y)`$ one can pick a label $j$ and a list of at most $R$ suppliers $x$ whose question sets cover $`E_j`$, with

```math
t b(E_{1-j})+\sum_{x\ {\rm listed}}\ln\left(1+\frac{1}{t\theta(\mathcal I(x,E_{1-j}))}\right)\le L. \qquad (1)
```

A zero probability costs infinity. The list may be empty for an empty side. There is a common deterministic exact report of length $`O(L+\log(w+1))`$. Its reader sees just the report and question. Neither $t$ nor list sizes are charged in the leading term, because the public table can identify a union in one field.

To see this, mix $`\theta`$ with weight $`1-1/(2w)`$ and the distribution of $`H_i`$ obtained by choosing $i$ with probability $`w_i/w`$ in an optimal fractional cover with remaining weight $`1/(2w)`$. We may require each listed supplier to admit some question in $`E_j`$, dropping unnecessary entries. For such $x$ choose $`z\in C_x\cap E_j`$. Every rectangle covering $`(x,z)`$ has $`C_x\subseteq H_i`$ and $`H_i\cap E_{1-j}=\varnothing`$. Indeed every supplier in $`U_i`$ admits $z$, so none admits an opposite question. Thus the mixed probability of the interval is at least $`1/(2w^2)`$, and is also at least half its original probability.

## A polynomial list before taking unions

On any $n$ positions carrying sets $H$, the intervals have at most $`(n+1)^{2R}`$ distinct traces. Here are both shattering arguments.

* For the test $`C_x\subseteq H`$, on shattered sets $`H_1,\ldots,H_d`$ choose $`x_j`$ failing just test $j$. A question in $`C_{x_j}\setminus H_j`$ is missed by all other chosen suppliers.
* For the test $`H\cap B=\varnothing`$, choose $`B_j`$ meeting just $`H_j`$ and $`z_j\in H_j\cap B_j`$. Since $`H_j`$ is a union of supplier sets, there is a supplier admitting $`z_j`$ with all its questions in $`H_j`$. It misses every other chosen question.

Both lists have length at most $R$. Multiply the two trace bounds from the binomial sum, encoding subsets of at most $R$ positions by padded lists. In particular the interval family has VC dimension $`O((R+1)^2)`$, since $`2^n\le(n+1)^{2R}`$ implies that bound. Apply the [finite sampling estimate](https://github.com/amcnamara/research-complexity/blob/7136a487f10e3d50753f4182551f74229aacc842/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-growing-labels/sampling.md#a-sampling-fact) with additive error $`1/(4w^2)`$ on intervals and also the individual avoidance tests (these are intervals using the empty supplier set if a formal empty row is added, or follow from the second trace bound alone). Since $`R\le w`$, some list of $`n=(w+1)^{O(1)}`$ sets has empirical probability at least one quarter of the original $`\theta`$ probability on every required interval. Its empirical probability of meeting $B$ is at most $`b(B)+1/w`$.

## Simultaneous choice

Activate each list position independently with probability $`1-e^{-4t/n}`$. The chance of hitting a required interval of original probability $a$ is at least $`1-e^{-ta}\ge(1+1/(ta))^{-1}`$. By the [finite association inequality](Association.lean), the chance to hit all intervals is at least the product of those lower bounds. Independently, insist that no position meeting $`B=E_{1-j}`$ is activated. This uses disjoint positions from all interval events and has probability at least $`\exp(-4t b(B)-4)`$ since $`t\le w`$. Combining the two bounds, the union of the activated sets contains $`E_j`$ and misses $B$ with probability at least $`\exp(-4L-4)`$.

The conditions on a draw are described by the forbidden positions and at most $`\lfloor R\rfloor`$ interval traces. With padding they have at most $`2^{n(1+\lfloor R\rfloor)}`$ different profiles. Take $`\lceil e^{4L+4}(1+n(1+\lfloor R\rfloor))\rceil`$ independent draws. A union bound gives a library working simultaneously. Send the bit $j$ and a successful library index. The reader uses $j$ on the indexed union and $`1-j`$ elsewhere, applying $`D_2`$ as usual. This proves the claim.

## An application at small hitting number

Suppose every pair has a side that can be hit by $s$ suppliers anywhere, with $`1\le s\le w`$. Delete redundant suppliers. The remaining list has at most $R$ members by choosing a private question for each. Take $`t=s`$ and the normalized optimal weights directly for $`\theta`$. The coverage calculation gives interval probabilities at least $`1/w`$. The bound becomes

```math
O\left(s\ln(1+w/s)+\log(w+1)\right).
```

In particular at the assigned budget the desired report order follows if $`s=O(w^{1/4}/\log(2w))`$. This test permits public descriptions of arbitrarily many questions without sending a supplier name. In the [missed-list example](obstacle.md) one supplier hits a whole required group in each fixed class. The theorem supplies a common short report for that partition even though the supplier lists themselves fail. The direct two-bit rule there is still shorter.

Splitting a class only when **both** sides need more than $s$ suppliers takes at most $`w/s`$ binary choices along each path. Each discarded side has triangular length greater than $s$ on the parent, by greedily hitting it within the parent. Its witnesses append after a child list. This gives $`s\asymp w/p`$ at the allowed first length. Condition (1) still needs a better distribution or a different choice of classes to remove the logarithm in general.
