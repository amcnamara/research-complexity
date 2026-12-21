# Detecting one hidden Gaussian three-spin law from whole words

VALUE · `j20-value-spin-detection` · 21 December 2026 UTC · start `80f1cf846`

## Experiment and threshold

For $`n\ge6`$, let $U$ be uniform on $`\{-1,1\}^n`$ and $`x_e=\prod_{j\in e}x_j`$ for the $`D=\binom n3`$ unordered triples of distinct sites. Fix a known constant $`0\lt\beta\le1/16`$. With independent standard normals $`G_e`$, put

```math
 H_G(x)=\frac{\beta}{n}\sum_e G_e x_e,\qquad
 P_G(x)=2^{-n}\frac{\exp H_G(x)}{\mathbb E_{y\sim U}\exp H_G(y)}.
```

Observe $t$ whole words. Test $`Q_0=U^{\otimes t}`$ against $`Q_1=\mathbb E_G P_G^{\otimes t}`$. Draw the disorder once and keep it hidden. Allow randomized tests, free computation and both error probabilities at most $`1/3`$, averaging the second over the disorder. This is the family in [DEPEND (1)](j20-depend-random-three-spin.md) at `4ca5a0418`, [checked](j20-check-random-three-spin.md) at `e23c99a5c`. Their typical exponential component obstruction is already detectable at the following sample count under this promise.

**The least count is**

```math
 t_*(n)=\left(\frac{2\sqrt{12}\,\Phi^{-1}(2/3)}{\beta^2}+o(1)\right)\sqrt n ,\qquad (1)
```

where $`\Phi`$ is the standard normal cdf. More precisely, for $`t/\sqrt n\to c\in[0,\infty)`$ put $`I=c^2\beta^4/12`$. Then

```math
 \mathrm{TV}(Q_0,Q_1)\longrightarrow 2\Phi(\sqrt I/2)-1,\qquad
 \inf_{\rm tests}\max(\mathrm{err}_0,\mathrm{err}_1)
 \longrightarrow\Phi(-\sqrt I/2). \qquad (2)
```

A single word has exactly law $U$ by invariance under coordinate sign changes applied also to the couplings. Redrawing disorder independently per word would give identical experiments at every count.

Before testing I knew the supervisor's pairwise overlap and truncation suggestions and the two source records by pointer. I predicted a square-root threshold from the sum of centered triple products. The key correction to this heuristic comes from a random shift of the partition function on the same scale as its natural fluctuations.

## A test computed from pairwise overlaps

Let $`\alpha=\beta^2/n^2`$, $`v=D\alpha`$ and $`d=D\alpha^2`$. The covariance of the Hamiltonian is

```math
 K(x,y)=\alpha\sum_e x_e y_e
 =\frac{\alpha}{6}\left(r^3-(3n-2)r\right),\qquad
 r=\sum_{a=1}^n x_a y_a .
```

The linear correction deletes the repeated indices in the cube. For observations $`X_1,\ldots,X_t`$ define

```math
 S=\sum_{i\lt j}K(X_i,X_j),\qquad I_n=\binom t2 d.
```

For $`0\lt c\lt\infty`$, choose the alternative when $`S\gt I_n/2`$. This takes $`O(nt^2)`$ arithmetic operations. We prove that under $`Q_0`$ the statistic tends to $`N(0,I)`$, and under $`Q_1`$ it tends to $`N(I,I)`$. Optimality in (2) requires controlling the full likelihood.

### Null calibration

For fixed $x$ and uniform $y$, $K$ is centered and symmetric with second moment $d$. For each fixed nonnegative integer $j$,

```math
 \mathbb E_y |K(x,y)|^j e^{2|K(x,y)|}=O_j(n^{-j/2}).\qquad (3)
```

Indeed $`R=r/\sqrt n`$ has tail $`\Pr(|R|\ge u)\le2e^{-u^2/2}`$. The formula for $K$ gives both $`|K|\le\beta^2(|R|^3+3|R|)/(6\sqrt n)`$ and $`|K|\le 2\beta^2 R^2/3`$ using $`|r|\le n`$ and integrality. The latter bound controls the exponential weight. Orthogonality of the triple characters gives

```math
 \mathbb E_y K(x,y)K(z,y)=\alpha K(x,z).
```

Write $`S_j`$ for the sum through word $j$, and $`Y_j=S_j-S_{j-1}`$. Under $`Q_0`$ the increments have conditional mean zero and conditional variance

```math
 (j-1)d+2\alpha S_{j-1}.
```

In particular $`\mathbb E_0 S_j^2=\binom j2 d`$, so the sum of expected absolute deviations from the deterministic variances $`(j-1)d`$ is $`O(\alpha t)=o(1)`$ for $`t=O(\sqrt n)`$. Conditioning instead on $`X_j`$, the terms of $`Y_j`$ are independent centered variables with the moments in (3). Expanding the fourth power gives $`\mathbb E_0 Y_j^4=O(j^2/n^2)`$, whence $`\sum_j\mathbb E_0 |Y_j|^3=O(t^{5/2}/n^{3/2})=o(1)`$.

