# A single vector at the logarithmic-bin scale

We can meet the [worst-case distance guarantee](windows.md) and the [random-order guarantee](continuation.md) with **one** sufficient monotone observation. Both heights are $`O(P/\ell)`$. For the second claim take any one-bit projection on the installed switches and measure through the last independent prefix in a uniform order. The bound holds in expectation, also after conditioning on any event of probability at least $`P^{-c}`$ for fixed $`c\ge1`$. The probability of exceeding the bound before conditioning is at most $`P^{-c}`$. The observation has size $`O(P^{15/2})`$. It is independent of the space, placement, parameter, prefix order and stopping time. The preceding [signed estimates](continuation.md#a-simultaneous-observation-with-no-random-inputs) for the random test use the unnested version only.

## One hierarchy per data weight

Use the [same sampling proof](continuation.md#many-tolerated-continuations-force-a-small-terminal-list), $a$ and $B_0$. At each level $`0\le i\le I=\lceil L\rceil`$ take

```math
 h_i=\lceil v/2^i\rceil,\qquad q_i=1/(2\cdot 2^i),\qquad
 p_i=q_i/(2a),\qquad C=\lceil24a\rceil .
```

Use the corresponding continuation probability for $h_i$ more steps. If fewer remain, call the mask bad at that level. Otherwise it is good exactly when this probability is at least $`P^{-B_0}`$. In the [window computation](windows.md#stop-at-large-unions), take width $w_i$ equal to the largest power of two no larger than

```math
 1+\left\lfloor\frac{\ell}{8\log_2(4C2^i)}\right\rfloor .
```

Set $`g_i=w_i-1`$ and $`b_i=C2^i g_i`$. Eventually all $g_i$ are positive. These widths are nonincreasing, satisfy $`1/w_i=O((i+1)/\ell)`$, and give nested partitions of $`0,\dots,v`$ by starting at zero and truncating the last window. Equal widths in consecutive levels cause no difficulty. We have $`b_i=O(\ell^2)`$, $`\binom{b_i}{g_i}\le P^{1/8}`$ and terminal sizes at most $`3v/(C2^i)\le p_i v/2`$. The smallest $`p_i v`$ still tends to infinity. The proof of (3) and the subsequent two samplings thus apply at each level, with $`2P`$ fixed partition trees per level. Choose them separately. At a matched window and data slice the two positive signals at this node agree on the answer whenever the current mask is good for level $i$. For arbitrary words they have the same one-sided guarantees. These guarantees require **only** the matched window. No goodness information is a gate input.

## Mask the boundary tests too

At a node for a window $`[l,h]`$ use its lower and upper bits $D,H$. At the last level take the child payload to be the raw word. Otherwise take the concatenation of the blocks of its child windows, **including their boundary tests**. The block returned by the node consists of

* the threshold $`[r\ge l]`$,
* both bits $D,H$, and one bit $`D\lor(H\land Z)`$ for each bit $Z$ of the child payload, all three kinds clipped to $`[l,h]`$ by the window clip.

Concatenate the blocks of the first level and clip the entire result to the matching data weight. Include the data themselves. A decoder at a visited level locates the active node by the last high lower-end threshold, returns the agreeing sign, or continues on disagreement with the actual child payload. At the last disagreement it gets all raw ports. An impossible crossed pair can be ignored. This suffices for both full closures. Every node has only one parent, so the additional masking costs at most the total unmasked length times $`I+1`$. The raw part has $`O(P^2)`$ bits per slice, and there are $`O(P(I+1))`$ other local bits per slice before masking. These costs fit the gate bound. The decoder can even use signed selectors level by level and one final affine test at polynomial cost inside that bound. No small NOT estimate for this decoder is required.

The order of operations matters. Clipping descendants after masking by the ancestor's agreement could reveal every descendant boundary. Here at agreement the entire payload below a visited active node is constant. Outside a node's window even the masked payload has saturated.

## Charge the tails

On a chain with one switch opening per step, every report change is accounted for by at least one of the following events.

1. At a visited level the rank moves to a new window, or an active node's $D$ or $H$ changes.
2. The decoder reaches exposed raw input at both ends of the step and the raw word changes.

Indeed, if all active ancestor windows and their bits stay unchanged, then either they keep a constant agreement payload or the common child is visited at both ends. Inactive blocks remain saturated unless a boundary was crossed. A parent event already accounts for the whole step, even if every descendant also changes. Each window has at most two changes of its own two bits while active by monotonicity. Thus a level of width $w$ visited only in a tail of length $s$ contributes at most $`O(1+s/w)`$ changes, without assuming that visits fill the tail.

With probability at least $`1-(I+1)P^{-B_0}`$, for **each** level $i$ the portion of the stopped chain from its first bad prefix has at most $`h_i+1`$ steps including entry. This is the [first bad prefix argument](continuation.md#a-simultaneous-observation-with-no-random-inputs) and a union bound. It concerns only the order and dependency space. Until then this level hides all descendants when reached. The first level can be visited throughout. Subsequent levels require a disagreement of the preceding level, hence visits are confined to that preceding tail. The exposed raw steps are confined to the last tail. Sum the resulting bounds to get

```math
 O\left(1+\frac{v}{w_0}+
       \sum_{i=1}^I\left(1+\frac{h_{i-1}+1}{w_i}\right)+h_I\right)
 =O(P/\ell)
```

by convergence of $`\sum_i(i+1)2^{-i}`$ and $`2^I\ge\ell`$. Exceptional steps contribute at most $`P^{1+c-B_0}(I+1)`$ to the conditional expectation. This estimate is uniform in all the fixed laws and translations for a given permutation and space.

Finally place the [deterministic distance observer](windows.md#the-physical-observation) outside this construction, replacing its raw payload in each window with the common hierarchy payload at that data weight. Only the outer masks need repeating, with $`O(P^4(I+1))`$ extra gates more than sufficient. On the distance tests the outer pairs agree, so their bound is preserved. On all other chains at fixed data, the outer boundaries and two-bit changes cost $`O(P/\ell)`$ in total. A remaining visible change requires a change of the same underlying hierarchy payload. Hence the second bound survives too. All computations together fit $`O((I+1)P^{29/4})=O(P^{15/2})`$. This gate bound is strictly below the literal eighth power eventually and counts every tree, guard and output gate.
