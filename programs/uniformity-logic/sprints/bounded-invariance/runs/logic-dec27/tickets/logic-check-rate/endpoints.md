# Fixed endpoints under independent changes of letters

This is the graph step in the [rate review](review.md). I checked the [pinned argument](https://github.com/amcnamara/research-complexity/blob/8f535e4d3397f6ec701279cae9ed2f7435829d51/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-rate/weights.md) with two modifications. A path to the initial state fixes the class at the first selected frame. Pairing cube edges then bounds the number of small scores. The [record count](Savings.lean) in the review only needs a fixed window.

Let $F$ be a finite strongly connected directed multigraph with one bit and an integer weight of magnitude at most $B$ on each edge. Assume a cycle of positive mean $`\rho`$. For states $`s,t`$ let $`M_{st}(u)`$ be the greatest weight of a path from $s$ to $t$ with label string $u$, undefined if none exists. For any fixed integer $`w\ge 0`$, the fraction of length $k$ strings for which **some defined** $`M_{st}(u)`$ belongs to $`[-w,w]`$ tends to zero. Both endpoints may depend on the string.

## Where the class comes from

If a nonempty string has no path anywhere, the fraction admitting any path tends to zero by testing disjoint blocks for this string. Otherwise every string occurs. Ignore weights temporarily. Write $`Xu`$ for the set of endpoints obtainable from a subset $X$ on word $u$, and $`bu`$ for the image of the singleton at $b$.

Choose a nonempty word $e$ minimizing the number of distinct images of subsets. Its Boolean relation can be made idempotent by taking a power. Indeed the powers are eventually periodic and an exponent beyond the transient divisible by the period works. Taking powers cannot increase the image size. Let $`\mathcal H`$ be its family of images. Each word $`eue`$ has image contained in $`\mathcal H`$ and of at least its cardinality, and acts through $e$ first. Thus its restriction to $`\mathcal H`$ is onto and is a permutation. Both directions preserve inclusion since the inverse is a power.

Take an inclusion-minimal nonempty $`R\in\mathcal H`$. From any $`a\in R`$ follow a path with label $u$ to a state $b$ having nonempty row $`be`$. Then $`be\subseteq R(eue)`$ since $`Re=R`$. Minimality forces equality. This proves that all nonempty rows are minimal and that any one can be transported to any other. If two minimal sets shared a state, the same path from it would send both to $`be`$, contradicting injectivity. Every minimal set is a row because images are unions of rows.

Write $`R_1,\ldots,R_r`$ for the distinct nonempty rows and $`L_i=\{b:be=R_i\}`$. Within each family the sets are disjoint. As $`R_i e=R_i`$, the set $`R_i`$ meets $`L_i`$ and meets no other $`L_j`$. The relations of $e$ and $`eue`$ are respectively

```math
\bigcup_i L_i\times R_i,\qquad
\bigcup_i L_i\times R_{\pi_u(i)}.
```

Here $`\pi_u`$ is the permutation on rows. At a join the output class of one factor must be the input class of the next, and a joining state exists. Fix a word of the second form for each required transport between classes.

## A small maximum constrains a whole pair of classes

Suppose the fraction in question stays above some positive constant along a sequence of lengths. With probability tending to one, the first and the last $`\lfloor\sqrt{k}\rfloor`$ bits each contain a copy of $e$, by disjoint trials. At arbitrarily large such lengths choose a string with both copies and a small defined maximum. Fix its endpoints and one path. Split the word as $`xvy`$ with $`v=eue`$ delimited by these disjoint copies. Suppose that path crosses $v$ from $`L_j`$ to $`R_h`$.

Take **any** competing traversal of $v$ between these classes. Refit the first copy of $e$ to begin at the original entrance while ending at the competitor's first cut in $`R_j`$. Refit the last copy from the competitor's last cut in $`L_h`$ to the original exit. Both changes are legal because each entrance can reach every exit in the corresponding class on $e$. Together they lose at most $`4B|e|`$. Restoring the original outside path costs at most $`2B\lfloor\sqrt{k}\rfloor`$. Hence every competitor weighs at most

```math
w+4B|e|+2B\lfloor\sqrt{k}\rfloor.
```

For each $i$, transport from $i$ to $j$ before this word $v$ and from $h$ back to $i$ afterwards. Every path in class $i$ now has mean at most $`\rho/4`$ for sufficiently large chosen $k$. The connectors have bounded cost and $`|v|\ge k-2\lfloor\sqrt{k}\rfloor`$.

For the opposite choice, start and end with $e$. In between, go from a state of $`R_i\cap L_i`$ to the positive cycle, turn sufficiently many times, and return to that state. Every pair in $`L_i\times R_i`$ has a route of mean at least $`3\rho/4`$. Both resulting words induce permutations fixing $i$. Take powers to make the permutations identity on all classes and then match the two lengths by repetition. The upper bound on the low choice persists on every path in class $i$, and the high routes concatenate through $`R_i\cap L_i`$.

Thus there are distinct words $`P_i,Q_i`$ of the same positive length, both with relation $e$, satisfying

```math
M_{ab}(P_i)\ge M_{ab}(Q_i)+1
\qquad (a\in L_i,\ b\in R_i).
```

The inequality uses integrality. Its direction need only hold on the indicated class.

## The conditioning test

Use disjoint frames of length $`D=\sum_i |P_i|`$ in a new uniform word of length $k$. Select a frame if it is one choice from each pair in order. All $`2^r`$ choices are distinct. The selection probability $`2^{r-D}`$ is fixed and positive, so with probability tending to one the number $n$ selected is at least half its mean, by the binomial variance bound. Reveal the selected positions, unselected frames and leftover bits. The choices within selected frames remain independent fair bits. Every selected frame has relation $e$.

Fix endpoints $`s,t`$. Feasibility is independent of the unrevealed choices. For feasible endpoints, the **first class is already forced**. Fix a path from a state in $`R_1`$ to $s$ with label $z$. If $x$ precedes the first selected frame, then $`R_1(ezxe)`$ is a single row containing all possible exit states from that frame. This fixes its class by disjointness. Between frames the intervening word determines the next class in the same way. Within one frame every piece uses that frame's class.

In each selected frame of class $i$ leave only its $i$-th choice hidden. This selection depends on the fixed endpoints and revealed data, so there are $n$ independent fair choices left. Changing any one from $`Q_i`$ to $`P_i`$ increases the maximum by at least one. Indeed take a maximizing path before the change and replace just that piece at its actual endpoints. The maximizing path after the change may be different.

## A count by edge flips

For the resulting score $`f:\{0,1\}^n\to\mathbb Z`$, let $g$ clip $f$ to $`[-w-1,w+1]`$, write $`x^{(i)}`$ for a flip, and put $`\sigma_i(x)=2x_i-1`$, $`S(x)=\sum_i\sigma_i(x)`$. At a vertex with $`|f(x)|\le w`$ each signed difference is at least one, and elsewhere it is nonnegative. Pairing each flip with its reverse gives

```math
n\,\Pr[|f|\le w]
\le \mathbb E\sum_i \sigma_i(x)\bigl(g(x)-g(x^{(i)})\bigr)
=2\mathbb E[Sg]\le 2\sqrt n\,(w+1).
```

The last step uses Cauchy–Schwarz and $`\mathbb E S^2=n`$. [RateCheck.thin](Cube.lean) checks the squared integral version of this bound, including the second moment, assuming strict increase along every coordinate. This is the monotone influence calculation applied to a clipped integer score. Compare [O'Donnell, Proposition 2.31 and Theorem 2.33](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf#page=50) for Boolean functions.

The conditional fraction tends to zero since $n$ grows at least linearly with $k$ outside an event of vanishing probability. Sum over the finitely many endpoint pairs **after** bounding each event. This contradicts the positive fraction. In particular, no assumption that a single change benefits every starting state was used.
