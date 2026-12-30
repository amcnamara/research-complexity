# Dense continuous weights constant along each payload row

**Author theorem.** In [the dense bipartite test](variation.md) allow every left label $a$ a different weight $s_a$ on its $q$ edges. They can vary independently over any prescribed interval $[1,U]$, $U\ge1$. At every selector split **every** edge weight arbitrarily between its two ends, with the choices completely independent between selectors. The least width over common additions on all translated columns is $\Theta(D\log D)$ for balanced $p,q,t$. The upper bound needs $O(D\log D)$ negative inequalities. It allows arbitrary permutations, real amounts and every tie. One may alternatively take weights constant on each column, or combine the two **families of tests** by adding their summands. This last operation does not add the weights inside one test.

The main point is the continuous aggregation. Even $t$ sets of $pq$ arbitrary fractional assignments have a short common certificate here. The [uniform proof](uniform.md) permutes labels on both sides. Now that may change the weights. The [sparse proof](../paired-slack/mixtures.md) pays for every active edge at each selector, which here would be cubic. We use symmetry only on the right.

## The exact histogram

Use one selector first, writing $b_a$ for its left totals and $c_j$ for its right totals. Require $0\le b_a\le q s_a$. In each row of the matrix of amounts **sent left**, the entries are in $[0,s_a]$ and sum to $b_a$. Their convex set is the hull of the permutations of the vector $u^a$ which fills early positions to capacity, then has at most one partial position and zeros thereafter. Two strictly partial positions would permit a signed exchange contradicting extremality. Hence possible right totals satisfy exactly

```math
 \left(\sum_a s_a-c_j\right)_{j=1}^q\in\Pi(L),\qquad L=\sum_a u^a.      \qquad (11)
```

Indeed the Minkowski sum of these permutation hulls is the hull of permutations of the sum, since each direction is maximized by the same order in all summands. The [variable sorting relation](uniform.md) costs $O(q\log(2q))$ inequalities.

Define atom weights at integer knots $0,\ldots,q$ by

```math
 m_{ak}=(s_a-|b_a-ks_a|)_+,\qquad z_k=\sum_a m_{ak}.
```

Only the two neighboring knots of $b_a/s_a$ can contribute. Their masses sum to $s_a$, and their first moment is $b_a$. With all mass at $k$ the filled row has $k$ entries of $s_a$, so by interpolation

```math
 L_j=\sum_{k\ge j} z_k\qquad(1\le j\le q).
```

The task is to enforce all $z_k$ without paying for every $(a,k)$ pair.

## Four keys per row

