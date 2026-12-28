# When the reader sees only a few points

**Supervisor candidate for [chain](../../../../../OBLIGATIONS.md).** On a family with a two-bit noisy first cut and an exact one-bit second cut, questions containing at most $k$ points can force balanced cost of order $`\sqrt{w\log_2 k}`$, where $w$ is the fractional rectangle weight. The logarithmic penalty can grow arbitrarily slowly. A large *set of possible* padding points matters even if the reader sees very few at a time.

This extends the [hidden placement example](https://github.com/amcnamara/research-complexity/blob/75750e6b5bf25d6d545066215361fe927c9c09ee/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-exact-scale/proof.md) and its [decoder estimate](https://github.com/amcnamara/research-complexity/blob/75750e6b5bf25d6d545066215361fe927c9c09ee/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-exact-scale/effects.md). We change the aspect ratio and the padding law. The upper bound uses approximate membership. The lower bound permits arbitrary reports and arbitrary changes to the supplier message. The matching order is for this family. There is no general conversion here.

## Family and claim

Take integers $`1\le l\le a`$, with $`a\to\infty`$. Put
```math
m=2^a,\qquad k=2^l,\qquad t=lm,\qquad n=4tm.
```
Use the parent's placement $`K=(D,\phi)`$ with $`D\subseteq[n]`$, $`|D|\le3n/4`$ and an injection $`\phi:[t]\times[m]\to[n]\setminus D`$. The supplier has $`x=(K,X)`$ with $`X\in[m]^t`$. The observer has $`y=(K',u,V)`$ with its own placement, $`u\in[t]`$ and $`V\in\{-1,1\}^m`$. The reader has a nonempty set $`z\subseteq[n]`$ of size at most $k$. Require correctness on exactly the product of
```math
P(x,z)=[z\cap\{\phi(i,X_i):i\in[t]\}\ne\varnothing],\qquad
Q(y,z)=[\exists T\subseteq D',\ \exists j\in[m],\ z=T\cup\{\phi'(u,j)\}].
```
On a match $`K=K'`$ the required sign is $`V_{X_u}`$, otherwise it is $-1$. On a legal match $`j=X_u`$. The observer and supplier may disagree on the placement even on legal inputs.

As in the parent, point rectangles cover $P$ with $`w=n`$. For the lower bound on weight, the cyclic intervals of $t$ points starting at each $i$ are all possible selected sets. Pair each with the singleton $`\{i\}`$. No rectangle contains two pairs since $`2t\le n`$. Thus reducing question size preserves the exact weight. The separate decoder given $y,z$ can compare a public two-bit random color of the supplier placement with its own, answering $-1$ on disagreement and $`V_j`$ otherwise. Mismatches cost error at most $1/4$. Given $x,y$ the exact answer takes one bit.

For a chain $`D_*(B(A(x),y),z)`$, use independent public randomness after fixing each legal input. Count both fixed maximum lengths $p,q$ including control. Descriptions and computation are free. At error at most $1/3$ the optimum satisfies, uniformly in $l$,
```math
\min\max(p,q)=\Theta(t)=\Theta(\sqrt{w\log_2 k}).
```

### Construction

Send the two-bit color. On disagreement send an empty filter. Otherwise mark the points $`\phi'(u,j)`$ for positive entries. For each of $`l+3`$ independent public random functions from $`[n]`$ to $`[2m]`$, send a bit vector of occupied buckets. Return positive if some point of $z$ passes every test. A marked point passes surely. Each other point passes with probability at most $`2^{-l-3}`$, so all false positives together cost at most $1/8$ for a fixed question. On a mismatch only a color collision can hurt. Hence $`q=2m(l+3)`$ suffices. At fixed $m,t,n$ restricting to singleton questions would need only $`O(m)`$ report bits by the same argument with three tests.

### What the reader can learn from sparse padding

Fix the tape, so the reader uses a menu of at most $`2^q`$ sign functions $d$ on subsets. Extend each by arbitrary signs on unused questions. First include each point in $D$ independently with probability $1/2$. Given $D$, include each of its points in $T$ independently with probability $`r=k/(16n)`$. Put
```math
\delta_{d,i}(D)=\mathbb E_T[d(T\cup\{i\})-d(T\setminus\{i\})],\qquad
L(D)=\max_d\sum_{i\notin D}\delta_{d,i}(D)^2 .
```
The needed replacement for the parent estimate is
```math
\mathbb E L(D)\le\frac1{r(1-r)}+
\frac{4\sqrt{2nq\ln 2}}{(1-r)^2}. \qquad (1)
```
For each $D,d$ the centered membership bits inside $D$, divided by $`\sqrt{r(1-r)}`$, are orthonormal. Their correlations with $`d(T)`$ are $`\sqrt{r(1-r)}\,\delta_{d,i}(D)`$. Bessel's inequality bounds the inside sum by the first term.

