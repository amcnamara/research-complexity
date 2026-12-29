# Paying for one comparison with a moving cutoff

Use [the definitions and equation (1)](packing.md#objects-and-prices). This is a proof of the specific circuit interface needed in the counting argument. Neither the old word nor the new label is available as a free input to the block separator.

## Size of the redesign

Let $`s=u+k`$ and count $b$ as in [the statement](packing.md). The following are sufficient physical budgets on the **full host**.

* [CERT (9)](../l3-cert/shift.md#the-ordered-segments-and-the-price) at `038ef2040fb81a9752f2a1f5005bf0b9f6d09a6c` with $`t=k,\ h=k+1,\ Q=2N`$ and singleton segments gives

```math
 G_C=u+h+hb+2P^2+(h+1)(6Qh+4(N-1)+4k).
```

* [SPREAD (8)](../l3-spread/grid.md#counting-physical-gates) at `f7c8aa470d11cd1dd699d990f23a11284ce563eb`, with $`H=N`$ and $`h=\lceil\log_2 D\rceil`$ as defined below, gives

```math
 G_S=u+h+hb+P(P+1)+(h+1)(2N+4k)+16NQ.
```

Each construction asks one positive comparison per new bit, negates the answer to get both rails, then runs one final positive pass to decide the legal sign. Only the binary gates having both an earlier and a later NOT on a path through them need to be budgeted in all $`h+1`$ passes. Others on the input side are shared and output-only gates can wait for the last pass. In particular a gate used by several producers pays once per pass. They use different lookup circuits. CERT shifts a table of population thresholds by a dual-rail target. SPREAD hardwires one threshold per old prefix and active-flag position. The references give the selector charges. Both preserve the required two closures with no change to the host. Neither estimate ignores the cost of an input complement.

Here is the grid property we use, restated to specify precisely how clipping enters. At an attained cell $`(p,v)`$ of old word and weight $`v=|x|`$, mark every required sign there. Order cells coordinatewise. Along a strict step to $`(p',v')`$ charge the maximum of zero and the following applicable quantities.

* Charge one if $`p\lt p'`$ and the earlier cell supports a positive and the later a negative.
* Charge $`\lfloor Nv'/P\rfloor-\lfloor Nv/P\rfloor`$ if both support positives.

Let $L$ be the maximum sum on a chain ending at each cell, and extend to missing cells by the maximum on dominated cells or zero. This is increasing and obeys each step charge. Take $`D=1+\max L`$ over negative cells. Since strict word rises total at most $`N-1`$ and weight charges at most $N$, $`D\le2N`$. The redesigned word is

```math
 T=\begin{cases}
 L,&L\lt D-1,\\[0pt]
 Q-1,&L\ge D-1.
 \end{cases}
```

The first case means regular. An increasing integer test of the old tag $`z=2p+y`$ and weight is

```math
 V(z,v)=\max\left(\{2L(\lfloor z/2\rfloor,v)\}\cup
 \{2L(i,t)+1: (i,t)\text{ supports a positive},\ 2i+1\le z,\ t\le v\}\right).
```

At a required input set $y$ to the old output. The low bit of $V$ is the sign. A positive contributes itself, and on a negative each contributing positive is strictly lower in old word, forcing at least one level rise. This also explains the endpoint case $`D=1`$. The top tag test $`V\ge 2D-1`$ accepts all clipped positives and no required negatives. A comparison only against the last label without that tag could leave arbitrarily many matched saves at the clipped value.

## One traversal for all the flags

This circuit is built **instead of running the redesign** on the fixed product when deriving a contradiction to block hardness. Compute the flags $`F_i`$ of one interval $I$ as in [the proof](packing.md#the-monotone-test-used-at-a-step). The next function of the old tag $`z=2p+y`$, given physical weight $v$ and these flag values, is increasing in each argument. Use

```math
 \Phi(z)=\bigvee_{i\in I}(F_i\land A_i(z,v)).
```

The following cases give the required table $A$.

| Implementation | Test against label $i$ |
|---|---|
| Shift | $`[\lfloor z/2\rfloor+\lfloor v/w\rfloor\ge(i+1)B]`$ |
| Grid, $`i\lt n-1`$ | $`[V(z,v)\ge 2\min((i+1)B,D-1)]`$ |
| Grid, $`i=n-1`$ | $`[V(z,v)\ge 2D-1]`$ |

For a grid label below the last, a clipped word passes the corresponding strict comparison, and an unclipped word passes precisely if its level reaches $`(i+1)B`$. For the last label only the extra positive case passes. Thus on legal inputs these tests give the exact behavior used in (3). At a fixed tag each entry is one constant or one positive threshold in $v$. No nonmonotone bit of $v$ needs to be computed.

In the old topological order take the old binary gates once with the NOTs cut. At a cut let $c$ be its producer. Maintain a prefix flag for the tentative old word, starting at one. For each possible prefix before this cut, let $z'$ be the largest tag beginning with this prefix and a zero digit next, with all later digits and the final bit set to one. Use as replacement $a$ the OR over those prefixes of their flags AND $`\Phi(z')`$. Generate left and right child flags by AND with $a$ and $c$ respectively. No answer is required of the resulting flags after an error.

As long as $c,a$ are opposite, each supply equals the true complement of the producer, and there is a single correct live prefix. With that prefix, two ones mean the true tag is greater than $z'$ and passes. Two zeros mean it is at most $z'$ and fails. At the leaves use the live-prefix selection of $`\Phi(2p+y)`$, using the modified output for $y$. In reverse order of the cuts update that tail by

```math
 Y\gets(c\land a)\lor((c\lor a)\land Y).
```

So the first equal pair overwrites every subsequent error. Otherwise the output and tag are genuine. This is the monotone tag traversal of [SPREAD](../l3-spread/grid.md#monotone-queries-from-one-pass), now using all the correction flags for the current interval as target inputs. They can vary with **all** product blocks. Holding them fixed just during an evaluation is sufficient.

For at most $W$ flags charge the following binary gates.

* At most $u$ old binary gates, each shared across all old prefixes and all correction flags. For the shift the answer bit $y$ is unused, so only binary gates feeding the old NOTs are needed.
* At most $`P(P+1)`$ for the positive population table by the two-gate prefix threshold recurrence, $`2(N-1)`$ for the old prefix flags and $`4k`$ for the sweep.
* At each of the $`N-1`$ internal positions and each target flag, at most three gates for the conjunction of the two flags with a threshold and the OR aggregation. At each of $N$ leaves and each target flag, at most five. First compute $`A_i(2p,v)\lor(y\land A_i(2p+1,v))`$, then combine with both flags. Thus $`8NW`$ suffices. Costs cover inactive as well as active positions.

Adding the hit, a final OR and the flag DAG gives (1). In particular the term $hb$ in the cost of the actual redesign does **not** recur in this monotone block argument. For the shift the last label always has false strict test, and for the grid the highest flag is constant one whenever its interval is used.

## Other correction interfaces

Suppose instead the early digits of the **redesigned** circuit are given a joint positive replacement guard on an interval as in [the earlier result](../l3-guard/matches.md#a-general-descent-on-matched-inputs) at `d9f61cf0b99e5c0224f5c0ffd7f8e26e02f79fd3`. Let $`u'_j`$ count binary ancestors of those $j$ producers after the redesign, and let the guard cost $L'$ outside that cone. Run only those producers with the replacements, and use the first-collision sweep with **constant false tail**. A missed interior positive must match. A negative below the interval is rejected on a collision and every internal negative is rejected even on a match. Comparable matches share a prefix because both monotone rails are complementary. Thus the same bound per interval follows directly with sufficient block budget

```math
 u'_j+L'+4j+P^2 2^{d-1}+1
```

for the shift. Count every shared gate once in the union. For the grid additionally OR the positive clipped test, charging at most $`u+P(P+1)+2(N-1)+4k+8N+1`$ more by the one-target traversal, or its actual incremental price. This variant protects the interval count even for joint strategies with arbitrary taps priced in the positive circuit. It does not require extracting separate tests from such a strategy or paying for the entire suffix. The ordered-pair theorem uses the less expensive one-traversal bound directly.