Use the [exact gate lemma](../paired-slack/mixtures.md#a-linear-test-at-exact-evaluations-of-maxima) at `78a4dee43789f983ea8a8558456de85fb10e7b5c`. At exact negative support height it gives all binary maxima of signed homogeneous linear inputs with two inequalities per maximum on each side. We first describe the gates in units of the row scale. Use $(x)_+=\max(0,x)$.

For each residue modulo four, consider the list of its nonnegative knots up to $q$. Pad it to a power of two with consecutive further knots of that residue. An empty list may be skipped. For input $(b,s)=(b_a,s_a)$ compute the distance $d$ to the closest **scaled** knot $ks$ and a key $K$ in the range of **unscaled** knots. It must equal the integer $k$ whenever $d\lt s$. In this case the closest knot is unique. The record has amount $(s-d)_+$. Padded knots add no mass because $b\le qs$. Thus every nonzero record has the exact key of its atom. A zero record may have a nonintegral key.

Here is a recursion with only one call at each level. A singleton $k$ gives $`d=|b-ks|`$, $K=k$. For a longer list let $h$ be the midpoint of its extreme knots. Reflect about the midpoint, calling the half-size construction with $`b'=|b-hs|`$ and the list $2,6,\ldots$ of positive offsets. Let its output be $d,K'$. Keep that distance and set

```math
 K=h+\min(K',B(b-hs)_+)-\min(K',B(hs-b)_+),
 \qquad B=16(q+1).
```

This is in range. Reflection preserves the nearest distance. When $d\lt s$, the offset is at least two and $`|b-hs|\gt s\ge1`$. Therefore the correct sign of the full offset is restored, since $B$ exceeds every padded knot. This proves the requirement, including all midpoint ties where the mass is zero. Computing all the records takes $O(p\log(2q))$ maxima. No discontinuous choice of a closest index is requested at zero mass.

## Sorting without leakage at ties

Adjoin $q+1$ records with keys $k$ and signed amounts $-z_k$, imposing $0\le z_k\le pU$. The keys are functions of the price alone. The unknown marker amounts are **linear witnesses**. The following constraints certify that the total in each bin is zero. Their validity on zero records is important, since an unconstrained chain of them could transfer mass between bins.

For each key $K$ compute the tag

```math
 g(K)=(1-4\,\mathrm{dist}(K,\mathbb Z))_+ .
```

A nearest distance on the bounded nonnegative key interval costs $O(\log(2q))$ maxima. Pad a consecutive integer list covering the interval to a power of two and repeatedly reflect about the midpoint, keeping the positive offsets with spacing one. At the singleton take the absolute difference. The tag is four-Lipschitz. Use a sorting network on the $O(p+q)$ keys. For comparison of $x,y$ with tags $g_x,g_y$, the tag on the smaller output is

```math
 \min\big(g_x+4(x-y)_+,\ g_y+4(y-x)_+\big),
```

and subtracting it from the tag sum gives the other. These are exact by the Lipschitz bound even if the keys coincide. Thus we pay only a constant per comparator for transporting tags.

Let $H=pU$. On **every wire** require the signed amount $v$ to satisfy $`|v|\le H g(K)`$. In each comparator preserve the sum of amounts. For inputs $x,y$ in that order and outputs sorted increasingly, require

* the absolute amount discrepancy along each straight connection at most $2H(1-2(y-x)_+)_+$,
* the discrepancy along each crossed connection at most $2H(1-2(x-y)_+)_+$.

The right sides are gate outputs. Actual sorting of whole records respects these inequalities, with either tie decision allowed. In an arbitrary feasible routing, every nonzero amount lies in an open band $`|K-k|\lt1/4`$ about one integer. If two keys are in different bands, their gap exceeds $1/2$, so the appropriate two connections are exact. If at most one key is in a band, all other amounts are zero and conservation suffices. If both are in the same band, conservation preserves the total there. Thus each band total is invariant, regardless of exchanges between nearby keys.

For the sorted list let $C_i$ be the signed prefix sum through position $i$. Require the final sum to be zero and, at every consecutive pair, impose

```math
 |C_i|\le 2H\min\big(g(K_i),g(K_{i+1}),(1-2(K_{i+1}-K_i))_+\big).
```

The sum resets to zero at every band boundary, even if ghost records fill the gaps. Hence the incoming band totals are zero and the claimed histogram follows. Conversely, for the true histogram choose honest sorting. Only integer keys carry nonzero amounts. Any nonzero prefix sum is inside a run of identical integer keys and has magnitude at most $H$ because the total positive mass is at most $pU$. This supplies all witnesses, with no requirement that the sorted order of equal keys be unique.

## Counting and scope

Use the fixed selector penalty $P\gt pqU$ of (1), read the scale from a selector price divided by $P$, impose nonnegativity of that scale and homogenize every constant above. At zero scale impose zero prices by the bounds on the weights and totals, or directly by coordinate bounds. Enforce equality of all $q$ weights in each left row, the selector price equations and the scaled bound. At exact gate height, (11) proves validity for all words. Every real assignment supplies witnesses. The [scale lemma](../paired-slack/cone.md) now supplies a single common addition and a common factorization on every column, at cost

```math
 O\big(D+t(p+q)\log(2(p+q))\big)
```

in both lift inequalities for the addition and nonnegative factors. Signed linear signals can be shared, with $O(1)$ wires per comparator or recursive step, $O(D)$ price equations and linear-size prefix computations. The maximum depth is bounded by the number of gates. With an AKS sorting network it is logarithmic before the LP conversion. All input constants and the penalty can have polynomial bit lengths for rational polynomial-bit $U$, and the triangular multiplier and final scale arguments preserve polynomial bit length. The gate counts concern certificate conditions. They do not count a circuit for the unrestricted support.

The [uniform lower comparison](uniform.md) applies to the included unit weights at every $Q$ on all columns. It proves the matching order for balanced sizes. The construction also allows a fixed number of independently weighted rectangles partitioning the edges **when the selector totals per rectangle are visible to the gate inputs**. Without these readings one cannot silently compute keys for a hidden decomposition. In particular independently perturbing all $pq$ weights destroys the common column symmetry used in (11).
