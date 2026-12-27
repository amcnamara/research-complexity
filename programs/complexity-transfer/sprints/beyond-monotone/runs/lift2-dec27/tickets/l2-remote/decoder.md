# A monotone decoder on arbitrary host words

There is a stronger comparison than simply reading the face. It allows extra enabled ports, even on the transmitting tree. Use the [flag layout and map](flag.md), with all address permutations fixed. For any family $`B\subseteq V_H`$ of source negatives, there is a set $`Z_B`$ of remote host negatives giving, for either $`\mathcal C=C_k`$ or $`\mathcal C=J_m`$,

```math
\mathcal C(U_H,B)
\ \le\ \mathcal C(X_*,Z_B)
\ \le\ \mathcal C(U,Z_B)
\ \le\ \mathcal C(U_H,B)+4P. \qquad (1)
```

These are [optimized prices](price.md#optimization-and-cost-convention). No ranks or NOTs are added in (1), and the same decoder works for all $B$.

## What to compute

Use logical addresses. Given an arbitrary target word $y$, mark the outgoing edge at the start of the path if **any** enabled tuple gives it address zero. At each other internal vertex of the flag tree mark an outgoing edge if its incoming edge was marked or **any** enabled tuple has different addresses on this incoming and outgoing pair. Treat each outgoing edge separately. Thus a mark propagates along its descendants. Empty stars issue no new marks.

For a source vertex $u$ let $`A_u`$ be the list of projections onto source edges of all enabled tuples with flag one. Define $`D(y)_u`$ by

* returning the full source list if the attachment to $u$ was marked or some enabled tuple with flag zero has a nonzero source projection,
* otherwise returning $`A_u`$.

These are monotone functions on the entire host cube. An OR per outgoing edge, including its parent's mark, costs at most 16 gates per edge, with fewer than $v$ edges. At $u$, OR the offending flag-zero ports together with the attachment mark for at most 16 gates. Form all projections with flag one by ORs on disjoint port classes for at most 16 more gates. OR the error flag into each resulting bit, at most eight gates. The total is at most $`56v\lt4P`$. A logical address swap just permutes inputs. **One copy** of this decoder feeds the entire circuit or the whole bank of cuts and decisions.

## Why the directions agree

First, $`D\Phi`$ is exactly the identity. No transmission is marked and the only flag-zero tuples at source vertices have zero source projection.

Second, $`D(U)\subseteq U_H`$. Consider the actual row below a host positive. At every unmarked attachment the addresses along its route must all be one, by induction from the root. Hence the row's internal tuple is available at every source vertex, either from its projected list or from the full replacement. These choices agree on all internal edges.

Third, $`D^{-1}(V_H)\subseteq V`$. Suppose a source witness $(s,r)$ covers $D(y)$. On any full list the incident slopes and right side vanish by testing the zero tuple and each unit. Lift the witness exactly as in [the homogeneous equation](flag.md#the-map-on-all-words). The flag tree carries the sums of descendant right sides. If a flag edge is marked, every descendant attachment is marked and its source right side is zero. Thus that edge has slope zero. At an internal vertex with a nonzero outgoing slope, each such child edge agrees with the incoming edge on every enabled tuple, since it is unmarked. Their sum cancels the incoming term. With all outgoing slopes zero, the incoming slope also vanishes. The first edge has slope one, so the root has no enabled flag zero. At a source vertex replaced by a full list every term is zero. Otherwise every flag-zero tuple projects to zero and every flag-one tuple satisfies the source witness. The unused incidences have slope zero. This verifies (1) of [the witness model](flag.md#model-and-witnesses) and the logical right sides sum to one.

The third assertion would fail for a rule that just ignores nonzero projections at flag zero. Take a source consisting of one edge. Its two flag-one lists require opposite addresses, zero on the left and one on the right. Start with the image and also enable the left flag-zero tuple with source address one. A decoder ignoring it still sees a contradiction. But at the left star the three enabled pairs of flag and source address have the fourth pair in their binary affine hull. A global address with flag one and internal address one now obeys every affine equation valid on the lists. This rules out any odd witness on the host. The full-list rule removes the spurious demand. No claim is needed about whether all negative words decode to negatives.

## Consequences for a common implementation

Set $`Z_B=Y_*\cap D^{-1}(B)`$. It contains $`\Phi(B)`$. Even the smaller set obtained by also requiring every odd component of every witness to contain the fixed path still contains $`\Phi(B)`$. Restriction to the face gives the first inequality in (1), positive containment gives the second, and precomposition with $D$ gives the last. All three comparisons remain valid for any intermediate $Z$ with $`\Phi(B)\subseteq Z\subseteq Z_B`$.

For downward closed $B$ this includes all downward changes to the face-negatives that remain remote, by monotonicity. It also covers many words **above** each image. At any interior path vertex one may add a tuple differing from a present tuple only on an unused incidence. Do this independently at any subset of the interior vertices. The decoder is unchanged. Every witness of a larger word is still a witness of the original, and at least one remains by the third assertion. Hence these $`2^{\Omega(P)}`$ variations per image in the linear layout still have the same compulsory path. This observation uses the base definition of $`Y_*`$.

A related exact identification applies if there were no excluded words on the positive side of the image. On $`D^{-1}(U_H)`$ versus $`D^{-1}(B)`$ the prices are within the same additive $4P$ of the source by precomposition and restriction. This last positive set can extend beyond $U$. Inequality (1) already uses actual host positives.
