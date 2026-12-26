# A sharp obstruction to calibration on native HALF-CLIQUE

Let $V$ be every sufficiently large native order, $`N=\binom V2`$, $`q=\lfloor\log_2 N\rfloor`$, and $f$ the HC bit with clique threshold $`\lceil V/2\rceil`$. Use finite input-independent laws, success at least $`(1+\gamma)/2`$ on **each** input of weight between $`N/3`$ and $`2N/3`$, polynomial mean binary size and at most $q$ NOTs per draw. Require positive depth-two unbounded-fan-in descriptions for the test feeding each next NOT after any prefix has been fixed, of polynomial mean total size. All bounds are nonuniform with common exponents over lengths.

**Result.** Suppose the output after the tests uses the layer answers as specified below. Then

```math
\gamma=O\left(\frac{D(\log N)^{3/2}}{N}\right). \qquad (12)
```

At $`D=1`$ this rules out the requested $`(\log N)^2/N`$ scale **for this calibration procedure**, even with shared guard inputs, dependent groups, varying tie rules and arbitrary use of earlier answers in choosing synthetic thresholds. [The constructive bound](groups.md) attains the order under the separate premise of ordinary polynomial HC size. The upper bound does not assume that premise.

## Continuations covered

For a draw and a fixed answer transcript $t$, consider two Boolean functions $`U_t(x),V_t(x)`$ giving the responses if the target label were provisionally zero or one. The actual response is the corresponding function at the true label. The notation $`V_t`$ denotes a Boolean response, while $V$ without a subscript is the graph order. The following are sufficient.

1. $`U_t`$ is increasing, $`U_t\le V_t`$, and whenever $`x\le y`$ and $`|y|\ge|x|+D`$, we have $`V_t(x)\le U_t(y)`$. Here $D$ is bounded by a fixed power of $`\log N`$.
2. On every **fixed weight** $w$, each provisional response has a signed unbounded-fan-in AND/OR description of some common constant depth on the raw inputs. It need only agree on that slice. Require polynomial mean total description size over weights, prefixes and both labels.

The main case is any positive combination of weight predicates $`[|x|\ge j]`$ and the clipped layer answers [(1)](groups.md), after the transcript has been specified. Condition 1 follows by comparing the two possible labels one weight apart. Condition 2 is automatic because each provisional response is then a constant on a fixed weight. A separate circuit is allowed for every transcript. This covers the entire method of matching a synthetic count to any number of groups, where the chosen weight cut depends on their answers and the draw. One does not need to assume those counts have the same law.

More generally, a clipped answer on an interval $`[l,l+d-1]`$ with $`d\le D`$ becomes $`[|x|\ge l+d]`$ for provisional zero and $`[|x|\ge l]`$ for provisional one. Positive raw arguments may be used too, as long as condition 2 holds after the substitutions. For example arbitrary constant-depth positive logic on raw bits, weight cuts and clipped answers qualifies, even if the clipped answers internally have unbounded depth. For an ordinary circuit redesigned to use the internals of layer circuits or arbitrary positive continuations, condition 2 has not been established. Neither provisional label is assumed available to the actual circuit.

## Product upper bound with raw arguments

Take a pool of $`L=\Theta(N)`$ variables, making constant substitutions elsewhere. Give the pool independent product bits of bias $`p\in I=[1/8,3/16]`$. Write $`T(x)`$ for the actual transcript. For short let $`U(x)=U_{T(x)}(x)`$ and $`V^\star(x)=V_{T(x)}(x)`$ at each draw. Define

```math
H(p)=\mathbb E_p[V^\star(X)-U(X)].
```

The [signed score bound](bias.md) yields

```math
\int_I H(p)\,dp=O(D\sqrt q\log N/N). \qquad (13)
```

For clarity, condition 1 suffices for this step without condition 2. In (8) use $`G=U(X)`$. The read sum is unchanged in the proof, since only boundedness is used. At a leaf with $s$ positions unread and transcript $t$, average $`U_t,V_t`$ on the uniform $j$-subsets of the unread positions. Call these scalar averages $`u(j),v(j)`$. Their laws are independent of $p$ once the leaf assignments have been specified. Uniform slices are coupled by the first $j$ and first $`j+D`$ entries in one random ordering. Thus $u$ is increasing, $`u(j)\le v(j)`$ and $`v(j)\le u(j+D)`$ wherever defined. In the unread sum $`J-sp`$ is constant on each slice. Equations (10)–(11) of the score bound therefore apply to $`u,v`$ without change, with $J$ itself as the index. This proves (13). The full responses with $T$ varying need not be monotone.

## Force both labels at the same weight

The following step is needed because product inputs alone need not place substantial mass on both HC labels. It also avoids assuming success for a counterfactual label on a given word.

Take $`v=4\lfloor V^{1/6}/4\rfloor`$, $`k=v/4`$, $`b=\lfloor V/4\rfloor`$, $`L=\binom b2`$, $`n=\binom v2`$. Join a fixed clique of size $`\lceil V/2\rceil-k`$ to the $b$-vertex pool and isolate all other vertices. All images have weight in the promised middle third. Indeed the limiting extreme weight fractions are $`1/2`$ and $`9/16`$, from the forced clique and join and then the whole pool. HC here asks for a $k$-clique in the pool.

At fixed $`p\in I`$ generate the entire product pool graph $X$. Independently choose a uniform $v$-set $S$ in the pool, and let $m$ be its internal edge count. With failure probability $`o(1/N)`$, uniformly in $p$, all of the following hold.

