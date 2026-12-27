# Four simultaneous readings on almost every position

**Confirmed under `locality`.** For exact decision in the assigned model, the number of positions read by at most three distinct observations is $`o(N)`$. Consequently the raw pin count is at least $`(4-o(1))N`$ and the observation count is at least $`(4-o(1))L`$.

Take binary logarithms, $`N=2^n`$, $`s=n^2`$, integral $`B=\Theta(n^4\log n)`$ and $`L=N/B`$. Let $Y$ consist of exactly the tables computable on their address by at most $s$ paid gates. Binary AND and OR, unary NOT and constants cost one each. Inputs, output designation and fanout are free. Each of $`Q=O(L)`$ fixed simultaneous observations returns one bit and reads at most $B$ raw positions. Overlaps and Boolean functions are arbitrary. Only this answer vector reaches the free decoder, which must decide membership on every input.

Write $`d_i`$ for the number of distinct observations reading position $i$. The two numerical consequences follow separately from

```math
W\ge\sum_i d_i\ge 4(N-o(N)),\qquad BQ\ge\sum_i d_i.
```

This counts repeated pins in $W$ even if the arity bound is interpreted as counting distinct positions. The result leaves open the cost of implementing a decoder, the sufficiency of four readings and the case of observations selected using earlier answers. It gives no unrestricted ordinary circuit lower bound.

## Review record

