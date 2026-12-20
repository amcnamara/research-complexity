# How much of the observation must a payoff test see?

**VALUE · i20-value-tester · 20 December 2026.** Seat 3, starting at `d09fe76ca`. Compare the [clipping obstruction](i20-value-payoff.md) and the [both-informed operational test](i20-value-conversion.md#preserving-the-observation) at `f573e657e`.

Sublinear access can fail even when measured by mutual information and even when every separately chosen event is free. For the noisy ternary product a tester needs linear information to detect a particular fixed shortfall in the communication rate. A sufficient statistic for that experiment uses the tag pattern and the noisy letters, discarding every revealed letter. We also give a finite formula for every deterministic partition. Posterior clipping contributes at most one extra bit of access in this comparison.

## Scoring only the report

Take finite nonempty alphabets with state $x$, observation law $`A_x`$ and target report law $`B_x`$. Both parties see the observation, the sender also knows $x$, and a message with $M$ values plus free independent shared and private randomness produces one reusable report. The error is maximum row TV after averaging observations and randomness. There is no prescribed coupling of report to observation.

Let $`T=\tau(Y)`$ be visible to the payoff test. For prior $`\pi`$ write $P$ for the joint state-observation law. For $`0\le f(x,t,z)\le1`$ set

```math
\begin{aligned}
b_\pi(f)&=\min_{C_x\in\Pi(A_x,B_x)}\sum_{x,y,z}\pi(x)C_x(y,z)f(x,\tau(y),z),\\[0pt]
v_f(y)&=\max_z\mathbb E_P[f(X,\tau(y),z)\mid Y=y],\\[0pt]
\Delta_T(L)&=\max_{\pi,f}\left[b_\pi(f)-\mathbb E_P\min\{1,Lv_f(Y)\}\right].
\end{aligned} \qquad (1)
```

Here $`\Pi`$ denotes all couplings of the two given laws. Ignore null observations. The minimum is essential. For any actual report law with row error at most $`\epsilon`$, maximally couple the report to its target at each state and retain the actual observation. The resulting admissible target coupling changes mean payoff by at most $`\epsilon`$. Dropping the conditional probabilities of individual messages from the nonnegative actual payoff and bounding also by one gives the clipped term with $`L=M`$. The public seed is independent of the state given the observation. Consequently $`\Delta_T(M)\le\epsilon`$.

## Finite comparison and the extra bit

Fix $`L\ge1`$, let $`A_x^T`$ be the summary law and let $R$ be a stochastic observation-to-report matrix. For an observation subset $S$ put

```math
K_{x,S}^R(t,z)=\sum_{y\in S:\tau(y)=t}A_x(y)R_y(z).
```

Use $`C_x^T`$ for an arbitrary coupling of $`A_x^T,B_x`$. All such couplings lift to admissible observation couplings by taking the conditional observation given the summary and state. Define

```math
E_T(S)=\min_{R,C^T}\max_x\left[\sum_{t,z}\left(C_x^T(t,z)-L K_{x,S}^R(t,z)\right)_+-A_x(S^c)\right],\qquad e_T=E_T(\mathcal Y).
```

The dependence on $L$ is implicit. Then

```math
\boxed{\Delta_T(L)=\max_{S\subseteq\mathcal Y} E_T(S),\qquad e_T\le\Delta_T(L)\le\max_S e_{(T,\mathbf1_S)}\le e_Y.} \qquad (2)
```

To prove the equality, choose $S$ for the observations charged the linear amount in (1), paying one elsewhere. For fixed $S$ substitute $`w(x,t,z)=\pi(x)f(x,t,z)`$. The variables $`\pi,w`$ range over a compact polytope with $`0\le w(x,t,z)\le\pi(x)`$. The objective before maximizing is the minimum over $`C^T,R`$ of

```math
\sum_{x,t,z}w(x,t,z)(C_x^T(t,z)-L K_{x,S}^R(t,z))-\sum_x\pi(x)A_x(S^c).
```

Indeed minimizing over $R$ implements the observation-by-observation maximum with its negative sign. Apply finite minimax. Optimizing $w$ takes positive parts and the prior then selects the largest row. This proves the equality.

The first inequality uses $`S=\mathcal Y`$. For the second take any coupling and rule for the partition refined by the bit $`\mathbf1_S`$, then merge the two cells for each summary. In the positive parts charged against capacities from $S$ alone the mass from outside $S$ adds at most $`A_x(S^c)`$, canceled by the subtraction. The remaining deficit is at most the total refined deficit. Finally merging cells never increases $e$ by subadditivity of positive parts.

Thus for summaries optimized over at most $k$ bits, the best test lies between the largest $e$ with $k$ bits and that with $`k+1`$ bits. At zero access (1) reduces to the [state-report payoff](i20-value-payoff.md#the-test). At full access $`\Delta_Y=e_Y`$.

For clarity $e_T$ is exactly the best marginal TV error obtainable by a joint law of summary and report with summary margin fixed and cells bounded by $`L K_{x,\mathcal Y}^R`$. Indeed trim an exact coupling at its capacities and refill separately within each summary, possible since its total capacity is $L$ times the required mass. Lost report TV is at most the positive deficit. Conversely maximally couple any approximate report row to the target, keeping its summary. The resulting exact coupling has deficit no more than that TV. In particular $`e_Y`$ is the [observation-preserving price test](i20-value-conversion.md#preserving-the-observation). With full access this test recovers the communication threshold using shared proposals and acceptance when both parties know the observation. At finite lengths it is a lower bound on error with $M$ messages, with the earlier rejection construction giving error at most $`e_Y(L)+\exp(-M/L)`$.

**The extra bit can matter.** For fair ternary erasure and a uniform-other target at $`L=6/5`$, the constant summary has $`e_T=0`$. Propose a uniform other on reveals and uniform ternary at blanks. This gives $`5/6`$ times the target on valid cells. Yet taking the validity payoff and uniform prior in (1) gives deficit $`1-(1+4/5)/2=1/10`$. The one-bit reveal indicator has $`e=1/10`$: the same proposal can supply exact validity at reveals and $`4/5`$ at blanks, uniformly on other letters, under the conditional capacities. Equation (2), or the same validity payoff bound summed over each tag, gives the matching lower bound.

## A sufficient statistic for the full test

Ignore identically zero columns. Suppose that within each cell the observation columns of $A$ are pairwise either proportional or disjoint in state support. Then $`e_T=e_Y`$ for every target and $L$. To see this, partition the cell into proportionality classes. Each state seeing this cell can see exactly one class. Within a class the conditional law of the observation is independent of the state. Replace all proposal rows there by their average under that law. This preserves grouped capacities. For each state split its exact summary coupling proportionally among the observations in its unique class. Both the mass and the capacity at each observation now have the same splitting factor, so summed positive deficits are unchanged. This proves the reverse of the general merging inequality.

The same proof allows a distinguished overflow cell of arbitrary columns. Its contribution to full deficit is bounded by its mass even with an arbitrary compatible split. Thus if every state has overflow probability at most $`\alpha`$, then $`e_Y\le e_T+\alpha`$. The error charge has no multiplier $L$.

## An obstruction even with randomized summaries

Use the [noisy ternary example](i20-value-payoff.md#the-ternary-example) from `d09fe76ca`. Each coordinate reveals $x$ with probability one half and otherwise gives a noisy symbol with probability $`4/9`$ on the true letter and $`5/18`$ on each other letter. The target is uniform other. A singleton question is answered yes precisely on a different reveal. Complements, constants and coordinatewise threshold mixtures give every separate word event. Put

```math
d=\tfrac12[H(4/9,5/18,5/18)-1],\qquad \eta=2^{-32},\qquad a=2^{-64}.
```

The both-informed fixed-error rate is $d$. Take $`L\ge2^{n(d-\eta)}`$. We give a bound on (1) for any prior on input words. A summary may now be sampled from any kernel given the observation, independently of everything else conditional on it. In (1) average the payoff in the target minimum using this kernel and clip conditionally on the observation **and** summary. Thus in the clipped expression use

```math
v_t(y)=\max_z\mathbb E_P[f(X,t,z)\mid Y=y].
```

The same lower-bound interpretation holds by adjoining the same summary draw in the TV coupling. Write $`D_{\pi,f}`$ for this payoff difference and $K$ for the number of possible summaries. Then

```math
D_{\pi,f}\le 2^{-an}+\min\left\{K\,2^{-an},\frac{I(Y;T)+1}{an}\right\}. \qquad (3)
```

Information uses bits under this prior, and the full prior and tests may correlate all coordinates. In particular **any sublinear bit budget fails** at rate $`d-\eta`$, where the true error tends to one. Even producing a violation bounded away from zero along a sequence requires linear mutual information under the chosen priors.

### A rare event for each fixed summary value

We spell out the form of the earlier argument needed here. Under $`\Lambda`$, use the chosen input prior and first sample the product target $Z$. Choose independent fair tags, giving $x$ on reveals and sampling from the row indexed by $z$ of the ternary matrix with diagonal $`1/9`$ and off-diagonal $`4/9`$ otherwise. This gives exactly the true observation margin given the input.

For each fixed possible summary value $t$, use $`\lambda=2^{-an}`$ and define

```math
G_t=\{f(X,t,Z)\ge\lambda,\quad Lv_t(Y)\lt1\}.
```

We claim $`\Lambda(G_t)\le\lambda`$, **before** drawing any summary. This is the event step of the [prior proof, equations (4)–(9)](i20-value-payoff.md#a-consequence-of-a-large-violation). For precision, if the probability exceeds $`\lambda`$, conditioning on this event costs at most $`na`$ divergence. For each fixed observation and report, the original posterior mass of states passing this test is at most $`1/(L\lambda)`$ by Markov. These are exactly the two inputs to that proof with its scalar divergence allowance equal to $a$. In particular its equation (6) bounds the reverse conditional divergence per site by $`\eta+2a+\sqrt a\le2^{-30}`$. The conditional Hamming correction in (7) then edits at most a $`2^{-14}`$ fraction in expectation. It restores the observation margin while keeping the selected state-report margin fixed. The event survives since $t$ is held fixed throughout. The score improvement $`\log_2(8/5)/72\gt1/144`$ would be at most $`\eta+2a+\sqrt a+22\cdot2^{-14}\lt1/144`$ by (8)–(9). This proves the claim. No conclusion about the actual conditional law given a summary was needed.

### Charging the choice of summary

Let $J$ adjoin the actual summary draw to $`\Lambda`$, and let $`J_0`$ adjoin an independent draw with its same marginal. Use the event $`G=\{(X,Y,Z)\in G_T\}`$. By the preceding claim $`J_0(G)\le\lambda`$, and a union bound gives $`J(G)\le K\lambda`$. Also,

```math
I_J(Y;T)=D_{\rm KL}(J\Vert J_0)\ge J(G)\log_2(1/\lambda)-1.
```

Indeed project to the event bit and use binary entropy at most one. Null events follow by continuity or absolute continuity. Finally $`\Lambda`$ is admissible for the target minimum, so the target payoff is at most its expectation under $J$. When $`Lv_T(Y)\ge1`$ clipping already pays one, and on all other outcomes outside $G$ the payoff is below $`\lambda`$. Hence $`D_{\pi,f}\le J(G)+\lambda`$, proving (3).

### A linear access upper bound

Retain the pattern of reveals and the noisy letters only. Within each resulting cell the columns have disjoint support since the state determines every omitted reveal. This gives the full finite test. For a smaller asymptotic summary keep the same information when the number of noisy sites is at most $`n/2+n^{2/3}`$, and encode a single overflow symbol otherwise. Chebyshev bounds its probability by $`1/(4n^{1/3})`$ uniformly in the input. The number of bits needed is at most

```math
n+(n/2+n^{2/3})\log_2 3+O(1).
```

The overflow bound proves that this summary recovers the full test up to vanishing additive error at all message sizes. Together with (3) this determines the order of required observation access on this family. The optimal linear coefficient remains open.

## Comparisons and checks

[Bertschinger and Rauh, v1, Proposition 9 and Lemma 10](https://arxiv.org/pdf/1401.3146v1#page=6) identify the binary comparison and its relation to separate randomized decisions. The tests here quantify how much of the observation a payoff must see to certify the cost of a common report. The minimization over compatible couplings in (1) keeps the error criterion unchanged as access varies. This access is for the analyst and is separate from the communication between the two parties.

[Python](i20-value-tester.py) checks 144 erasure refinements, 22,620 noisy input-cell pairs through length four and 288 proportional splittings. [Lean](i20-value-tester.lean) checks the one-cell clipping inequality behind (2) and the final combination of event bounds in (3). Both results list only `propext`, `Classical.choice` and `Quot.sound`. The minimax, observation restoration, binary information inequality and asymptotics are handwritten. This result uses the [parent's Hamming argument](i20-value-payoff.md#two-directions-of-conditional-approximation). No independent verification or literature priority claimed. Use Lean 4.19.0 and a built `MATH_PROJECT` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-tester.py
file="$PWD/metrics/information-dec20/i20-value-tester.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```

Reopen if tests can also use state-dependent probes of the observation or if a sharp rate characterization for partial access becomes necessary. The summary in (3) uses only the observation as input.
