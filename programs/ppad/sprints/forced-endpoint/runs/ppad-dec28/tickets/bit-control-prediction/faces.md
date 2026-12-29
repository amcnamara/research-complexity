# A degree tail from tests on small faces

[Reply comparison](transport.md) · [Finite tests](check_faces.py) · [Formal estimates](Faces.lean)

We strengthen the upper-tail estimate for an entire map. The state may keep any function of that map and some temporary observations. Its dependence on these temporary observations must be through a short decision tree. We work on the independent product cube. Transfer to other laws is a separate step.

## Statement

Use the hypotheses and notation of [the reply comparison](transport.md#a-comparison-on-a-restricted-cube) at `d098d900d2fbfe4c96047abfd33afe0a3042d60a`. On a cube of $m$ unobserved sites, each label gives a clipped evaluation in at most $s\ge1$ probes. For $`\gamma(x)`$ the fraction of heavy labels, $`\ell=2^{K'+1}-1`$ and $`\theta=1/(8\ell)`$, write $`G=\{x:\gamma(x)\le\theta\}`$. At each good word there is a full pair $`F_x`$ of locality at most $K'$ agreeing with all light labels. Distinct such pairs disagree on at least a $`1/\ell`$ fraction of labels.

Fix a positive integer $r$ and a constant $A\ge1$. There is a common function $`\lambda:[0,1]\to[0,1]`$, depending only on $r,\theta$, equal to one through $\theta/2$ and zero from $\theta$ onwards, with the following property. Let $T(x)$ be any observation determined by a decision tree of depth at most $Ars$, and let $v$ be any function of two arguments with values of norm at most one in a finite-dimensional real Euclidean space. Set
```math
\psi(x)=\lambda(\gamma(x))v(F_x,T(x))\quad(x\in G),\qquad
\psi(x)=0\quad(x\notin G).
```
For the orthogonal projection $`P_d`$ onto product Walsh degrees at most $d\ge r$, we have
```math
\|\psi-P_d\psi\|_U\le
\left(\frac{Crs}{d}\right)^{r/2}.\qquad (1)
```
The norm is root mean square under the uniform product law $U$. The constant depends on $A,K'$ alone. In particular $r$ may grow. There is no bound on the number of possible full maps or on their label width.

## Detecting all the differences on one face

For any vector function $u$ define
```math
S_r(u)=\sum_{|J|=r}\mathbb E_{x_{\bar J}}
\left\|2^{-r}\sum_{x_J}\chi_J(x)u(x)\right\|^2
=\sum_I\binom{|I|}{r}\|\widehat u_I\|^2 .
```
Here $\chi_J$ is the product of signs on $J$. Summation over the face retains only characters with $`J\subseteq I`$. Their restrictions after multiplication by $\chi_J$ have distinct characters on the remaining sites. Orthogonality proves the identity.

Fix one such face. Sample $`b=\lceil 8\ell r\rceil`$ independent uniform labels. With probability at least $1/2$ they distinguish **all** pairs of good words of different full maps on this face, by light replies on both ends. Each pair is separated by one test with probability at least $`1/\ell-2\theta`$. Union bound over at most $`4^r`$ pairs. The same distribution of samples works on every face. No one simultaneous sample across all faces is required.

For a fixed sample let $H(x)$ be the unit basis vector recording $T(x)$ and all sampled clipped replies, with a symbol for heavy. This whole vector is computed in at most $`Ars+bs`$ reads. On a successfully separated face, equal records at good words imply the same value of $v$. Group the signed sum defining the face coefficient of $\psi$ by record. Each group contributes its scalar coefficient for $`\xi(x)=\lambda(\gamma(x))H(x)`$ times a fixed vector of norm at most one. Bad words have zero weight. Cauchy–Schwarz over at most $`2^r`$ groups bounds the squared coefficient by $`2^r`$ times the squared coefficient for $\xi$. Average over samples using success at least $1/2$, and sum over faces. This gives
```math
S_r(\psi)\le 2^{r+1}\mathbb E_{\mathrm{sample}} S_r(\xi).\qquad (2)
```
Only the number of vertices in the face enters the separation calculation. The coefficient vector $H$ has degree at most $`Ars+bs`$ by leaf expansion.

## A scalar cutoff with a summable approximation

For clarity we prove the dependence on $r$. Let $a=r+2$. Form $\lambda(t)$ by averaging the indicator of $`t\le\theta/2`$ translated to the right by a sum of $a+1$ independent uniform real variables in $`[0,\theta/(2(a+1))]`$. It has the stated plateau and support. It has $a$ continuous derivatives and
```math
\|\lambda^{(j)}\|_\infty\le (4(a+1)/\theta)^j\quad(0\le j\le a).
```
Indeed leave one averaging operation to make the initial step continuous and differentiate $j$ of the others once each. Each differentiation replaces an interval average by a difference divided by its length.

Put $`g(t)=\lambda((1+\cos t)/2)`$, even and periodic. For some $C_0$ depending only on $\theta$,
```math
\|g^{(a)}\|_\infty\le (C_0 r)^a .
```
To see this expand by differentiating the composition. The terms are indexed by partitions of the $a$ derivative positions into $j$ nonempty sets. Each set gives one derivative of the inner function bounded by one, with the outer derivative of order $j$. The indexing follows by adding the new derivative either to a present set or to a new singleton. There are at most $`\binom aj j^{a-j}`$ partitions, by marking the least member of each set and assigning the other indices to those representatives. The binomial theorem gives the displayed bound since $a\le3r$.

Integrating by parts $a$ times bounds the absolute Fourier coefficient at nonzero frequency $n$ by $`(C_0r/|n|)^a`$. The series converges absolutely to $g$ by Fourier uniqueness for continuous periodic functions. Truncating after frequency $L$ has uniform error at most
```math
\frac{2(C_0 r)^a}{(a-1)L^{a-1}} .
```
Evenness makes this a polynomial of degree at most $L$ in $`(1+\cos t)/2`$, by the cosine recurrence. For $`L_j=2^j\lceil 2C_0r\rceil`$ we obtain polynomials $p_j$ of these degrees with
```math
\|\lambda-p_j\|_\infty\le C_1 2^{-j(r+1)} \qquad(j\ge0)
```
on $[0,1]$, with $C_1$ independent of $r$. This elementary continuous cutoff differs from shifting a discrete cutoff across a selected conjunction in [the earlier width estimate](../bit-redundant-seeds/width.md).

## Combining the bounds

Since $\gamma$ averages the heavy indicators of clipped trees, its degree is at most $s$. Decompose $\xi$ into $`p_0(\gamma)H`$ and the successive terms $`(p_{j+1}-p_j)(\gamma)H`$ for $j\ge0$. The first has norm bounded by a constant and degree at most $`C_2rs`$. Each later term has norm at most $`2 C_1 2^{-j(r+1)}`$ and degree at most $`C_2 2^jrs`$ for a suitable common $C_2$.

The square root of $S_r$ is a seminorm. On functions of degree at most $L$ it is at most $`\sqrt{\binom Lr}`$ times the product norm. Since $`\binom Lr\le(\exp(1)L/r)^r`$, the later terms contribute at most
```math
2C_1(\exp(1) C_2 s)^{r/2}
\sum_{j\ge0} 2^{-j(1+r/2)}
```
to the seminorm. The geometric sum is at most two. The cube is finite, so passage from partial sums to the limit is valid. Including the first term gives $`S_r(\xi)\le(C_3s)^r`$ for a fixed $C_3$. Use (2) and $`\binom{d+1}r\ge(d/r)^r`$ to obtain (1).

The proof relies on the **same** nonzero amplitude function on the good part for all states under comparison. The temporary transcript may change even when the full map does not. Its own cap appears in $A$, separately from all information that is a function of the full map.

## Verification

[Faces.lean](Faces.lean) checks the signed group sum inequality for vector-valued records, the passage to a random sample succeeding with probability at least one half, projection from a weighted energy bound, and the scalar recurrence used when transferring an approximate update. All five trust-zero reports on the pinned Lean version with warnings fatal use only `propext`, `Classical.choice` and `Quot.sound`. The face identity, simultaneous distinction on the chosen face, cutoff, approximation and tail calculation are hand arguments.

[check_faces.py](check_faces.py) compares the two moment formulas with integer weights on all 665 positive-dimensional faces of a six-bit cube. It verifies grouping for 33,758 separating pairs of tests and records 8,802 nonseparating ones omitted from the grouping inequality. The test uses a small illustrative taper and unmasked test choices that avoid the two possible erasures. It also checks 1,830 inequalities for the counts of set partitions.
```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-control-prediction/check_faces.py
```
