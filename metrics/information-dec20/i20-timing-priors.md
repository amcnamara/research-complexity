# Independent one-letter priors can miss the interactive rate

TIMING · `i20-timing-priors` · 20 December 2026 · starting revision `e8823c9e3`

**A single three-turn description can pass every product prior while its directional budgets fail even with unrestricted interaction.** At a fixed reverse cap, the missing forward charge grows at least linearly with payload length. Each channel is finite and held fixed as word length tends to infinity.

The obstruction is variation of request density across input classes. For a partition into $m$ input-transitive classes, the product test uses the maximum of the class prices at the stated density. The universal test uses the least concave majorant of that maximum. Both statements have at most $`\log_2 m`$ bits per site of forward slack for describing the class. With one transitive class they are exact.

## Two prior tests

Use [the coordinate model](i20-timing-interact.md#result-and-charges) at `14126a207`. Alice has a word $`x^n`$ and Bob a subset represented by $`s^n`$ of weight $`l_n`$ with $`l_n/n\to\rho\in(0,1)`$. A fixed finite channel $B$ specifies independent reports at the requested positions and a dummy elsewhere. Require joint TV at most $`\varepsilon\in(0,1)`$ for every word pair after averaging all randomness. There are no side observations. Allow unlimited independent public randomness, independent private tapes and any finite interactive protocol tree, possibly growing with $n$. Charge all bits on every path, including headers. Let $`f,r`$ denote the forward and reverse asymptotic wire caps in bits per input site, allowing sublinear overhead.

For a one-letter prior on $`(X,S)`$ with $`\Pr(S=1)=\rho`$, a description is an alternating finite transcript $T$ including the public seed. Each sender uses only its own input and the history. Bob produces the report from $S$ and $T$. Its prices are

```math
I(X;T\mid S),\qquad I(S;T\mid X).
\qquad (1)
```

Take the closure in the induced joint input, request and report law and the two prices, allowing increases in the price bounds. The **product test** requires the target and budgets in this closure for every $`P_X\otimes P_S`$. The **joint test** requires this for every joint prior with the given membership mean. Different priors may use different descriptions.

[Yassaee, Gohari and Aref, v2, Theorem 1](https://arxiv.org/pdf/1203.3217v2#page=3) give (1) with unlimited common randomness for a specified iid joint source, fixed number of turns, dummy output at Alice and vanishing TV. The universal problem here allows worst pairs and a fixed positive error. [The interactive converse](i20-synth-envelope.md) at `098090125` and [the compilation and support correction](i20-timing-universal.md) at `d8528aa56` together identify the unrestricted wire region with the joint test. The compilation may use extra messages. The gap below survives **any number of extra messages**. It concerns which priors must be tested before compilation.

If worst receiver information caps $`j_f,j_r`$ per site are also imposed, replace $`f,r`$ throughout the joint test by

```math
\min(f,j_f/(1-\varepsilon)),\qquad \min(r,j_r/(1-\varepsilon)).
```

Each receiver information measures transcript information about the sender's input at fixed receiver input, conditioned on the shared seed and receiver tape, maximized over sender priors and receiver inputs. The overlap flag gives necessity and public abandonment gives sufficiency as in the cited results. Physical traffic is still charged on active paths.

## A growing gap with two classes

Fix an integer $`K\ge 48`$, density $`\rho=1/2`$, and the following channel on disjoint payload alphabets. Use $H$ for binary entropy and base-two logarithms.

| Input class | Payload | Requested report |
|---|---|---|
| Short | $K$ bits | Always the tagged payload |
| Long | $`3K`$ bits | Tagged payload with probability $`1/2`$, tagged blank otherwise |

Set $`h=H(1/3)=\log_2 3-2/3`$. The product test passes at

```math
f_0=3K/4+1,\qquad r_0=1-3h/4 .
\qquad (2)
```

Every universal protocol at $`r\le r_0`$ requires $`f\gt37K/48`$. Thus its forward cost exceeds the product witness price by more than $`K/48-1`$. For example, with $`K=64`$, the product witness uses at most 49 forward bits per input site and the universal requirement exceeds $`49+1/3`$ at reverse cap about 0.311278.

**One description for all products.** Alice gives the class. Bob sends a flag, and Alice gives the payload exactly when flagged. Only requested sites produce reports. The flag probabilities are

| Class | Requested | Unrequested |
|---|---|---|
| Short | $1$ | $`1/2`$ |
| Long | $`1/2`$ | $0$ |

The target rows hold exactly. With any independent input prior, the class costs at most one bit and the conditional payload cost is at most $`3K/4`$ in either class, using flag probabilities $`3/4`$ and $`1/4`$ respectively. Given the input, the flag leaves uncertainty $`3h/4`$ in membership. No other turn adds reverse information. This verifies (2) for all independent priors, including nonuniform payloads.

**A binding joint prior.** Give the short class mass $`3/4`$ and membership probability $`1/3`$, the long class mass $`1/4`$ and membership probability one. Payloads are uniform and independent of membership within class. The overall membership mean is still $`1/2`$.

First take a finite description exact on the support. Drop the nonnegative forward information about class and condition both prices on class. On the long class, data processing through the requested output costs at least $`3K/2`$ forward, contributing $`3K/8`$ overall. On the short class the input and membership have independent posteriors given $T$ by the rectangle property. If a leaf has positive membership posterior, the payload there must be determined by the transcript. Indeed at membership one Bob must output that payload exactly, and his output kernel has no further access to the payload. Call these leaves active and let $d$ denote their total probability conditional on the short class. Their contribution to the short-class forward cost is at least $`Kd`$.

Predict membership one with probability $`2/3`$ on active leaves and zero on the rest. The expected log loss in the short class is $`\frac13\log_2(3/2)+(d-1/3)\log_2 3=d\log_2 3-1/3`$. This upper bounds conditional entropy, also when additionally conditioning on the payload. Hence, writing $`a=\log_2 3`$,

```math
f\ge K(3/8+3d/4),\qquad r\ge \frac34(h-da+1/3).
\qquad (3)
```

The same bounds hold in the closure with some $d$. On the short class take each transcript leaf's membership posterior, payload posterior and requested output kernel. These parameters lie in a compact product of simplices. Independence makes the conditional joint law a continuous function of them, as are both posterior entropies. Preserve their averages and the joint law by finite convex combination reduction and pass to a convergent subsequence. The limit is a finite mixture of the same conditional products with exact requested reports, so the active-leaf argument applies **after taking the limit**. On the long class the data processing bound passes by continuity of the finite input and output law. This handles the zero-probability cell of the joint prior directly.

At $`r\le r_0`$, (3) gives $`3da/4\ge 3a/2-7/4`$. If $`d\le19/36`$ this implies $`53a\le84`$, contrary to $`3^{53}\gt2^{84}`$. Thus $`d\gt19/36`$, proving the claimed forward lower bound. With receiver information alone the same conclusion is multiplied by $`1-\varepsilon`$ when the reverse information cap is also scaled by this factor.

## What the class prices predict

Partition the input alphabet into $m$ nonempty classes. On each class $j$, suppose a finite group acts transitively on its inputs and permutes the output alphabet preserving its rows. The actions may differ between classes and output supports need not be disjoint.

For each pair of weights $`u,v\ge0`$, define $`c_j(q)`$ as the minimum weighted price $`u f+v r`$ in the one-class closure for uniform input independent of membership with probability $`q\in[0,1]`$. Let $`C(q)=\max_j c_j(q)`$ and write $`\widehat C`$ for its least concave majorant. For **all** pairs of weights impose the corresponding inequalities

```math
\begin{array}{ll}
\text{Product test} & u f+v r\ge C(\rho),\\[0pt]
\text{Joint test} & u f+v r\ge \widehat C(\rho).
\end{array}
\qquad (4)
```

Each family is necessary for the indicated test. If the family holds at $`(f,r)`$, that test passes at $`(f+\log_2 m,r)`$. This is a statement about all supporting inequalities together, with one common pair of budgets. At $`m=1`$ the two tests coincide. For $`m=2`$ the example above gives a gap growing well beyond the one-bit class allowance.

### One-class prices

The [transitive reduction](i20-timing-interact.md#a-one-letter-posterior-and-its-symmetric-channel) gives a convenient finite formula. Use a random atom $D$ sent by Bob from membership, with weights $`w_i=\Pr(D=i)`$, posterior $`q_i=\Pr(S=1\mid D=i)`$ and a channel $`W_i`$ from class input to report sent by Alice on each atom. With $`I_j`$ denoting mutual information at uniform class input, minimize

```math
u\sum_i w_i I_j(W_i)+v\left(H(q)-\sum_i w_i H(q_i)\right),
\quad
\sum_i w_i q_i=q,\qquad \sum_i w_i q_i W_i=q B_j.
\qquad (5)
```

Here $`B_j`$ is the class restriction. To see necessity at the one-letter level, condition a transcript on a leaf. The uniform class input and independent membership have independent posteriors there. At positive membership posterior sample the input posterior and requested output kernel independently, then apply one shared uniform group element to both. The transformed input is uniform. Given the group element the transformed letters are independent, so channel information is at most log class size minus the original leaf input entropy. Average over leaves. Group invariance preserves the target and the membership entropies. At zero posterior take a constant channel. Convex combination reduction preserving the displayed moments and prices gives compactness even for approximate targets. Conversely the atom and channel realize (5) directly. The channels can be averaged over their group translates without increasing uniform mutual information by convexity. Each resulting channel then attains its maximum information at uniform input by symmetry and concavity.

The function $`c_j`$ is concave. Use fixed two-turn kernels realizing the class rows exactly, and take the infimum over such kernels. For fixed kernels the forward cost is affine in membership probability, and reverse information is concave in that probability. At zero membership one may send membership first and report only upon request, giving zero price and exact requested rows even there. At one the requested channel itself suffices. These endpoint choices justify using one common family of kernels on the closed interval.

### Necessity, sufficiency and density mixing

For product necessity concentrate input uniformly in any one class. For joint necessity choose arbitrary class probabilities $`p_j`$ and densities $`q_j`$ of weighted mean $\rho$, with uniform independent payloads within each class. Dropping the forward class information and conditioning the two prices gives

```math
u f+v r\ge\sum_j p_j c_j(q_j).
\qquad (6)
```

This holds in the closure by the classwise compact reduction in (5). Taking the supremum on the right gives $`\widehat C(\rho)`$. Indeed the concave majorant value is the supremum of finite averages of $C$ at mean $\rho$, by mixing the averages. Assign each term a maximizing class. Repeated occurrences of the same class can be pooled at their mean density without decreasing the value, by class concavity. Conversely (6) uses only such averages with a choice of class at each density.

For sufficiency fix an arbitrary prior of the indicated kind and use its class probabilities and conditional densities. For a product prior all positive classes have density $\rho$. Under either corresponding family of inequalities in (4), the pair $`(f,r)`$ dominates some weighted average of feasible class pairs with weights $`p_j`$. Otherwise separation from the closed convex upward set of such averages gives nonnegative weights $`u,v`$ contradicting (6) and (4). Compactness of the bounded class choices follows from (5), and public mixtures preserve feasibility.

Alice first sends the class at cost at most $`\log_2 m`$. Then use the chosen symmetric version of (5) for that class. Even if payload and membership are dependent within class, the reverse cost given the input is bounded by the price in (5) since $`I(S;D\mid X)=I(S;D)-I(X;D)`$ within class. Forward information at each atom and membership is at most the uniform channel capacity. The requested channel average is exact since Bob chooses the atom from membership alone. At density zero one may use the exact-row endpoint choice. This proves the sufficient guarantees. For the joint test [universal compilation](i20-timing-universal.md#universal-coding) then applies.

### Independent words can still witness the lower bound

The failed restriction uses **only one-letter product priors at a common density**. One can retain independence of the entire input and request words if allowed to distribute their coordinates differently. Here is a direct fixed-error proof of (6) for the wire and receiver region.

Fix a deterministic class pattern with counts $`n_j/n\to p_j`$ and choose requested counts $`l_j/n_j\to q_j`$ on each positive class, summing to $`l_n`$. Round the target membership and nonmembership cell counts separately at totals $`l_n,n-l_n`$, which achieves these limits. Use independent uniform input letters in the designated classes and, independently, uniform requests of the designated weights in the separate classes. The positional pattern can be common knowledge.

As in [the transcript argument](i20-timing-interact.md#the-transcript-before-and-after-conditioning), normalize the overlap with the required joint law to $Q$, with mass $\alpha$ and $`b=\log_2(1/\alpha)`$. Write $\Pi$ for seed and transcript, $`U_i=(\Pi,X_{\lt i})`$, and $`F,G`$ for the two tilted information costs from [the directional bounds](i20-timing-interact.md#directional-charges-under-one-overlap-law). The original rectangle property and the input chain give

```math
\sum_i I_Q(X_i;S_i,Z_i\mid U_i)\le I_Q(X^n;S^n,Z^n\mid\Pi)\le b .
```

Write $`m_i`$ for the size of the class at position $i$ and $`t_i=l_j/n_j`$ for its local request fraction. The two uniform prior entropies are now $`\sum_i\log_2 m_i`$ and $`\sum_j\log_2\binom{n_j}{l_j}`$. The same entropy chains give

```math
\begin{aligned}
\sum_i(\log_2 m_i-H_Q(X_i\mid U_i))&\le F+b,\\[0pt]
\sum_i(H(t_i)-H_Q(S_i\mid U_i))&\le G+b+m\log_2(n+1).
\end{aligned}
```

The tilted input, request and report law has divergence at most $`b+m\log_2(n+1)`$ from the product of the local targets with membership means $`t_i`$, by the binomial mode bound on each class. Average within each positive class using a uniform index included in the atom. The membership mean is exact there because the requested count is fixed. Marginal divergence and the conditional dependence defect per site vanish there by subadditivity and the first display. Pinsker permits replacing the conditional joint law by the product of the input posterior and the request and output posterior. Applying the group transformation in (5) within each class and taking compact limits yields (6). In particular the two-class instance again gives (3), using the active atoms of (5) on the short class. For original receiver charges $`J_f,J_r`$ in bits, the two additional bounds are $`F\le(J_f+1)/\alpha`$ and $`G\le(J_r+1)/\alpha`$, alongside the physical caps. Thus the obstruction survives arbitrary finite round counts at every stated error, even with independent words under this stratified test.

## Verification and remaining scope

The [Lean file](i20-timing-priors.lean) checks the equal product payload costs, the strict binary logarithm bound via integer powers, the prediction identity, the implication from (3) and the reverse cap, and the resulting excess. All five declarations report propext, Classical.choice and Quot.sound at trust zero. The [Python checks](i20-timing-priors.py) compute exponentiated conditional entropies exactly at all 2,002 denominator-five payload priors for the one-bit version and check 10,200 active counts against the predictor and cap through 300 short sites.

```sh
p="$PWD/metrics/information-dec20/i20-timing-priors"
python3.13 -B "$p.py"
(cd $HOME/Workspace/math && $HOME/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The information, compactness and coding arguments are hand proofs. Priority and independent verification remain open. The general class bounds leave a forward allowance for communicating class. Determining when that cost can be eliminated would sharpen (4).
