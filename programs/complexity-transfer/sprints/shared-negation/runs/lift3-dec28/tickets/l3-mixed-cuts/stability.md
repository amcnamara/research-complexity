# Near equality forces actual row labels on one class

**Candidate extension of [the cut proof](../l3-redesign/feedback.md) at `e041592aed158357c386462a4df39c8b26a7cb50`.** Use the [same graph, signs, basis and common pins](mixed.md). Here the $m\le r$ clean centers need only be independent. Put their ports left, the varying query ports and answer right. Partition every other gate arbitrarily but once, before the test values. Let $f,b$ count distinct forward and return sources, including bypasses, shared once regardless of fan-out. On a uniform match write $Z,U$ for the actual vectors of their values. Set

```math
h=-\log_2\max_u\Pr[U=u],\qquad \Delta=f+50h-16m.
```

The earlier result gives $`\Delta\ge0`$. We obtain the following bounds without any extra circuit size assumption.

1. $h\le4\Delta$. There is one class of at least $`2^{4m-68\Delta}`$ matches having the same return values. On this class all but at most $46\Delta$ centers have their **sixteen singleton indicators** as distinct actual forward signals, up to a common assignment of signals to labels. The selected sources are distinct across all retained labels and centers.
2. At **any** fixed return value $u$, one monotone readout of $Z$ costing at most $`30mf+240m`$ binary gates recovers all the center symbols on the entire class $U=u$. With unrestricted returns the analogous readout can use $Z$ and the complements of $U$, pricing the local replays below.

Thus $`f+50h=16m+o(m)`$ gives direct readings for $m-o(m)$ centers on one class of density at least $`2^{-o(m)}`$. The class need not be typical. The observation, wire assignment and class are for one cut. They need not agree across cuts. The simultaneous [mixed-gate observation](mixed.md) has different quantifiers.

## Reading with a fixed reply

Use the cut circuit from the earlier proof. On center input $X$ and supplied return tuple $u$ let $M(X,u)$ denote the sender's forward vector and $L(X,u)$ its conjunction of all guessed-one producer tests assigned left. These are monotone in both arguments. For the row product $Y$ full except at $i$ with hyperplane $H$, compute

```math
E_{i,H}=\neg L(Y,U)\ \lor\ \bigvee_{j=1}^f (Z_j\land\neg M_j(Y,U)).
```

