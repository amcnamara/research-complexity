# Sharp affinity and private message cost for even triples

DEPEND · j20-depend-parity-rate · 20 December 2026 · start `9295267ca`. Hand proof with partial formal and exact checks. Independent verification and literature priority open.

## Decision and resource

**Cross-triple interactions do not improve the exponential rate.** At whole-word TV error $`1/8`$ the minimum fixed message length is $`n\log_2(4/3)+O(1)`$ bits. The converse allows every pair edge between the $`3n`$ visible bits, arbitrary strengths depending on length and label, and probability on illegal words.

Let $`E=\{000,011,101,110\}`$, $`G_n=E^n`$, and $`P_n`$ uniform on $`G_n`$. A component $q$ belongs to the closure of the family proportional to $`\exp H`$ for real quadratic scores $H$ on the full binary cube, including arbitrary fields. No auxiliary sites. A single known request specifies $`P_n`$ exactly. A private encoder draws and sends one of $M$ labels. The decoder sees just the label and draws one word from the associated component. There is no common seed, observation of target samples or side information. Computation, parameter description and private randomness are free. The output law is an arbitrary mixture of $M$ components, and any such mixture is realized with $`\lceil\log_2 M\rceil`$ bits by using the mixture weights at the encoder. The component restriction is essential for a known request.

Define affinity by $`\mathcal A(P,q)=\sum_x\sqrt{P(x)q(x)}`$. For all $n$,

```math
 F_n=\sup_q\left(\sum_{x\in G_n}\sqrt{q(x)}\right)^2=3^n,  \qquad \sup_q\mathcal A(P_n,q)=(\sqrt{3}/2)^n. \qquad (1)
```

This quantity multiplies exactly under concatenation even if all cross edges are added. The product benchmark is achievable with no cross edges. It also applies with arbitrary prescribed parities after bit flips.

