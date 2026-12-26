# The weight cut can spend only the square root of the query count

This bound controls the chance that a layer answer can matter. It includes arbitrary correlation between the chosen cuts and the guard circuits. It needs no exact balance or independence of the tests.

## Model and claim

Leave $`L=\Theta(N)`$ positions free, with all other positions fixed, so full weight is $`W=c+|X|`$ for a fixed $c$. For analysis take $X$ to be a vector of $L$ independent Bernoulli bits at density $`p\in I=[1/8,3/16]`$. The law of the draw is independent of $X$ and of $p$. Put $`q=\lfloor\log_2 N\rfloor`$.

Let $T$ be the transcript of at most $q$ adaptive binary tests. At every prefix each next test admits an unbounded-fan-in depth-two description, with polynomial mean total size over the frozen tree. Constants and signed literals are allowed in this estimate. In particular one may use the actual sequence of inputs to the NOT gates of the circuits in [the comparison](groups.md). The tests need not be fresh or independent. Include all other external choices when fixing a draw.

For each draw and transcript $t$, let $`u_t(w)`$ and $`v_t(w)`$ be functions on weights in $`[0,N]`$ taking values in $`[0,1]`$. Write $`h_t=v_t-u_t`$. Require $`u_t`$ nondecreasing and

```math
0\le h_t(w)\le u_t(w+D)-u_t(w) \qquad (6)
```

for $`1\le D\le(\log N)^B`$ with fixed $B$, extending $`u_t`$ by one above $N$. These values can depend arbitrarily on the draw and transcript, independently of the analytic parameter $p$. They need not have small descriptions. We think of $`u,v`$ as hypothetical rejection-label and acceptance-label continuations, respectively. For a clipped layer (1), $`u_t(w)=[w\gt j]`$ and $`v_t(w)=[w\ge j]`$. Thus at $`D=1`$ the difference is precisely the hit indicator.

**Bound.** In this model, with expectation over both the law and product input,

```math
\int_I \mathbb E_p h_T(W)\,dp
= O\left(\frac{D\sqrt q\,\log N}{N}\right). \qquad (7)
```

On a fixed interval this also bounds the average. It concerns a signed gain, even if the number of actual output drops is much larger.

## Switching the tests

