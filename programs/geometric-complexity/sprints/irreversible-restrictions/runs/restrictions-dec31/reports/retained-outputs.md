# Which old reading must survive a redesign?

**Supervisor verification · [signed](../../../../../OBLIGATIONS.md) · both unrestricted rates Open.** On the same tree, start from the same largest admissible space and require the same missing bottom outputs. Keeping the prefix and **one** specified old reading can fit the budget with room to spare or exceed it by a quadratic number of comparisons. Here a reading means a function obtainable by linear recombination of signals. If we can choose which $p$ independent old readings to retain, the exact cost including $q$ missing bottom outputs is $p+2q$.

This checks the scope of [RESTRICT](../tickets/ir-block/maximum.md) at `3187fd946dcdeea8b30e05a2f79b70f0cba5e9b8` and the [independent translation test](../tickets/ir-check-block/review.md#5-an-independent-lower-bound-by-translations) at `3bd5bbdf5f84740c121d6008cdb0ef6e2a7517ef`. I used the files on main at `627c22bfd2acdf5a916b4af15c01d01a1e511a76`. The new conclusions below are supervisor hand proofs with partial formal checks. They have no separate independent verdict. Priority is open.

## One price space and one budget

Work on all real child prices in the [unrestricted model](../../../SPRINT.md). Write $R$ for the span of the raw singles and distinct pair prices and $`|X|=\dim(X/R)`$ for a signal span containing $R$. A generated span starts with $R$ and adjoins positive parts $`H(a)=\max(0,a)`$ of available linear combinations. Its [exact generation cost](retained-space.md#the-part-that-can-already-be-built) is $`|X|`$. Each shared binary maximum adds at most one dimension. In generation order skip every dependent reading by substituting its signed linear expression at every consumer. Affine graphs cannot evade the lower bounds. Scale prices by $t$, divide all wires by $t$ and take the limit at positive infinity. Biases and bounded absolute errors vanish and every homogeneous prescribed reading survives, even if recovered by recombination.

Start with any minimum graph for the support function of the binary singles and pair hull at size $m$. Use the [unshifted supplied graph](../tickets/ir-block/patch.md#5-a-generated-prefix-of-prescribed-dimension) with $`n=m-\lceil2\log_2(m+1)\rceil`$. The paid input follows the two retractions. It copies every retained coordinate. The $2r+1$ leaves are linear pair scores $`w_i+w_\ell+w_{i\ell}`$ and $j=(2r+1)/3$ bottom triples are formed first. Here $`r=\Theta(m^2)`$ counts internal nodes. Write $`F_v`$ for each subtree maximum. Only the root has an extra fallback. At each bottom triple with leaves $a,b,c$ the proposal is exactly

```math
 Y_v=F_v-a=\max(a,b,c)-a=H(c+H(b-c)-a).
```

Thus two maxima suffice directly from raw prices, including at ties.

Let $`d_0`$ be the cost of the direct child on the common lift after compression. Use any integer ceiling $`N\lt d_0`$ with $`N/r\to\infty`$. In the obstructed branch of the [hour-three comparison](2026-12-31-181230-hour-three.md) take $N=C$, the actual target ceiling. To test the phenomenon at every sufficiently large size without assuming records, take $`N=d_0-1`$. Indeed $`G(n)\le d_0\le G(m)+1`$ and the [reviewed face bound](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` gives $`G(n)/r\to\infty`$. This second ceiling measures a saving of one comparison from the direct construction. It need not equal the required record budget.

For clarity, the prefix argument still applies without a fixed lower fraction of $G(m)$. The [surjective trim](../tickets/ir-check-block/review.md#3-a-large-generated-prefix-with-an-affine-restriction) pulls back the raw and direct readings to a space of dimension $`D_n+d_0`$ with $`D_n=n(n+1)/2`$. It vanishes on an open patch, so its intersection with raw linear functions is zero. Adding the common hinge to $R$ to form $L$ costs $`b_0=1`$ and loses at most one dimension. Thus there are enough independent ordinary readings to take the first $u$ in order, where

```math
 B=\lfloor r/2\rfloor,\qquad u=N-b_0-r-B,\qquad
 w=b_0+u,\qquad T=u+r.
```

The resulting generated prefix $`U_0`$ has $`|U_0|=w`$ and is affine on the patch where all leaf increments vary independently and the fallback loses. In particular $u$ is positive at large sizes and $`u/r\to\infty`$.

## What the translation test forces

Put $`W=U_0+\mathrm{span}\{F_v\}`$. For a generated space $S$ containing $L$ set $`i=\dim((S\cap W)/L)`$ and $`e=\dim((S+W)/W)`$. Admissibility means $`Te\le Bi`$. Fix any admissible $U$ of maximum dimension. The [reviewed equality case](../tickets/ir-check-block/review.md#all-maximizers-and-the-exact-joint-price) gives

```math
 s=\left\lfloor\frac{Bu}{u+r-B}\right\rfloor,\qquad
 U_0\subseteq U,\qquad |U|=w+2s,\qquad
 U\cap W=U_0+\mathrm{span}\{F_v:v\in A\}.
```

Here $A$ has $s$ internal nodes and contains all their internal descendants. It excludes the root since $`s\lt r`$. Conversely **any** such set is attainable. Generate the prefix and then two ordinary maxima per node in descendant-first order. There is no fallback at these nodes. The translation bound below forces all $2s$ new dimensions, of which exactly $s$ are in the desired space modulo the prefix. Indeed the general inequality $`e\ge i-u`$ and the $s$ available node readings force equality. The floor formula gives admissibility and maximality.

The lower bound used throughout is the following part of CHECK's argument. If readings in a generated span $X$ have node coefficients modulo $`U_0`$, mark every node occurring with nonzero coefficient in any such reading and include its internal descendants. For this marked set $D$,

```math
                 \dim((X+U_0)/U_0)\ \ge\ 2|D|.                 \qquad (1)
```

Only readings in $`X\cap W`$ are used to mark nodes. Grant $`U_0`$ and compress the rest in order. On the patch each surviving gap contributes at most one raw linear form after separating earlier hinges and affine terms. A translation killing all these forms changes each reading by a point-independent increment. At a node with nonzero coefficient, tie two leaves from different children for the lead there. Make all outside leaves distinctly higher and the remaining inside leaves distinctly lower. Only that node changes winner. Hence the translation coordinates on those two leaves must agree. Comparing through another child forces equality on the entire subtree. A maximal marked subtree with $t$ internal nodes imposes $2t$ independent equalities, and these subtrees are disjoint. This proves (1) even for a single signed sum with many nonzero coefficients. The same isolated switches give independence of the node functions modulo $`U_0`$. Even the root can be tested since the fallback loses throughout the patch.

To see why the budget change preserves the equality case, put $`i_0=\dim((S\cap U_0)/L)`$ and $`d=i-i_0`$. There are at least $d$ marked nodes. The left side of (1) is $d+e$ for $X=S$, so $`e\ge d`$. Admissibility implies $`Te\le B(u+e)`$, hence $`e\le s`$. The attainable bound $`i+e\le u+2s`$ forces $`i_0=u`$, $e=d=s$ at every maximum. Equation (1) then allows only $s$ marked nodes. The projection fills their entire coordinate space, and the prefix is present, so each $`F_v`$ on them is readable exactly.

## Freely chosen overlap

Fix any set $K$ of $q$ missing bottom nodes, so $K$ is disjoint from $A$. Require all their $`Y_v`$ and at least $p$ independent old readings of one's choice modulo raw prices, with $`0\le p\le |U|`$. The new graph may abandon all earlier gates and change every inactive gap. Let $X$ be its span.

The combined graph $U+X$ is generated by appending. Apply (1) to it with $`A\cup K`$ marked. Subtract $`\dim(U/U_0)=2s`$ to get $`\dim((X+U)/U)\ge 2q`$. Thus

```math
 |X|=|X\cap U|+\dim((X+U)/U)\ \ge\ p+2q.                   \qquad (2)
```

For equality take the first $p$ independent generators of $U$ over raw prices and compute the $q$ ordinary pairs directly from the leaves. All preparation actually used is charged. By (2) even the resulting intersection is exactly $p$ dimensions over $R$. The same proof works for a specified **generated** subspace of $U$ of dimension $p$ over $R$. If $`2q\le N`$, the fewest old dimensions that must be lost under the ceiling is therefore

```math
 \max(0,|U|+2q-N)=\max(0,2(s+q)-r-B).
```

If $`2q\gt N`$, discarding everything cannot suffice. Requiring the prefix as well is possible in the equality construction for $`p\ge w`$ by generating it first, then appending the generators of $U$ and skipping dependencies. The distinction between generated and arbitrary prescribed subspaces matters.

## What changes when the reading is specified

Keep all of $`U_0`$ and the same $q$ missing outputs. Specify additional linear combinations of $`F_v`$ for $`v\in A`$. Let $D$ be the set of nodes occurring in these combinations with nonzero coefficient, closed under internal descendants. The exact cost is

```math
                       w+2(q+|D|).                              \qquad (3)
```

The lower bound follows by marking $`D\cup K`$ in (1). For equality generate $`U_0`$, compute the descendant-closed forest $D$ by ordinary pairs and supply the missing triples. All nonroot maxima used here are true maxima of raw leaf scores on the whole price space. The same costs hold if the $q$ new outputs are replaced by the single sum $`\sum_{v\in K}Y_v`$ since each coefficient remains visible at its isolated switch.

Here is a budget separation **within one fixed largest space**. Since $`u/r\to\infty`$, eventually $`2r/5\le s\le r/2`$. Choose $`h=\lfloor s/4\rfloor`$ upper nodes in descendant-first order among the $r-j$ nonbottom nodes. All upper descendants of the chosen nodes are already chosen. Add their bottom descendants, at most $3h$ in total since each has a chosen parent. Fill with other bottom nodes to obtain $`|A|=s`$. This is possible since $`4h\le s`$ and $`s\lt j`$. Use the space constructed for this $A$. Let $K$ be **all** its missing bottom nodes, so $q=j-(s-h)$, and let $`v_0`$ be a covered bottom node.

| One required old reading beyond the prefix | Exact total cost including every missing bottom output |
|---|---|
| $`F_{v_0}`$ | $w+2(q+1)$ |
| $`\sum_{v\in A}F_v`$ | $w+2(q+s)=w+2(j+h)$ |

Both readings are available by free signed recombination in the original space. Each adds one prescribed dimension to the prefix. The second already costs as much as keeping the entire old space, even if the new graph may discard everything else outside the prefix. For $`r\ge120`$ in the stated range of $s$, using $3j=2r+1$ gives

```math
 w+2(q+1)\le N-\lfloor r/8\rfloor,\qquad
 w+2(q+s)\ge N+\lfloor r/60\rfloor .
```

In particular the first price is at most $w+2j$ and the second uses $`h\ge r/10-1`$. The difference is $`2(s-1)=\Theta(m^2)`$. This rules out inferring affordability for **any specified** set of old readings from affordability at its dimension. The two alternatives concern the same price space. No losses from them are added.

## Decision and checks

These costs concern requests for intermediate readings. A circuit for $`h_n`$ can omit both requests. The supplied parent has been enlarged, and the direct child may already meet the record ceiling. The [hour-three decision](2026-12-31-181230-hour-three.md#end-to-end-price-on-one-child) stands. We still need one all-price child from a true minimum $M=G(m)$ at total cost at most $`\lfloor Mf(n)/f(m)\rfloor`$ in the record test. Neither the unrestricted $G$ rate nor the separate two-lift $V$ rate improves. This verification establishes no class implication.

[Lean](RetainedOutputs.lean) checks appending generated spaces, obtaining every prefix dimension, the intersection lower bound and attainment given a joint lower bound and a matching raw construction, the loss arithmetic and the integer inequalities for the separation. It uses the graph of the hinge restricted to the finite span of the readings under consideration. The tree construction, patch argument, application of the joint bound and circuit interpretation are by hand. [Finite checks](retained_output_checks.py) cover 125 raw triples and 36 cases across three tree shapes. They check counts and closure, without testing optimality of arbitrary graphs.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/reports
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/RetainedOutputs.lean")
python3 -B "$d/retained_output_checks.py"
node graph/github_math.cjs "$d/retained-outputs.md"
```
