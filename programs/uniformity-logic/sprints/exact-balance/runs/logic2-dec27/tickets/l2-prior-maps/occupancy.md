# A count for one good map, including unequal bins

PRIOR · [Decision](../../../../../../OBLIGATIONS.md) · [Required property (9)](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/pairs.md#one-good-partition-among-a-fixed-family) · Source comparison

**A published overview appears to give the needed loss, but the formal theorem has a larger term.** Counting injective subsets rules out the literal overview rate even if the seed can be selected after seeing the support. This exception concerns the regime of dense occupancy in that overview. It leaves open the requested regime with more bins. It is independent of any decoding procedure.

## A finite necessary condition

Let $D$ maps send $N$ labels into at most $B$ bins apiece. Empty bins are allowed. For every set of $d$ distinct labels suppose some map loses at most $s$ distinct images, with $`0\le s\le d\le N`$. The same conclusion applies if at most $s$ labels have a peer in their bin. Put $`m=d-s`$. Necessarily

```math
 B^m\binom Nd\ \le\ D\binom Bm N^m\binom{N-m}{d-m}. \qquad (1)
```

For one map with bin loads $`b_1,\ldots,b_B`$ on the entire universe, the number of injective $m$-subsets is the coefficient of $`z^m`$ in $`\prod_i(1+b_i z)`$. Scale every load by $B$, multiplying that coefficient by $`B^m`$. The new mean is the integer $N$. For two scaled loads $`N+u,y`$ with $`u\gt0`$ and $`y\lt N`$, replace them by $`N,y+u`$. The linear coefficient of their two factors stays fixed and the quadratic coefficient grows by $`u(N-y)`$. Every remaining factor has nonnegative coefficients. Fixing one mean entry at a time gives the upper bound $`\binom Bm N^m`$ on the scaled coefficient. This is the familiar balancing step for perfect hash families, compare [Cheraghchi, Lecture 15, Claim 3.4, p. 3](https://www.cs.cmu.edu/~venkatg/teaching/ITCS-spr2013/notes/lect-mar21.pdf#page=3). Integer scaling avoids assuming divisibility.

Each such injective subset extends to at most $`\binom{N-m}{d-m}`$ supports. A good map supplies at least one such subset by choosing one label per occupied bin and truncating. Covering all supports gives (1). The calculation even allows different bin counts $`B_i`$ by summing the separate bounds $`\binom{B_i}{m}(N/B_i)^m`$ before counting extensions.

For $`1\le m\le B\le N/2`$ cancel binomial coefficients and use natural logs. Then

```math
 1\ \le\ D\binom ds\prod_{i=0}^{m-1}\frac{1-i/B}{1-i/N},
 \qquad
 \log D+\log\binom ds\ \ge\ \frac{m(m-1)}{4B}. \qquad (2)
```

Indeed the ratio is $`1-i(1/B-1/N)/(1-i/N)\le\exp(-i/(2B))`$. If $`m\gt B`$, (1) already excludes coverage. Thus for polynomial $D$ and $`d=\Theta(B)`$ growing as a positive power of $N$, even $`s=o(d)`$ fails since $`\log\binom ds\le s\log(ed/s)=o(d)`$ for positive such $s$. The case $`s=0`$ is immediate. For the requested $`d=N^\kappa`$, $`h=N^a`$, $`D=h`$, $`B\asymp dh`$, $`0\lt a\lt\kappa`$, (2) only forces $`s=\Omega(d/(h\log N))`$. The [nonuniform argument (10)](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/pairs.md#one-good-partition-among-a-fixed-family) has enough logarithmic slack.

## Which theorem can be used?

[Chattopadhyay, Gurumukhani, Ringach and Zhao, RANDOM 2026, informal Theorem 5, p. 34:4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol392-approx-random2026/LIPIcs.APPROX-RANDOM.2026.34/LIPIcs.APPROX-RANDOM.2026.34.pdf#page=4) print $`K_L=\Omega(q^{s+1})`$ and $`A_L=q-n(s+2)`$. Here $s$ is their derivative order, unrelated to the preceding error cap. **Use [formal Theorem 23 on p. 34:9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol392-approx-random2026/LIPIcs.APPROX-RANDOM.2026.34/LIPIcs.APPROX-RANDOM.2026.34.pdf#page=9)**, which invokes [Kalev and Ta-Shma, RANDOM 2022, Theorem 3, equation (1)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol245-approx-random2022/LIPIcs.APPROX-RANDOM.2022.12/LIPIcs.APPROX-RANDOM.2022.12.pdf#page=3). In the latter's notation the certified expansion factor is

```math
 A=q-\frac{n(s+2)}2(qK)^{1/(s+2)}. \qquad (3)
```

The same distinction occurs in [arXiv:2409.04549v3, Theorem 2.1](https://arxiv.org/pdf/2409.04549v3#page=4) versus [Theorem 4.1](https://arxiv.org/pdf/2409.04549v3#page=9). The maps for the left side evaluate a polynomial and its first $s$ derivatives at seed $y$. The right vertex also records $y$, so the total number of right vertices is $`q^{s+2}`$ while each seed needs only $`B=q^{s+1}`$ bins.

For instance take $`n=30`$, $`s=14`$ and growing primes $`q\gt30`$, inside the field and dimension restrictions. On the literal uniform reading of the overview choose $`d=\lfloor c q^{15}\rfloor`$ for a sufficiently small fixed $`c\gt0`$. Then $`N=q^{30}`$, $`B=q^{15}`$ and $`D=q`$. Its claimed loss would give at most $`30\cdot16d`$ lost images across all seeds, hence at most $`480d/q=o(d)`$ in one seed on every support. This contradicts (2). In (3) the relative loss at this size is of constant order and the contradiction disappears. No conclusion against the formal statement follows.

Even without a seed coordinate, the overview rate would fail for arbitrary graphs of degree $q$ on the same sizes. Draw $d$ labels independently with replacement. Their expected number of distinct labels is at least $`d-\binom d2/N`$ by subtracting equal pairs. Each right vertex has some hit probability $p$ on a single draw, with average at most $`1/B`$ over $`qB`$ right vertices. By concavity of $`1-(1-p)^d`$ their expected occupied count is at most $`qB(1-(1-1/B)^d)`$. Relative to $`qd`$ this tends to $`(1-e^{-c})/c\lt1`$. Expansion up to size $d$ at the printed overview rate would force the ratio to tend to one. The published right-to-left estimate addresses a different domain.

## Distinguish three kinds of collisions

At a fixed seed, let $P$ count unordered equal pairs, $L$ count lost images, and $Y$ count labels with a peer. A bin of load $`u\ge2`$ contributes $`\binom u2,u-1,u`$ respectively. Thus $`L\le P`$ and $`L\le Y\le2L`$. With 64 labels, one load of 16 and 48 singletons give $`(P,L,Y)=(120,15,16)`$. Fifteen doubletons and 34 singletons give $`(15,15,30)`$. A bound on the average of $P$ suffices for a good seed, but charging all pairs can lose a large factor.

* A family meeting an average loss bound can have a fixed subset of $t$ labels redirected into one new bin in every map. Average loss increases by at most $t$ on every support. Pair count is at least $`\binom t2`$ on any support containing that subset. One may take $`t=\lfloor d/h\rfloor`$.
* A good seed need not imply low average loss. Append as many constant maps as there were original maps to any family satisfying (9). This preserves every good seed with only a factor two in the number of maps. Average loss on a $d$-set is at least $`(d-1)/2`$.
* A root bound of one coincidence per pair need not give **any** good seed. Take a prime $`p\asymp dh`$, $`p\ge dh`$, with $`2p\le N\le p^2`$. Give the first $N$ labels the pairs $`(x,y)`$ in increasing order of $`x+py`$, $`0\le x,y\lt p`$. Use $`g_t(x,y)=x+ty\bmod p`$ for $`0\le t\lt h`$. Two distinct labels coincide at most once. Take even $d$ and both rows $`y=0,1`$ with $`0\le x\lt d/2`$. When $`h=o(d)`$, seed $t$ makes exactly $`d/2-t`$ doubletons, so **every** seed leaves at least $`d-2(h-1)`$ colliding labels. The whole-universe bins even differ by at most one in size. The hypotheses on $p$ hold eventually in the ticket range since $`1/2\lt\kappa`$ and $`\kappa+a\lt1`$.

## Reproduction and scope

[Loads.lean](Loads.lean) proves the scaling and coefficient comparison for all load lists and (1) given the extension count as an explicit premise. It uses Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The smoothing and permutation lemmas use only `propext`. The two aggregate inequalities additionally use `Classical.choice` and `Quot.sound`. The interpretation of the coefficient, covering argument, log estimates and source comparison are hand deductions.

[loads.py](loads.py) matches the recurrence against 122,987 exhaustive map and subset-size cases. At $`(N,B,d,D)=(2048,128,128,16)`$ the first cap allowed by (1) is 24, with no sufficiency claim. For $`(N,p,d,h)=(1103,257,64,4)`$ all 7,368 coincident pairs across seeds are distinct while the four bad-label counts on one support are 64, 62, 60 and 58.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-maps
python3 -B "$D/loads.py"
node graph/github_math.cjs "$D/occupancy.md"
(
  cd lean || exit
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$D/Loads.lean"
)
```