On the match $p$ this is exactly $`[p_i\notin H]`$. If $p_i\in H$, containment of the singleton rows in $Y$ proves it. On a miss, if this test were zero, the actual frozen feedback at $Y$ with exterior $p$ would be at least $U$, by the [causal comparison](../l3-redesign/feedback.md#why-the-same-forward-signals-suffice-for-the-count). Indeed using $U$ would give forward values at least $Z$, so by induction in return-wire order each actual frozen reply dominates the supplied one. Every receiver test would pass by comparison with the match at $p$. Every sender test would pass since $L(Y,U)=1$. This contradicts rejection. This proof accommodates even a hyperplane containing no projected point of the chosen class.

AND the 15 tests for hyperplanes missing $x$ to obtain $[p_i=x]$. If $p_i\ne x$ a differing coordinate gives a hyperplane containing $p_i$ and missing $x$. With $U=u$ fixed, each test is a constant or an OR over a subset of $Z$, giving the claimed cost. These subsets are nonuniform advice about one actual return vector.

With varying replies, negate each of the $b$ return sources once. Dualizing the cut sender gives the required complemented outputs with no more NOTs, using at most $30m(s_L+k+2f)+240m$ extra binary gates if $s_L$ is its original binary count. This allows one replay per column and sharing of each used producer inside a replay. No such replay is charged to the original circuit. At $s=P^8$ even the fixed-return readout needs its own slack if appended physically.

## Counting almost tight signals

Take a largest class with reply $u$, then perform the earlier [conditioning step](../l3-redesign/feedback.md#fix-a-frequent-return-value). Fix any $a$-coordinate assignment heavier than $`(5/64)^a`$ under the current uniform law, remove those coordinates and repeat. Let $t$ be the total number removed, $n=m-t$, and $2^{-D}$ the final density on $n$ remaining symbols. Call this set $S$. The previous argument gives

```math
D+t\log_2(5/4)\le h,\qquad f\ge16n-40D.
```

Since $`5^{550}\gt2^{1277}`$, we have $`\Delta\ge t/11+10D`$. In particular $h\le4\Delta$ by substituting the lower bound on $f$ in the definition of slack.

Each of the $f$ signals covers one rectangle. Its point side consists of those $p\in S$ with the bit one in $Z$, reinserting the removed coordinates. Its column side consists of those $i,H$ on surviving coordinates with corresponding bit zero in $M(Y,u)$. Together the rectangles cover exactly the nonincidences. Indeed every retained hyperplane meets some projected point, since the opposite eight symbols have mass at most $40/64$. Thus $L(Y,u)=1$ on each of these columns, and the readout above applies.

Call a signal **assigned** if its point side is nonempty, its projection at exactly one surviving coordinate has a proper affine hull, and at that coordinate its projection is a singleton $x$. Assign it to this label $(i,x)$. It can be one only on matches with that label, and it can cover columns only there. Let $B$ be the number of other signals. No condition has yet been put on how much of its slice an assigned bit covers.

Raise the previous marginal floor from $5/96$ to $7/128$. Give each missed pair at coordinate $i$ weight

```math
\frac{1}{15|S|\max\{\mu_i(p_i),7/128\}},
\qquad \mu_i(x)=\Pr_{p\in S}[p_i=x].
```

Each label has weight at most one. Each unassigned rectangle has weight at most $20/21$.

* If only one coordinate projection is proper of codimension $c$, at most $2^c-1$ hyperplanes can miss it, by annihilating all differences. Sum over at most $`2^{4-c}`$ symbols. The bound $`2^{4-c}(2^c-1)/15`$ is at most $14/15$ unless $c=4$, the assigned case.
* With $a\ge2$ proper projections of codimensions $c_j$, the atom bound gives mass at most $`(5/4)^a 2^{-\sum c_j}`$. As in the earlier proof, $`\sum_j(2^{c_j}-1)/2^{\sum c_j}\le a/2^a`$, maximized at all ones. Weight is at most $`(128/105)a(5/8)^a\le20/21`$. An empty point side or no proper projections gives zero.

The summed weight is at least $16n-51D$. To see this, put $z=16\mu_i(x)$. The shortfall at a symbol is $`\max(0,1-8z/7)`$, bounded for $0\le z\le1$ by

```math
(16/7)(1-z)^2 \le (32/7)(z\ln z-z+1).
```

Use the square $`(4z-3)^2/7`$ for the first comparison with the shortfall. For the displayed inequality integrate the second derivative $1/z\ge1$ and take the continuous endpoint. Above one the shortfall vanishes. The sum of the entropy expressions is at most $`16\ln(2)D`$ by subadditivity, and $`(32/7)16\ln2\lt51`$.

Let $l$ be the number of labels without an assigned signal, and $e$ the number of extra copies beyond one per occupied label. Count all assigned rectangles for the same label together, taking their union. Then

```math
16n-51D\le (16n-l)+20B/21=f-e-B/21.
```

It follows that $`e+B/21\le\Delta+D`$, so $`B\le23.1\Delta`$, $`e\le1.1\Delta`$ and $`l\le51D+20B/21`$. These are physical counts, including signals that gave empty rectangles.

## Turning one-sided labels into exact readings

Condition further on the most frequent pattern of the $B$ unassigned values. The new class has size at least $`2^{4n-D-B}`$. At most $`c\le(D+B)/4`$ surviving coordinates are constant there, by comparing with $`16^{n-c}`$. Discard the removed coordinates, constant coordinates and coordinates having any missing or duplicate label. Their number is at most $`t+c+l+e\le46\Delta`$. The loss in the logarithm of the class size is at most $`4t+D+B\le68\Delta`$.

For a retained coordinate and a point $p$ of the new class, choose another point $q$ there differing at that coordinate. Choose a hyperplane containing $q_i$ but missing $p_i$. Its column must be separated from $p$. No unassigned bit can do so, since its value at $q$ is identical and $q$ is contained in that column. The only possible assigned bit is the unique one for $(i,p_i)$. It must be one. All other bits assigned at that coordinate are zero. This proves exactness on the whole new class.

Even before this last conditioning, if no assigned bit for a present label fires, the unassigned pattern cannot be below any pattern of a point lacking that label. Use the same separating hyperplane to see this. The upward closure of such exceptional patterns together with the assigned bits therefore decodes the label on $S$. [Mixed.lean](Mixed.lean) checks this logical implication. The direct column readout avoids enumerating patterns.

[Slack.lean](Slack.lean) checks the real inequalities from the displayed hypotheses and the clipping identity. [slack.py](slack.py) checks both floors, numerical estimates and readout controls with and without reliance on the sender test. The density, entropy, gate interpretation and class argument are hand proofs.