Use [the adaptive switching calculation](../sim-limit-adaptive/influence.md#switching-along-the-path) at `dc9018452b80c90e65647525126fa18dd97fe2f2`. We give the needed parameters, since control of the maximum number of queries matters here. Increase a fixed $A$ so the mean description size is at most $`N^A`$. Except on mass $`N^{-6}`$ the size is at most $`N^{A+6}`$. Pad with constants as necessary.

Independently keep each position free with probability $`1/4096`$, assigning every other position an independent bit of bias $p$. At height one each gate is a width-one DNF or CNF. By (14) there for one such test, except with probability $`O(N^{-6})`$ for the whole collection, every height-one gate now has a decision tree of depth at most $`w=\lceil(A+20)\log_2 N\rceil`$. This follows by a union bound using $`8\cdot32^{-w}`$ per gate. Expand the children of each upper OR by their one paths, or of each upper AND by their zero paths. The resulting tests are DNFs of width $w$ or CNFs of width $w$, with the number of terms unrestricted.

On the remaining positions take a second common independent restriction of retention $`1/(4096w)`$ at the same bias. At its end the adaptive decision procedure in that proof evaluates the entire transcript with maximum path length $H$ satisfying, conditionally on any successful first stage,

```math
\Pr(H\ge t)\le 4^q\sum_{j=t}^{t+w-1}32^{-j},\qquad t\ge1.
```

In brief, expose the unset variables in the first surviving term as a block and carry answers to subsequent tests. In addition to the standard encoding of the blocks, store the path of test answers and the numbers of blocks per test. The cited injection yields this tail, with the whole path cost appearing once. Hence $`\mathbb E H=O(q)`$ and the tail beyond $`C\log N`$ is $`O(N^{-6})`$ for fixed large $C$. On any earlier failure ask all remaining bits. The same expectation and tail orders hold unconditionally since $`L=O(N)`$.

The combined live mask $M$ has independent inclusion probability

```math
\theta=1/(4096^2 w)=\Theta(1/\log N).
```

Equivalently sample all product bits, independently sample both masks and expose the fixed positions in stages. Always sample both masks even on failure. The procedure does not inspect a still-live bit except by a recorded query. At a leaf the unread live bits are therefore still independent product bits, even conditional on the entire exposed history. The tests, restrictions and queries in this argument are for bounding an expectation. They add no operations to the supplied circuit.

## A signed score split

Set $`G=u_T(W)`$ and $`F(p)=\mathbb E_p G`$. The function on complete inputs is fixed independently of $p$. Differentiating its finite product expectation and retaining each score summand independently gives

```math
\theta p(1-p) F'(p)
=\mathbb E_p\left[G\sum_{i\in M}(X_i-p)\right]. \qquad (8)
```

The equality uses independence of the masks and the complete-input value $G$. We never differentiate the rule choosing a decision tree for a restriction.

**Read positions.** Let $Z$ be the sum of the centered answers on the queried live positions and $Q$ their number. Each new answer conditional on the earlier history is an independent bit of bias $p$. Thus $`\mathbb E Z^2=p(1-p)\mathbb E Q`$, by expanding the square with the stopped increments set to zero. In particular

```math
\mathbb E[G Z]\ge -\sqrt{p(1-p)\mathbb E Q}=-O(\sqrt q). \qquad (9)
```

This is the distinction from paying a unit at each first difference. A bounded continuation cannot exploit all the signed changes in the same direction in the product derivative.

**Unread positions.** Fix a leaf and let $s$ be the number of unread live positions, $b$ the weight already determined including the fixed positions, and $t$ the transcript. Then $`J\sim\mathrm{Bin}(s,p)`$ ones remain. Write $`\Delta u_t(w)=u_t(w+1)-u_t(w)`$. The conditional contribution of these positions in (8) is

```math
\mathbb E[(J-sp)u_t(b+J)]
=p\,\mathbb E[(s-J)\Delta u_t(b+J)]. \qquad (10)
```

Indeed condition on all but one bit, take the difference for that bit, then sum. The right side counts the zero bits at which the weight can increase. It is nonnegative.

Except on mass $`O(N^{-6})`$ we have $`s\ge\theta L/2`$, by concentration of the original live count around $`\theta L`$ and the query tail above. On these leaves $`|J-sp|\le s^{2/3}`$ except with probability $`2\exp(-2s^{1/3})`$. For $`D=1`$, (6) directly bounds (10) below by a constant times $s$ times the mean of $`h_t(b+J)`$ on this typical event, since $`s-J\ge s/2`$ there.

For general $D$ use (6) and telescope the next $D$ increments. On the typical range, and for $`0\le l\lt D`$, the binomial masses $`\pi_j`$ satisfy $`\pi_j\le2\pi_{j+l}`$ eventually. The successive ratios $`\pi_{i+1}/\pi_i=(s-i)p/((i+1)(1-p))`$ are $`1+O(s^{-1/3})`$ throughout these shifts and $`Ds^{-1/3}=o(1)`$. Also $`j+l\le s/2`$ there. Consequently

```math
\sum_{|j-sp|\le s^{2/3}}\pi_j h_t(b+j)
\le 2D\sum_{i\le s/2}\pi_i\Delta u_t(b+i)
\le \frac{4D}{s}\,\mathbb E[(s-J)\Delta u_t(b+J)].
```

No truncation loss is charged on the read positions. Averaging (10), using $`p\ge1/8`$, the unread contribution in (8) is at least

```math
\frac{\theta L}{64D}\left(\mathbb E_p h_T(W)-O(N^{-6})\right). \qquad (11)
```

Here $`h_t\le1`$ handles exceptional leaves and atypical counts.

Combine (8), (9) and (11). Divide by $`p(1-p)`$, which stays bounded away from zero, before integration. Since $`0\le F\le1`$, the integral of $`\theta F'`$ over $I$ is at most $`\theta`$. This gives

```math
\int_I \mathbb E_p h_T(W)\,dp
\le O(N^{-6})+O\left(\frac{D}{\theta L}(\theta+\sqrt q)\right),
```

as claimed. The balance of the comparison never entered this upper bound.

## Verification

[Bias.lean](Bias.lean) proves the stopped second-moment identity by induction on a finite raw query tree. Its leaf values are conditional responses in the unit interval. The formal bound with free scale $a$ is $`-2a\mathbb E[GZ]\le p(1-p)\mathbb E Q+a^2`$, sufficient for (9) after averaging and optimizing. The file also checks the one-bit identity used in (10) and the local hit inequality. Five axiom reports at trust zero are contained in propext, Classical.choice and Quot.sound under the [pinned setup](groups.md#checks). [bias.py](bias.py) checks the split, stopping variance, score bound and (10) by exact arithmetic in 30,720 word-mask cases and 960 mask identities with overlapping adaptive tests. The probability model, switching application, derivative, concentration and integration are hand proofs.
