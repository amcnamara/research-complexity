# How overlap changes the clause threshold

SYNTH · candidate for [family](../../../../../../OBLIGATIONS.md). Keep the written split in each clause. [The disjoint result](count.md) assumes that the raw literals are outside a common regional scope. The question itself permits some of them to be inside. This changes the clause count at which density can first violate the proposed list budget, even if all the regional tests read one common region. We give the leading constant and exhibit the effect of moving literals between the two parts of a clause.

## The unrestricted count

Use [the same law and notation](address.md) with $`A\ge1`$ fixed. For $`\sigma=p/m`$ put
```math
h_*=\max_{a\in\{1,2,\ldots\}}H_2((1-\sigma)^a),\qquad
H_2(q)=-q\log_2 q-(1-q)\log_2(1-q).
```
Choose a maximizing integer $a$. It is one of the two integers bracketing $`1/(-\log_2(1-\sigma))`$, since binary entropy increases up to one half and then decreases. Thus $a$ is bounded uniformly on the strip, and $`h_*`$ is bounded away from zero.

Fix $`0\lt\epsilon\lt1`$. For $`N/L\to\infty`$ and $`N\le (1-\epsilon)m/a`$, among terms with at most $N$ mixed clauses, $`\mu(F)\ge n^{-A}`$ and price at most $`n^A`$,
```math
\max_F\log_2 M(F)=(h_*+o(1))N . \qquad (19)
```
The upper bound holds at every larger $N$ within the price budget too. It allows signed raw clauses of arbitrary width, any collection of allowed regional tests and additional pure clauses. The lower example has one distinct mixed clause per index, all raw literals positive, one **outside** position common to every clause, and a single scalar membership test per occurrence. It passes almost all winners along with all their one-exchange neighbors.

