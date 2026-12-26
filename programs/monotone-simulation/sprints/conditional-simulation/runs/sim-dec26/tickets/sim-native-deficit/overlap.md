# Predicting concentrated pivots from a noisy word

[The deletion test](deletions.md) leaves open a specific case. A label at a high word may break a required output having almost linearly many pivotal inputs. We give a second test for this case. It permits arbitrarily many outputs meeting in small sets, even when every input has large pair incidence. Only the outputs with **large overlaps** need to be covered.

Use $`P=\Theta(k^2)`$, the same fixed conjunction, monotonicity, arity at most $k$ and mass $`c+2|x|`$ on the whole cube. Write $`S_h`$ for the essential input set of a labelled output position $h$. For an integer $`1\le a\le k`$, consider, for each position $h$ of the full vector, the list

```math
\mathcal N_a(h)=\{g:\ g\text{ required},\ |S_g\cap S_h|\gt a\}.
```

Include $h$ itself when it qualifies. Suppose each list is covered by at most $B$ collections of required outputs, the union of the input sets in each collection having size at most $`uk`$, for $`u\ge1`$. The cover for one position can be chosen independently of the others. Taking $`u=1`$ and using singleton collections always works with $B$ the maximum list length.

**Claim.** Fix $`u\ge1`$ and let $`F=F(k)`$ satisfy
$`\ln\ln k=o(F)`$ and $`F\le(\ln k)/4`$. Suppose for some constant $`\eta\gt0`$ that

```math
\ln(k/a)-2\ln B\ge\eta F ,\qquad B\ge1 . \qquad (12)
```

Then the deficit of the event of acceptance with at least $`P/8`$ present pivots is $`\Omega_{\eta,u}((P/k) F)`$. In particular, writing $`f_k=\sqrt{\ln k/\ln\ln k}`$,

* $`a\le k^\delta`$, $`B\le k^{(1-\delta)/2-\varepsilon}`$ with fixed $`0\le\delta\lt1`$ and $`0\lt\varepsilon\le(1-\delta)/2`$ give order at least $`(P/k)\ln k`$.
* $`a=\lfloor k\exp(-3f_k)\rfloor`$, $`B\le\exp(f_k)`$ suffice at the requested scale. Here overlaps of order $`k^{1-\varepsilon}`$ for any fixed positive $\varepsilon$ are eventually too small to enter a list.

## The prediction

Write $`D_i(x)`$ for the two positions changing on insertion of $i$, regardless of its current value. Generate $Y$ by replacing each input of $x$ by an independent fair bit with probability $t$, independently across labels. Fix any $`g\in D_i(x)`$ with $`|S_g|\gt a`$. Then $`g`$ can be predicted by the two lists at $`D_i(Y)`$ if it is required and either corresponding support overlaps it in more than $a$ places. For every $x$ and $`0\lt t\le1/(2a)`$,

```math
\Pr[\forall h\in D_i(Y),\ |S_g\cap S_h|\le a\mid x]\le 4at. \qquad (13)
```

Indeed, keep the replacement experiment outside $`S_g`$ fixed. Inside $`S_g`$ the experiment simply flips each bit independently with probability $`p=t/2`$. For an unordered pair $`h,h'`$ with both overlaps small, the event $`D_i(Y)=\{h,h'\}`$ depends on at most $`2a`$ such bits. Testing the two derivatives suffices by conservation. Thus both positions differ from $g$. With no flips in those relevant bits the event is impossible, since without any flips in $`S_g`$, $g$ must still change. Each contributing flip pattern on $`b\le 2a`$ relevant bits has $`l\ge1`$ flips. Compare it to the same experiment with flip probability $`q=1/(4a)`$ inside $`S_g`$.

```math
\left(\frac{p}{q}\right)^l
\left(\frac{1-p}{1-q}\right)^{b-l}
\le \frac{p/q}{(1-q)^{2a}}\le 4at .
```

The last step uses $`(1-q)^{2a}\ge1-2aq=1/2`$. The pair events are disjoint under the comparison law. Summing proves (13). The prediction uses both changed positions, including any unrequired ones.

## Apply the prediction at a surviving family

