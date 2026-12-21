# Planning for rewards supplied after noisy short experiments

RANK · `j20-rank-late-planning` · 21 December 2026 UTC · start `312e3a587`. Hand proof with partial Lean and exact finite controls. Independent review and priority open.

## Operation and guarantee

Use the [controlled learning model](j20-rank-controlled-reconstruction.md) `312e3a587`. Actions precede observations, with fixed alphabet sizes $`p,q`$. The unknown nonnegative action-observation series $P$ has empty weight one and satisfies $`\sum_y P(u(a,y))=P(u)`$ for each prefix $u$ and action $a$. The ordinary rank of its **one infinite Hankel table** $`(P(uv))_{u,v}`$ is bounded by a fixed $r$. No realization, numerical conditioning or latent reward function is supplied.

Fix a deployment horizon $`n\ge1`$ and $`0\lt\varepsilon\lt1`$. Train once on independent length-$`2r-1`$ records with open-loop actions and known independent uniform observation replacement at rate $`1/100`$. After training, supply an arbitrary deterministic automaton with $s$ states, an initial state, transition $`D(c,a,y)`$ and terminal rational values $`R(c)\in[0,1]`$. A policy sees clean observations and can use its own actions. Only the final automaton value is scored. On **one** training success event of probability at least $`2/3`$, for **every** such later reward the planner outputs a deterministic controller $`\widehat\pi`$ with
```math
 \begin{aligned}
 \sup_\pi V_P(\pi)-V_P(\widehat\pi)&\le\varepsilon,\\[0pt]
 \text{training records}&=O_{r,p,q}(n^{4r-2}/\varepsilon^2),\\[0pt]
 \text{controller labels per time}&=O_r\left(s(n/\varepsilon)^{(r-1)/2}\right).
 \end{aligned}
 \qquad (1)
```
Here $`V_P`$ is expected terminal reward. The supremum allows full history and randomization. The training event supports even adaptive choices of later rewards. Each use concerns one run with a fresh start. A stored clock multiplies the label count by at most $`n+1`$. No additional register carries the reward state. Bit work is polynomial in $`n,1/\varepsilon`$ and the explicit reward description at fixed $`r,p,q`$. Only planning is repeated for a new reward.

The point is to retain the **small signed representation** found before producing the stochastic simulator. Planning on the larger hidden space of the simulator could make the exponent of the running time depend on $n$. Here even a signed representation with zero or negative prefix masses is usable.

## Information retained after training

