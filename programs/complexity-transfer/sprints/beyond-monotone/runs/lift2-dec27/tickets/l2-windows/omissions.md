# A cost of supplying the intermediate answers on Hamming windows

**SUPPORT · circuit · unconditional hand proof for a restricted method.** Write $g=d-1$ for the difference between the last and first weights of a window. One natural method of removing negative literals supplies a smaller problem after fixing a reverse coordinate. Even if each response may keep $`g-h`$ of the $g$ coordinates visible, the simultaneous responses below need $`\Omega_g(n^h)`$ physical binary gates at the center. The response can be chosen separately on each pair of inputs, from either side of the comparison. The example is a binary span predicate with one distinct nonzero vector per input. Its answer alone needs only linear monotone size.

## What is counted

Fix an increasing predicate $f$ on $n$ bits, identifying inputs with their sets of ones. Use binary AND and OR, free inputs, constants, wires and fan-out, and arbitrary depth. The weights run from $k$ through $`k+g`$ inclusive. For any $g$-set $T$ of positions consider the two families

```math
X_T=\{x:|x|=k,\ x\cap T=\varnothing,\ f(x)=1\},\qquad
Y_T=\{y:|y|=k+g,\ T\subseteq y,\ f(y)=0\}.
```

For every $`x\in X_T`$ and $`y\in Y_T`$ require **some physical signal** $b$ of the same monotone DAG that is independent on the whole cube of at least $h$ positions of $T$, and satisfies either of the following.

* $`b(x)=1`$ and $`b(y')=0`$ for **every** $`y'\in Y_T`$ with $`|x\setminus y'|=1`$.
* $`b(y)=0`$ and $`b(x')=1`$ for **every** $`x'\in X_T`$ with $`|x'\setminus y|=1`$.

The choice of signal, omitted positions and side has no cost. A signal can serve as many challenges as its truth table permits. No requirement is made on the rest of that signal's domain except monotonicity and the stated independence. If either family is empty there is no demand. Input and constant signals would be free if they sufficed.

The signal need not even separate the selected pair if it is far apart. Only the indicated one-sided neighbors are tested. Merely separating the selected pair with no neighborhood condition would be trivial by one input. Conversely, if one common response for $T$ accepts every row and rejects every column, the display is more than satisfied provided it omits the required positions. The main size question asks for a single output with **no** omission condition.

## Why test this method

[Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) supplies monotone replacements for negative literals by shortening the interval one layer at a time. At a fully expanded path of $g$ different fixes the residual layer has weight $k$ outside $T$. For any pattern $`D\subseteq T`$ fixed to one, the test on this layer can compute $`f((w\setminus T)\cup D)`$. This accepts every $`x\in X_T`$ and rejects every $`y\in Y_T`$, by monotonicity. It ignores all of $T$. Arbitrary choices between fixing a variable low or high are therefore covered when all these residual answers are supplied. The bank of simultaneous minors also covers shared rank tests used to supply such individual answers. The claim does not force an optimized computation to materialize those answers.

Here is a useful weaker sufficient condition, allowing several choices of masks. For each positive endpoint $x$, support a sequence of at most $g$ requests for absent coordinates. At a request for a still live position, erase any additional set including it, retaining a signal independent of all erased positions. After $j$ requests, if $a$ present bits of $x$ have been erased, the signal must accept $x$ and reject every word whose remaining bits fail $f$ after erasure and have weight at most $`k-a+g-j`$. Replacing the cleared positions by zeros is understood. This is the accepting-path and all-negative guarantee of the [short-witness construction, equations (1)–(2)](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md).

For any $T$ disjoint from $x$, request its nonerased positions until it is exhausted. At that point the common erased set contains all of $T$. The remaining part of $x$ has value one under $f$, or else the signal could not accept $x$. For any $`y'\in Y_T`$ with just one missing bit of $x$, that missing bit must still be live, since otherwise the remaining part of $x$ would be contained in $y'$. Thus **all** $a$ erased ones of $x$ also occur in $y'$, in addition to the $g$ erased ones from $T$. The residual weight of $y'$ is at most $`k-a`$ and the residual predicate is false by monotonicity. So the signal rejects $y'$ as required. This supplies the first side even when the path can erase redundant ones. Applying the same argument to the dual and interchanging AND and OR gives the second side for the corresponding construction. One may choose which of the two guarantees to use separately at every endpoint pair. There is no requirement to retain a private word, a common witness, an editing transcript or a rectangle name.

