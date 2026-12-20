# The cost of answering before the next question is known

TIMING · `i20-timing-online` · 20 December 2026 · starting revision `aa92d4144`

A decoder that learns the questions one at a time has a finite one-letter price. It can lie strictly between the price of an announced list and the price of a single common report. This happens for every fixed depth $`k\ge2`$ under the same input, communication schedule and joint transcript error. In particular two questions can be free together when announced and require linear communication when only the first is known at the first answer.

## Three timing rules

Use the [prior-message model](i20-timing-summary.md#matched-test-and-prices) at `563ad1246`. For finite channels $`A_x(y),B_x(z)`$ take independent coordinates at each fixed state word $`x^n`$. Alice knows the state word, Bob alone gets $`Y^n`$ from the side channel $A$. Alice sends a single classical fixed-slot message $M$ **before any question**. Private randomness and an unlimited shared seed $S$ independent of the experiment are free. There are no subsequent messages. Prices in bits are log message alphabet size and $`\sup_\pi I_\pi(X^n;M\mid Y^n,S)`$ over word priors.

The target draws a single word from $`B^{\otimes n}_{x^n}`$ and answers every event by membership of that word. Test TV of the entire transcript under a question procedure, after averaging the observation and randomness. Take the worst state word and worst procedure. Include arbitrary deterministic binary trees of depth $k$ choosing the next event by previous answers, with repetitions and padding allowed. Independent random procedures are mixtures. They receive no side observation or private decoder randomness.

* **Announced.** The decoder knows the question tree before answering. The leaf is one of at most $`2^k`$ colors. Conversely any such coloring is a list of membership bits.
* **Online.** Only the next event is disclosed, and the answer is irrevocable. The decoder must use the same first response across all continuations.
* **Common report.** Bob must sample a word before the questions and use it for every answer. We price this stronger interface by worst-row TV of the word itself, equivalently unrestricted identifying questions.

The announced and online interfaces have identical tests. Neither requires a latent report valid jointly for counterfactual trees. If only the same depth-$`k`$ transcript test is used for a decoder required to sample a word first, its worst-case error is still its word TV for $`k\ge1`$ by taking the maximizing first event separately for each state.

## Finite characterization

Let $\mathcal E$ be the set of all one-letter events. A policy assigns a bit to each nonempty event prefix of length at most $k$. Write $`t[e]`$ for the response string on prefix $e$ and $`t_z`$ for membership of $z$. Deterministic policies can use event history alone since earlier responses can be recomputed. Sample random policies by drawing a whole private random tape in advance. This representation permits arbitrary finite memory on a finite tree.

Use a stochastic encoder $`P_x(u)`$ on the finite set of maps $u$ from side observations to policies. Take $`U\perp Y\mid X`$. Require

```math
\sum_{y,u}A_x(y)P_x(u)\mathbf1_{\{u(y)[e]=b\}}=\sum_z B_x(z)\mathbf1_{\{t_z[e]=b\}}
\qquad (1)
```

for every $x$, prefix $e$ and answer string $b$. Denote by $`H_k`$ the minimum over these kernels of $`\max_\pi I_\pi(X;U\mid Y)`$ for single-letter priors. This notation refers to a price, with entropy written explicitly when needed. A randomized causal decoder given any finite auxiliary can be converted to such a map by sampling its decision table for each hypothetical $y$ from the auxiliary alone. This cannot increase information and preserves each path law. The finite constraints (1) imply equality for adaptive tests, since each leaf has the probability of a particular response string along its prescribed path. At positive tolerance constrain TV of each tree directly, and write $`H_k(\varepsilon)`$ for the analogous minimum.

**Theorem.** The minimum receiver information for exact online answers is $`nH_k`$. At error $\varepsilon$ the receiver and wire prices are both at least $`nH_k(\varepsilon)`$. The limiting optimal wire rate for vanishing error is $`H_k`$. For any two finite experiments used independently on arbitrary state pairs, the one-letter online price for their product equals the sum of the two prices at the same depth.

In particular $`R_{\min(2^k,K)}\le H_k\le R_K`$ for $`K=|\mathcal Z|`$ and the [announced-list rates](i20-timing-summary.md#one-finite-optimization-per-batch-size). Equality holds throughout for $`2^k\ge K`$ since one list identifies the letter. With only one question the first two prices agree. For differing rates, strict gaps persist at sufficiently small fixed error by continuity at zero and the vanishing-error upper bounds.

### Proof by causal substitution

The constraints for fixed tree TV are convex and compact, the conditional information convex in the encoder and concave in the prior. Minimax exchanges the order, and $`H_k(\varepsilon)\to H_k`$ by compactness. For an independent identical prior on all letters, as in [the batch converse](i20-timing-summary.md#proof-of-the-batch-theorem),

```math
I(X^n;M\mid Y^n,S)\ge\sum_i I(X_i;M,S,Y_{-i}\mid Y_i).
```

At any single site lift incoming questions to cylinder events on the word. The auxiliary $`(M,S,Y_{-i})`$ is independent of $`Y_i`$ given $`X_i`$. Averaging the other letters preserves each tree's worst-row bound. The same auxiliary and causal decoder must serve all continuations. This proves the lower bound. For a product of two different experiments use the two maximizing priors independently.

For the other direction take an exact optimum and let $`C_x`$ be the law of the actual policy $`u(Y)`$. Supplying such a policy can replace a target report in **any deterministic causal response** that uses that report. Indeed, let $`f_z(e)`$ be the next bit of such a rule after receiving prefix $e$, including its current question. The original questions here can be from any finite alphabet. When prefix $e$ arrives, submit to the supplied policy the event

```math
T_e=\{z:f_z(e)=1\}.
```

Use the returned bit immediately. Along any fixed question sequence the translated sequence is fixed and has exactly the same length. Membership of $z$ in the successive events produces the original responses. Equation (1) therefore gives the right probability of every answer string. The translations on a prefix agree across continuations. Each adaptive leaf follows as before. Random rules follow by fixing the tape.

Start from word membership and replace the first report letter in this manner, freezing the remaining arguments. The resulting deterministic rule takes the first policy and the remaining letters as arguments. Freeze the policy when replacing the next letter, then continue. These are substitutions in the **description** of the rule. The final procedure uses only the policy word and the actual incoming questions. Independence gives the desired law at each state word through every substitution. No hypothetical letter is supplied at run time.

Sampling and sending the independent auxiliaries gives exact receiver price at most $`nH_k`$ by subadditivity of conditional entropy and the product encoder. The same reasoning gives the upper bound for distinct product factors. For wire rate use [COINS, equation (1)](i20-coins-conversion.md#exact-rate-with-sufficient-shared-seed) at `e42652db9` with common target $C$ and observation $A$. The encoder above realizes this policy channel by evaluation, so the required wire rate is at most $`H_k`$. Marginal word TV suffices since running an adaptive question procedure on the policy word is a postprocessing. This proves the theorem.

## A compatibility test with no message

The price $`H_k`$ vanishes exactly when Bob alone can answer. A zero-information encoder for a full-support prior can be sampled from the observation alone, and the reverse implication uses an independent table of private coins. This yields a small geometric test of the extra timing requirement.

For a subset $T$ of report letters let

```math
P(T)=\{w\ge0:A w=B\mathbf1_T\},\qquad
C_0(T)=P(T),\qquad
C_j(T)=\bigcap_{V\subseteq T}\big(C_{j-1}(V)+C_{j-1}(T\setminus V)\big).
\qquad (2)
```

Here plus denotes Minkowski sum in observation coordinates. Remove unused observation columns. Then $`H_k=0`$ exactly when the all-ones vector belongs to $`C_k(\mathcal Z)`$. Indeed $w(y)$ is the probability under observation $y$ of reaching a given history whose surviving report set is $T$. For every possible next question its yes and no children must sum to **the same** $w$. Conversely divide each chosen child vector by its parent coordinatewise to obtain transition probabilities, assigning arbitrary transitions at zero mass. Induction gives exactly the path identities. This also applies to subtrees whose parent mass vector is prescribed.

For an announced list, replace $`C_j(T)`$ in the test by

```math
D_j(T)=\bigcap_{\mathcal P}\ \sum_{V\in\mathcal P} P(V),
```

where partitions of $T$ have at most $`2^j`$ cells. Use zero for the empty sum. This just allocates observation mass after learning the entire coloring.

**One kernel direction cannot separate zero costs.** If $`\dim\ker A\le1`$, announced feasibility implies online feasibility for the same depth. Assume $`k\ge1`$, so every singleton fiber $`P(\{z\})`$ is nonempty by binary tests. Every sum associated to a partition of $T$ contains the common nonempty sum of singleton fibers of $T$. All such sums are compact intervals or points on the same affine fiber, since nonnegative coordinates are bounded by the positive entries in their columns. Choose origins additive in $T$ by choosing one element from each singleton fiber. For intervals with nonempty intersections within each family,

```math
\left(\bigcap_i I_i\right)+\left(\bigcap_j J_j\right)
=\bigcap_{i,j}(I_i+J_j)
```

by comparing left and right endpoints. Thus in (2) the intersections distribute over child sums. Every partition of size at most $`2^j`$ can be divided into two subpartitions of size at most $`2^{j-1}`$, and conversely. Induction gives $`C_j(T)=D_j(T)`$. This claim concerns zero-cost feasibility of the original experiment, without a restriction on the nullity of augmented experiments.

## Two incompatible continuations

Fix $`k\ge2`$ and $`L=2^k`$. Take $L$ report letters indexed by binary strings of length $k$ and a distinguished letter $\star$. Take shared observation symbols $`a_1,\ldots,a_k`$ and one additional private observation unique to each state. The table below specifies row masses in integer units. Divide by the indicated total. All unspecified mass on the observation side goes to the row's private observation.

| State | Total | Shared observation masses | Target masses |
| --- | --- | --- | --- |
| Global | $`N=k-1+L`$ | One on every $`a_i`$ | $`k-1`$ on $\star$, one on each string |
| $`(i,b)`$ for a position and a bit | $`D=1+L/2`$ | One on $`a_i`$ | One on $\star$ and on every string whose bit $i$ is $b$ |

Every coloring with at most $L$ colors merges two letters. If a string merges with $\star$, send all shared observations to that color. The global color has capacity at least $k$ and each other row has capacity at least one. Otherwise select two merged strings and a position $i$ at which they differ. Assign $`a_i`$ to the merged color and all other shared observations to the color of $\star$. Both rows $`(i,0),(i,1)`$ have capacity there, and the global row fits. In each row use its private observation to supply the nonnegative residual masses. Thus the price of an announced list of length $k$ is zero.

Now ask first whether the letter is $\star$. Write $`t_i`$ for the probability of yes at $`a_i`$. In continuation $i$ ask whether the letter is a string with bit $i$ equal to one. For state $`(i,0)`$ the transcript no then yes is impossible, and for $`(i,1)`$ no then no is impossible. At worst-row transcript error $\varepsilon$ these two constraints give $`1-t_i\le2D\varepsilon`$. The global row gives $`\sum_i t_i\le k-1+N\varepsilon`$. Consequently every silent online decoder has error at least

```math
\gamma=\frac1{N+2kD}.
\qquad (3)
```

Only the second question varies. No adaptive branching is needed. The private columns make the row rank full and the nullity $k$. In particular nullity two suffices at depth two, sharp for the preceding no-message implication.

For an explicit cost, use the uniform state prior in the one-letter problem. Replace an online encoder by sampling its auxiliary from its posterior given only $Y$. This makes a silent procedure. Some row and question procedure then have error at least $\gamma$. By contraction, the row TV between the two joint observation-auxiliary laws is at least $`(\gamma-\varepsilon)_+`$. Pinsker's inequality in bits and averaging the row relative entropies yield

```math
H_k(\varepsilon)\ge\frac{2(\gamma-\varepsilon)_+^2}{(2k+1)\ln2}.
```

Thus (3) gives a linear lower bound on both prices for products, even at small fixed positive error.

## A further cost to require one report

Keep $`L=2^k`$ and take $`L+1`$ states and report letters. The target is uniform off the state. The sensor reveals the state except for a blank of probability $`1/L`$. In $`P(T)`$ the blank mass $v$ determines every reveal mass by

```math
w_x=(|T|-\mathbf1_{\{x\in T\}}-v)/(L-1).
```

Hence $`0\le v\le (|T|-1)_+`$ for nonempty $T$, also valid for the empty set. Under (2) the permitted interval at remaining depth $j$ is

```math
0\le v\le (|T|-2^j)_+ .
```

Indeed the two intervals add, and minimizing their summed upper endpoints over splits balances the sizes up to one. At the root of depth $k$ the upper endpoint is one, so the all-ones vector works. But a common report at a blank cannot avoid every state. Its price is exactly $`L^{-1}\log_2((L+1)/L)`$ per letter, by the uniform-prior exclusion bound on blanks and the auxiliary uniform off the state. This family already has nullity one.

Take the independent product of this experiment with the previous one at the same depth. Announced, online and common prices add separately by [the batch transfer](i20-timing-summary.md#proof-of-the-batch-theorem), causal substitution and [COINS composition](i20-coins-conversion.md#exact-rate-with-sufficient-shared-seed). Thus on **one fixed experiment** the announced rate is zero, the online rate is positive and the common rate is strictly larger. Multiplying by an independent noiseless binary target with no side information adds one bit to all three if positive rates are desired. No claim that the joint transcript alone identifies a common report is needed.


## Checks and scope

The [Lean proof](i20-timing-online.lean) verifies deterministic causal substitution on arbitrary finite paths, including preservation of length and answer probabilities after translating the entire policy. It also verifies the scalar obstruction in (3) from the two mass inequalities. At trust zero both declarations report only propext, Classical.choice and Quot.sound.

The [exact Python tests](i20-timing-online.py) enumerate all 51 partitions for depth two and all 21,146 for depth three, ignoring color renamings, checking every row's remaining capacity. For the five-letter exclusion example they verify 20,480 leaf probabilities using all ordered event pairs and state letters, with the first split fixed before each second event. They check the blank capacity recurrence through depth nine.

```sh
p="$PWD/metrics/information-dec20/i20-timing-online"
python3.13 -B "$p.py"
(cd ~/Workspace/math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The information, minimax and geometry arguments are mathematical derivations. Independent replication and priority are open. The first-order claims use vanishing error or exact receiver information. Reopen the fixed-error wire question if a converse can charge a protocol's failures on different question paths without assuming one common output law.