I checked only [four.md](https://github.com/amcnamara/research-complexity/blob/3771bb67c95dc30b8830656bb29ec9824d952d97/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-simultaneous/four.md) under `mag-oracle-simultaneous`, as specified in the [post-freeze supervisor report](https://github.com/amcnamara/research-complexity/blob/6f9d68e7a251909620742e07319ae59859a76b1a/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-105444-menu.md#L99). The single pin was `3771bb67c95dc30b8830656bb29ec9824d952d97`. The file matched SHA-256 `bf7c51fb12499b59dfdc6a22450f8b22c6daa5f536826d77acc84f9f152765de`.

The following test and exposure were frozen at 11:00:18 UTC on 2026-12-27.

> Try to save a constant fraction of pins using a three-uniform incidence hypergraph with large girth and nonlinear tests, including OR and exact sparse-pattern predicates. First test which local collisions are actually impossible under a decision decoder. A collision on two cheap tables does not refute exactness. Look for a way to splice many local alternatives around one sparse or otherwise cheap positive base so the resulting common observation class exceeds the entire catalog. Stress arbitrary scattered positions, repeated neighborhoods, unbounded pair codegrees, and dependence on fixed outside values. Check whether an argument forcing parity uses a uniform background that cannot be realized by a positive table. Keep distinct readers separate from pin multiplicity and verify all losses against the stated scale.

> I have checked earlier questions in this run including the deterministic image, query depth and error, ordinary linear and hybrid costs, cuts, affine branches, incidence projections, mixing, rounds and both affine list bounds. I know the sparse positive ball, simultaneous transcript counts, and sensitivity and even-set arguments for two direct readers with an affine record. I saw supervisor summaries concerning a changed weight layer and limited test selection giving three leading raw pins, as well as a reference to a graph comparison and the single-name four-pin construction. I have not seen a proof of this three-reader assertion for arbitrary simultaneous observations with a free decoder.

The distinction between a decision and a reconstruction requirement matters here. At any positive input, a whole class of tables with identical answers must lie in $Y$. Two positives in one class are harmless. The source proves that even one particular small collision can be moved to opposite sides of the decision threshold. My independent test instead builds many simultaneous alternatives at a single positive input. I recorded the approach before opening `four.md`.

Both checks use $`\Lambda=\log |Y|=O(n^2\log n)`$, by describing each gate, at most two input indices per gate and the output. Suppose at least $`\epsilon N`$ positions have degree at most three along a subsequence, with $`\epsilon>0`$ fixed. Collapse repeated pins within an observation for the argument. Pad the selected positions to exactly three readers with constant observations. In each of three rounds batch missing occurrences into groups of at most $B$ using fresh observations. This adds at most $`3\lceil L\rceil`$ observations and does not change equality of answer vectors. Write $`q\le C L`$ for the resulting count with $C$ fixed and $F$ for the padded vector.

## Check of the pinned proof

### Why the restricted sparse collision is fatal

Choose the three omitted address coordinates uniformly. For each nonempty reader support $A$ let $X$ be uniform on $A$. For a fixed omitted triple $I$, the conditional entropy of the omitted bits given the others equals the average logarithm of the fiber size. The fraction with a second address in the same fiber is at most that entropy. In increasing coordinate order each summand conditions on all earlier coordinates and possibly some later ones. Dropping the latter gives the ordinary chain rule upper bound. The selection probability $`3/n`$ per coordinate therefore gives at most $`3\log |A|/n`$ on average. Summing bad incidences costs at most $`3qB\log B/n=o(N)`$. Removing entire eight-address fibers containing any site of degree above $`H_0`$ costs at most $`8CN/H_0`$ addresses. Choose $`H_0`$ large compared with $`C/\epsilon`$.

Keep the larger half for the last omitted bit $v$. For each surviving candidate its three readers avoid all seven siblings. Mark readers independently with probability one half. Requiring the three marks and avoiding all marks on sibling readers costs probability at least $`2^{-3-7H_0}`$ per candidate. Thus a linear-sized set $S$ survives one marking. Every reader meeting $S$ is marked. No sibling of any element of $S$ occurs in any such reader. This last statement rules out conflicting prescriptions even across different readers.

Fix $K$ constant. For a putative equal-answer pair on distinct supports $`a,b\subseteq S`$ of size at most $`Kn`$ each, let $U$ be the union of all reader supports meeting the change $`a\triangle b`$. It has at most $`6KnB`$ sites. On the remaining $`n-3`$ coordinates $x$, the projected ones of $a$ in $U$ define an indicator $D$ agreeing with all of $a$ on $U$. In blocks of $`\lfloor\log n\rfloor`$ bits all point indicators cost $`O(n^2/\log n)`$ by shared prefix conjunctions, including negations. Combining the blocks for $`Kn`$ specified points and taking their union costs $`O_K(n^2/\log n)`$ more. A pattern on $`\lceil\log(|U|+1)\rceil`$ bits unused by those projections of $U$ gives a cylinder $R$ with $`|R|>\Lambda`$ at large $n$.

The threshold crossing in `four.md` is valid with the paid constants. Start below $s$ with output $y$ on $R$ and $D$ elsewhere, where $`y,u,v`$ are the omitted bits. Substitute a single gate expression for all uses of one input in a minimum circuit. One shared gate suffices even if the expression contains that input. To append a conjunction on $R$, substitute $`y\gets y\lor u`$, multiply $u$ by the literals and finally set it to the paid one. The three successive substitutions for a negative literal compose to $`\neg(\neg u\lor x_i)=u\land\neg x_i`$. The function off $R$ stays fixed and $v$ stays unused. Endpoints of these sequences realize $`2^{|R|}`$ different choices on the slice $`y=0`$ of $R$. Some sequence passes above $s$. Minimum size rises by at most one per substitution, so its predecessor at the first crossing has size exactly $s$.

Call that predecessor $f$. After toggling $`a\triangle b`$ it depends on $v$ since the entire nonempty change lies in one half. The opposite restriction still has minimum size $s$. Indeed, dropping an unused input preserves minimum size by restriction with constant propagation and free extension. The restriction is nonconstant, so all constants introduced in restriction can be eliminated, also when constants cost one. A circuit computing the changed table must use $v$ and has a first gate reading it. Under the opposite restriction that gate simplifies to a constant or a wire. A bare output of $v$ is impossible by nonconstancy of the restriction. Thus the changed table costs at least $`s+1`$. On every reader touching a change the two local inputs agree with the corresponding prescriptions of $a$ and $b$, and every other reader sees no change. This contradicts exactness and proves the source's (2).

### Where arbitrary reader functions enter

In the source, a pair of readers is heavy if it shares at least $`\lambda=n`$ sites of $S$. Each reader lies on at most $`2B/\lambda`$ heavy pairs. If a positive fraction of all positions belonged to $S$ and had such a pair, assign each to one. A greedy proper edge coloring of the pair graph with $`O(B/\lambda)`$ colors yields a matching with $`\Omega(L\lambda)`$ assigned positions. Requiring both ends marked and the third reader unmarked retains one eighth in expectation. Each surviving position joins a matched pair to an individual reader. A common triple of singleton answers, with the pair ordered consistently, retains at least another eighth. The resulting bipartite multigraph has $`\Omega(L\lambda)`$ edges on at most $q$ vertices. Parallel edges suffice. Otherwise peeling vertices of degree at most two leaves minimum degree three, and a tree to depth $n$ would exceed $`2^n`$ vertices. On a short even cycle the two alternating sets each put exactly one bit at each participating reader. The singleton labels force the same answers, contradicting (2). Hence removing all sites on heavy pairs leaves $`|T|\ge 2\delta N`$ for some fixed $`\delta\gt0`$.

The alternative at a site is a missed flip on some context of at most $k$ other sites of $T$ in one reader, everything else zero. Take $`a_0\gt 4(C+1)/\delta`$ and integral $`k\ge 6a_0`$. If at least $`\delta N`$ sites lack any such miss, sample those sites at rate $`a_0/B`$ and delete sites touching readers with more than $`k+1`$ samples. Conditional on selection, each of three readers has at most $`a_0`$ other samples in expectation. The union bound on deletions is at most one half. A surviving set of size at least $`\delta a_0 L/2\gt q+\Lambda`$ exists. On its entire cube each reader toggles at every step in each incident direction, hence gives parity plus a constant. The fiber at zero contains more than $`2^\Lambda`$ inputs by rank. Zero is positive. This contradicts decision even though it need not contradict sparse injectivity alone.

Thus at least $`\delta N`$ sites admit a miss. Fix a witnessing reader and context per site. Color the former red and every other reader of the site and its context blue by independent fair choices, retaining sites where this succeeds. All context positions touch the witnessing reader and have degree three. The success probability is at least $`2^{-3-2k}`$. Some coloring gives $`\Omega(N)`$ edges on the blue readers, colored by the corresponding red reader. The local multiplicity per color is below $`\lambda`$ by the pair bound. Edges per vertex grow as $`\Omega(B)=\omega(\lambda n^3)`$.

Take two cycles of lengths at most $`2n`$ through a common vertex with all edge colors distinct, as justified below. Their set $D$ of sites strictly outnumbers the blue vertices they use. Each red reader on the cycles sees just its own site from $D$ and just its own context from the union $P$ of the contexts. The coloring forbids hitting any other selected red reader even through a context. This also gives $`P\cap D=\varnothing`$. On $`P\cup J`$ for $`J\subseteq D`$, all red answers are fixed and only the blue endpoints can vary. This pigeonhole argument allows arbitrary interactions in blue readers. It gives a collision of weight at most $`4(k+1)n`$ on each side, within (2) since $k$ was constant.

### Why two cycles share a vertex

I checked the root dependence of the trace argument in (4)–(5). Peeling below half the original ratio of edges to vertices leaves a nonempty graph of minimum degree $`d=\omega(\lambda n^3)`$. For symmetric normalized adjacency $`M=\sum_c M_c`$ split by color, the square roots of degrees give an eigenvector of eigenvalue one. Cauchy–Schwarz over edge occurrences bounds

```math
\sum_{c,i}(M_c z)_i^2\le \frac{\lambda}{d}
  \sum_j d_j\,\frac{z_j^2}{d_j}.
```

The diagonal masks $`D_c`$ for incidence of color $c$ in a vertex's forbidden list have $`\sum_c D_c^2\preceq 2nI`$. In an eigenbasis of $M$ with eigenvalues $`\mu_i`$, put $`T_r=\sum_i|\mu_i|^r`$. The two factors in the weighted Cauchy–Schwarz estimate of (4) use the bound

```math
\sum_{c,i,j}|(X_c)_{ij}|^2 |\mu_i|^a |\mu_j|^b
\le \sum_{c,i,j}|(X_c)_{ij}|^2
  \frac{a|\mu_i|^r+b|\mu_j|^r}{r}
\le \alpha T_r ,
\qquad r=a+b\gt0,
```

for symmetric $`X_c`$ with $`\sum_c X_c^2\preceq\alpha I`$. Both the row and column bounds follow from the same diagonal bound. If either exponent is zero, take the corresponding power as one. This gives (4) without requiring positive eigenvalues. For $`h=1,2`$, the dimension at most $`2^n`$ and $`T_{2n}\ge1`$ give $`T_{2n-h}\le 2^{h/2}T_{2n}`$ by Hölder.

In the positive weighted walk count with total $`T_{2n}`$, specifying two equal-color steps uses two $`M_c`$ factors, costing a fraction at most $`2\lambda/d`$. To forbid a color at an arbitrary step based on the **root's** list use $`\sum_c\mathrm{tr}(D_c M^a M_c M^b)`$ for $`a+b=2n-1`$. The diagonal factor stays at the root regardless of $a$, so the fraction is at most $`2\sqrt{2n\lambda/d}`$. The union over step pairs and single steps costs $`O(n^2\lambda/d+n\sqrt{n\lambda/d})=o(1)`$. Keep a surviving walk to its first return, then erase internal loops between repeated vertices. The root remains and a length-two cycle uses distinct parallel edges. First give each vertex admitting a short rainbow cycle the list of colors of one such cycle through it, leaving other lists empty. The resulting root necessarily admits a first cycle and the surviving cycle through that root avoids all its colors. This proves precisely the joint guarantee needed above.

## Independent test by combining changes at one positive table

Here is a second proof of the assigned statement. It uses the common setup through padding and the catalog count, but needs neither the exact threshold extension nor the colored walk estimate. It addresses two risks in the frozen test. An arbitrary background might be too expensive to compute, and a change chosen after seeing that background might succeed too seldom on cheap inputs.

### A thin set of active sites

Fix $`\eta=\epsilon/4`$, $`c\ge 32(C+1)/\eta`$, an integer $`J\gt48c`$, $`\kappa=2^{-J-5}`$ and $`r=512`$. Take a sufficiently large integer $d$ depending on these constants, fixed before $n$ tends to infinity. In particular $`d\gt c`$. Let $`\Delta=8d`$.

Apply a random binary affine map on the address to $`\lceil\log B\rceil`$ bits and keep the set $A$ where the output, interpreted as an integer, is below $d$. Independent fair coefficients including the constant terms give pairwise independent retention, since two distinct addresses give independent uniform outputs. The density in expectation is between $`d/(2B)`$ and $`d/B`$. Conditional on keeping a given degree-three candidate, the expected number of other active sites in any incident reader is at most $d$. Disqualify candidates touching a reader with more than $`\Delta`$ active sites. The conditional loss is at most $`3/8`$. Fix $A$ leaving a set $H$ of qualifying candidates of size

```math
m\ge \epsilon N\frac{d}{2B}\left(1-\frac38\right)\ge \eta dL.
```

All sites of $A$ remain active, including disqualified sites and sites of unbounded degree. Only the choices of changes are restricted to $H$. Every reader touching $H$ sees at most $`\Delta`$ active sites.

Let $X$ be uniform on the whole cube on $A$, zero outside. For any fixed $K$ we can also sample a **positive** table $y$ with the following property. On any specified $`u\le Kn`$ active sites its law is a mixture of the uniform law and an exceptional law with exceptional mass at most $`\binom u2/2^j`$, where $`j=\lceil\log(8K^2n^2)\rceil`$. Take $`K\ge 1`$. Use a fresh uniform affine map to $j$ bits and an independent uniformly filled Boolean lookup table on those bits, masking the answer by membership in $A$. On the event of no coincident images at the specified sites the lookup gives independent fair bits. The pair union bound proves the mixture assertion. Consequently any event on those sites has probability at least half its ideal probability, even if exponentially rare. On at most $`\Delta`$ sites its probability is also at most the ideal one plus $`O_d(n^{-2})`$.

To check the price, both maps and the mask comparison use $`O_K(n\log n)`$ paid gates by binary parity and a binary comparison with a constant. A binary parity uses four gates via the OR of the inputs and the negation of their AND, combined by AND. Split the lookup into rows and $P$ columns where $P$ is a power of two between $`(\log n)/2`$ and $`\log n`$. All row and column indicators cost $`O(2^j/P+P+j)`$ by branching on successive literals. Precompute all subset disjunctions of the column indicators with $`O(2^P)`$ gates by adding one column at a time, including a paid zero. Use the indicated disjunction for each row, conjoin with its row indicator and take the union. Including the final mask costs $`O_K(n\log n+n^2/\log n)=o(s)`$. This is a separate circuit for each sampled table, as allowed by the definition of $Y$.

### Readers that almost always detect a flip

Call a site of $H$ weak if at some incident reader the probability of equal answers before and after flipping that site on $X$ is at least $`\kappa`$. For each weak site designate one such reader.

Suppose at least $`m/2`$ sites are not weak. Sample each of these at rate $`c/d`$ and trim sites touching readers with more than $J$ samples. Conditional on sampling a site, the expected other samples in any incident reader are at most $`8c`$. Thus the chance of deletion is at most $`24c/J\lt1/2`$. Fix the remaining set $Z$ with $`|Z|\ge\eta c L/4`$.

At a reader of a given $`i\in Z`$, test the flip of $i$ following **every** subset of flips in $Z$ at this reader. Translating $X$ by any fixed subset preserves uniformity. The probability of any missed test at that reader is at most $`2^J\kappa`$. The union of these tests depends on at most $`\Delta`$ active bits, so at $y$ it costs at most $`2^J\kappa+o(1)`$. Summing over three readers leaves a choice of $y$ with at least half of $Z$ passing all tests. This gives more than $`q+\Lambda`$ passing sites since $`\eta c/8\ge4(C+1)`$ and $`\Lambda=o(L)`$. Throughout the cube of their flips at $y$ every reader is a constant plus the parity of its incident flips. Its joint fiber at $y$ has more than $`|Y|`$ members by rank. This contradicts exactness.

### A cycle working for many backgrounds

We now have at least $`m/2`$ weak sites. Fix any remaining set of at least $`m/4`$ weak sites. Draw $r$ independent trials of the ideal background $X$ on the original $A$. Keep the sites at which the designated reader misses the flip in **every** trial. The expected retained fraction is at least $`\kappa^r`$. Since the fraction is at most one, with probability at least $`\kappa^r/2`$ there remain at least $`\kappa^r m/8\ge \rho dL`$ sites, for $`\rho=\kappa^r\eta/8`$. Dependence between sites in a trial is harmless.

For each such successful tuple make a bipartite multigraph with one site per retained edge, allowing further deletions. Vertices represent disjoint groups of one or two readers. Every incident reader of an edge's site belongs to an endpoint group, except possibly a single private reader which misses that flip on all trials and touches no other retained site. We require at least $`\Omega(d^{1/6})`$ edges per vertex, with the implicit constant independent of $d,n$. There are two cases.

1. At least half the sites contain a reader pair occurring at least $`d^{1/3}`$ times among the retained sites. A maximal matching of such pairs has $`\Omega(L)`$ pairs. Indeed its endpoints meet all such sites and each endpoint sees at most $`8d`$ active sites. Each matched pair accounts for at least $`d^{1/3}`$ sites and a site cannot contain two disjoint pairs. Independently choose each matched pair with probability one half as a group. Keep its sites if the third reader is outside all chosen groups. This retains at least one quarter in expectation. For a suitable choice join each chosen pair to the individual third readers on the other side. There are $`\Omega(Ld^{1/3})`$ edges on at most $q$ vertices. No private reader is needed.

2. Otherwise remove all sites containing such a pair. Group the survivors by their designated reader $w$. At least $`\Omega(L)`$ readers receive at least $`d^{3/4}`$ sites each, since smaller groups total at most $`CLd^{3/4}`$ and the maximum is $`8d`$. At each such $w$, view the two other readers of each site as a pair. This multigraph has maximum degree below $`d^{1/3}`$ by the multiplicity bound with $w$. A greedy matching therefore supplies at least $`d^{5/12}/2`$ disjoint pairs.

   Assign each reader independently to the left or right with probability $`p=d^{-1/6}`$ each, otherwise leave it neutral. The probability that $w$ is neutral with a crossing pair in its matching is at least
   $`(1-2p)(1-\exp(-p^2d^{5/12}))\gt 1/2`$
   for sufficiently large $d$. Let $U$ count eligible readers and $V$ count assigned readers. Then $`\mathbb E U\ge bL`$ for some $`b\gt0`$ independent of $d,n$, and $`\mathbb E V\le 2pCL`$. Taking expectations of $`U-bV/(4pC)`$ gives a coloring with $`U\gt bV/(4pC)`$. Choose one crossing pair for each eligible $w$. Each selected $w$ is private, since it is neutral and used just once. Individual assigned readers form the vertices, giving the desired ratio.

At each vertex label an incident edge by the answers of that group of readers, in a fixed order, on each of the $r$ trial backgrounds after flipping just the edge's site. Independently pick one uniform label from the full bit strings at each vertex. Keep edges matching both endpoint choices. A site uses at most three grouped readers in total, so its retention probability is at least $`2^{-3r}`$. For some choice the ratio of edges to vertices is still at least $`b' d^{1/6}`$ for a constant $`b'\gt0`$ independent of $d,n$. This uses the earlier constants in the order specified, even when $`\kappa^r`$ is very small.

Take $d$ large enough that $`b'd^{1/6}\gt d^{1/8}`$ and $`d^{1/8}-1\ge d^{1/9}`$. Peeling below degree $`d^{1/8}`$ leaves a nonempty graph. It has an even cycle of length at most

```math
\ell=\left\lfloor 24 n/\log d\right\rfloor .
```

Indeed parallel edges suffice. Otherwise a breadth-first tree to depth $`\lfloor\ell/2\rfloor`$ would exceed $`2^n\ge q`$ vertices for large $n$ if no such cycle existed. A collision of tree branches gives a cycle of length at most twice the depth, and bipartiteness precludes edges within a level.

Call the two alternating sets of sites on this cycle $`D_0,D_1`$. On each trial the two modifications flipping $`D_0`$ or $`D_1`$ give identical answer strings. Each endpoint group sees just one flip on either side and the labels agree. A private reader sees at most one flip, which it misses on all trials. No other reader is touched. These observations use the grouping of **all three** listed readers of each site, regardless of which arguments a Boolean function actually uses.

### Fixing the change before choosing the positive input

The graph, labels and cycle may all depend on the whole tuple. An ordered cycle list of sites already determines the comparison between its two alternating sets. Consecutive sites share a reader, giving at most $`3\Delta`$ choices at each step. Over all tuples and all such choices, the number of possible lists is at most

```math
N\ell(3\Delta)^\ell\le 2^{51n},
```

since $`\log(3\Delta)\le 2\log d`$ for large $d$. For a fixed list let $`p_*`$ be the single-trial probability of the comparison. The probability of success on all trials for that list is $`p_*^r`$. A union bound over lists covers at least $`\kappa^r/2`$ of the tuples. Thus **some fixed list** has

```math
p_*\ge \left(2^{-51n}\kappa^r/2\right)^{1/r}\ge 2^{-n/8}
```

for all sufficiently large $n$, since $`51/512\lt1/8`$. Translate $X$ by the fixed set $`D_0`$ to conclude, writing $`D=D_0\cup D_1`$ and $`\oplus`$ for flipping a set, that

```math
\Pr[F(X)=F(X\oplus D)]\ge 2^{-n/8}.
```

Remove all weak sites touching any reader of $D$ from consideration, leaving the distribution of $X$ unchanged. Each iteration removes at most $`3\Delta\ell`$ sites. Repeat while at least $`m/4`$ weak sites remain. This gives $`\Omega_d(L/n)`$ nonempty changes whose sets of incident readers are pairwise disjoint. The changes themselves are also disjoint, since every candidate has three readers.

For each fixed change the equality event depends on at most $`3\Delta\ell`$ active sites. Use the same distribution of positive inputs $y$ for all of them, with $`K=72\Delta`$. The mixture estimate gives expected successes at least a constant times

```math
\frac{L}{n}\,2^{-n/8}=\frac{2^{7n/8}}{nB}\gg\Lambda .
```

No independence across changes is needed. Some positive $y$ admits more than $`\Lambda`$ successful changes. Every union of them preserves its answer vector because each reader sees at most one of the changes. The unions give distinct tables and hence more positive tables than exist. This rules out the entire assumed subsequence and confirms the assigned lower estimates.

For the proposed stress cases, a large OR on active sites can miss almost every flip and a sparse-pattern test can distinguish only exceptional inputs. Such misses enter the weak case without any preassigned helper sites. A parity reader never misses. The argument tests its entire restricted cube in the other case. Arbitrary mixtures are covered by the split at the sites, with no girth or overlap hypothesis.

## Comparison and verification limits

The pinned graph proof credits [Kim, Lee, Liu and Tran, Theorems 1.1 and 1.3 and Section 2](https://arxiv.org/pdf/2211.03291#page=1) for the related method. Their arXiv v1 treats proper edge colorings and includes a prescribed even length. [Lin, Theorem 1.1](https://arxiv.org/pdf/2611.05034#page=2) allows weighted local bounds on edge color lists. Those statements give one rainbow cycle. Here the proof uses two short cycles meeting at a vertex with all colors distinct across both, and the forbidden colors depend on the root. I checked that additional step directly. The independent proof uses ordinary bipartite cycles and repeated trials.

I compared the program and semantic indexes with the academic graph, including the references and citations indexed under arXiv:2211.03291, [the journal DOI](https://doi.org/10.1007/s00493-024-00101-7) and arXiv:2611.05034. Coverage limits include the computer science slice of S2AG dated 2026-11-10, citing years starting in 2020, a July 2026 Crossref to arXiv mapping and arXiv updates through 2026-12-25. The checks above use the arXiv texts. The journal text and full recent citation coverage remain unverified. No priority verdict follows.

[Simultaneous.lean](Simultaneous.lean) verifies two finite counts in the independent argument. `FourReview.frequent` bounds a union of product sets of successful trials. Apply it with the finite cube on $A$ as trial space, possible ordered lists as patterns and the successful tuples as the covered set. Equivalently, if each success set has size at most $h$, at most the number of patterns times $`h^r`$ tuples can be covered. `FourReview.joint` and `FourReview.many_positive` give the final bound $`2^t\le |Y|`$ for $t$ disjoint nonempty successful changes with disjoint incident readers at one accepted input. The latter takes closure of that input's answer class as a hypothesis, supplied here by exact decision. The graph arguments, circuit constructions, probability estimates, asymptotics and pinned proof remain hand proofs.

Replay from the repository root with the checkout's Lean 4.19.0 and adjacent Mathlib build.

```sh
file="$PWD/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-four/Simultaneous.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file")
```

The three axiom reports list only `propext`, `Classical.choice` and `Quot.sound`.

**Next decision.** Retain the necessary four readings under simultaneity. Extending this argument to sites with four readers would require a new way to combine changes when a missed flip still leaves three interacting readers. Neither cycle argument establishes that implication.