## One binary configuration for both directions

Take $`m\ge2`$ and $`1\le h\le g\lt m`$. Use an independent basis $`z,e_i,b_i`$ for $`1\le i\le m`$, augmented by $`w_1,\ldots,w_{g+1}`$. The target is $z$. Enable the following individual columns, once each.

| Data or control | Columns |
|---|---|
| Data pair at row $i$ | $`e_i,b_i`$ |
| First controls | $`A=z+\sum_i e_i`$ and $`U_i=e_i+b_i`$ |
| Second controls | $`V_i=z+e_i+b_i`$ |
| Extra conjunction | $`w_j`$ for $`1\le j\le g+1`$, and $`W=z+\sum_j w_j`$ |

There are $`n=4m+g+3`$ inputs and $`2m+g+2`$ basis vectors. All sums are over the binary field. Choose $`k=2m+1`$, so $`2k+g=n-1`$. This puts the window at the center up to rounding.

* With just the first controls enabled and the extra conjunction off, the data must hit each pair. Modulo each $`U_i`$ the two data columns coincide. To obtain $z$ one must use $A$ and cancel its component at every row. Let $x$ have these first controls and exactly one data bit in each pair, making weight $k$.
* With just the second controls enabled and every $`w_j`$ but no $W$, at least one complete pair is needed. Using $`V_i`$ requires both its data columns to cancel that row. Conversely a full pair and its control suffice. Let $y$ have these second controls, all $`w_j`$ and exactly one data bit per pair, making weight $`k+g`$.

Every column is essential. For $A$ and the data, use the first control setting. For $`U_i`$ choose $`b_i`$ in that setting. For $`V_i`$ complete just its pair in the second setting. The extra conjunction works with all controls and data off.

The active $`U_i`$ can be redundant when $`e_i`$ is the chosen bit. This is why the argument for paths above checks which erased positions survive in a neighboring input. It makes no minimality assumption.

## Counting

Choose a uniformly random $g$-subset $G$ of the $m$ rows and a fair bit in every row of $G$ to make $T$. In the construction of $x$ take the other data bit of each chosen row, and in $y$ take the bit from $T$. Outside $G$, choose the bits in the two words independently and uniformly. Thus $`x\in X_T`$ and $`y\in Y_T`$.

Fix a physical signal $s$. Mark a row if it ignores at least one of that row's two data bits. Write $Q$ for the fixed set of marked rows, $`q=|Q|`$. To be usable it needs $`|Q\cap G|\ge h`$. Moreover each row outside $G$ has a forced dependency.

* If $s$ serves the first side, it must depend on the bit chosen in $x$ at that row. Otherwise remove that bit, add $T$ and add one $`w_j`$. The new word is in $`Y_T`$ since the row is empty and the extra conjunction is incomplete. Ignoring the removed bit and monotonicity force $s$ to accept this word, a contradiction.
* If $s$ serves the second side, it must depend on the unchosen bit in $y$ at that row. Otherwise remove $T$, remove one $`w_j`$ and complete the row. The word belongs to $`X_T`$ because the completed pair with $`V_i`$ produces $z$. By monotonicity and independence from the added bit, $s$ would reject it.

Thus for either side each marked row outside $G$ imposes a condition of probability at most $1/2$, independently conditional on $G$ and $T$. The probability that this signal serves a random demand is at most

```math
2\,\mathbb E\left[{\bf1}_{|Q\cap G|\ge h}\,2^{-|Q\setminus G|}\right]
\ \le\ 2\left(\frac{2g}{m-g}\right)^h. \qquad (1)
```

For the inequality put $`p=g/m`$. Sum over possible $h$-subsets of $Q$ contained in $G$, each of probability at most $`p^h`$. Conditioned on any such inclusion, each additional specified set of $j$ rows has inclusion probability at most $`p^j`$ by drawing without replacement. In the $`q-h`$ remaining marked rows expand the product of $`(1+{\bf1}_{i\in G})/2`$. Its expectation is at most $`((1+p)/2)^{q-h}`$. Hence before the factor two we get, for $`q\ge h`$,