Assume along a subsequence the deficit of the pivotal event is $`o((P/k)F)`$. Choose $`A\ge1`$ with $`A=o(F)`$ and starting deficit $`o(AP/k)`$. [Fix patterns of excess density](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/entropy.md#step-1-fix-patterns-of-excess-density) until the uniform law $Q$ on the surviving family satisfies

```math
Q[x_S=y]\le 2^{-|S|}\exp(A |S|/k)
```

for every set of remaining bits and pattern. These fixes remove $`o(P)`$ labels, since each fixed bit spends more than $`A/k`$ of deficit on average. Let $m$ be the remaining dimension. It is asymptotic to $P$, every surviving word has at least $`m/16`$ pivotal present bits, and the remaining deficit is still $`o((m/k)F)`$. Retain the original lists and covers, even though supports can shrink. In (13) use the actual restricted supports. They can only lose overlaps.

Choose $`L=\exp(c F)`$ with $`0\lt c\lt\min(\eta/4,1)`$, and $`r=k/L`$. By [the profile bound (6)](deletions.md), applied on this restricted cube, the expected number of pivotal labels breaking positions with $`r_g(X)\le r`$ is $`o(m)`$. Indeed $`\Theta(F)`$ scales have $`100\ln m\le K_j\le L^2`$. Hence in expectation at least $`m/32`$ distinct labels break a required position with $`r_g(X)\gt r`$. For each such label at $X$ select one such $g$ before sampling any noise. Its actual support size exceeds $a$ by (12).

Use $`t=1/(32a)`$ in (13). Write $J$ for the random set of resampled bits. For each selected $g$ with its given label $i$, the chance that $g$ is in at least one of the two original lists at $`D_i(Y)`$ is at least $`7/8`$. Also, with probability $`1-o(1)`$, at least $`tr/2`$ of its present pivots lie in $J$, by the binomial lower tail since $`tr\to\infty`$. Neither event needs independence of the other. The collection containing $g$ in the successful list gives a conjunction which is high at $X$ and has at least that many live pivots, since all its members are required.

## Reverse the experiment

Draw $i$ uniformly from the remaining labels. Under $`X\sim Q`$ the test just described succeeds with probability at least $`1/64`$ eventually. We bound it by testing all the collections for both positions in $`D_i(Y)`$. Use the following event for each position $h$ and collection in its cover.

1. $`h\in D_i(Y)`$.
2. At $X$ the collection's conjunction is high with at least $`tr/2`$ pivotal present bits from $J$.

For fixed $i$, mask $J$ and fresh random bits, each event depends on at most $`(1+u)k`$ bits of $X$. Thus we can bound the expected **sum of these indicators** by $`\exp((1+u)A)`$ times its expectation when $X$ is fair. No conditioning on a successful choice is used in this comparison.

For fair $X$, $Y$ is fair and independent of $J$. Given $Y,J$, the bits of $X$ outside $J$ are known and those inside are independent fair bits. Only two covers, each with at most $B$ collections, need testing. For a fixed one of their conjunctions, let $s$ be the size of its union of inputs intersected with $J$. Under this conditional fair law, the expected number of present pivots on high words, counting zero on low words, is at most $`\sqrt s`$. Indeed it is half the total influence of one increasing Boolean function on $s$ bits. This is its covariance with the sum of independent signs, at most $`\sqrt s`$ by Cauchy. For fixed $Y$, averaging over $J$ gives at most $`\sqrt{tuk}`$ since the collections are specified by $i,Y$. By Markov and the two covers the claimed success probability satisfies

```math
\frac1{64}
\le \exp((1+u)A)\, 2B\,\frac{2\sqrt{tuk}}{tr}
=4\sqrt{32u}\, \exp((1+u)A)\, B L \sqrt{a/k}.
```

The logarithm of the right side is at most $`O_u(1)+o(F)+(c-\eta/2)F`$, a contradiction. This proves the claim.


## Two stages of sorting

On [the disjoint sorted example](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/checks.md#disjoint-sorted-blocks) use $`a=1`$, $`u=B=1`$ since all large overlaps lie in one block. The proof gives the sharp order there, including every choice of ranks. On the row and column example the same parameters work, since a row and a column have intersection of size one.

The cover condition is not automatic. For odd $`b\to\infty`$ take $`b+1`$ disjoint blocks of size $b$, so $`P=b(b+1)`$ and put $`k=2b`$. Sort each block into all its positive ranks. Partition the edges between blocks into $b$ perfect matchings. In round $`t=1,\ldots,b`$, on each matched pair compare their two rank-$t$ wires, emitting AND and OR. Duplicate the resulting vector. Each rank wire participates once, so weight is exactly doubled. Both outputs use exactly the two blocks. There are at most $`2(b+1)b^2+P`$ binary gates with free wiring. The matchings are explicit. Name one vertex separately and index the others modulo $b$. In round $t$ pair the separate vertex with $`t-1`$ and pair the two vertices at each opposite nonzero offset from $`t-1`$. Each pair of ordinary vertices has a unique midpoint since $b$ is odd.

Write $`d=(b+1)/2`$. Require one copy of each OR in the $`\lfloor\sqrt b\rfloor`$ rounds ending at $d$. Each requirement is necessary. To fail only that requirement in round $t$, give its endpoints count $`t-1`$ and fill every other block. For $`a\lt b`$ the neighbors of any output include the required ORs touching one of its blocks. Their second blocks are distinct, forcing $`B\ge\lfloor\sqrt b\rfloor/(2u)`$. This precludes (12) for fixed $u$. For $`a\ge b`$, $`\ln(k/a)\le\ln2`$ already.

Give one endpoint of each round-$d$ pair count $d$ and the other $`d-1`$. All requirements hold. Each one in every count-$d$ block is pivotal, giving $`d^2\ge P/4`$ pivotal labels at positions with $d$ simultaneous pivots. This family alone has probability at least $`(b+1)^{-(b+1)}`$ by the binomial modes. In the other direction any pivotal label must be in a block with count equal to the rank of a required OR whose other block lies below that rank. There can be many such ranks. Use instead [the block-length argument (12)](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#short-certificates-in-blocks) with these $`b+1`$ equal blocks. A zero certificate for every OR meets just two blocks. Conditional on a pivotal word, the expected number of pivotal last ones is at least $`P/(8b)`$. With probability at least half for each, its block is exposed last in its certificate, predicting its length exactly. Hence with probability bounded away from zero there are $`\Omega(b)`$ exact predictions. Each specified prediction costs a factor at most $`2/\sqrt b`$ under the original law, and there are at most $`2^{b+1}`$ sets of predicted steps. This gives deficit $`\Theta((P/k)\ln k)`$ even though (12) fails. Thus the example separates the cover condition from the desired conclusion.

[Overlap.lean](Overlap.lean) proves the flip-pattern comparison and the summation inequality for disjoint events. [overlap.py](overlap.py) uses [the three-bit enumeration](pairs.py) to test all possible outside words and three noise levels per eligible choice. With exact integers it checks 21,888 cases, 1,872 admitting a pair with both overlaps small. It also checks the matchings, irredundancy and counts for seven odd block sizes up to 129. Run `python3 -B overlap.py` in this directory. The probabilistic proof, construction in general size and asymptotic conclusions remain hand arguments.