For each fixed frequency replace the increments by independent centered Gaussians of variances $`(j-1)d`$, working from last to first in the characteristic function. Through order two only the conditional variance differences contribute, bounded in sum as above. The third absolute moment errors tend to zero for both arrays. The Gaussian sum has variance $`I_n\to I`$, proving the null limit including $`I=0`$.

## A shifted partition function

From here through (6), take the words under $`Q_0`$ and $G$ independent of them. Write

```math
 W_G(y)=\exp(H_G(y)-v/2),\qquad
 V_X(y)=\sum_{i=1}^t K(y,X_i),\qquad
 Z_*=\mathbb E_{y\sim U} W_G(y)e^{V_X(y)} .
```

The exact marginal likelihood satisfies

```math
 L(X)=\frac{dQ_1}{dQ_0}(X)=e^S\,\mathbb E_G Z_*^{-t}.\qquad (4)
```

Indeed the product of the $t$ numerators tilts the standard Gaussian vector by $`(\beta/n)\sum_i (X_{i,e})_e`$. Its normalizing log factor is $`tv/2+S`$. This shift adds $`V_X`$ to the Hamiltonian, and dividing each shifted partition function by $`e^{v/2}`$ cancels $`tv/2`$.

We claim the expansion in joint probability

```math
 Z_* = 1+J_G+td/2+o_{\Pr}(n^{-1/2}),\qquad
 J_G=\frac{\alpha}{2}\sum_e(G_e^2-1).\qquad (5)
```

**Unshifted term.** Let $`Z_0=\mathbb E_y W_G(y)`$. Gaussian moments give

```math
 \mathbb E_G Z_0=1,\quad
 \mathbb E_G (Z_0-1)^2=\mathbb E_{y,z}e^{K(y,z)}-1=d/2+O(n^{-3/2}),\quad
 \mathbb E_G Z_0 J_G=\mathbb E_G J_G^2=d/2 .
```

Here $y,z$ are independent uniform words. The second equality uses (3) and Taylor expansion. For the last, tilting a single word shifts the mean of each coupling by $`(\beta/n)y_e`$ and adds $`\alpha`$ to its second moment. Thus $`Z_0-1-J_G`$ has second moment $`O(n^{-3/2})`$.

**Change of the uniform mean.** Conditional on $y$, the terms of $`V_X(y)`$ are iid centered under $`Q_0`$. By (3), $`\mathbb E_X e^{\pm2V_X(y)}=1+O(t/n)`$, and the same holds at exponents $`\pm1`$. Expanding the sixth power leaves at most three distinct indices per surviving term, giving $`\mathbb E_X V_X(y)^6=O(t^3/n^3)`$. Hence the expected absolute remainder after the quadratic Taylor polynomial in $`e^{V_X}`$ is $`O((t/n)^{3/2})`$ by Cauchy–Schwarz. Also

```math
 \mathbb E_y V_X(y)=0,\qquad
 \mathbb E_y V_X(y)^2=td+2\alpha S.
```

As $`S=O_{\Pr}(1)`$, this proves $`\mathbb E_y(e^{V_X}-1)=td/2+o_{\Pr}(n^{-1/2})`$.

**Centered cross term.** Set $`f_X=e^{V_X}-1`$, with $`\mathbb E_X\|f_X\|_{L^2(U)}^2=O(t/n)`$ by the preceding exponential moments. Conditional on the words,

```math
 \mathbb E_G\left(\mathbb E_y (W_G(y)-1) f_X(y)\right)^2
 =\langle f_X,\mathcal C f_X\rangle_{L^2(U)},\qquad
 \mathcal C(y,z)=e^{K(y,z)}-1 .
```

Use $U$ as the kernel's integration measure. The linear term $K$ is $`\alpha`$ times the orthogonal projection on triple characters. The absolute row sums of the symmetric remainder $`e^K-1-K`$ are $`O(1/n)`$ by (3), which bounds its operator norm by Cauchy–Schwarz. Therefore the joint second moment of this cross term is $`O(t/n^2)=O(n^{-3/2})`$. This completes (5).

Since $`t^2d/2\to I`$ and $`t(Z_*-1)^2=o_{\Pr}(1)`$, taking logs gives

```math
 t\log Z_* = t J_G+I+o_{\Pr}(1),\qquad
 t J_G\ \Longrightarrow\ N(0,I).\qquad (6)
```

The second assertion is the ordinary central limit theorem for independent centered Gaussian squares. The leading fluctuation depends only on $G$.

## Clipping and the limit of the entire experiment

Rare aligned replicas make a direct annealed moment argument unsafe. For example, the null event that all words coincide gives

```math
 \mathbb E_0 e^S\ge2^{-n(t-1)}\exp\left(v\binom t2\right).
```

