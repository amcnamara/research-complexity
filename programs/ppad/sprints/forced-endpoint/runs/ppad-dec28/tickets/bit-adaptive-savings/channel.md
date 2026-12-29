# A per-role likelihood bound under adaptive observations

Use [the same words, reads, labels and attempts](thresholds.md). Supply the common colour and fix it. Write $`X_i`$ for the word in role $i$. Choose the three words **independently and uniformly** among the $`2^a`$ possibilities per role. All bounds below concern deterministic worst-case success on every print and every total reply rule. Our random choices serve only to exhibit adverse inputs. In particular, the decoder has no randomness and gets no information about which witness was used.

At the old last-bit budget $`p=d-1`$ this gives the following results for $`L=n^2`$.

* With predetermined caps on the numbers of digits read in each role, summing to at most $`d+o(d)`$, the leading lower coefficient on $q$ relative to $d$ is at least $`1/\log_2(5/4)\gt3.1062`$. This covers arbitrary order, interleaving, label selection and position choice within the caps.
* Without caps, under one explicit reply distribution, a strategy using $`q\le\gamma d`$ calls for fixed $\gamma$ must, except with vanishing probability, spend at least $`(1-0.1579\gamma)d-o(d)`$ digit probes on a single role that it hits. For example, below two calls per unit of $d$, a hit in a role given at most $`0.684d`$ digits has vanishing probability.
* With **no** direct probes the leading lower coefficient is at least $`1/0.1579\gt6.33`$, even allowing adaptive labels. The same calculation excludes savings below $`3.16d`$ by a particular two-stage approach described below.

## One change of measure for each possible hit

Follow the all-negative path of [the counting experiment](count.md) with the adverse print simulation there. At a first occurrence of a function, draw a response from a distribution supported on the values at the three names. Cache it by function. This can be done on demand since any such partial assignment extends to a legal total rule. Arbitrary witness changes and the identity of repeated functions both matter. Stop at the budget or a halt, truncating any undefined continuation. Let $`H_i`$ denote the event that at least one attempt along this path gives the actual full role-$`i`$ name. A correct strategy has $`\Pr(\bigcup_i H_i)=1`$. If there is no hit, all negatives are truthful and all inspected suffixes can be completed, which would realize a failure. The simulator never branches on whether a name was actually hit.

Let $P$ be this experiment and $`p_i`$ the number of direct digits probed in role $i$. For each $i$ use a reference experiment $`Q_i`$ with the same input law. Reveal the **other two words to the analysis**. Under $`Q_i`$ simulate role-$`i`$ digits by fair coins, retaining recorded replies. Keep other digits real. At each fresh label simulate an answer without using $`X_i`$. This simulated answer can be illegal. Take the references below, whose support contains the real responses. Any auxiliary randomness included for likelihood accounting is invisible to the strategy. Under $`Q_i`$ the attempted names are independent of $`X_i`$ conditional on the other words. Thus $`Q_i(H_i)\le L2^{-a}`$.

For each fresh label let $\Delta$ be the base-two log ratio of real to reference conditional probabilities for that step, given the history **and all three words**. Include any auxiliary draw at that step in this ratio. Suppose the conditional mean under $P$ is at most $K$ and its range has length at most $B$. Pad repeats and unused calls by zero. The log likelihood of the entire transcript including the words is at most $`p_i+\sum_{j=1}^q\Delta_j`$. Each direct observation of the target role costs at most one bit, and other observations, deterministic choices and attempts add zero. For $`q\ge1`$ and $`u\gt0`$,

```math
P(H_i,\ p_i\le h)
\ \le\ L\,2^{h-a+qK+u}+\exp\bigl(-2u^2/(qB^2)\bigr).
\qquad (1)
```

Indeed, for a centered bounded variable its log moment generating function at zero has value and derivative zero. Its second derivative at any tilt is a variance bounded by $`B^2/4`$ by comparison to the midpoint. Applying the resulting bound $`\exp(\lambda^2 B^2/8)`$ conditionally at each label gives the second term by exponential Markov with $`\lambda=4u/(qB^2)`$. We may condition on the immediately preceding reads since they are determined by the words and past replies. Outside this exceptional event, multiply the reference hit probability by $`2^{h+qK+u}`$. For $`q=0`$ or a channel entirely ignoring the role, just use $`L2^{h-a}`$.

This proof also permits a predictable charge $`K_j`$ at each label. Bound the event $`H_i,\ p_i+\sum_j K_j\le s`$ by replacing $`h+qK`$ with $s$ in (1). Each use of (1) for different roles must have the **same real transcript law** for the three bounds to be combined. The reference experiments may differ.

## A weighted choice when the division of reads is bounded

Let $`C=\log_2(5/4)`$. At every new question answer at a randomly chosen role with probabilities $`w_1,w_2,w_3`$, independently from call to call. For each $`w_i\le1/2`$ we can take $`K_i=2w_i C`$ and $`B=2`$.

