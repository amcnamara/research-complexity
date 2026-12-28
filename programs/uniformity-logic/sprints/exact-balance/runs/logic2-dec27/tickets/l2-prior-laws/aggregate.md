# When does a single quadratic count survive conditioning?

PRIOR · [realization](../../../../../../OBLIGATIONS.md) · Transfer criterion and adverse control

The [pinned clock claim](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/result.md#exact-hypotheses) specifies winning names and conditional type counts. The proposed replacement keeps a fixed winning isolate and imposes only a quadratic expectation on the total vote. **There is an exact precedent for the polynomial. Propagation of its equality requires more.** Below is a sufficient condition using two locally readable versions of each incidence. A separate graph example rules out a general propagation theorem, even for pairs drawn from a genuine balanced distribution.

## Which sign is available?

Let $`n=2h`$. There is a nonnegative normalized law on answers to each set of at most $k$ named centres, agreeing under restriction. For a sum of functions, each depending on at most $k$ names, $`\mathcal L`$ evaluates the summands in those laws. All identities below can be expanded termwise. With Boolean votes $`b_x`$ readable at a centre, write

```math
 B=\sum_x b_x,\qquad z=B-h,\qquad S=n+1-2B,\qquad
 P=S(S-1)=3z(z-1)+z(z+1).
```

[Burer and Letchford, Math. Program. 143 (2014), p. 244, Proposition 12, (7)](https://sburer.github.io/papers/037-miqp.pdf#page=14) give exactly $`P\ge0`$ on integer vectors and their lifted convex hull. Substitute $`v_i=-2`$ throughout and use their scalar $`s=n`$. At Boolean points identify $`b_x^2=b_x`$. A true joint law with $`\mathcal L[P]\le0`$ therefore has $`B=h`$ almost surely since the second root is half-integral. This argument applies to **any** joint law with the given first and second moments. Such a law need not agree with the reported triples. An equality of the first two moments alone supplies no such extension.

For example let $`N=n-1`$ and let the isolate win. Give the other $N$ abstract votes the restrictions of uniform sampling without replacement from $k$ bits with exactly half ones, $`2\le k\lt N`$ even. Exchangeability makes these laws consistent. Then $`S=\sum_{x\ne1}(1-2b_x)`$ is formally centred. The product of two distinct signs has mean $`-1/(k-1)`$, since the sum of all $k$ sampled signs is zero. Thus

```math
 \mathcal L[P]=\mathcal L[S^2]=N-\frac{N(N-1)}{k-1}=\frac{N(k-N)}{k-1}\lt0 .
```

This is the finite covariance obstruction of [Konstantopoulos and Yuan, v4, Appendix A.1](https://arxiv.org/pdf/1501.06188v4#page=22). Even the matrix of moments of constants and single signs fails positive semidefiniteness here. This first example only concerns abstract votes.

## A sufficient local certificate

Suppose $`k\ge3`$. Let $`D=\sum_x d_x`$ with nonnegative integer readings $`d_x`$ from one answer each. Suppose on the product of unary supports we have the formal identity

```math
 S-D=\sum_i(f_i-g_i).
```

Each $`f_i`$ and $`g_i`$ uses one named answer. The two readings agree on the support of the corresponding joint law on at most two names. This assumption is compatible with disagreement on the unconstrained product of unary supports. For any event indicator $A$ on $a$ fixed names we get

```math
\begin{aligned}
 \mathcal L[A(S-D)]&=0 &&(a+2\le k),\\[0pt]
 \mathcal L[AP]&=\mathcal L[AD(D-1)] &&(a+3\le k).
\end{aligned}
```

For the first line evaluate each difference in the joint law with $A$. For the second, multiply the difference by $`S+D-1`$ and expand this factor into a constant and unary terms. Each product uses at most one additional name. This needs no common experiment on all summands.

Now assume only $`\mathcal L[P]\le0`$ at the empty observation. At that observation the second line gives

```math
 0\ge\sum_x\mathcal L[d_x(d_x-1)] + \sum_{x\ne y}\mathcal L[d_xd_y]\ge0 .
```

The last sum uses ordered pairs. Every term is a sum of nonnegative penalties times atom probabilities. Consequently **each positive singleton has reading zero or one, and no positive pair has two nonzero readings**. These support exclusions persist under all restrictions of larger positive tuples. In particular $`\mathcal L[AP]=0`$ for $`a\le k-3`$, including after normalization by $`\Pr[A]\gt0`$. The calculation assumed neither positive semidefiniteness nor a conditional quadratic constraint.

Two cautions delimit the inference.

* Pairwise exclusion need not imply $`\mathcal L[D]\le1`$. On $`N\gt k`$ names use the exchangeable restrictions of a uniformly placed single mark among $k$ positions. Every marginal is $`1/k`$. The formal sum is $`N/k`$.
* Agreement of two unary readings on pairs cannot in general be substituted after fixing $`k-1`$ other answers. Take bits $X,Y$ and $`k-1`$ other bits for $`k\ge3`$. On the set omitting $Y$ choose uniform even parity, and on the set omitting $X$ choose uniform odd parity. On each set omitting one other bit enforce $`X=Y`$ with this common bit and the remaining other bits independent fair coins. Restrictions agree because every proper subtuple of a parity law is uniform and overlaps retaining both special bits preserve their equality. Fixing all other bits to zero gives opposite answers for $X$ and $Y$ in the two available extensions.

### Interface to the proposed one-isolate test

Take as hypotheses the [local readings in the parent](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/returns.md#local-accounting-by-names) and their agreement on positive pairs. No inventory or specified nonisolated winners enter this calculation. Use a fixed winning isolate and a Boolean vote determined by each other ball under the fixed guard. Suppose only eligible tail positions can win among the nonisolates. Each covered position, including the root, has a unique owner. A root with corner flag $`a_y\in\{0,1\}`$ lists $c$ off-tail positions and $`c-a_y`$ eligible positions. Put the other flags at zero. Use the unary reading

```math
 d_x=\mathbf1_{\text{uncovered nonisolate at }x}+a_x+
 2\mathbf1_{\text{eligible nonvoter at }x}.
```

For each ordered pair $`(x,y)`$ read from $x$ the signed incidence with owner $y$, positive one off-tail and negative one on the tail, zero if absent. Read the same incidence from $y$ using its list. Include self-incidences. Summing the first readings leaves every covered nonisolate's sign $`1-2b_x`$ less twice its eligible failure indicator. Summing the second readings gives the corner count. Uncovered nonisolates contribute one to $S$ each. This gives the assumed identity. Each comparison costs two names, or three with a further unary multiplier.

Thus the empty quadratic rules out eligible failures and simultaneous defects under those hypotheses. **An additional local implication** that an uncovered nonisolate forces another uncovered nonisolate in a bounded extension would eliminate that case too. The no-exit and neighbour statements needed for this are specific geometric inputs.

For clarity, let $M$ be the formal count of roots, $U$ the number uncovered among nonisolates and $H$ the corner count. Using the *unsigned* incidences gives $`2c\mathcal L[AM]=\mathcal L[A(n-1-U+H)]`$ for $`a+2\le k`$. If a positive named corner answer is available, condition on it. The support exclusions give $`U=0`$, $`H=D=1`$ in every further one-name reading summed under this conditioning. Thus $`\mathcal L[M\mid A]=n/(2c)`$ and $`\mathcal L[B\mid A]=h`$ for that answer and compatible extensions with $`a\le k-2`$. If no corner has positive mass and uncovered vertices have been excluded separately, only $`\mathcal L[M]=(n-1)/(2c)`$ follows from the unsigned count. At $`n=2cs^2`$ integrality of this **expectation** is unavailable. A reason forcing a corner or excluding that branch and a way to recover the grid remain outside this certificate. It gives no prescribed histogram, no specific winner labels and no verdict on the parent proof.

## A balanced extension for every tuple still fails to propagate

Here is a different fixed two-variable sentence on the sprint's graph class. It accepts a singleton mark of degree at most one. Write $`N_F(x)=\exists y\,(E(x,y)\land F(y))`$ and interchange the two variable names for $`N_F(y)`$. Use $`\forall x\forall y\,((N_F(x)\land N_F(y))\to x=y)`$ with the inner bindings shadowing their respective variables.

Use $`N=2m`$ labelled blocks of four vertices, one fixed isolate and one fixed path of five vertices. An active block consists of two disjoint edges. An inactive block is a four-cycle containing those edges. The components never cross block boundaries. With indicators $`X_i`$ of activity and $`Y=\sum_i X_i`$,

```math
 n=4N+6,\qquad B=3+4Y,\qquad z=4(Y-m),\qquad P=64(Y-m)^2-8(Y-m).
```

Each named induced ball of any fixed radius at least one reads at most one bit and determines that bit in a block. Use any $`3\le k\le m`$. The true uniform choice of $m$ active blocks has the following mass on the number $t$ active among any $k$ distinct blocks. Modify that mass as follows, interpreting the last binomial as zero for $`t\gt3`$.

```math
 q_t=\frac{\binom mt\binom m{k-t}}{\binom{2m}k},\qquad
 \delta=\frac18\min_{0\le t\le3}q_t,\qquad
 q'_t=q_t+\delta(-1)^t\binom3t .
```

All masses stay positive and sum to one. Choose uniformly at each count. Project this exchangeable $k$-bit law to the distinct blocks touched by the queried names and read all their balls. Reuse a bit for repeated blocks. The laws are consistent under every restriction. Every positive tuple extends to an actual **balanced** graph since at most $m$ bits have been exposed, with at most $m$ ones and at most $m$ zeros. This extension claim concerns each tuple separately.

The third difference annihilates each polynomial of degree at most two. Hence the one- and two-block laws, and therefore **all one- and two-name answer laws**, are unchanged. In particular $`\mathcal L[B]=h`$, $`\mathcal L[P]=0`$ and even the moment matrix indexed by constants and unary indicators is positive semidefinite. For three distinct blocks the change in $`\mathcal L[X_i X_j X_\ell]`$ is $`\eta=-6\delta/(k(k-1)(k-2))`$ by the third falling factorial. The corresponding products below had expectation zero in the true balanced law. Only terms on three distinct blocks can change them, giving

```math
 \mathcal L[X_1X_2 z]=4(N-2)\eta\lt0,\qquad
 \mathcal L[X_1 P]=64(N-1)(N-2)\eta\lt0 .
```

Conditioning on two active blocks breaks mean balance. Conditioning on **one inactive block** gives strictly positive quadratic expectation since $`\mathcal L[P]=0`$. Each conditioning uses genuine positive named answers. No global probability can give all these laws, since the pair moments already force balance almost surely in any such probability. This separates the inferences for arbitrarily large levels, including any fixed multiple of $`\sqrt n`$ for sufficiently large $m$. Balanced witnesses exist here. The example concerns propagation, and does not challenge the existence conclusion for the clock.

## Checks

[Slack.lean](Slack.lean) proves the split identity, the transfer with the tested readings as hypotheses, the atom exclusion given the nonnegative expansion, and the finite-difference identity. The additive map in the transfer can act on formal polynomials in unary indicators by assigning zero on monomials outside the available degrees of observation. Only the budgeted tests are used. The proof above supplies the tests and the combinatorics by hand. Lean 4.19.0 commit `6caaee842e94` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reported only `propext` and `Quot.sound`, plus `Classical.choice` for the exclusion.

[laws.py](laws.py) checks exact rational projections and both violations for all $`3\le k\le m`$ at $`m\in\{3,4,7,11,20,35\}`$. At $`m=k=3`$ it also enumerates all 4,526 name sets through level three, constructs radius-two answers including the induced edges, compares support to all balanced block choices, checks every deletion and every one- and two-name probability, and obtains conditional quadratic expectation $16$ given the first block inactive. Further controls test parity for levels three through eight and the negative split example for even levels through 32.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-laws
python3 -B "$D/laws.py"
node graph/github_math.cjs "$D/aggregate.md"
(
  cd lean || exit
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$D/Slack.lean"
)
```
