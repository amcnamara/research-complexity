# A single pair of distributions for every redesigned law

**Candidate transfer to RANDOM.** Fix a nonconstant increasing bit $h$ on $m$ inputs. Write $`M=S_0(h)`$, $`s=S_1(h)`$ for the minimum exact gate counts. Circuits are unrestricted nonuniform DAGs, with binary AND and OR and unary NOT at unit cost, free wires, inputs, constants and fan-out. For $`F=h(x_1)\lor h(x_2)\lor h(x_3)`$ on three private blocks, take any input-independent law of mean cost $u$, at most one NOT in each draw and success at least $`2/3+\epsilon`$ on every raw word, $`0\lt\epsilon\le1/3`$. The draws need not be increasing. Changing the law, every gate and every guard is allowed.

There exist distributions $Y,Z$ on winners and losers of $h$, **fixed before the law, size or excess is chosen**, with the following property. At each of three steps form [Sheshadri's single positive test](https://arxiv.org/pdf/2608.07611v2#page=30) for the drawn circuit with the preceding loser blocks fixed. For each such test let $q,r$ be the probabilities of accepting $Y,Z$ respectively. Define

```math
d=\min(q+r,2-q-r),\quad
b=\frac{(q-r)_+^2}{d},\quad
D=\sum_{i=1}^3\mathbb E d_i,\qquad I=\sum_{i=1}^3\mathbb E b_i,
```

taking $0/0=0$. The expectation is over the circuit and prefix **after** scoring each conditional test. For an absolute constant $K$,

```math
(6\epsilon+\sigma)^2\le D I,\qquad
(M+1)I\le 3K(m+1)^3(u+1). \qquad (1)
```

Here $`\sigma\ge0`$ is the unused part of the one unit for changes of guard, defined below. This is a necessary condition on every law for the actual minimum $M$. The following cases give different bounds.

* Since $`D\le3`$, we recover the quadratic dependence on inverse excess. If $`D\le p(m)\epsilon`$ we obtain $`\epsilon(M+1)\le K(m+1)^3p(m)(u+1)/12`$. The same linear dependence holds if $`\sigma^2\ge\epsilon/p(m)`$, even for dense tests. Here $p$ may be any positive polynomial.
* More locally, suppose tests with $`q-r\ge \alpha d`$ contribute a sum of expected drops at least $`c\epsilon`$ for positive $\alpha,c$. Their contribution to $I$ is at least $`\alpha c\epsilon`$. This includes one-sided evidence and allows arbitrary other draws. An inverse polynomial lower bound on the **relative** drop on enough mass suffices.
* Consequently, a superpolynomial violation of the proposed linear price needs more than many draws. On this same pair the guard must leave very little unused and the excess must rely on tests with small relative drop. The theorem does not force those tests to be replaceable at a linear price.

## The positive comparison

For each positive circuit $C$ put $`c(C)=1+|C|`$. Give it rates $`q=\Pr[C(Y)=1],r=\Pr[C(Z)=1]`$ and score $b$ as above. We prove

```math
\frac1{M+1}\le
\lambda:=\min_{Y,Z}\max_C \frac{b}{c(C)}
\le \frac{K(m+1)^3}{M+1}. \qquad (2)
```

It suffices to consider the cheapest representative for each truth table. The rate function is continuous, since $`|q-r|\le d`$. The minimum exists. An exact optimal circuit gives the lower bound. One can take $Y$ on minimal winners and $Z$ on maximal losers by using those two classes throughout the proof. Any positive separator then computes $h$ everywhere by monotonicity.

**Precedents.** [Fathi v1, p. 12 after Theorem 13](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=12) uses directed gaps at one size and samples at inverse-square cost. [Ben-David and Blais, Theorem 1.4 and Lemmas 1.5–1.6](https://cs.uwaterloo.ca/~eblais/assets/pdf/minimax.pdf#page=3) optimize score per cost and amplify forecasts. Their [Theorem 7.1](https://cs.uwaterloo.ca/~eblais/assets/pdf/minimax.pdf#page=45) compares general randomized circuits, with quadratic dependence on bias. Here we need positive *binary* gates, the exact optimum and directional comparisons simultaneously at all costs. The following proof uses a bounded quadratic penalty so every sampled gate enters with a nonnegative coefficient. For $`q\ge r`$ the score is comparable to squared Hellinger distance for the two Bernoulli laws, by rationalizing each square-root difference. For $`q\lt r`$ it is zero. Reversing an arbitrary positive test is unavailable.

### From rate gaps to a mixture

Use actions $`(C,a,t)`$ with $`a\in\{0,1\}`$, $`t=2^{-j}`$ for $`1\le j\le L=2m+3`$. Write $`z(x)=t(C(x)-a)`$. The payoff on a winner and loser is

```math
\frac{z(y)-z(y)^2-z(x)-z(x)^2}{c(C)} .
```

Against any distribution on pairs only the marginals matter. Choose a maximizing $C$ in (2) for these marginals and the center $a$ minimizing the sum of probabilities of differing from $a$. The unnormalized mean is $`t(q-r)-t^2 d`$. Here $`q-r\ge b\ge\lambda`$. The optimum $`t_*=(q-r)/(2d)`$ is between $`\lambda/2`$ and $1/2$. Since the minterm circuit gives $`M\le m2^m`$, our grid has $`t_*/2\le t\le t_*`$. This yields at least $`b/8`$ before division.

Finite minimax gives a distribution on actions attaining at least $`\lambda/8`$ on every pair. Divide its masses by the corresponding $c(C)$ and renormalize. If the new expected price is $v$, the normalizing multiplier is exactly $v$. Under the new distribution,

```math
\min_y\mathbb E[z(y)-z(y)^2]-
\max_x\mathbb E[z(x)+z(x)^2]\ \ge\ \gamma:=\lambda v/8.
```

### From a mixture to one exact circuit

Take the midpoint $\theta$ of the two extrema. For $`|z|\le 1/2`$ use $`e^{-z}\le1-z+z^2`$ and the same bound for $-z$. Thus $`\mathbb E e^{-z(y)}\le e^{-\theta-\gamma/2}`$ and $`\mathbb E e^{z(x)}\le e^{\theta-\gamma/2}`$. On $`J=\lceil4(m+1)/\gamma\rceil`$ independent draws the sum compared to $`J\theta`$ therefore fails anywhere, counting ties as failure, with probability at most $`2^m e^{-J\gamma/2}\lt1/4`$. Total price above $`4Jv`$ has probability at most $1/4$. Fix a list avoiding both events. We have $`\gamma\le1`$ and $`Jv\le40(m+1)/\lambda`$.

The decision on the list is one integer comparison of the $J$ positive answers, with weights powers of two below $`2^L`$. Move the constants to the right, scale by $`2^L`$ and round the threshold up. This is nonuniform and requires no real-valued gate. For a nonconstant test choose $2^k$ greater than the total weight and add the difference between $2^k$ and the threshold as a binary constant. At each column sort the bits of that weight, the constant bit and incoming unary carries. Take every second bit from the top as the next unary carries. The carry out of column $`k-1`$ is the answer. This is the [positive threshold construction of Beimel and Weinreb](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=5).

Each selected bit enters **one** column. Over all columns the total carry count is at most $`J+k`$ by summing the halving inequalities. The total number of bits sorted is at most $`2(J+k)`$, with $`k=O(L+\log(2J))`$. [Batcher sorting](https://doi.org/10.1145/1468075.1468121) uses two binary gates per comparator, thus costs $`O((J+k)\log^2(2J+2k))`$. Since $`\log(2J)=O(m+1)`$ from the lower bound on $\lambda$, the full price, including all $C$, is at most $`K(m+1)^3/\lambda`$ for an absolute $K$, absorbing the extra one. This proves (2). Neither a fair tape nor a common support was assumed.

## Removing the dependence between the two inputs

**Comparison after recovery.** [RANDOM (9) and (11)](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/penalty.md#pivotal-restrictions-and-a-dual-obstruction) give a dual over arbitrary joint laws with a charge for reversed comparisons. The following deduction from (2) uses one **product** law simultaneously for every positive test and every extra penalty $`0\lt\eta\le1`$, even if the penalty depends on the test. It charges only $`1+|C|`$ per test before the penalty factor, with no source size added.

Write $`g=q-r`$ and let $A,B$ be the probabilities of the ordered outcomes $`(1,0),(0,1)`$ on a winner and a loser. Always $`A-B=g`$. Under the product law $`B=r(1-q)`$. For any coupling $\pi$ with the same marginals, denote the second probability by $`B_\pi`$. Then

```math
g+2B_\pi\le d\le 2(g+2B).
```

The left inequality counts disagreements against both the ones and the zeros. For the right inequality use $`g+2B=q+r-2qr`$ and $`4qr\le(q+r)^2`$ when $`q+r\le1`$. Otherwise apply the same argument to the two complements. Thus

```math
\begin{aligned}
\eta\,[A-(1+\eta)B]
&\le (1+\eta/2)\eta g-\eta^2d/4\\[0pt]
&\le 9b/4
\le \frac{9K(m+1)^3(1+|C|)}{4(M+1)} .
\end{aligned}\qquad (2a)
```

The second step completes a square when $g$ is positive. If $`g\le0`$ the expression is nonpositive. Conversely, at $`g\gt0`$ choose $`\eta=g/d`$. Even replacing $B$ by $`B_\pi`$ gives at least $`b/2`$ on the left of (2a). Thus optimizing this scaled penalty test by test is equivalent within constants to the directed score.

For a *fixed* penalty, replacing a coupling is already elementary with a change of parameter. Indeed $`g-\eta B\le (1+\eta/4)g-(\eta/2)B_\pi`$. A bound for the joint law at extra penalty $`\eta/(2+\eta/2)`$ transfers to its product marginals at extra penalty $\eta$. What (2) adds is simultaneity across all scales. In particular if a family of weighted tests has net penalized vote at least one on every pair, allowing test-specific extra penalties $`\eta_C`$, then averaging (2a) gives

```math
M+1\le \tfrac94 K(m+1)^3\sum_C w_C(1+|C|)/\eta_C .
```

Here $`w_C\ge0`$. This locates the remaining problem at **zero** extra penalty. The argument divides by $\eta$, and the directed score can be quadratic in $g$ at balanced rates. Independence of the endpoints alone does not solve that problem.

## Returning to the actual law

Choose a minimizing pair in (2). Independently draw $`Y_i,Z_i`$ with these laws, independently of the receiver. Let $`X_0=0`$ and use

```math
W_i=(Z_1,\ldots,Z_{i-1},Y_i,0,\ldots,0),\quad
X_i=(Z_1,\ldots,Z_{i-1},Z_i,0,\ldots,0).
```

These are [Sheshadri v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) comparisons. See also [Fathi, Lemmas 7 and 12](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=12). Write the draw as $`f=H(\cdot,\neg G)`$ for positive $H,G$. For a positive draw take $G=0$ and ignore the last argument. At prefix $`X_{i-1}`$ put $`a=G(X_{i-1})`$. With only the fresh block varying, use $`H(\cdot,0)`$ if $a=1$, otherwise $`G\lor H(\cdot,1)`$. This test is positive. It costs at most the draw size, since deleting the NOT pays for the OR and all shared gates remain shared. For a positive draw just use $f$.

On each extension $w$ the test equals $`f(w)+(G(w)-a)(1-f(w))`$. Its conditional drop is $`q_i-r_i`$. Subtract the expressions at $`W_i,X_i`$ and telescope. Keeping the lost terms gives

```math
\begin{aligned}
\sigma={}&1-\mathbb E G(X_3)+\mathbb E G(X_0)\\[0pt]
 &+\sum_i\mathbb E\big[(G(W_i)-G(X_{i-1}))(1-f(W_i))\\[0pt]
 &\hspace{65pt}+(G(X_i)-G(X_{i-1})) f(X_i)\big],\\[0pt]
\sum_i\mathbb E(q_i-r_i)
={}&\sum_i\mathbb E(f(W_i)-f(X_i))-1+\sigma
 \ \ge\ 6\epsilon+\sigma .
\end{aligned}
```

All terms of $\sigma$ are nonnegative. Pointwise correctness applies because the endpoints are independent of the draw. Cauchy–Schwarz on the positive drops gives the first inequality of (1). Apply (2) to each conditional test separately, then average its actual price and sum the three steps. This proves the second. The proof works unchanged for countable support of finite mean by boundedness of the scores. It uses the minimum $M$ after **all** redesigns, with no common wiring hypothesis.

## Varying the law

For a fixed input length and excess, the proposed bound $`\epsilon M\le p(m)(s+u+1)`$ is equivalent up to polynomial factors to the following test with the pair above. Can one change the law, retaining its guarantee and one NOT per draw, at price at most $`p'(m)(s+u+1)`$ so that $`I\ge\epsilon/p'(m)`$?

One direction is (1). Conversely use [RANDOM's baseline and rare exact draw (8)](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/law.md#three-or-four-atoms-at-arbitrarily-small-excess). Mix the baseline with probability $`3\epsilon`$ of evaluating $F$ by three exact positive copies and two ORs. The mean is $`O(s+1+\epsilon M)`$. On the exact draw all three restricted tests have $q=1,r=0$, so $`I\ge9\epsilon`$. This converse spends the very price being tested. It proves equivalence, without producing a general low-cost change of law. If $h$ is constant, the original price question is trivial.

## Verification

[Pair.lean](Pair.lean) proves the dyadic rounding inequality, the passage from expected score to exponential moment, the single-test identity, the three-step linear combination and the signed weighted quadratic bound. It also proves the product disagreement, price and coupling comparisons. All nine declarations use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The minimax application, sampling and circuit construction are hand proofs. [score.py](score.py) checks 23,820 rate pairs including comparison with the maximal reverse coupling at five penalties, 3,360 three-block mixtures, 1,197 negative conditional differences in the parallel two-cut calculation, and 19,832 binary carry cases. It uses both the Sheshadri comparison and [the two positive cuts of RANDOM](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/three.md#two-cuts-per-draw). These experiments test identities and controls, without estimating the optimum over circuits.
