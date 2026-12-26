# The criterion for all widths

The [first criterion](threshold.md) used masks chosen on Alice's side. A different treatment of collisions gives the full width range. This step uses the one-sided coloring idea of [Artsemyeu, SparseWindow.lean, lines 727–804](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L727-L804). The source there gives a circuit for a globally sparse window. Here the sparse positions need only come from the set of possible reverse exits. We give an all-pairs DAG implementation and a converse under local reconstruction.

## Statement

Let $N$ be even, $`a=N/2`$, $`1\le r\le N/2+1`$ and $`0\le l\le N/2`$. Use all $r$ layers starting at $a$. Use the [same restart rule](threshold.md#the-rule-being-tested) with coordinate 0 outside $R$, where $`|R|=N/2`$. As before, consider total monotone targets accepting whenever $`|x\cap R|\gt l`$ and supplied ordinary DAG protocols on the full domain with reverse exits confined to $R$. This last condition applies to every consistent source step naming an answer. Sources have polynomial size and logarithmic local depth with fixed constants.

**Polynomial local reconstruction for this class is possible exactly when**

```math
r\log_2(1+l/r)=O(\log N). \qquad (11)
```

On the positive side all openings certify every forward answer. In fact the upper bound only uses $`|y\cap R|\le l`$ on Bob's initial inputs and the reverse exit condition on calls during the protocol. This gives one circuit with no dependence on the particular pair. The lower bound only requires reconstructing on the actual routes. It applies even to arbitrary choices of legal gate moves in the signed circuit below. Thus the conclusion is about following the supplied protocol with local changes. It leaves arbitrary redesign open.

## Proof of sufficiency

If $l=0$ no reverse exit is possible. Otherwise set $`h=\min(l,r)`$ and $`m=\lceil 2l^2/h\rceil`$. There is a public family of at most $`O((N+1)\exp(h))`$ colorings of $R$ with $m$ colors such that every set of at most $l$ positions is injectively colored by at least one member. Indeed a random independent coloring succeeds for a fixed set with probability at least

```math
\prod_{j=0}^{l-1}(1-j/m)\ \ge\ \exp(-l(l-1)/m)\ \ge\ \exp(-h).
```

Use $`1-z\ge\exp(-2z)`$ on $`[0,1/2]`$, then independent repetitions and a union bound over at most $`2^N`$ sets. Fix a successful family.

Bob chooses one such coloring for his original ones in $R$, announcing its index with $`O(\log N+h)`$ bits at the root. The state contains the coloring and a set $C$ of at most $h$ colors. Put $W$ equal to all positions of $R$ colored in $C$. The guard checks three conditions.

* Bob checks injectivity on his **original** ones in $R$.
* Bob checks every color of $C$ is occupied by one of those ones.
* Alice checks she has no one in $W$.

The joint cost of these checks is constant after the coloring and color set are fixed by the state. The virtual pair is $`x,v=y\setminus W`$, so $`|y\setminus v|=|C|`$. If this count reaches $r$, enter the weight routine of [the basic construction](restart.md#the-public-memory). Otherwise run the supplied protocol. A reverse answer $i$ has an uncleared color and is a true one of $y$ missing from $x$. There are two cases at the dispatcher.

1. Alice has a one at $j$ of that color. She sends $j$ using $`\lceil\log_2 N\rceil`$ bits. Since $`j\ne i`$ and Bob's original ones have distinct colors, $`y_j=0`$. Return $j$ directly, which is allowed since $`j\in R`$.
2. Alice has no one of that color. Add it to $C$ and restart. This adds exactly one freshly erased one of Bob's, preserves both guards and advances the stage. If $`h=l\lt r`$ and $`|C|=h`$, no reverse answer in $R$ remains possible. The ordinary protocol then gives a forward answer.

For literal dispatchers that are never entered, require the same color guards, the ordinary branch, a genuine difference for $x,v$, and membership in $R$ if reverse. Every incoming edge preserves these checks by the source hypothesis. Every weight and copied node also checks the guards. In particular no step presumes that earlier calls actually selected the recorded colors. Branches answering forward for the virtual pair are sound by Alice's guard. The outer order and length bound in (3) apply with at most $h$ restarts. At any first crossing the local masks already reconstruct the words. The case of an initially heavier Alice can use the original pair immediately.

For each coloring there are at most

```math
\sum_{j=0}^h {m\choose j}\ \le\ (em/h)^h\ \le\ (3e(l/h)^2)^h
```

states, by the binomial theorem at $h/m$. For $K$ source nodes and local depth $T$, (1)–(3) give the following bounds on the new protocol and on the one binary monotone separator.

```math
\begin{aligned} k &\le (K+N+1)N^{O(1)}\exp(O(h\log(1+l/h))),\\[0pt]
t &\le T+O(\log N+h),\\[0pt]
\mathrm{size} &\le (K+N+1)4^T N^{O(1)}\exp(O(h\log(1+l/h))). \end{aligned}
```

For $`r\le l`$ the exponent in the last exponential is $`O(r\log(1+l/r))`$. For $`r\gt l`$ it is $O(l)$ and $`r\log_2(1+l/r)=\Theta(l)`$. This proves sufficiency, including logarithmic local depth under (11). The construction works also at noncentral starting weights where the interval fits. Its polynomial cost does not imply a polynomial bound for a dense reverse pool with large $l$.

## Necessity at every width

It is enough to take $`l\ge16`$, since smaller $l$ makes the left hand side of (11) bounded. Apply the [incidence experiment](threshold.md#necessity-including-protocols-that-edit-both-words) with a **shorter interval** inside the requested one. Use

```math
d=\min(r,\lfloor l/16\rfloor),\qquad k_0=\min(l,\lfloor N/4\rfloor)-d.
```

Use $d$ in place of $r$ in that experiment and $`k_0`$ in place of its $k$. The two original weights $a$ and $`a+d-1`$ are permitted. Since $`k_0+1\ge l/2-d\ge7l/16`$, (7) forces

```math
\log_2 M+t\ \ge\ \lceil d/2\rceil\log_2((k_0+1)/d)-1\ \ge\ \Omega(r\log_2(1+l/r))-1.
```

Indeed for $d=r$ we have $`l/r\ge16`$ and the two logarithms are comparable. Otherwise $`d\ge l/32`$ and the ratio in the first logarithm is at least seven. In this case use $`r\log_2(1+l/r)\le l/\ln 2`$. The crossing is compulsory on these pairs irrespective of the upper endpoint of the original interval. This proves necessity without having to divide away a factorial at a width larger than the sparse pool can support.

## A signed source with no escape by changing tie choices

Use threshold bits $`T_j=[|x\cap R|\ge j]`$, including $`T_0=1`$. The same total monotone test target $`x_0\lor T_{l+1}`$ has the following supplied binary De Morgan DAG.

```math
T_{l+1}\ \lor\ \bigvee_{j=0}^l\big( T_j\land (x_0\lor T_{j+1})\land \neg T_{j+1}\big). \qquad (12)
```

Compute the threshold table and its De Morgan dual by the usual prefix recurrence, sharing all entries. The only negative leaves are in the dual table on $R$. This costs $`O(N^2)`$ gates. At a count at most $l$ exactly its own index can pass both threshold conditions, and there the middle factor is $`x_0`$.

On a hard pair with fewer than $d$ genuine edits in force, both current counts stay at most $l$ and Alice's remains strictly smaller. Alice has a unique passing index $j$. At that conjunction Bob has $`T_j=T_{j+1}=1`$, so his **only** false factor is the last one. Binary parenthesization does not change these forced destinations. Inside the dual threshold every answer is reverse. With all $d$ edits in force the counts tie and only the middle factor fails for Bob, forcing a forward answer at 0. These statements apply to any routing that follows the ordinary gate game of choosing a true child at OR and a false child at AND. They also hold if each child choice depends on both original inputs and all previous moves, provided it respects these gate values.

Rewriting (12) by simplifying the threshold cases gives the easy monotone target immediately. The obstruction does not apply to a converter allowed to replace the supplied gate game by a new one. This boundary is essential.
