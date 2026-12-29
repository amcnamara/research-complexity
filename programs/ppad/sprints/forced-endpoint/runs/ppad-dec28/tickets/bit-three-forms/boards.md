# Face counts, sharing and omitted layers

## Shared implementation

For the [two-bit observation model](https://github.com/amcnamara/research-complexity/blob/11ad207e1a4981811c4ac2391e59dc632ceff813/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-patterns/groups.md#the-observations), let $`M=4^n`$, and let $I$ be any set of at most $n$ marked addresses. Membership is the source of information about $I$. Print two valid questions before receiving either bit. Each bit tests the sign of the literal right charge $`d_i`$. Include preparation and complete circuits, headers, addressing and the cost of supplying a valid full face for each board. Correctness must allow every valid supply. There is no outside selection channel. Include verification of the address, labels, orientation and half, and any later decoder inspection. Let $`q_0`$ bound probes per padded address including preparation, and let $Q$ cover the empty-input setup and all four clocked empty-input decoder branches together. For a polynomial oracle circuit evaluate each shared gate once in an evaluation. Both computations can reuse their gates and observations. The only replies are the two bits.

Write $`H_i(I)`$ for the actual unsigned full faces on **both** halves, with all cancellations counted. By total charge one the score $`2d_i-1`$ is the sum of the signs on the right and the reversed signs on the left. It is odd. Keep all nonzero inspection leaves separately, with one padding per face and zero from invalid addresses.

For a random top set $A$ of $n$ addresses the [common restriction proof](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tradeoff.md#from-observations-to-a-fixed-cube) has failure bound

```math
 n Q/M+\frac{\epsilon}{1-\epsilon}
       \mathbb E_A[H_1(A)+H_2(A)],\qquad \epsilon=nq_0/(M-n).
```

Indeed avoid all empty-input probes above. Conditional on containing a leaf's required positives, the top set hits a required negative with probability at most $\epsilon$. Charge this event against the complementary firing event for the same leaf, then sum. Thus on success the decoder is fixed and every firing leaf anywhere below the top is active at the top. Each score is a sum of at most $`H_i(A)`$ signed membership units on the whole cube. A shared address or internal wire creates no extra independent query. The count of actual signed contributions still includes both questions.

For $`q_0,Q=2^{o(n)}`$ and $`H_i(I)\le H`$ with subexponential $H$, this succeeds on a $`1-o(1)`$ fraction of top sets. One can also use the mean total count $`\mathcal H=\mathbb E_A(H_1(A)+H_2(A))`$. If $`\ln(2+\mathcal H)=o(n^{3/4}/\sqrt{\ln n})`$ along a subsequence then success has probability tending to one, and with probability at least one half the total is at most $`2\mathcal H`$. Use such a top and the [degree restriction and exact argument](grid.md#consequence-for-two-printed-boards) with that bound. Hence even

```math
 \ln(2+\mathcal H)=\Omega(n^{3/4}/\sqrt{\ln n})
```

for exact parity. This proof needs no maximum cap assumption for the mean conclusion. With polynomial activity at outer length $P$ and the stated probe hypotheses it requires $`n=O((\ln P)^{4/3}(\ln\ln P)^{2/3})`$ by monotonicity and inversion of the bound, for large $P$.

The [grouped tests](forms.md) are analytic directions on the resulting scores. For example one can describe a test by the coefficients on supports choosing at most one address from each of at most $`t_*`$ groups, at most $`\sum_{j\le t_*}\binom mj b^j`$ real entries. A support check on the pool would require at most its degree in probes. We do not claim an efficient method for selecting the direction, polynomial description length or bounded coefficient norm for it. None of these coefficients supplies information during preparation or decoding.

## A fully costed finite control

Here is a test of the distinction between simultaneous constant tests and the full quadratic forms. Use four named addresses, split into two pairs. With $x,y$ their respective numbers of marks and $`r=|I|`$, put

```math
 A(x,y)=-50+550x+49y-1100\binom{x+y}2,\qquad
 P_1=r^2 A(x,y),\quad P_2=r^2 A(y,x).
```

Use the [verified seam layout](https://github.com/amcnamara/research-complexity/blob/11ad207e1a4981811c4ac2391e59dc632ceff813/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-patterns/boards.md#printing-and-verification-of-both-boards). Each occurrence of $`r^2`$ uses ordered marked addresses with repetition. Each binomial term takes unordered distinct named addresses. Use separate copy and summand indices, keeping all cancellations, and one padding per possible word. At most four membership probes suffice per word. A word test, the two full circuit prints and all addressing have polynomial size in $n$, with $`2n`$ bits for a general address. More explicitly, for word width $w$ take four by two boxes of side $`36\cdot2^w`$, three seam pair lists and two positive bias slots. Place the two nondefault labels at heights $`4i+2,4i+3`$ in slot $i$ in the order prescribed by the unit sign. Every active slot makes one full face of that sign on the right and one of the opposite sign on the left. The fixed bottom exterior contributes positive one on the left. These are the only adjacent label-zero and label-one pairs. Thus the normalized scores, right charges and unsigned counts are

```math
 \begin{aligned}
 f&=3(1+2P_1),\qquad g=3(1+2P_2),\qquad d_i=3P_i+2,\\[0pt]
 H_1(I)&=6r^2(50+550x+49y+1100\binom{x+y}2)+5,
 \end{aligned}
```

with $x,y$ exchanged for the other count. Both charges $`d_i,1-d_i`$ are nonzero with opposite signs. Only the seam-adjacent bottom boxes are occupied. Supply the fixed exterior face on each board. Any valid supply gives the same bit. Setup and all decoder branches have zero probes. Face address validation with three labels has $`q_0=O(1)`$, allowing all sharing.

At size zero both scores are positive. At positive sizes the three possibilities of zero or one named mark yield $`(-,-),(+,-),(-,+)`$. Two or more named marks make both scores negative, since $`550(x+y)-1100\binom{x+y}2\le0`$ then. Thus AND rejects all odd inputs and errs on every positive even input.

Use $`n=512`$, a base of 256 other marks, a pool of 256 including the named four, $`m=64`$, $`b=4`$ and take those four as the first group. The larger cap $`6n^2\cdot7848+5=12343836677`$ gives $`t_*=19`$. The exact [finite check](groups_check.py) sums over the three first-group outcomes with probabilities $`1/2,1/4,1/4`$ and the binomial count in the other 63 groups. With the constant test, even counting **only odd inputs** in the numerator, the fractions of the respective total absolute masses are approximately $`0.416453,0.416453,0.415699`$. All exceed $`3/8`$. On this very family take $`p=1-x-y`$, the empty indicator in the first group. This degree-one square makes the first and second forms strictly negative, even if their numerators include erroneous even inputs.

## Other omitted sizes and free answers

* In the [fixed-sign parent](https://github.com/amcnamara/research-complexity/blob/a54ece1d11c9afdd03194bd7ff43800f9265cd92/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/layers.md#finding-many-negative-odd-answers-together) the extreme base has both odd signs negative on every extension. Both first cells are empty on odd inputs. On these same extensions the [sign formula](https://github.com/amcnamara/research-complexity/blob/a54ece1d11c9afdd03194bd7ff43800f9265cd92/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/boards.md#the-two-signs) makes both signs negative at omitted even sizes as well, and selected even sizes give $`(+,+)`$. Thus the first two forms fail with a constant test there.
* The [positive-multiplier examples](https://github.com/amcnamara/research-complexity/blob/11ad207e1a4981811c4ac2391e59dc632ceff813/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-patterns/earlier.md#a-deterministic-test-for-any-sign-table) fail a weighted comparison. The present [three-form result](forms.md#selecting-one-family) applies directly without any auxiliary weight when $`\ln H=o(n^{3/5})`$, including arbitrary sign tables at $`\lambda=n^{11/20}`$. It needs no common multiplier.
* Both [rare-region controls](https://github.com/amcnamara/research-complexity/blob/11ad207e1a4981811c4ac2391e59dc632ceff813/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-patterns/comparison.md#a-weight-fitted-to-the-first-count-detects-both-controls) have a specific fitted negative square. One passes even the tested rare-event occurrence condition. Their errors consist of all inputs on omitted even layers. They are covered again by the arbitrary-sign result regardless of how their advice was chosen. For every such control with the stated degree and magnitude bounds, [the grid estimate](grid.md#why-three-cells-suffice) supplies a tilt assigning more than $`5/72`$ probability to the omitted sizes. It need not be the uniform distribution, even if that distribution sees error tending to zero.

The exact use of parity is identifying $`\chi F_e`$ as negative precisely on $`C_e`$ and positive elsewhere. A wrong even answer reverses that identity. This breaks both the parity interpretation of the grid correlations and the proof of nonnegativity of the grouped forms. The negative directions themselves survive arbitrary score changes at the stated price.

These claims are about the sparse oracle and a fixed bit of each valid signed question. They impose no cost on a different observable or an unrestricted circuit inspecting full explicit PPAD descriptions. In particular free mixed answers in that setting need not have this signed representation. A conversion preserving the joint charges, observations and all required answers would need its own proof.
