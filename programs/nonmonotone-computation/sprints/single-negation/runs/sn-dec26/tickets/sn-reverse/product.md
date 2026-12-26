# What remains of the coupling at penalty two?

Use the [exact circuit model](rank.md#model-and-estimate). On nonempty sets of winners $Y$ and losers $Z$, let $`D_\rho`$ minimize the weighted price of positive tests requiring forward weight minus $`\rho`$ times reverse weight at least one on **each** pair. The unit price is $`c(P)=a+S_0(P)`$, where $`a=s+1`$ unless explicitly varied. Throughout $`a\ge1`$. For a joint distribution on pairs and one test put

```math
p=\Pr[P(y)=1],\qquad q=\Pr[P(z)=1],\qquad
b=\Pr[P(y)=0,P(z)=1].
```

The score at penalty $`1+\eta`$ is $`p-q-\eta b`$. By [finite minimax](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/penalty.md#pivotal-restrictions-and-a-dual-obstruction) the minimum over joint laws of the largest score divided by price is $`1/D_{1+\eta}`$. The test player normalizes by the *paid* weight. Each optimization allows all positive circuits on the raw inputs.

## An independent pair suffices up to a polynomial

Let $J$ be the minimum over **independent** marginals of the largest penalty-two score divided by price. Write $`D^\times=1/J`$. Then

```math
\tfrac12 D_{\sqrt2}\le D^\times\le D_2\le M_{Y,Z}+a,\qquad
M_{Y,Z}\le O((m+1)^3 D^\times), \qquad (4)
```

where $`M_{Y,Z}`$ is the least price in gates alone of a positive separator on the indicated sets. Thus the full question is equivalently whether an independent pair good for penalty two can always be **replaced** by a pair good for penalty one, up to polynomial cost. Reusing the same pair in general fails as shown in [the support example](tags.md). The existence conclusion overlaps [SYNTH's simultaneous penalty comparison (2a)](https://github.com/amcnamara/research-complexity/blob/a9706a6a7ae9148864a0b2567e3559b261446993/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-margin-prior/pair.md#removing-the-dependence-between-the-two-inputs). Count that conclusion once. Here the direct threshold for a single binary comparison can be made sharp.

Indeed take $`\eta=\sqrt2-1`$ and a joint witness with score at most $`w\ge0`$ for a given test. Set $`x=\min(q,1-p)`$ and $`y=\max(q,1-p)`$ in this calculation. We have $`b\le x`$, and

```math
1-x-y-\eta x\le w .
```

On making the marginals independent the penalty-two score becomes $`1-x-y-xy`$. When $`y\ge\eta`$ it is at most $w$. Otherwise $`(2+\eta)(\eta-y)\le w`$ since $`\eta(2+\eta)=1`$ and $`x\le y`$. The increase over $`1-x-y-\eta x`$ is only $`x(\eta-y)\le w`$. Apply this simultaneously with $`w=c(P)/D_{\sqrt2}`$ to the optimal joint law. This proves the left inequality of (4). The others in its first chain use the enlarged feasible set of joint laws and an exact test. The threshold $`\sqrt2`$ is sharp **for this one-test implication**. At larger $`1+\eta`$, assign reverse mass $`t=1/(2+\eta)`$ and forward mass $`1-t`$. The original score is zero and the independent score is $`1-2t-t^2\gt0`$.

For completeness, normalize weights for $`D_{\sqrt2}`$ by their sum $W$. On each pair the one-trial exponential moment of $`(\sqrt2)^{P(z)-P(y)}`$ is at most $`1-(1-1/\sqrt2)/W`$ by expanding the three possible outcomes. Take $`\lceil 32(m+1)W\rceil`$ independent trials. The probability of a nonpositive count gap on any pair is less than one quarter by Markov and the union bound. With positive probability the total price is also at most four times its mean. One common threshold now separates all pairs. The [sorting and fallback charges](rank.md#rounding-with-linear-constraints) give the last bound of (4), using the ambient $h$ for a longer list. This is the [earlier fixed-penalty argument](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/penalty.md#why-a-little-extra-penalty-suffices) on a promise.

## A common pair and the remaining term

For independent marginals the score is

```math
g(p,q)=p-2q+pq=2-(2-p)(1+q).
```

For $`0\le w\le1`$ the condition $`g(p,q)\le w`$ is the convex constraint $`2-p\ge(2-w)/(1+q)`$. This is a constraint on **the same two measures for every test**. It needs no knowledge of where the original coupling paired their points. The unit score is $`g(p,q)+q(1-p)`$. A useful sufficient condition is that under one such witness each positively biased test of price $c$ has $`q(1-p)\le L J c`$. Then those marginals give $`D^\times\le(1+L)D_1`$. It suffices to check this under a cap $`c\lt1/((1+L)J)`$ since the unit score is at most one. For a one-sided test that correction is zero.

Restricting to minimal winners and maximal losers leaves both minima of maximum normalized scores unchanged. Move each winner down and each loser up to such an endpoint. Every test score weakly decreases, and independence survives separate moves. For a one-NOT representation $`H(x,\neg G(x))`$, a pivotal point has $`H(x,0)=0`$ and $`H(x,1)=1`$. On these points $`h(x)=\neg G(x)`$. If both labels occur there, restricting to pivotal pairs changes $`D_\rho`$ by at most a factor of two for a minimum source with $`a=s+1`$. Compose each restricted test $P$ with $`H(x,P(x))`$ at extra price at most $s$. Nonpivotal endpoints can only improve its contributions. If a label is missing there, one cofactor suffices. These are the [original pivotal comparisons](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/penalty.md#pivotal-restrictions-and-a-dual-obstruction).

A useful consequence for any cheap redesign follows directly from $g$. For a source of size $B$ computing the same total bit, the two positive cofactors are an under- and an overestimate. For the former $`q=0`$, and for the latter $`p=1`$. Thus at most $`(a+B)J'`$ of the winners and the same fraction of the losers are nonpivotal for that source under **any** independent witness of value at most $`J'`$. When this bound is small, conditioning both sides separately on being pivotal increases the maximum normalized score by at most $`4(a+B)J'/a`$. Indeed each acceptance probability changes by at most the removed mass and both partial derivatives of $g$ have magnitude at most two. This holds per chosen rewrite and needs no union over all sources.

The [tag construction](tags.md) will separate linear control from the independent inequality even after reweighting the support and allowing every positive test. Its product witnesses are nearly optimal for the independent objective. Equation (4) only guarantees a polynomial comparison with the best joint objective. [Product.lean](Product.lean) checks the independent conversion and its scalar sharpness example.
