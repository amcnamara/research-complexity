# The decision-tree bound survives a hidden winner

**Strengthening of [the list bound](lists.md).** For every increasing target, $t$ slots per input, $d$ weights per slot and $K$ common ranks,

```math
D(f)+1\le Ktd .
```

There is no lower bound assumption on the positive complexity of the target. Invalid slots can be off band and the winning index need never be computed. In particular the [word bound](proof.md#the-completion-rule) still holds with $t=1$. The sharpening replaces the number of individually critical bits at one point by bit decision-tree depth. The K3 and HC conclusions in the two earlier notes continue to hold.

## Keep the code, drop its order

Choose any one valid witness $w(x)$ at each point. Suppose a code $c(x)$ with at most $C$ values has just the following property.

```math
x\le y,\qquad c(x)=c(y)\qquad\Longrightarrow\qquad w(x)=w(y).
```

This code need not be monotone or have cheap cuts. On any subcube $[u,v]$ with different endpoint answers, choose a position $i$ where $w(u)$ has a zero and $w(v)$ a one. Such a bit exists since otherwise $w(v)\le w(u)$ contradicts monotonicity and the answers of the two witnesses. It is free since $u\le w(u)$ and $w(v)\le v$.

* In the one child every point $x$ is above $u$. Reusing $c(u)$ would force $w(x)=w(u)$, hence $f(x)=0$ and $x\le w(u)$. This contradicts the bit just fixed.
* In the zero child every point $x$ is below $v$. Reusing $c(v)$ would force $w(x)=w(v)$, hence $f(x)=1$ and $w(v)\le x$. Again the bit prevents this.

Each child loses at least one available code. With one code the endpoints agree, so the interval is constant. Induction yields $D(f)\le C-1$. Use the triple of rank, slot and index of the chosen weight within its name. Repeating it on comparable inputs forces the one-hot names to agree, then the two comparable words of equal weight to agree, as in [the chain proof](lists.md#a-chain-chosen-from-the-actual-completions). Hence $C\le Ktd$. All the variable-capacity and binary-name variants there admit the same improvement. With heterogeneous slots one counts the sum of capacities at each rank. For binary names of $b$ bits the Hamming weight of the visible code adds at most a factor $b+1$.

[Completion.lean](Completion.lean) checks the unordered-code argument as `tree`, the mixed-radix encoding as `slots` and its specialization as `bands`. The premises include equality of the chosen words on comparable inputs at equal triple, the two directions of completion and monotonicity. The circuit-to-triple step and gate counts are hand arguments. The [earlier version](https://github.com/amcnamara/research-complexity/blob/e84096a02ca059935859ac91893c91390e49116f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-cuts/Completion.lean) proved the ordered single-word and critical-bit cases separately.

## Why the improvement matters

Take AND of $m$ disjoint ORs each of $m$ bits, with $n=m^2$. A yes input has at most one critical bit in each row. Changing one bit of a no input can help only when exactly one row is empty, and then there are $m$ such bits. Yet $D(f)=n$. Give zero on fresh queries to a row until its last bit and then one, retaining earlier replies on repeated queries. Before all rows are finished, both answers remain possible by completing an unfinished row with zeros or completing every unfinished row with a one. Every bit must be queried on this path.

Indeed for **any** increasing function of bit decision-tree depth $n$ with polynomial positive size, the minimum rank count under the relaxed list rule at polynomial gate size is exactly

```math
K=\left\lceil\frac{n+1}{td}\right\rceil.
```

The lower bound was just proved. The [block construction](lists.md#simultaneous-positive-cuts-for-the-converse) with scalar rank count one attains it. Bisection and the transcript converse give the exact minimum $`\lceil\log_2 K\rceil`$ NOTs. This comparison charges all list outputs and allows $t,d$ polynomially bounded. There is no requirement to expose the valid index. Requiring that index in one-hot form instead restores the single-word price.

The [name-only test](names.md) removes even the candidate words. The [coordinate test](coordinate.md) changes what a valid name means. Neither weaker interface guarantees a common invocation of a layer evaluator on a certifying input.