To see this, for the chosen target $i$ first draw a base bit from the other two roles in proportion to their weights. Independently draw an active flag with probability $`2w_i`$. On inactivity both experiments give the base bit. On activity the real response is an equal mixture of the base and the target bit. This reconstructs the desired real response law exactly. The reference in the active case gives the base bit with probability $`4/5`$ and its opposite otherwise. Put the base and flag inside the one-step comparison, with the same distribution in both experiments. When active and the two bits agree the increment is $C$. When active and they disagree the increments are $`C-1`$ and $`C+1`$, equally likely. The inactive increment is zero. This proves the bounds, including for arbitrary feedback.

Suppose $`p\le d-1`$. The fixed caps $`h_i`$ can each be truncated at $`d-1`$. Write $`\delta_i=d-h_i`$ and $`e=\max(0,\sum_i h_i-d)=o(d)`$. For any fixed $`\epsilon\gt0`$ suppose $`q\le(1/C-\epsilon)d`$. Take $`u=d^{2/3}`$ in (1).

Put $`T=d^{4/5}+\sqrt{d e}=o(d)`$.

1. If all $`\delta_i\ge T`$, start with weights $`\delta_i/D`$ where $`D=\sum_i\delta_i\ge2d-e`$. Clip at $`1/2`$ and distribute any excess over remaining room. The total clipped mass is at most $`e/(2D)`$ since at most one weight exceeds half and every $`\delta_i\le d`$. As $`e=o(T)`$, the resulting weights satisfy $`w_i\le(1+o(1))\delta_i/(2d)`$ for every $i$. Thus $`qK_i\le(1-C\epsilon/2)\delta_i`$ for large $d$. As $`\log_2 L\lt a-d+1`$, each hit probability is smaller than every inverse polynomial by (1), a contradiction.
2. If $`\delta_i\lt T`$ for some $i$, omit that role entirely and assign weight one half to each other role. Their two caps sum to at most $`e+T=o(d)`$, so (1) again makes their hit probabilities smaller than every inverse polynomial. Role $i$ has miss probability at least

```math
1-L\,2^{h_i-a}\ \ge\ 1-\frac{L}{2^{1+\lfloor\log_2 L\rfloor}}\ \ge\ \frac1{2L}.
```

The last inequality uses integrality and is important near a power of two. There must be a simultaneous miss. This proves the capped result. For $`\sum_i h_i\le d`$ one can skip all clipping and just use $`w_i=\delta_i/D`$ in the large-deficit case.

## A minority answer with a small price for all three roles

Return a unanimous bit if present. Otherwise return the minority bit with probability $`\beta=0.2705`$ and the majority bit with probability $`1-\beta`$. When the two nontarget bits agree, the reference gives their opposite with probability $`t=0.1036`$. When they differ, use a fair coin. Writing $`H_2`$ for binary entropy, the three possible conditional means, in order of unanimity, a dissenting target, and differing nontarget bits, are

```math
-\log_2(1-t),\quad
\beta\log_2(\beta/t)+(1-\beta)\log_2((1-\beta)/(1-t)),\quad
1-H_2(\beta).
```

All are below $`K=0.1579`$. Likelihood ratios on real outcomes are between $`1/2`$ and $3$, so $`B=3`$ suffices. [rates.py](rates.py) verifies these strict inequalities by exact integer powers. Under this one real law (1) and a union bound give, except with probability smaller than every inverse polynomial when $`q=O(d)`$,

```math
H_i\quad\Longrightarrow\quad p_i\gt d-Kq-2d^{2/3}
\qquad\text{simultaneously for all three roles.}
```

This proves the concentration and no-read statements. One cannot now designate the most-read role and retrospectively replace the law by the weighted law omitting it.

## A proposed use of adaptivity that fails

First use arbitrary adaptive labels on one fixed $`t`$-digit projection per role, with all $`2^t`$ values equally possible, and **no** direct reads. Require a polynomial list of tagged prefixes hitting every possible triple. Then finish every shortlisted prefix by reading the remaining private digits in all represented roles, sharing suffix positions among candidates for one role. Even allowing $`O(\log n)`$ missing digits per represented role for final enumeration, the following obstruction holds.

Take $`t/\log n\to\infty`$. A majority transcript on the projected game has to list at least two roles since $`2^t`$ exceeds the list budget, by the same one-role restoration as in [count.md](count.md). Thus the required reads give

```math
d-1\ \ge\ 2(a-t-O(\log n)),\qquad t\ge d/2-O(\log n).
```

Applying the no-read result to the first stage alone (replace $a$ by $t$ and $L$ by the polynomial prefix budget) yields $`q\ge d/(2K)-o(d)\gt3.16d`$ for large $d$. The conclusion concerns this two-stage requirement. Partial inspection of a selected subset or a fully interleaved strategy need not have such a prefix list.

Run `python3 -B -Werror rates.py` in this directory to check the rational estimates. The change of measure, adversarial rules and asymptotics are hand proofs.