Thus at any fixed relative distance below $`2^{-19}c\nu/h_*`$ mixed clauses the requested list always suffices. Above this count at fixed relative distance it can fail. Use (19) at the two boundary counts, rounded to integers, and nesting. Both counts are $`\omega(L)`$ and $`o(b)`$, so one largest region suffices for this transition. For a common region with all literals outside, [equation (16)](count.md#threshold-for-a-common-regional-side) moves the transition to order $`(c\nu)^2/L`$. Neither statement identifies the exact finite transition.

## Probability loss for observing the raw part

Write $`D=L+N/\ell^{1/8}=o(N)`$. For any fixed $`J\subseteq[m]`$ with $`|J|=O(LN)`$, and any event $E$ on $J$, we have
```math
\mu(E)\le 2^{-\omega(L)}+2^{O(D)}\Pr_\sigma(E). \qquad (20)
```
The right side uses independent bits. For $`N\ge k\ell^{1/8}`$ there are at most $`2k\le2D`$ possible changes in $J$ by [equation (4)](address.md#the-part-of-the-planting-law-used-here). Otherwise put $`t=\min(c,\lceil D\rceil)`$. By (3) the probability of more than $D$ possible changes is at most
```math
\binom{|J|}t(2k/m)^t
\le \left(O\left(\frac{LN}{kt}\right)\right)^t=2^{-\omega(L)}.
```
Indeed $`N/t=O(\ell^{9/8})`$ since $`k/c=O(\ell)`$, whereas $`k/L=\Theta(\ell^{3/2})`$ and $`t\ge L`$ eventually. As in [the completion argument](count.md#price-of-moving-to-the-planted-law), pay at most $`64^{2D}`$ to restore product bits on the changed positions. Changing bias from $`\beta`$ to $`\sigma`$ costs at most $`(m/(m-k))^{|J|}=2^{O(N/\ell^{3/2})}`$. Finally divide by the success probability $`2^{-o(L)}`$. This proves (20).

Include in every identifier all the long raw disjunctions with more than $`C_4L`$ distinct positions, using [the long-clause estimate](count.md#price-of-moving-to-the-planted-law) at total loss $`o(n^{-A})`$. Also handle pure clauses as there. The remaining mixed clauses have a joint **raw** support $J$ of size at most $`C_4 LN`$. None of their regional positions need be added to $J$. It suffices to list a set of likely raw truth patterns and take, for each, the conjunction of all raw parts true in that pattern. By (20), a missing mass of $`2^{-\omega(D)}`$ under the product law suffices. We charge (20) only for the event of missing the entire pattern list.

## A typical set for dependent disjunctions

Work under independent bias $`\sigma`$ throughout this section. Set
```math
r=\lceil (N/D)^{1/3}\rceil,\qquad
\eta=(D/N)^{1/6}.
```
Delete repeated literals, record constant clauses, and mark any disjunction with complementary literals true. While some unread position appears in more than $r$ undecided clauses, expose that bit in a fixed tie order and simplify. At least half its occurrences have a common sign. With conditional probability at least $`1/32`$ the bit satisfies that sign and settles more than $`r/2`$ clauses. At most $`2N/r`$ such steps are possible. Consequently after $`T=\lceil1024N/r\rceil`$ exposures the probability of still requiring a step is $`\exp(-\Omega(N/r))`$. Indeed the success indicators dominate independent trials of probability $`1/32`$ by generating the favored sign from a fresh uniform number at every step and continuing with dummy trials after the process stops. Use the binomial lower tail. This error is $`2^{-\omega(D)}`$ and $`T=o(N)`$.

For each finished transcript the other bits remain independent with the same bias. Each is read by at most $r$ remaining disjunctions. Denote their values by $`Y_i`$, their individual output probabilities by $`q_i(y)=\Pr[Y_i=y]`$, and put $`Z_i=-\ln q_i(Y_i)`$. A positive disjunction has failure probability $`(1-\sigma)^j`$ for some positive integer $j$. A disjunction containing any negative literal fails with probability at most $`\sigma`$. Hence
```math
\mathbb E Z_i\le h_*\ln 2,\qquad
\ln\mathbb E\exp(tZ_i)\le t h_*\ln 2+C t^2\quad(0\le t\le1/2) . \qquad (21)
```
The absolute constant is uniform even for very rare failures. The second derivative of $`\sum_y q_i(y)^{1-t}`$ is bounded by twice the maximum of $`\sqrt{x}(\ln x)^2`$ on $`0\lt x\le1`$, omitting zero probabilities. Apply Taylor's inequality at zero and $`\ln u\le u-1`$.

For nonnegative functions $`f_i`$ of the respective inputs the [generalized Hölder inequality of Finner](https://doi.org/10.1214/aop/1176989534) gives
```math
\mathbb E\prod_i f_i\le\prod_i(\mathbb E f_i^r)^{1/r}.
```
For the direct argument compare [Zhao, Theorem 5.3.11](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec17-18.pdf#page=21). Integrate one bit at a time. Apply Hölder to its at most $r$ incident functions with equal exponent $r$, padding by ones. Replace each incident function by its conditional $r$-norm over that bit. This introduces no new dependences. Iteration gives the display. Apply it with $`f_i=\exp(tZ_i/r)`$. From (21) and Markov's inequality with $t$ a sufficiently small constant times $`\eta`$ we get
```math
\Pr\left[\sum_i Z_i\gt N(h_*\ln 2+\eta)\right]
\le \exp(-\Omega(\eta^2N/r))=2^{-\omega(D)} . \qquad (22)
```
This controls the information of the individual outputs even when their probabilities differ. The tail estimate holds on every finished transcript, so averaging incurs no factor for their number.

Each retained pattern has mass at least $`\exp(-N(h_*\ln 2+\eta))`$ under the **artificial product of the output marginals on that transcript**. This is only a counting device. Its masses sum to one, so the number of retained patterns is at most the reciprocal. There are at most $`2^{T+1}`$ transcripts. Combining their lists and restoring the previously decided outputs costs at most $`(h_*+o(1))N`$ bits to specify a list entry. All choices of which patterns to list are made in advance. The full loss is $`o(n^{-A})`$ by (20) and the estimate for long clauses. This proves the upper bound.

## A matching example that can be reassigned

Choose one position $y$ with $`\Pr_\mu[X_y=1]\le1/8`$. Such a position exists even if required outside a prescribed largest region, by averaging the fixed weight over its complement. Exclude the entire region of $y$. In each other sufficiently large region reserve a set $T_H$ of size $`t=\lceil L\ell\rceil`$. From the remaining positions take $N$ disjoint sets $`A_i`$ of $a$ positions, each wholly within a region $`H_i`$. This is possible because we lose at most $`b+O(\ell^5(t+a))=o(m)`$ positions to exclusion, reserves and rounding. At the transition the $N$ sets and their reserve even fit in the single chosen largest region.

Write $`U_i=\bigvee_{j\in A_i} x_j`$ and $`f_H=[|X\cap T_H|\ge\lceil t/128\rceil]`$. Use the mixed clauses
```math
r_i=x_y\lor U_i,\qquad
p_i=[U_i=0]\wedge f_{H_i},\qquad
F=\bigwedge_{i=1}^N (r_i\lor p_i). \qquad (23)
```
Each regional part tests membership in the interval $`[\lceil t/128\rceil,t]`$ after the scalar sum
```math
(t+1)|X\cap A_i|+|X\cap T_{H_i}|.
```
There is no wrap modulo $m$. Even full arrays at every occurrence cost $`m^{O(1)}`$ bits in total. Each clause can fail. On the weight slice one can, for example, put all ones outside the chosen region and position $y$ to make that clause false.

By [the local typicality estimate](matrix.md#local-estimates-under-the-successful-draw) on each reserve, all of them have at least $`t/64`$ ones except with probability $`2^{-\omega(L)}`$, also after summing over the regions. Then every $`f_H`$ remains true after two arbitrary bit changes. This gives the density and neighbor claims, including a losing neighbor as in [the exchange in the dense example](matrix.md#dense-example-for-disjoint-scopes).

For **any** $G$, on its covered set with $`x_y=0`$ we have
```math
U_i=1\quad\Longleftrightarrow\quad G\Rightarrow r_i\text{ on the weight slice}.
```
Indeed implication forces the raw clause to hold, and without implication the regional part must hold, forcing $`U_i=0`$. Thus each $G$ accounts for at most one word of $`(U_i)_{i=1}^N`$ on that portion of the slice.

Under bias $`\sigma`$ these outputs are independent with common zero probability $`(1-\sigma)^a`$. Except for product mass $`2^{-\Omega(\eta^2 N)}=2^{-\omega(D)}`$ their fraction of zeros differs from this probability by at most $`\eta`$. Every such pattern has product mass at most $`2^{-(h_*-O(\eta))N}`$, since the maximizing probability stays bounded away from zero and one. Apply (20) to the union of the atypical event and all typical patterns of a proposed list, on $`J=\bigcup_i A_i`$. Its total coverage, allowing all $`x_y=1`$ for free, is at most
```math
1/8+o(1)+M\,2^{-(h_*-o(1))N}.
```
As the accepting mass tends to one this proves the lower half of (19).

**Why keep the written split explicit.** Reassign $`U_i`$ to the regional side of its own clause. The raw part is now just $`x_y`$ and the regional part is $`U_i\lor f_{H_i}`$. The empty conjunction and the single literal $`x_y`$ together cover every acceptance. In particular (19) is a sharp statement about the identifiers requested for a given split. The disjoint examples in [address.md](address.md) and [matrix.md](matrix.md) do not rely on a raw literal inside the region of its clause. No example here gives a lower bound against general circuit redesign.

## Checks and source scope

[shared.py](shared.py) compares every subcollection before reassignment, calculating implications against all words on three small slices. On the slice of weight five on 19 positions, the six clauses have 64 raw subcollections. At most 3,220 of 9,626 accepting inputs are covered by two entries in the original split. Two entries after reassignment cover all 9,626. The check concerns deterministic equivalence and coverage, with a threshold of one on the toy reserve. It uses no approximation of the winner law.

[Residual.lean](Residual.lean) checks the identifier from a fixed truth pattern. The concentration and exposure arguments are hand proofs. For comparison [Gavinsky, Lovett, Saks and Srinivasan, v1, Theorem 1.1](https://arxiv.org/pdf/1205.1478v1#page=2) treats sums of bounded-read indicator variables. The quantities in (21) are information values with no fixed upper bound. We derived the needed moment estimate directly. The [earlier local application of Finner's inequality](https://github.com/amcnamara/research-complexity/blob/6a9d595214f4047e6c1060c31c8826ae14255271/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-cycles/packing.md#a-lower-certificate-from-regions) concerns weighted interaction counts. Here the input coordinates with high incidence are exposed first and the remaining quantity is a count of likely raw truth patterns.