* Every exterior pool vertex has at most $`v/5`$ neighbours in $S$. The bias gap $`1/5-3/16`$ is fixed, so Hoeffding and a union bound suffice.
* There is no exterior pool clique of size above $`v/32`$. At $`j=\lfloor v/32\rfloor+1`$ the failure probability is at most $`b^j(3/16)^{\binom j2}`$.
* $`\binom k2\le m\le\lfloor v^2/4\rfloor`$. The endpoints divided by $n$ approach $`1/16`$ and $`1/2`$, outside $I$ by constant margins. Apply binomial concentration.

On this event any pool clique meeting the exterior has size at most $`v/5+v/32\lt k`$. On the internal positions choose one graph of size $m$ containing a $k$-clique, and another of the same size contained in a balanced complete bipartite graph. The latter lacks such a clique for $`k\ge3`$. Replace the graph on $S$ by the first or the second, each with a uniform random labelling of $S$. Denote the resulting words by $`X^+,X^-`$. They have the same total weight $W$ as $X$. In the exceptional case use the same uniformly relabelled graph of size $m$ for both words. The choices are independent of the draw.

On good embeddings the expected difference between the yes and no answers is at least $`\gamma`$ by pointwise success. We can equivalently compare $`V^\star(X^+)`$ with $`U(X^-)`$ there. Allowing the worst sign on bad embeddings gives

```math
\mathbb E_p[V^\star(X^+)-U(X^-)]\ge\gamma-o(1/N). \qquad (14)
```

## Hide the placement, keeping the weight index

For each $w$ extend the specified slice descriptions to two circuits $`C_{0,w},C_{1,w}`$ on the pool, agreeing with $`U,V^\star`$ respectively when the total weight is $w$. For each transcript use the AND of the tests or their complements along its path and the appropriate provisional description, then OR over transcripts. Push complements down to signed literals by duality. Each path uses frozen tests so depth increases by only a constant. Total size is polynomial in mean even duplicating the descriptions for each path and weight, since $`2^q\le N`$. Off their designated weight these circuits are arbitrary.

To generate $S$, first choose a uniform set of $`U_0=\lfloor bV^{-1/8}\rfloor`$ pool vertices, then a uniform $v$-subset of it. Use the [clique switching estimate, equation (6)](../sim-limit-shallow/switching.md#iteration-and-the-support-bound) at `9a99866c5e800af2857eca8ea9f3e911494447ee` on the first set, fixing edges outside it to their values in $X$. With failure probability at most $`2V^{-6}`$ all $`2(N+1)`$ descriptions have at most $`V^{1/100}`$ relevant remaining positions **each**. In detail, take $`A\ge1`$ large enough to bound the mean total size by $`V^A`$, discard mass at most $`V^{-6}`$ by Markov at $`V^{A+6}`$ and use the gate union estimate $`V^{-A-26}`$ of that proof, even allowing a further union over the outputs. Its density range includes $I$.

Now expose the complete $X$ and hence $W$ **before selecting the final subset**. The second choice is still uniform. For each of just the two descriptions at $W$, two distinct relevant edges have at least three endpoints. No new relevance can arise by fixing other positions. The probability either restricted response needs two or more data positions is therefore at most

```math
2V^{-6}+2V^{2/100}(v/U_0)^3
=O(V^{-6}+V^{2/100-17/8})=o(1/N). \qquad (15)
```

Paying for every possible weight again in this last estimate would spoil it.

For the averaging argument one must now **forget** the internal edges. Each final support and the event that it has size at most one are determined by the draw, $S$, exterior assignments and $m$ via the total weight $W$. The same holds for the good embedding event. We use (15) only as an unconditional error bound, so do not condition the internal law on success of the intermediate switching procedure. Given the draw, $S$, exterior and $m$, the original data graph is uniform on that slice. The original and either relabelled replacement put probability $`m/n`$ on each individual data edge by symmetry of the vertices. For a function of at most one such edge this fixes the entire mean. Apply this separately to the two responses, which may use different edges. Bad final supports cost at most twice (15). Therefore

```math
\mathbb E_p[V^\star(X^+)-U(X^-)]\le H(p)+o(1/N). \qquad (16)
```

Equations (13), (14) and (16), integrated over the fixed positive length of $I$, give (12).

## A necessary test for departing from this calibration

Even without condition 2, equations (13) and (14) imply that an advantage of order $`(\log N)^2/N`$ at $`D=1`$ requires a discrepancy of that order in at least one of the following two comparisons, averaged over $I$ and the law.

```math
\mathbb E[V^\star(X^+)-V^\star(X)],\qquad
\mathbb E[U(X)-U(X^-)] .
```

These compare the same total weight and provisional label. For arbitrary provisional responses in condition 1, at least one must have this much probability of needing two or more edges on the random data slice, since dependence on at most one position gives zero discrepancy. Merely observing many flips of the guard bits does not witness this effect. For example the inclusion probability of a particular edge is fixed by the weight, while the joint inclusion probability of adjacent edges may depend on the graph. The obstruction leaves raw positive postprocessing of unrestricted depth open.

## Checks and proof scope

[Hidden.lean](Hidden.lean) checks the order and averaging steps, embedding arithmetic and transfer of exceptional mass. The six axiom reports are contained in propext, Classical.choice and Quot.sound at trust zero under the [same setup](groups.md#checks). [hidden.py](hidden.py) checks 1,256 single-edge expectations under exhaustive vertex relabelling, finds 11 pairs separated by a two-edge test and tests the slice order for 831 small positive continuations with raw positions. It uses fixed small triangles and bipartite graphs to test the averaging mechanism. The full HC embedding, switching, bounds and quantifiers are hand proofs.