The initial checkpoint predicted a gain from a finite joint quadratic face with more than $`3^k`$ legal maximizers and no illegal ones. The registered falsifier was a sharp tensor bound allowing leakage. Prior exposure included the [general support obstruction](j20-depend-boundary.md#product-obstruction-with-arbitrary-leakage) `f3dbb7244`, the [four-state maximizer comparison](../information-dec20/i20-mix-zeros.md#a-finite-maximizer-test-for-even-triple-parity), and the translation benchmark. Equation (1) falsifies the prediction. The earlier support obstruction gives an unspecified exponential loss here. Indeed at one triple the four legal and four illegal letters give the same sum of every quadratic, so the whole legal set cannot be exposed by such a score.

## Two replicas and the matching bound

Work with positive components. The supremum is unchanged by continuity and $`F_n\le4^n`$ by Cauchy–Schwarz. Draw $`X,Y`$ independently from $q$. Their bitwise difference $`S=X\oplus Y`$ must belong to $`G_n`$ if both are legal. For $`s\in G_n`$ put

```math
 a_s=\sqrt{\Pr(S=s)},\qquad q_s(x)=\frac{q(x)q(x\oplus s)}{a_s^2},  \qquad b_s=\sum_{x\in G_n}\sqrt{q_s(x)} .
```

Since $`G_n`$ is closed under bitwise addition modulo two, expanding the square counts all ordered legal pairs once. Thus

```math
 \left(\sum_{x\in G_n}\sqrt{q(x)}\right)^2  =\sum_{s\in G_n}a_s b_s,\qquad \sum_{s\in G_n}a_s^2\le1. \qquad (2)
```

The last inequality charges the original probabilities, with no renormalization onto legal words.

At fixed $s$, coordinates split into agreements $A$ and disagreements $D$. With spins $`\sigma_i=(-1)^{x_i}`$ and $`z_i=(-1)^{s_i}`$ the conditional log score up to a constant is

```math
 \sum_i h_i(1+z_i)\sigma_i+  \sum_{i\lt j}J_{ij}(1+z_i z_j)\sigma_i\sigma_j .
```

Every pair crossing the split disappears. Hence $`q_s=q_A q_D`$ is a product of two quadratic laws, each permitting arbitrary internal interactions. This is the [agreement-mask identity](../information-dec20/i20-mix-positive.md#two-independent-copies-and-their-agreement-mask). [Houdayer, section 2.1](https://arxiv.org/pdf/cond-mat/0101116#page=2) uses the related two-replica cancellation for energy-preserving cluster moves.

Let $d$ count the changed triples of $s$. Each has exactly two changed bits. The agreement coordinates consist of $`n-d`$ intact triples $v$ and $d$ single bits $u$. The disagreement coordinates $w$ consist of $d$ pairs. Write $`\pi(w)`$ for their vector of binary parities. Legality is exactly $`v\in G_{n-d}`$ and $`\pi(w)=u`$. Define

```math
 L_u=\sum_{v\in G_{n-d}}\sqrt{q_A(u,v)},\qquad  R_u=\sum_{w:\pi(w)=u}\sqrt{q_D(w)} .
```

Pinning $u$ leaves a quadratic law on the intact triples. Each parity class in the other sector has exactly $`2^d`$ words. Therefore by definition of $`F_{n-d}`$ and by Cauchy–Schwarz respectively,

```math
 L_u^2\le F_{n-d}\sum_v q_A(u,v),\qquad  R_u^2\le 2^d\sum_{w:\pi(w)=u}q_D(w).
```

The first probability sum uses **all** intact words. Each family of probability sums totals one over $u$. A second Cauchy–Schwarz gives

```math
 b_s^2=\left(\sum_u L_uR_u\right)^2  \le\left(\sum_u L_u^2\right)\left(\sum_u R_u^2\right)  \le 2^d F_{n-d}. \qquad (3)
```

## Closing the recursion

Start with $`F_0=1`$. Apply Cauchy–Schwarz to (2), then (3). The zero mask contributes at most $`F_n`$ since $`q_0`$ is proportional to $`q^2`$ on the full cube. For the other masks $`n-d\lt n`$ and there are three possible changed pairs per changed triple. Taking the supremum of the fourth power and applying induction gives

```math
 F_n^2\le F_n+\sum_{d=1}^n\binom nd 6^d F_{n-d}  \le F_n+9^n-3^n. \qquad (4)
```

Equivalently $`(F_n-3^n)(F_n+3^n-1)\le0`$, so $`F_n\le3^n`$ for $`n\ge1`$. For equality, use the uniform product on triples of Hamming weight two. This is the limit as $t$ tends to infinity of the laws with score $`-t\sum_i(\sum_{j=1}^3 x_{ij}-2)^2`$. It has $`3^n`$ equiprobable legal words. This proves (1).

## Exact faces and an independent counting argument

In particular the largest legal-only set of global maximizers of a quadratic has size $`3^n`$. Scaling the score gives the uniform law on that set, to which (1) applies. Conversely every component support is such a maximizing set if wholly legal. Indeed, on a convergent sequence of positive approximants subtract the score at one support word. The restrictions to the support converge to finite log ratios. Subtract a bounded quadratic lift of each restriction, using a fixed linear right inverse on the restriction image. The resulting scores vanish on the support and tend to minus infinity elsewhere. Any sufficiently late score works.

Here is a separate check for maximizers alone. Let $`C\subseteq G_n`$ be the set of all maximizers. Take any four members with bitwise sum zero modulo two. Each column is constant or balanced. Complementing all balanced columns preserves every column sum and every pair product sum over the four rows. For two balanced columns this follows by expanding $`(1-x)(1-y)`$, and a constant column only uses the other sum. Hence the total score is unchanged and all four outputs are still maximizers. No triple can have all four legal letters among the input rows, since its three columns would all be complemented and the outputs there would be illegal.

Fix a nonzero $`s\in G_n`$. Any two pairs $`(x,x\oplus s)`$ and $`(y,y\oplus s)`$ in $C$ give such a quadruple. On a changed triple their unordered letter pairs must coincide, since different pairs with the same nonzero difference are disjoint. There are therefore at most $`2^d`$ first-word patterns on changed triples. Pinning one occurring pattern leaves exactly a legal-only maximizer set on the unchanged triples. By induction this bounds the number of first words for that mask by $`2^d3^{n-d}`$. Summing over differences, with $`|C|`$ for zero, gives (4) with $`|C|`$ in place of $`F_n`$ on the far left and right. The base case is the empty word. This counting proof by itself does not control leakage.

## Mixture rate at fixed whole-word error

Let $`M_n(\epsilon)`$ be the least label count attaining TV at most $`\epsilon`$. For $`Q=\sum_{j=1}^M p_jq_j`$, square-root subadditivity, (1) and $`\sum_j\sqrt{p_j}\le\sqrt M`$ give

```math
 1-\mathrm{TV}(P_n,Q)\le\mathcal A(P_n,Q)\le\sqrt M(\sqrt{3}/2)^n. \qquad (5)
```

For the upper bound translate the weight-two product face independently $M$ times by uniform elements of $`G_n`$, using bitwise addition modulo two. Each translate remains a product quadratic component in the closure. At a fixed legal word, one translated law takes the value $`3^{-n}`$ with probability $`(3/4)^n`$ and zero otherwise. Its mean is $`4^{-n}`$. Taking the standard deviation of the empirical average to bound the mean absolute error and summing over legal words gives expected TV at most $`\tfrac12\sqrt{((4/3)^n-1)/M}`$. Fix a list attaining this bound. Randomness in choosing the list is unnecessary at simulation time.

For $`n\ge1`$ and $`0\lt \epsilon\lt 1`$ we have proved

```math
 (1-\epsilon)^2(4/3)^n\le M_n(\epsilon)  \le\left\lceil\frac{(4/3)^n-1}{4\epsilon^2}\right\rceil . \qquad (6)
```

At $`\epsilon=1/8`$ the lower prefactor is $`49/64`$ and the upper multiplier before rounding is $`16`$. Thus below $`\log_2(4/3)`$ bits per triple by any fixed positive gap the overlap vanishes exponentially. Above it the error can decay exponentially. Concatenating two finite menus multiplies counts and adds at most their TV errors by coupling. Equation (5) applies even when the joint decoder discards this product structure. This settles the exponential cost comparison while leaving the minimum finite count and the exact zero-error rate separate.

## Prior work and scope

[Cuff, Corollary VII.2, equations (106)–(109)](https://arxiv.org/pdf/1208.4415#page=16) already gives the upper rate by using the translation as input and a uniform word in its translated face as channel output. Information density on the joint support is the constant $`n\log_2(4/3)`$. Direct variance retains the subtraction of one in (6). That achievability statement puts no converse bound on the best choice of a different channel for every length. Here arbitrary alternative conditional laws per message are allowed within the entire visible quadratic family. The key additional step is the uniform square-root bound (3) and its self-consistent closure (4).

The [fixed-group reduction](j20-synth-face-rate.md) `d150e7c15` converts largest legal face sizes into the rate for fixed group caps, including label-dependent partitions. The face count above supplies its input. That comparison independently handles bounded groups. Equations (1)–(5) bypass a fixed cap and a small-exponent limit. The [proper-feature maximizer test](../information-dec20/i20-mix-zeros.md#a-finite-maximizer-test-for-even-triple-parity) permits products of two local degree-two features on different triples, potentially degree four overall. The cancellation here requires degree at most two overall. The [bounded-group positive parity result](../information-dec20/i20-mix.md) and [weak-bias obstruction](../information-dec20/i20-mix-positive.md) treat positive targets and reverse second moment. Their noisy parity question remains separate. No shared-seed, hidden-site, learning or computational guarantee follows. A changed target or decoder that breaks the matching identity would require a new test. No priority claim or resolution of an external open problem is asserted.

## Checks and replay

An exploratory bounded-coefficient face search gave no improvement at two triples and timed out at three. No optimizer output is used. The [integer replay](j20-depend-parity-rate.py) checks 16 laws through four triples, including dense positive scores, sharp faces and approximations, 1,360 masks, 4,329,600 factorization equalities and 4,160 ordered quadruples. The [Lean file](j20-depend-parity-rate.lean) checks the crossing cancellation, the matching Cauchy–Schwarz step given sector bounds, the sum of mask weights, the zero-mask correction, the final quadratic inequality and strong induction over all lengths. In `EvenRate.allLengths` the index set is the family of positive components, the least upper bound of fourth powers is $`F_n^2`$ by (2) and continuity of squaring on a bounded nonnegative interval, and a changed mask supplies $`k=n-d`$ and $`D=2^d`$ by (3). Lean 4.19.0 with trust zero reports only propositional extensionality, classical choice and quotient soundness. The conditional law construction, interpretation of masks, instantiation of the supremum hypotheses, face argument and simulation bounds are by hand.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-parity-rate.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-parity-rate.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