Write $`e_i=1-2[i\in D]`$. For a maximizing decoder chosen at $D$, the outside sum is the inside sum plus $`\sum_i e_i\delta_{d,i}^2`$. Take two fresh independent masks $B,C$ on all points with retention $r$. Write $`R=B\cup C`$ and $`\partial_i d(F)=d(F\cup\{i\})-d(F\setminus\{i\})`$. The signed sum equals
```math
(1-r)^{-2}\,\mathbb E_{B,C}\sum_{i\notin R}
e_i\,\partial_i d(D\cap B)\,\partial_i d(D\cap C).
```
Indeed each difference ignores the mask bit at $i$. Move the maximum inside this expectation for an upper bound. Conditional on $`B,C,D\cap R`$, each fixed menu entry gives a sum of independent fair signed terms bounded in magnitude by four per term. The expected maximum is at most $`4\sqrt{2nq\ln 2}`$ by the finite choice bound in the parent, proving (1). Conditioning on a selected decoder instead would invalidate this step.

### A test against every chain

Now condition $D$ on $`|D|\le3n/4`$, costing at most a factor three in (1). Choose a uniform injection into its complement, use matching placements and independent uniform $X,u,V$. Test the reader on $`T\cup\{\phi(u,X_u)\}`$. Do **not** truncate $T$ in the estimate. The probability of $`|T|\ge k`$ is at most $`nr/k=1/16`$ by Markov. Thus a correct randomized protocol has expected product of output and target at least $`(15/16)/3-1/16=1/4`$ even counting invalid tests adversarially.

Suppose $`p,q\le t/65536`$. For each fixed tape the [first-message estimate, equation (4)](https://github.com/amcnamara/research-complexity/blob/75750e6b5bf25d6d545066215361fe927c9c09ee/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-exact-scale/proof.md#an-obstruction-for-arbitrary-chains) bounds the correlation by
```math
\sqrt{2p\ln(2)/t}+
\mathbb E_{D,J,V}\max_d\frac1m\sum_j V_j
\mathbb E_T d(T\cup\{J_j\}), \qquad (2)
```
where $J$ is an ordered uniform row without replacement outside $D$. Indeed at fixed placement each possible first string gives a sum of $t$ bounded scores, one per independent $`X_i`$, after averaging over the table and padding. Maximizing over those strings costs the first term. For a fixed string the observer cannot see the selected column or padding, so the best menu entry at that row and table upper bounds its mean. This argument needs only independence of padding from the word and table given the placement.

* For $`l\lt256`$ the second term is at most $`\sqrt{2q\ln(2)/m}`$ by the same maximum estimate on the signs. Together the two terms are below $1/4$.
* For $`l\ge256`$, (1) under the size condition gives $`\mathbb E L/n\le96/k+1/\sqrt m`$, using $`r\le1/2`$ and $`q/n\le1/(262144m)`$. Hence $`L\le nk^{-1/4}`$ except on mass at most $`96k^{-3/4}+k^{-1/4}`$. At any such good $D$ and for each decoder, at most a $`4096k^{-1/4}`$ fraction of the complement has absolute effect above $1/32$. Sampling without replacement and taking a union over decoders and row subsets bounds the probability of even one decoder with at least $`m/32`$ such row entries by
```math
2^{q+m}(4096k^{-1/4})^{m/32}
\le 2^{m(11/8+l/65536-l/128)}\le 2^{-m/2}.
```

On the remaining rows, every decoder has average absolute effect at most $`1/32+2/32`$. The common term $`\mathbb E_T d(T)`$ contributes at most $`|\sum_j V_j|/m`$, of expectation at most $`1/\sqrt m`$. Even adding the two exceptional probabilities and the first term of (2), the result is below $1/4$. The contradiction survives averaging over the tape.

## Verification and boundary

The [finite replay](thin_padding.py) checks 6,144 decoder and subset pairs on three points at three retention probabilities, selecting a maximizing decoder separately for each subset. It also checks 4,096 pairs of bucket maps and the numerical margins. [Lean](ThinPadding.lean) checks the one-coordinate covariance, the factor from two omitted bits and scalar comparisons. The distributional reduction, orthogonality bound, probabilistic maximum and protocol remain hand arguments. The parent's formal fair-mask estimate alone does not certify (1).

For replay from the checkout root, use the pinned mathlib packages and toolchain of the [parent run's two-bit check](../tickets/sb-two-bits/verify.sh).

```sh
here=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports
python3 -B "$here/thin_padding.py"
pkgs="$HOME/Workspace/math/.lake/packages"
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -DwarningAsError=true "$here/ThinPadding.lean"
```

The filter uses the [approximate membership idea of Carter et al.](https://research.ibm.com/publications/exact-and-approximate-membership-testers). [Sağlam and Tardos, v1, Theorem 2](https://arxiv.org/pdf/1304.1217v1#page=10) give a one-round lower bound for deciding whether two words agree somewhere. Their sender has no earlier private message about a hidden column. Here (2) must remove that dependence and handle a query containing a single planted position among irrelevant points. Independent review and priority remain open. The example rules out a uniform constant times $`\sqrt w`$ even along sequences of slowly growing caps. It leaves bounded caps for general factored tasks open.