This diverges when $`t/\sqrt n\to c\gt0`$, even though $S$ has a Gaussian limit. We will use only bounded approximations to (4) and its exact mean one.

For fixed $`M\ge1`$, let $`g_M(z)=\min(M,e^z)`$ and put

```math
 B_M(X)=g_M(S)\,\mathbb E_G g_M(-t\log Z_*),\qquad 0\le B_M\le L.
```

By (6) and bounded Lipschitz continuity, the second factor differs in null $`L^1`$ by $`o(1)`$ from the deterministic $`\mathbb E_G g_M(-tJ_G-I)`$. This uses Jensen after comparing on the joint space. Let $`Y,Y'`$ be independent $`N(0,I)`$ variables. Then under the null

```math
 (S,B_M)\Longrightarrow (Y,g_M(Y)a_M),\qquad
 a_M=\mathbb E g_M(-Y'-I).
```

In particular $`\mathbb E_0 B_M\to a_M\mathbb E g_M(Y)`$ by boundedness. As $`M\to\infty`$, $`a_M\uparrow e^{-I/2}`$ and the limiting mean of $`B_M`$ increases to one. Consequently

```math
 \lim_{M\to\infty}\limsup_{n\to\infty}\mathbb E_0 |L-B_M|=0.\qquad (7)
```

For any bounded continuous function of $S$, (7) permits replacing the true likelihood by $`B_M`$, passing first to the limit in $n$, then removing the clip. The limiting alternative weights $Y$ by $`e^{Y-I/2}`$, giving $`N(I,I)`$. The same argument applies to the Lipschitz function $`z\mapsto(1-z)_+`$ of the likelihood. Thus

```math
 \mathrm{TV}(Q_0,Q_1)=\mathbb E_0(1-L)_+
 \longrightarrow\mathbb E (1-e^{Y-I/2})_+=2\Phi(\sqrt I/2)-1 .
```

The two errors of any test sum to at least one minus this TV before taking limits. For positive $c$ the displayed statistic at threshold $`I_n/2`$ attains equal limiting errors, proving (2). At $`c=0`$ a fair coin attains the limit. Sandwich the least count between fixed constants below and above the unique positive solution of $`\Phi(-c\beta^2/(2\sqrt{12}))=1/3`$, using monotonicity in the number of words. This proves (1).

## Prior and scope

[Bovier and Schertzer, Theorem 1.1 and equations (1.1), (1.7)–(1.9)](https://arxiv.org/pdf/2205.15080v1#page=2) treat high-temperature free-energy fluctuations with the same distinct triples at order three. Their inverse temperature corresponding to our normalization is $`\beta\sqrt{D/n^3}\to\beta/\sqrt6`$. Their fixed-temperature variance formula at the limiting parameter agrees with $`\beta^4/12`$ for the variance of the limiting unshifted $`\sqrt n\log Z_0`$. They identify fluctuations arising from the squared couplings. We rederive only the elementary unshifted estimate in this smaller range. The present test needs the extra $`td/2`$ from the shift by the observed words, together with a controlled inverse partition factor in the marginal likelihood.

[Klivans and Meka, Theorem 7.2](https://arxiv.org/pdf/1706.06274#page=16) give structure recovery for identifiable bounded-width Markov random fields with specified interaction strength and derivative bounds. Here the dependency graph is already complete almost surely, and individual triple coefficients have scale $`\beta/n`$. [Testing Ising Models, Sections 1 and 5](https://arxiv.org/pdf/1612.03147#page=3) studies pairwise models with a distance promise. The present decision uses a shared hidden cubic law averaged over Gaussian disorder. It gives no worst-disorder guarantee, general identity test or structure-learning rate. The literature comparison establishes no priority claim.

The representation statement in the source record holds with probability tending to one under the alternative. Conditioning the same disorder prior on that event changes the mixture at any count by at most the event's failure probability, by data processing. This transfers (1)–(2) to that conditioned promise. The result prices recognition only within this specified experiment.

## Checks

[Python](j20-value-spin-detection.py) checks 2,040 exact kernel and convolution records, 5,440 conditional variance records and 16 exact lower bounds from identical words. The integer index of the all-positive word must be zero for the convolution check. [Lean](j20-value-spin-detection.lean) verifies five steps including finite clipped mass and TV control, the centering correction and the cubic recurrence, at trust zero using standard axioms.

A separate floating-point comparison in the Python script uses $`n=3`$ and $`a=\beta/3`$. For a given record of parity signs with $h$ positives, direct integration of $`(1+\tanh(aG))^h(1-\tanh(aG))^{t-h}`$ under the standard normal agrees with (4) to within $`10^{-12}`$ on 108 test cases, including a larger bias as a stress test. This is a numerical check only. The asymptotic proof is by hand and independent verification remains open.

```sh
python3.13 -B metrics/information-dec20b/j20-value-spin-detection.py
file="$PWD/metrics/information-dec20b/j20-value-spin-detection.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
