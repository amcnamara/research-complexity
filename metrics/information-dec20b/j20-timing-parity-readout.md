# One chosen parity beside a noisy total

TIMING · `j20-timing-parity-readout` · 20 December 2026

**Knowing calibration when programming the subset list changes the number of settings needed for identification.** For arbitrary preparations, one parity selected before each readout suffices with polynomially many shots and polynomially many calibrated settings. A list frozen before calibration can require $`\exp(\Theta((\log n)^2))`$ settings for the same task, even with unlimited shots for its lower bound. The learner still knows every error rate before choosing from the list. A matching list uses only subsets of logarithmic size.

## Experiment and quantifiers

Each shot supplies a new independent copy of an arbitrary binary random word $X$ of length $n$. The target $w$ is the histogram of its clean weight. The sites of $X$ may be dependent and the conditional law given weight is unrestricted. Write $Y$ for $X$ after independent symmetric flips of known probabilities $`0\le q_i\lt1/2`$. The admissible devices obey

```math
 d_i=1-2q_i,\qquad A=\prod_i d_i\ge R^{-1},\qquad
 1\le R=R_n\le n^c
```

for a fixed positive $c$. After selecting a public subset $S$ and before seeing any current outcome the protocol commits to observing only

```math
 T=|Y|,\qquad \chi_S(Y)=(-1)^{\sum_{i\in S}Y_i}.
```

The two data come from the same shot. There is no preflip or access to individual outputs. The list counts the different available subsets. The choice within the list may depend on calibration, past records and private randomness. For a random list frozen before calibration the adversary chooses devices and law independently of the list draw, and success averages over the draw. The goal is TV at most $`1/8`$ for $w$ with probability at least $`2/3`$ for each admissible array and law. Computation and exact calibration are free.

* **After calibration**, $`O(nR^3)`$ available subsets and $`O(nR^3)`$ shots suffice, with a deterministic list independent of the preparation.
* **Before calibration**, the same shot bound suffices with all subsets through size $`\lceil\log_2(128 R^2)\rceil`$, or through $n$ if smaller. If $`R_n\to\infty`$, the least list size $L$ satisfies

```math
 \log L=\Theta_c(\log n\log R_n).
 \qquad (1)
```

The lower bound applies also to a list drawn randomly once. Thus polynomial list size and polynomial shots together are possible before calibration **if and only if** $R_n$ stays bounded. For an unbounded but nondiverging sequence use (1) on a diverging subsequence. For $`R=n^c`$, (1) charges order $`(\log n)^2`$ bits to give a fixed-length index into the available settings. This is neither a lower bound on the bits of the recorded output nor a count of the different settings actually used during a polynomial-shot experiment. A selector with free access to all small subsets already has the large menu.

## Upper bound by a signed count correction