For a deterministic policy tree $`\pi`$ and observation string $w$ write $`\pi[w]`$ for the induced word of action-observation pairs. Save the selected tuple from [`312e3a587` (4) and its fitting step](j20-rank-controlled-reconstruction.md#fitting-from-short-restarts), before stochastic conversion. It has rational column $x$, row $f$ and matrices $`A_{a,y}`$ of dimension at most $r$, with common denominator $B$ polynomial in $`n,1/\varepsilon`$ and entries of modulus at most one. The signed weight $`M(u)=fA_u x`$ uses products acting first on the right. On the stated event
```math
 E=\max_\pi \sum_{|w|=n}|P(\pi[w])-M(\pi[w])|\le\varepsilon/8 .
 \qquad (2)
```
This is the stronger intermediate assertion in that proof. The sign and leaf masses need no additional validation. The endpoint screen used in training is [`ef22f2c56` (1)](j20-synth-policy-screen.md). Storage for the tuple is $`O_{r,p,q}(\log(2n/\varepsilon))`$ bits with dyadic tolerance rounded down within a factor of two.

Write $`V_M(\pi)`$ for the sum of signed path weights times rewards. Then $`|V_P(\pi)-V_M(\pi)|\le E`$ for every tree and later reward simultaneously. The width of the set of signed root values is at most $`1+2E`$. Randomized policies are mixtures of trees by fixing their private randomness.

## A planning bound for arbitrary signed models

We prove a deterministic approximation on every input direction. It does not require (2) until the final error transfer. Use column vectors for policy values so their inner products with a starting column are signed rewards. The exact lists of possible vectors for time $t$ and automaton state $c$ are
```math
 \begin{aligned}
 L_{n,c}&=\{R(c)f^\top\},\\[0pt]
 L_{t,c}&=\bigcup_a
   \left(\sum_y A_{a,y}^\top L_{t+1,D(c,a,y)}\right).
 \end{aligned}
 \qquad (3)
```
The sum takes one vector independently per observation. This follows by choosing the first action and a continuation tree for each outcome and adding the unnormalized contributions. It applies also at a prefix of zero signed mass because $`A_u x`$ may still be nonzero. There is no division by a prefix weight.

For a finite nonempty set $L$ and any direction $z$, let $`h_L(z)=\max_{v\in L}v^\top z`$, and let $`\omega_L(z)=h_L(z)+h_L(-z)`$ be its directional width. Given $`0\lt\delta\lt1`$, we will use subsets $`U\subseteq L`$ satisfying for every $z$
```math
 \omega_U(z)\ge(1-\delta)\omega_L(z),\qquad
 0\le h_L(z)-h_U(z)\le\delta\omega_L(z).
 \qquad (4)
```
The first inequality implies the second because each of the two support losses is nonnegative and their sum is the width loss. This holds also when the whole projected interval is negative, or when it is a singleton. Keeping a direction and its negative as though both were actual policies could violate implementability.

**Rational subset construction.** Form the list of all differences $`v-w`$ of points of $L$, retaining a pair of endpoints for each. On its actual span of dimension $`b\le r`$, its symmetric convex hull $K$ has support $`\omega_L`$. If $`b=0`$, retain a single original vector. Otherwise use a maximum determinant basis of the difference list after selecting independent coordinate rows. Then $K$ contains the coordinate cross-polytope and is contained in the unit cube by column replacement. Apply [the finite support calculation of `e5d5f17d9`](../information-dec20/i20-rank-repair.md#a-finite-support-calculation) with cube radius one. It produces an inner hull containing $`(1-\delta)K`$ with at most
```math
 2b+4b(1+2\sqrt{b/\delta})^{b-1}
```
selected actual differences, including their opposites. Here a support query scans the difference list. The calculation starts with the basis and its negatives, tests all vertices of the current polar against $K$, and adds violating maximizers until the inclusion holds. Its shell packing bound controls the number of additions. All tests use rational arithmetic in the actual span. Keep **both endpoints** of each selected difference, reversing the pair to witness its negative. Their pairwise differences include the selected list, proving (4). This gives $`O_r(\delta^{-(r-1)/2})`$ retained policies, including in rank one.

**Backwards calculation.** Keep the terminal singleton lists unchanged. At each earlier time use (3) with only the retained children, producing a raw list $`B_{t,c}`$. Apply (4) to that list to get $`U_{t,c}`$. When several constructions give the same vector keep one. Every retained vector records an actual action and one retained child index for each observation. In particular
```math
 U_{t,c}\subseteq B_{t,c}\subseteq L_{t,c}.
```
The following loss bound uses the **exact** width, even though that width is never computed.
```math
 0\le h_{L_{t,c}}(z)-h_{U_{t,c}}(z)
 \le (n-t)\delta\,\omega_{L_{t,c}}(z).
 \qquad (5)
```
It holds at the horizon. Otherwise fix a maximizing first action for $`L_{t,c}`$ at $z$. The support of its branch is the sum of exact child supports on $`A_{a,y}z`$. By induction the total loss when restricted to retained children is at most
```math
 (n-t-1)\delta\sum_y\omega_{L_{t+1,D(c,a,y)}}(A_{a,y}z).
```
The sum of widths is exactly the width of the branch for that same action, since the choices for the different observations can be made independently at both endpoints. This branch lies in $`L_{t,c}`$. Taking the best raw action cannot worsen the loss, and (4) costs at most $`\delta\omega_{B_{t,c}}(z)\le\delta\omega_{L_{t,c}}(z)`$. This proves (5). No norm of a long matrix product occurs.

Take $`\delta=\varepsilon/(4n)`$ and maximize the retained root vectors on $x$ at the initial reward state. Follow the stored pointers. By (2) and (5) the regret is at most
```math
 2E+n\delta(1+2E)\le 2(\varepsilon/8)+(\varepsilon/4)(1+\varepsilon/4)
 \le\varepsilon .
```
In particular no reward-dependent union bound or new data is needed. The short records were used only to fit the tuple globally.

**Implementation and accounting.** With at most $`W=O_r(\delta^{-(r-1)/2})`$ vectors per retained list there are at most $`pW^q`$ raw vectors per time and reward state. Enumeration, differences, fixed-order determinant searches and polar vertex tests are polynomial for fixed $`r,p,q`$. Let $J$ be the product of the denominators of all terminal rewards. At time $t$ the common denominator divides $`JB^{n-t+1}`$, and every absolute entry is at most $`(qr)^{n-t}`$ by (3). The bit length of $J$ is at most the sum of the reward bit lengths up to a constant. Basis calculations and polar tests use bounded-order minors of these rational coordinates. Retained endpoints are original vectors, so transient changes of basis introduce no growing denominators in later layers. These bounds apply also when training fails.

At run time a node label includes the automaton state and index of the chosen retained vector. Emit its prescribed action, then on observation $y$ follow its $y$ pointer to the next node. All reward-state updates are compiled into pointers. Distinct paths can merge because the node realizes a fixed policy tree on every signed starting vector. The table has $`O(nsW)`$ nodes, each with one action and $q$ pointers needing $`O_{p,q}(\log(2nsW))`$ bits. Deployment requires only the current node index and lookup workspace of the same bit order. The table is read-only and charged in the description. There is no readback of past history, online belief computation or external reward-state register.

## Two cost controls

**Records needed even for a small reward.** Use two actions and binary observations with the action-independent mixtures from [`d3867940b` (11)–(12)](j20-rank-noisy-learning.md#sharpness-and-statistical-cost). For $`h=2r-1`$ and $`n\ge2h`$ the two mixtures of $r$ iid laws each give identical observations at lengths below $h$. For a scale $t$ satisfying $`hnt\le1/2`$ their clean probabilities of $`0^n`$ differ by at least $`4^{-h}(nt)^h`$. At any fixed observation length at least $h$ their one-record chi-squared divergence after uniform replacement is at most $`C_{r,L}t^{2h}`$, with $L$ the chosen record length.

Set $`t=(8\cdot4^h\varepsilon)^{1/h}/n`$ for sufficiently small $`\varepsilon`$ depending only on $r$. Offer a choice on the first action. One option pays one on the all-zero event and zero otherwise. The other pays a single rational amount within $`\varepsilon`$ of the midpoint of the two probabilities, using the same amount in both cases. A dyadic with $`O(\log(2/\varepsilon))`$ bits suffices. Four states implement this rule, tracking the initial choice and whether any one has occurred. The preferred first actions differ and the gaps are at least $`3\varepsilon`$. An $`\varepsilon`$-optimal policy must choose the better action with probability at least $`2/3`$, so its first-action distribution identifies the alternative. This decision need not be computed efficiently for the lower bound.

The post-training reward provides no information distinguishing the alternatives. The observations are action independent, so all training actions and randomization can be simulated from the raw records and independent coins. As in the parent, training TV must be at least $`1/3`$ for success at least $`2/3`$ under each alternative. The product chi-squared bound then requires $`\Omega_{r,L}(n^{4r-2}/\varepsilon^2)`$ records. Shorter lengths than $h$ fail even with unlimited records. Thus planning itself attains the observation lower bound in this regime.

**Reward-state memory.** Let the environment give iid fair bits regardless of action, of rank one. For $`n=2k`$, $`k\ge1`$, pay one if the last $k$ actions copy the first $k$ observations in order. A deterministic reward automaton uses $`s=O(2^k)`$ states. Store a prefix in the first half. At full length enter a distinct set of suffix states that check the first remaining bit against the action, then drop it, entering a failure state on mismatch. Success and failure states have opposite terminal values. Full history achieves one.

For a controller with $m$ labels at the midpoint, let $`a_{ij}`$ be the probability of label $j$ given first-half string $i$. Let $`b_{ji}`$ be the probability of outputting action string $i$ in the second half starting at label $j$. Fresh observations are independent of the prefix. Hence success is at most
```math
 2^{-k}\sum_{i,j}a_{ij}b_{ji}
 \le 2^{-k}\sum_j\sum_i b_{ji}=m/2^k .
```
This also holds after averaging over any source-independent random tape, by first fixing it. Thus at fixed error below one, $`m=\Omega(s)`$ on this family even with a free clock. The bound concerns labels, corresponding to logarithmic bits. No lower bound matching the power of $`n/\varepsilon`$ in (1) for growing horizon at higher fixed rank is claimed.

## Relation to earlier work

* [Liu et al. v3, Section 7, Algorithm 2 and Theorem 7.2](https://arxiv.org/pdf/2209.14997v3#page=29) give reward-free all-policy model estimation under strong SAIL. Their procedure calls a policy and model optimization over confidence sets. [`312e3a587`](j20-rank-controlled-reconstruction.md#relation-to-controlled-learning) gives the strong SAIL comparison for our global rank condition and a direct learner. The present step optimizes the **retained signed fit** after data collection. It does not implement their exploration oracle.
* [Cassandra, Littman and Zhang, equations (6)–(8)](https://arxiv.org/pdf/1302.1525v1#page=2) use observation cross sums and action unions for partially observed planning. [James, Singh and Littman, Section 4.2, Lemma 1 and equation (11)](https://web.eecs.umich.edu/~baveja/Papers/JamesSinghLittmanPlanningPSRs.pdf#page=4) already use linear policy-tree vectors for predictive state representations. Formula (3) is this established operation with the reward state explicit. [Even-Dar, Kakade and Mansour, Theorem 6.1](https://arxiv.org/pdf/1207.1388v1#page=7) give a discounted planning guarantee from a supplied POMDP by multiplicity automaton rank. We have neither supplied POMDP parameters nor a promise that the fitted matrices describe any valid stochastic model. The automaton size is variable and enters the list count linearly, outside the dimension exponent.
* Condition (4) uses a standard weak directional-width kernel, see [Agarwal and Har-Peled v2, Definition 2.6 and the introduction](https://arxiv.org/pdf/2207.07211v2#page=5). The size exponent is established geometry. The application here combines a rational construction on the span of differences, actual controller witnesses, and summed branch widths in (5). The width is allowed to vanish at particular directions or entire layers. [The signed policy screen](j20-synth-policy-screen.md) uses symmetric sets and maximizes absolute variation. Its sign choices need not be actions available to a reward-maximizing policy.

**Scope.** I had the global fit, earlier symmetric support proofs and the supervisor's planning question at assignment. I first predicted normalization by worst policy variation. The local width argument removes even that quantity from the planning recursion. Searches included multiplicity automata, predictive state planning, approximate pruning, reward-free optimization and directional kernels. The proposed implication is (1) with charged computational costs and the record lower bound. A direct prior theorem under the same training, output and uniformity requirements would change the priority assessment. Independent review and priority remain open.

## Checks

Run `python3.13 -B metrics/information-dec20b/j20-rank-late-planning.py`. [Python](j20-rank-late-planning.py) uses exact arithmetic in rank two with a planar hull shortcut, comparing pointer replay with exhaustive history search. It includes zero signed prefix masses and nonzero hidden coordinates down to $`2^{-192}`$. Of 2,295 distinct raw vectors counted across backups, 524 lie on the retained exact hull vertex lists and 391 survive width pruning. All 600 replay comparisons pass (5), including 82 strict losses. Fifteen exact mixture checks cover the common first-action reward threshold. No full learning grid was run.

[Lean](j20-rank-late-planning.lean) checks the interval endpoint bound, observation-width step, regret transfer and midpoint recall inequality. Lean 4.19.0 with repository Mathlib, `--trust=0 -DwarningAsError=true` and `#print axioms` reports only standard axioms. The full policy recursion, subset construction, bit costs, training premise and statistical reduction are hand arguments.
