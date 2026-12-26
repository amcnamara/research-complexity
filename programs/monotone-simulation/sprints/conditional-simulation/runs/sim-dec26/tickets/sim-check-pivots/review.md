# CHECK · Tail of the number of pivotal ones

**Confirmed** for [entropy.md (1)–(2) and its proof](https://github.com/amcnamara/research-complexity/blob/f9795736e442d2361ec0815ded7a59bc8586b841/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/entropy.md) at `f9795736e442d2361ec0815ded7a59bc8586b841`. I checked the six pinned hashes against `git show`. This verdict concerns only the probability for one fixed conjunction. It excludes downstream applications and subsequent extensions.

Let $F$ be a finite vector of increasing Boolean functions on $P$ independent fair bits. Each output depends on at most $k$ essential inputs. Suppose $`|F(x)|=c+2|x|`$ on the whole cube, counting repeated outputs separately. Fix the required coordinates before sampling. Write $`\mathcal B`$ for the set where all requirements hold and at least $`P/8`$ distinct present bits each destroy the conjunction upon deletion. For $`P=\Theta(k^2)`$ and sufficiently large $k$, the asserted strict bound is

```math
\Pr(\mathcal B)\lt \exp\left(-\frac{P\ln\ln k}{4096k}\right).
```

The onset can be chosen using only the comparison constants for $P$ and $`k^2`$. No description cost, depth, bound on occurrences of an input or independence between outputs enters the proof. Empty requirements, a required constant zero and any other case with $`\mathcal B=\varnothing`$ give probability zero.

**Prior exposure and first test.** I had reviewed earlier tickets through `sim-check-forest`, including work on restrictions, influence and signed reads. I may have seen related leads. I had not deliberately checked this precise estimate before freezing. My first challenge was to synchronize tight block thresholds using shared inputs, while retaining the exact slope by completing the ranks. I also checked the proof with a discrete change of biases and a count of surviving completions independent of its entropy split.

## Testing synchronization

Take $q$ a power of two, $`q\ge2`$. Use $q$ control bits. Start a balanced binary tree with the first control. At each fork compare the incoming bit with a fresh control, passing AND left and OR right. Each fork preserves total weight. Give each of the $q$ leaves $q$ private fair bits. Sort its incoming bit together with its private bits into the list of all positive thresholds. Duplicate the entire output vector. This combines the [shared control example](https://github.com/amcnamara/research-complexity/blob/c11ff179b38c3dd26ada876ec3b4a55d621e2e85/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-local/force.md#incidence-and-certification-are-different-counts) with repeated sorted blocks.

Here $`P=q(q+1)`$ and $`k=q+1+\log_2 q`$. The root is essential to **every** output. Set the path controls to the neutral values for their operations and choose the private weight one below the desired threshold. Yet every insertion changes exactly two output positions. Even at a fixed word several different present controls may route their deletions to the same leaf.

Require rank $`h=q/2+1`$ at every leaf. Let $`a_0,a_1`$ be the acceptance probabilities at a leaf given its incoming bit. Binomial symmetry gives $`a_0+a_1=1`$. When the control word has weight $j$, exactly $j$ leaves receive one. Thus the probability of acceptance is

```math
2^{-q}\sum_{j=0}^q\binom qj a_1^j a_0^{q-j}=2^{-q}.
```

This is precisely the relatively large scale I tried to attain with many pivots. But only $q$ controls can be pivotal. All other pivots come from private ones in blocks whose rank is met exactly. Hence at least $`(P/8-q)/q=(q-7)/8`$ blocks must be tight. Conditional on all controls the private counts are independent, and the largest binomial atom is $`O(q^{-1/2})`$. A union bound over at most $`2^q`$ block sets gives $`\exp(-\Omega(q\ln q))`$ for the event in this example. It does not contradict (2). The proof for general vectors cannot assume that any such private blocks exist.

## Restriction and missing outputs

On a restricted cube with $m$ free inputs the offset changes, while the slope remains two. Every insertion therefore changes exactly two output **positions**, by monotonicity. The difference between the two extreme output weights counts every nonconstant position once, so there are exactly $`2m`$. Dropping constant positions is safe on any cube meeting the event. The number $G$ of missing required outputs is nonnegative, decreasing and changes by at most two per input. A present free pivot stays pivotal when other bits are fixed compatibly, since both endpoints of its deletion edge remain in the cube.

Use $U$ for the fair product law on the current cube and $`\mathbb E_p`$ for product expectation at bias $p$. All family probabilities are uniform within the named family. Write $`R=P/k=M/K`$ at each scale. The reference sizes $`M,K`$ need not be integers. Assume $`m\le 2M`$, each free support has size at most $`2K`$ and $`K\ge1`$. For a nonempty surviving family $`\mathcal A`$ put $`D=\ln(2^m/|\mathcal A|)`$. On fixing $b$ bits to a pattern of family probability $`z\gt0`$, the new deficit is $`D-\ln(2^b z)`$ by counting. Thus (4) is exact. For a parameter $`A\gt0`$, fixing any pattern with $`2^b z\gt\exp(Ab/K)`$ decreases the deficit by more than $`ARb/M`$. There are only finitely many bits to fix.

Repeat until no such pattern remains. At termination each nonnegative function of at most $`2K`$ bits has family expectation at most $`\exp(2A)`$ times its fair expectation. This follows separately for each function by summing the pattern bounds. For any required output $h$ and bit $i$ use $`d_{hi}=h(x_{i\gets1})-h(x_{i\gets0})`$. Each such derivative is a zero-one function of at most $`2K`$ bits, and $`\sum_h d_{hi}\le2`$ pointwise. Every pivotal bit contributes at least one to the double sum. The cumulative estimate below leaves at least $`M/16`$ free pivots per word after the fixes. With $`I(p)=\sum_{h,i}\mathbb E_p d_{hi}`$, this proves (5),

```math
I(1/2)\ge e^{-2A}M/16,\qquad 0\le I(p)\le 2m\le4M.
```

## Two checks of the mean loss

For $`0\le t\le1/(4\sqrt K)`$, write $`p_\pm=1/2\pm t`$. For every specified derivative pattern of length $`b\le2K`$, the product of its two probabilities is its squared fair probability times $`(1-4t^2)^b\ge1-4bt^2\ge1/2`$. Sum over the patterns on which each derivative equals one, keeping the output and bit tags. Cauchy–Schwarz gives the pin's $`I(1/2)^2\le4I(p_+)I(p_-)`$ with slack. Applying (5) on both sides gives $`I(p_+)\ge 2^{-12}e^{-4A} M`$.

The product expectation is a polynomial affine in each separate bias. Its partial derivative for bias $i$ is the expected difference between the two settings of $i$. On the diagonal this gives $`-\frac{d}{dp}\mathbb E_p G=I(p)`$. Integrate the lower bound on the positive side and drop the nonnegative final mean. This gives (6),

```math
\mathbb E_U G\ge L=\gamma M/\sqrt K,\qquad
\gamma=2^{-14}e^{-4A}.
```

**Discrete check.** Take $`t=1/(4\sqrt K)`$ and order the free bits arbitrarily. Let $`J_i^\pm`$ be the expected sum of the required derivatives for bit $i$ with just earlier bits at bias $`p_\pm`$ and later bits fair. Let $`J_i^0`$ be the fair value. The opposite sum at each step is bounded by two even though its law varies with $i$.

For the probability $`w_0`$ of any tagged pattern and its mixed counterparts $`w_\pm`$, the same product calculation now counts just the earlier specified positions. Hence $`w_0^2\le4w_+w_-`$. For $`a=e^{-2A}/128`$, the square $`(w_+-a^2 w_-)^2\ge0`$ gives $`a w_0\le w_++a^2 w_-`$. Inserting one positive bias at a time lowers the expected loss by exactly $`t J_i^+`$. Telescoping gives

```math
\mathbb E_U G
\ge t\sum_i J_i^+
\ge t\left(a e^{-2A} M/16-4Ma^2\right)
=t e^{-4A}M/4096=L .
```

[Hybrid.lean](Hybrid.lean) checks the mixed pattern calculation and the sum from the fair bound, opposite caps, insertion identities and nonnegative endpoint.

## Paying for the exposed bits

In (3) a two-Lipschitz observable on $l$ fair bits has successive martingale increments of the form $`\pm a`$ with $`|a|\le1`$ given the past. Indeed the two sibling means differ by at most two by pairing completions. The centered exponential moment is at most $`e^{lt^2/2}`$ by $`\cosh z\le e^{z^2/2}`$ and conditioning. Jensen under any law $Q$ applied to the exponential divided by the likelihood ratio, on the support of $Q$, gives the one-sided mean difference at most $`D(Q\Vert U)/t+lt/2`$. Optimize over $`t\gt0`$ and repeat for the negative observable. This proves $`\sqrt{2lD(Q\Vert U)}`$ as claimed, with zero cases by constancy or a limit.

Now use $p$ for the retention probability. Set $`Z=BR`$, $`H=\gamma^2 R`$, $`p=\gamma^2/(64B)`$ with $`B,R\ge1`$. Thus $`L^2=MH`$ and $`64pZ=H`$. Assume $`D\le Z`$ and keep $`l\le2pM`$ live bits. After discarding at most half the family the deficit is $`D'\le D+\ln2\le2Z`$. This discard may destroy the earlier pattern bounds. It leaves the fair-cube mean of $G$ unchanged.

Write $Q$ for the uniform law on the retained family. Let $Y$ be the exposed pattern, $`D_Y`$ the relative entropy of its retained marginal from fair, and $`D_y`$ the conditional deficit on live bits. Averaging the exact count (4) yields $`D'=D_Y+\mathbb E_{Q_Y}D_y`$. Write $`g(y)`$ for the mean loss with **fair** live bits. Every retained completion has zero loss. Hence $`g(y)\le\sqrt{2lD_y}`$ for each occurring pattern. Pairing completions again makes $g$ two-Lipschitz. Applying (3) on the exposed coordinates and averaging the live bound gives (7),

```math
L\le 2\sqrt{M D_Y}+2\sqrt{p M D'}.
```

Here $`pD'\le H/32`$, so the second term is at most $`L/\sqrt 8\le L/2`$. Thus $`D_Y\ge H/16`$. Some occurring pattern leaves deficit at most $`D'-H/16\le D-H/32`$ once $`\ln2\le H/32`$. This is a net decrease even when the discard is necessary.

### Independent count of completions

Let $`\rho=e^{-D}\ge e^{-Z}`$ be the density **before** the discard. Write $`f(y)`$ for the fraction of all live completions retained at $y$, zero when there are none. Its mean under the fair exposed law is at least $`\rho/2`$.

The same exponential moment gives lower-tail probability at most $`e^{-a^2/(2d)}`$ for a drop of $`a\ge0`$ from the mean on at most $d$ fair bits, for any positive real upper bound $d$. Use this first on $g$ and then on the live loss. It gives

```math
\begin{aligned}
\Pr_U(g(Y)\le L/3)&\le e^{-(2L/3)^2/(4M)}=e^{-H/9},\\[0pt]
g(y)\gt L/3\quad&\Longrightarrow\quad
f(y)\le e^{-(L/3)^2/(4pM)}=e^{-16Z/9}.
\end{aligned}
```

If every slice had $`f(y)\le\rho e^{H/32}`$, its overall mean would be at most

```math
\rho e^{H/32-H/9}+e^{-16Z/9}\lt \rho/4+\rho/4 .
```

Indeed $`H\le Z`$, $`\ln2\le H/32`$ and $`1/9-1/32\gt1/16`$. This contradicts the retained mass. A slice therefore pays the required deficit even without using the entropy chain rule. [Slices.lean](Slices.lean) proves the tail on a finite tree with bounded sibling mean gaps, the two displayed tail estimates and the final averaging implication.

## One budget over all restrictions

Suppose the bound fails, so that $`D_0\le BR`$ for the original family. With natural logarithms take

```math
B=\frac{\ln\ln k}{4096},\quad A=64B,\quad
r=\lceil64B/\gamma^2\rceil,\quad
\eta=1/(128r),\quad
M_j=Pp^j,\quad K_j=kp^j .
```

Eventually $`B\ge1`$. Squaring the value of $`\gamma`$ gives $`\gamma^2=2^{-28}(\ln k)^{-1/8}`$. In particular

```math
r\ln(1/p)=O\big((\ln k)^{1/8}(\ln\ln k)^2\big)=o(\ln k).
```

So $`K_j\ge\sqrt k`$ through $`j=r`$. Also $`\eta^2 K_j/\ln P\to\infty`$ uniformly, since $`r^2=O((\ln k)^{1/4}(\ln\ln k)^2)`$. The assumption $`P=\Theta(k^2)`$ gives $`R=\Theta(k)`$ and $`H/32\ge\ln 2`$ eventually.

Before round $j$ require the dimension and maximum support to be at most $`(1+\eta)^j`$ times $`M_j,K_j`$ respectively. The multiplier is at most $`e^{1/128}\lt2`$. Require at least $`u_j M_j`$ pivots per word, beginning with $`u_0=1/8`$. If the density fixes in this round cost $`b_j`$ free bits, use

```math
u_{j+1}=(1-\eta)(u_j-b_j/M_j).
```

Every completed exposure has already paid for its own discard. The current fixes are also paid, before the new exposure, because the deficit just after fixing is nonnegative. Therefore

```math
AR\sum_{i=0}^j b_i/M_i\le D_0\le BR.
```

A surviving word loses at most $`b_j`$ pivots to the fixes. Unrolling the recurrence and using Bernoulli's inequality gives

```math
u_j-b_j/M_j\ge (1-\eta)^j/8-1/64
\ge (1-1/128)/8-1/64\gt1/16 .
```

This establishes the pivot input to (5) before using any gain from the current round.

Independently mark the remaining bits with probability $p$. The marked dimension and marked support counts must meet the next upper bounds. For any such count with mean at most $`\mu_*=(1+\eta)^j K_{j+1}`$ or $`(1+\eta)^j M_{j+1}`$, its upper exponential moment at $`t\gt0`$ is at most $`\exp(\mu_*(e^t-1))`$. Thus the Chernoff bound at $`(1+\eta)\mu_*`$ uses the upper reference mean even for tiny supports. Each failure costs at most $`\alpha=\exp(-\eta^2 K_{j+1}/3)`$ and there are at most $`2P+1`$ tests. Fixing unmarked bits later can only shrink the marked supports.

For one surviving word, the marked pivot count has mean at least $`(u_j-b_j/M_j)M_{j+1}`$. Its lower-tail failure probability at the next required count is at most $`\sigma=\exp(-\eta^2 M_{j+1}/32)`$. The expected number of failed support or dimension tests **plus twice the fraction of failed words** is at most $`(2P+1)\alpha+2\sigma\lt1`$ uniformly in the round. A marking with this sum below one has no failed tests and loses less than half the words. [Marking.lean](Marking.lean) checks this selection from the individual failure bounds. The marking is common to the family. No union bound over words or independence across tests is needed.

Discard failed words before choosing the exposed pattern. The live count is at most $`2pM_j`$, and any compatible pattern preserves all marked pivots of its surviving words. Thus the exposed pattern above both meets the next invariants and lowers the deficit by at least $`H/32`$ net of discard. This completes the induction. After $r$ rounds the deficit would have fallen by at least $`rH/32\ge2BR`$, impossible since $`D_0\le BR`$ and $`BR\gt0`$. This excludes equality in (2) as well.

## Replays and verification boundary

From the repository root with a built Mathlib project, run

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-pivots
git show f9795736e442d2361ec0815ded7a59bc8586b841:programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/controls.py | python3 -B -
python3 -B "$dir/stress.py"
sh "$dir/check-lean.sh" ../math
```

The [parent controls](https://github.com/amcnamara/research-complexity/blob/f9795736e442d2361ec0815ded7a59bc8586b841/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/controls.py) reproduced 92 three-bit vectors, 5,888 conjunctions, 14,642 nonempty families and 117,136 splits, plus the block, grid and shared-input tests. The entropy comparisons there use numerical tolerance.

My [independent script](stress.py) counts by conditioning on all $q$ controls. Each present control loses exactly one carry on deletion. For each leaf it records the number of such deletions ending there. A tight leaf contributes that number plus its private ones to the pivot count. The script convolves the private binomial counts at and above threshold. Direct deletion on the full cube agrees for $`q=2,4`$. At $`q=4`$ there are 65,536 accepting words and 61,900 words in the event. At $`q=16`$, 62,080 of the 65,536 control words send at least two deletions to a common leaf.

The script also tests restricted vectors with constants and repeated outputs, including empty and impossible requirements. It checks 720 hybrid steps in three bit orders and 3,555 exposure splits with 79,605 high-mean slices. The tail comparisons use the rational lower bound $`(1-z/16)^{16}\le e^{-z}`$ for the tested $`0\le z\le16`$. These are finite checks of the identities and inequalities. The examples are far below the onset of the asymptotic claim.

The [Lean replay](check-lean.sh) checks the [five pinned declarations](https://github.com/amcnamara/research-complexity/blob/f9795736e442d2361ec0815ded7a59bc8586b841/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/Pivots.lean) and nine independent ones in the three linked files. All 14 axiom reports use only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors. The pinned file checks the two-bias comparison, the existence of a slice that lowers the deficit, telescoping costs and pivot arithmetic. The independent files check discrete mean loss, exposure concentration and counting, and common marking. The correspondence of the finite sums and trees to the Boolean vector, the entropy and differentiation arguments, individual binomial tails, asymptotics and assembly of the full restriction induction remain hand proofs.

## Comparison

[Cerf, Proposition 5.1, v1](https://arxiv.org/pdf/2405.19541v1#page=8) states the Margulis–Russo identity used separately for each increasing coordinate. The expected pivotal count for a single Boolean function in Theorem 1.1 does not yield this exponential tail. [Göös, Pitassi and Watson, journal Lemma 3.5](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/GoosPitassiWatson_2020_journal.pdf#page=7) use a partition restoring density with a deficiency bound. Here one follows a single surviving family, charging fixes at the current support scale and obtaining a further decrease from the loss on fair completions. The comparison concerns hypotheses and method. Priority remains open.

I searched the program and historical indices for pivotal sets, opposite biases, density restoration and bounded differences, and used semantic and academic title searches. Some historical vectors were stale. I checked references and citations under `arXiv:2405.19541`, `10.1080/00029890.2025.2459044`, `arXiv:1703.07666`, `10.1109/FOCS.2017.21` and `10.1137/17M115339X`. The offline graph covered S2AG CS v2 dated 2026-11-10 with citing years from 2020, arXiv 316 updated through 2026-12-25 and Crossref preprint matches through July 2026. It lacked incoming matches for Cerf, references for the lifting conference record and a resolved lifting journal record. The linked primary texts govern the comparison.