Start from [Bravyi et al., Lemma 1 and equations (2), (5)–(7)](https://arxiv.org/pdf/2006.14044#page=3). With individual outcomes their inverse of the product readout acts on a weight generating function by assigning to a noisy bit $y$ the factor

```math
 \frac{(1-q_i)z^y-q_i z^{1-y}}{d_i}
 =z^y\big(\alpha_i(z)+(-1)^y\beta_i(z)\big),
 \qquad
 \alpha_i=\frac{1-q_i-q_i(z+z^{-1})/2}{d_i},\quad
 \beta_i=\frac{q_i(z^{-1}-z)}{2d_i}.
```

Its conditional mean given clean bit $x$ is $`z^x`$. Multiply over sites using conditional independence. The product for a fixed noisy word is

```math
 z^T\sum_{S\subseteq[n]}\chi_S(Y) C_S(z),\qquad
 C_S=\prod_{i\in S}\beta_i \prod_{i\notin S}\alpha_i .
 \qquad (2)
```

The product's conditional expectation given the clean word is $`z^{|X|}`$. Separating $`z^T`$ is essential. The rest of each term in (2) depends on the outcome only through the requested parity. Truncate individual Laurent polynomials to powers zero through $n$ **after** shifting by $T$. This linear operation preserves the mean target.

Write $`\|\cdot\|_1`$ for coefficient sum norm. By submultiplicativity, the factors give the following computable majorant and its composition rule for disjoint groups.

```math
 \begin{aligned}
 \|C_S\|_1&\le h_S=A^{-1}\prod_{i\in S}q_i,\\[0pt]
 H=\sum_S h_S&=\prod_i\frac{1+q_i}{d_i}\le A^{-3/2},\\[0pt]
 \sum_S2^{|S|}h_S&=\prod_i\frac{1+2q_i}{d_i}\le A^{-2}.
 \end{aligned}
 \qquad (3)
```

The last two inequalities use $`(1+q)^2(1-2q)\le1`$ and $`(1+2q)(1-2q)\le1`$. These majorants multiply for independent readout channels even if the preparations across groups are correlated.

Sample $S$ with probability $`h_S/H`$, equivalently including sites independently with probabilities $`q_i/(1+q_i)`$. Zero-weight sets are never sampled. Return the coefficient vector of its shifted signed term in (2), divided by the selection probability. Its sum norm is at most $H$. From $M$ fresh shots the mean of these vectors has expected sum error at most $`H\sqrt{(n+1)/M}`$ by the squared Euclidean variance bound and Cauchy–Schwarz.

For the list fixed before calibration, replace a sampled oversized set by the empty query and return zero on that branch. Equation (3) bounds discarded sum norm by $`R^2 2^{-k}`$ for cutoff $k$, uniformly in the noisy word. This is at most $`1/128`$ at the stated cutoff, or zero if all subsets are allowed. Taking $`M\ge 128^2(n+1)R^3`$ makes the expected error about this biased mean at most $`1/128`$. Project to a nearest histogram in sum norm. Its TV error is at most the sum error before projection. Markov gives the claimed success.

For the list programmed with calibration, first sample $L$ subsets independently from the untruncated proposal, keeping the same original weights on the estimator. At each fixed noisy word the per-setting vector has sum norm at most $H$. Every signed sum of its coordinates therefore lies in $`[-H,H]`$. Hoeffding and a union bound over $`2^n`$ words and $`2^{n+1}`$ sign choices give a list of length $`O((n+1)H^2)`$ whose empirical average differs from the exact inverse column by at most $`1/128`$ in sum norm **for every word**. Indeed the failure bound is $`2^{2n+2}\exp(-L/(2\cdot128^2 H^2))`$. Fix such a list and draw uniformly from it with replacement. Duplicates may be merged with weights. This changes the proposal and keeps the original correction factors. The same variance and bias calculation applies. This is a finite existence result with no efficiency guarantee for finding the list.

## Six sites with exactly the same noisy total

The [earlier nonexchangeable example](j20-external-controls.md#readout-mitigation-when-only-totals-survive) matches noisy counts with a difference of clean means. We need a distinction that survives adding many independent blocks. Group six positions into three ordered pairs with contrasts $`1/9,1/3,1`$ respectively on both members. The product is $`3^{-6}`$. Define $P$ by the table and let $Q$ be its bitwise complement law.

| Pairs in the clean word | Numerator over 320 |
| --- | ---: |
| `00 00 00` | 62 |
| `00 11 11` | 125 |
| `11 00 11` | 8 |
| `11 11 00` | 125 |

Every $P$ word has weight zero modulo four and every $Q$ word has weight two modulo four. The symmetric noise commutes with complementation. For $P$ the output weight polynomial, multiplied by $`320\cdot9^2\cdot3^2=233280`$, is

```math
 \begin{aligned}
 &62(5+4z)^2(2+z)^2+125(5+4z)^2(1+2z)^2 z^2\\[0pt]
 &\quad +8(4+5z)^2(2+z)^2 z^2+125(4+5z)^2(1+2z)^2\\[0pt]
 &=8200(1+z^6)+29120(z+z^5)+50200(z^2+z^4)+58240z^3 .
 \end{aligned}
 \qquad (4)
```

This has the required reflection symmetry. The noisy weight distributions agree exactly.

## The same unknown preparation defeats a whole list

Take $`r=\lfloor\log R/(6\log 3)\rfloor`$ blocks as in (4). We use this when $`r\ge1`$ and $`n\ge20r`$, which holds eventually along the diverging sequences of interest. Set aside one perfect zero site if $n$ is odd. Mark the block sites and that possible zero, in total $`h\le7r`$. Pair the remaining $`N=n-h`$ perfect sites. All locations and pairings are fixed across shots.

Under hypothesis $b$ on each shot draw $r$ fair bits conditioned on their XOR being $b$. Independently within each block given those bits, use $P$ for zero and $Q$ for one. Each background pair independently takes `01` or `10` with equal probabilities, also fresh each shot. The product is $`A=3^{-6r}\ge R^{-1}`$. The clean total lies in the single residue $`N/2+2b\pmod4`$, so the two target histograms have TV one. The noisy total law is independent of $b$ by (4).

For any queried subset, replacing it by its complement preserves exactly the available data since their signs differ by $`(-1)^T`$. Work with its smaller side of size $`s\le n/2`$. Either of these conditions forces identical joint laws for the two observations.

1. **The smaller side misses a block.** The other choice bits have identical joint law under both hypotheses. The omitted block contributes only its total, whose conditional law is the same for either value of its choice bit.
2. **The subset splits a background pair.** That pair contributes a fixed one to the total and an independent fair sign to the parity. The joint record then contains only the common total law and a fair coin.

These facts hold for each fixed layout. If every subset of a menu satisfies at least one condition, the two hypotheses induce identical full transcripts for any adaptive policy. Induct on the history using fresh independent shots. This conclusion holds even if all positions and pairings are disclosed after programming the list.

### How often a fixed subset can escape

Randomly permute the entire layout once. For any fixed subset to avoid both conditions its smaller side must contain at least $r$ marked positions and select only whole background pairs. The probability of this is at most

```math
 (162r/n)^r.
 \qquad (5)
```

For $`s\le9r`$ the probability of containing at least $r$ marked sites is at most $`\binom hr(s/n)^r`$ by choice of those sites and sampling without replacement. Use $`\binom{7r}r\le(7^7/6^6)^r\le18^r`$ from the binomial expansion with parameter $`1/7`$.

For $`s\gt9r`$, condition on the marked positions. The number $k$ of selected background sites lies between $`2r`$ and $`N-2r`$ because each side has more than $`9r`$ sites. The background pairing is uniform. The probability that no pair is split is zero for odd $k$, and otherwise

```math
 p(k)=\frac{\binom{N/2}{k/2}}{\binom Nk},\qquad
 \frac{p(k+2)}{p(k)}=\frac{k+1}{N-k-1}.
```

Symmetry and the ratio bound the probability by $`p(2r)`$. Exposing the partners of the selected sites successively shows $`p(2r)\le (2r/(N-2r))^r\le(4r/n)^r`$. This proves (5).

Union bound over the entire list, conditioning first on its draw. With probability at least $`1-L(162r/n)^r`$ the two hypotheses give the same record law for every permitted action. For a deterministic list, positive probability here supplies a fixed layout witnessing exact indistinguishability. For a randomized list include the layout and list in the transcript and use their common distribution under both hypotheses. The resulting TV is at most $`L(162r/n)^r`$ even with unlimited samples. The required accuracy would distinguish $b$ with event gap at least $`1/3`$ on every layout by testing estimated mass on its designated residue. Thus

```math
 L\ge\frac13\left(\frac n{162r}\right)^r .
 \qquad (6)
```

This argument selects a worst-case law and calibration independently of the random list. It also shows why success conditional on one handpicked layout would be a different requirement. Since $`r=O_c(\log n)`$, (6) and the cardinality of the truncated list prove (1).

## Scope, exposure and checks

**Shots versus settings.** For uniform words conditioned on even or odd clean weight, full noisy records differ only in their parity, whose mean is respectively $A$ and $`-A`$. Indeed the signed full character is multiplied by $A$ under these flips. This gives the known obstruction even with all individual outputs. The per-shot TV is $A$, so $M$ shots have TV at most $`MA`$. Polynomial shots would fail for superpolynomial reciprocal contrast on a subsequence. Here (6) is a separate obstruction within the polynomial-shot regime, from the available measurements themselves. We do not establish the optimal shot exponent or minimum calibrated list length.

**External premise.** Bravyi et al. already recover diagonal expectations of observables bounded by one in magnitude with standard deviation at most $`A^{-1}/\sqrt M`$ from all outcomes in this case. Their product formula supplies the local inverse in (2). [X-twirled shadow tomography, p. 4](https://arxiv.org/pdf/2310.17328#page=4) retains the final bit string and the measurement directions, and [van den Berg, Minev and Temme, Theorem IV.3](https://arxiv.org/pdf/2012.09738#page=4) control a random diagonalization procedure for expectation estimation. In [De, O'Donnell and Servedio, Theorem 1.1](https://theoryofcomputing.org/articles/v016a006/v016a006.pdf#page=3) the bit flip noise has a common rate and the population recovery accuracy is on individual word probabilities. These statements do not establish a menu cost under heterogeneous noise when only the simultaneous pair of statistics is supplied. The upper bound here implements a correction with one extra recorded bit. The lower bound concerns programming before calibration, including a menu drawn once at random. It does not charge postprocessing time, calibrating unknown devices, or changing a quantum measurement. A processor able to compute one parity and the total before deleting a string could implement the observation. A detector reporting only a total need not be able to do so.

**Exposure.** I had worked on [readout masks](j20-timing-masks.md) and knew the earlier two-site failure when I predicted that a Fourier correction relative to the weight would have multiplicative coefficient bounds, while microscopic changes invisible to many parities could obstruct a universal menu. That earlier model altered the readout orientation on exchangeable preparations. Its [two-device check](j20-check-readout-menu.md) addresses a different operation. Here both hypotheses use exactly the same symmetric readout. A first block construction using different clean means required growing repetitions. A small finite linear feasibility search indicated the possibility of clean weights separated modulo four. Geometrically spaced contrasts on three pairs gave (4) by imposing reflection of the output polynomial. The exact identity is the evidence used here. No optimality at six sites is claimed.

[Python](j20-timing-parity-readout.py) checks 222 exact inverse columns, including cancellation of off-range Laurent terms, and computes (4) by summing bit strings. Of 16,384 subsets for two blocks and one background pair, 7,200 distinguish the two joint laws. It also checks 2,710 placement bounds. [Lean](j20-timing-parity-readout.lean) verifies the homogeneous reflection identity over commutative semirings, multiplication by a common term, the local binary inverse, the scalar majorant inequalities and the matching ratio implication at trust zero. The first two use `propext`, the others `propext`, `Classical.choice` and `Quot.sound`. The statistical and asymptotic arguments are by hand. Independent verification and literature priority remain open.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-parity-readout.py
p="$PWD/metrics/information-dec20b/j20-timing-parity-readout.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```