```math
\binom qh p^h \left(\frac{1+p}{2}\right)^{q-h}
\le \left(\frac{2p}{1-p}\right)^h
```

by one term of the binomial theorem. For $`q\lt h`$ the probability is zero.

Each usable signal depends on at least $`m-g`$ different inputs on the tested pairs. When $`m-g\ge2`$ it must therefore be a binary gate. A union bound gives at least

```math
\frac12\left(\frac{m-g}{2g}\right)^h
```

physical gates, independent of all shared subexpressions and of any uncharged selection rule. With $`h=g`$, the following sharper count gives at least $`\binom mg/2`$. If $b$ of the $q$ marked rows have both bits ignored, all $b$ must be in $G$. The other $`g-b`$ rows of $G$ must be among the singly marked rows, and their ignored bit is prescribed. Conditional on this choice of $G$, the prescribed orientations and the witness requirements outside $G$ cost a factor $`2^{-(g-b)}2^{-(q-g)}`$. The first side therefore has probability at most

```math
\frac{\binom{q-b}{g-b}2^{-(q-b)}}{\binom mg}
\ \le\ \frac1{\binom mg},
```

with the same estimate for the second side. Impossible indices have probability zero.

## Sharpness on the same instance

Here is the unrestricted circuit. If $W$ and all its required private columns are available the answer is one. Otherwise the private coordinates force their coefficients and that of $W$ to zero. Try the two coefficients of $A$, requiring it enabled if used. Conditional on this coefficient $a$, each row must contribute $`a e_i`$ in its two private data coordinates and either parity in the $z$ coordinate. For each of the two required parities, OR the products of the input bits for the admissible choices of the four coefficients at the row. This costs a constant per row. Combine two such pairs of parity responses by OR over the two possible decompositions of each resulting parity, taking AND within a decomposition. This associative product sums contributions by parity. Require final parity $`1-a`$ and OR the two possibilities for $a$. Total size is $`O(m+g)`$.

Even the simultaneous requirement has the matching exponent $h$ for this example at fixed $g,h$. Supply one response $`f(w\setminus H)`$ for every $h$-set $H$ of positions. For challenge $T$ take any $`H\subseteq T`$. The response serves all pairs by monotonicity. For each value of $a$ precompute the products on all consecutive intervals of unchanged rows in $`O(m^2)`$ gates by accumulating from each possible start. Do the same for the extra conjunction. For $h=1$ just prefixes and suffixes suffice in linear size. Each response recomputes only rows touched by $H$ and combines them with the precomputed intervals in $`O(h+1)`$ gates, also accounting for disabling $A$ or an input to the extra conjunction. This prices physical gates once. The resulting size is $`O_h(n^h)`$ for fixed $`h\ge1`$. The shared scalar answer without these simultaneous requests is much cheaper when $h$ grows.

## Locations and scope

At $g=1$ even a single pair of adjacent central layers already needs linearly many responses when the one reverse coordinate must be omitted. At $g=0$ exact signs on a single layer follow from thresholds on all other positions. For an arbitrary starting weight $k'$ at order $N$, this lower example fits whenever $`k'\ge2m+1`$ and $`N-k'-g\ge2m+2`$. Add zero vectors with bits fixed high and low so that both endpoints translate by the same amount. Independence from challenged data bits survives fixing the padding. Thus one may use $m$ of order the distance to the nearer end when this distance is sufficiently large compared with $g$. This is a restriction on shared responses, including at sublinear distances from an end.

The [earlier local-reconstruction obstruction](https://github.com/amcnamara/research-complexity/blob/52f37ab790b9100ceec8d367363baa2ac3353d5a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-protocol/threshold.md) concerns a supplied communication protocol and words available on a route. Here there is no supplied circuit or protocol. Only a specified set of scalar responses is demanded and the input is an explicit binary span predicate. This distinction is also the limit. A circuit that directly builds a single accepting bit, responds only to selected reverse positions, or uses information from both sides without the neighbor guarantees can avoid the count. The proof gives no lower bound against sublinear global weight comparisons on the host.
