# A small price space that still needs the full counting rate

**Supervisor working proof · [signed](../../../../../OBLIGATIONS.md) · new obstruction to repair.** Let $C_n$ be the hull of all binary words in their singles and distinct pair products, $`D_n=n(n+1)/2`$, and $h_n$ its support. I use a linear subspace of prices, or equivalently a linear image of $C_n$.

**Claim.** For every fixed $`0\lt \epsilon\lt 1`$ and every sufficiently large $n$, there is an injective linear map $`J:\mathbb R^q\to\mathbb R^{D_n}`$ with
```math
 q=O(n^{1+\epsilon}),\qquad
 \log_2 N(J^\top C_n)=\Omega_\epsilon(n^2\log_2 n),                 \qquad (1)
```
where $N$ counts nonempty faces. One homogeneous signed circuit computing $`h_n(Jv)`$ for all real $v$ still needs $`\Omega_\epsilon(n^2\log_2 n)`$ physical binary maxima, with arbitrary affine wiring, skips, depth, reuse and redesign. A uniformly bounded absolute error also suffices for this conclusion by dividing every signal on scaled inputs by the scale and passing to the limit.

The [application below](#one-child-and-the-cost-of-changing-its-readings) reduces the comparison cost of hiding a slice with this much nonlinear work to $`O(m^{1+\epsilon})`$ on an equivalent supplied parent of length $m$. The obstruction survives changes of the entire proposed child if measured in *independent readings outside the proposed span*. It does not price how many extra slots are needed when all old ones may be reassigned. The unrestricted rates for $G$ and $V$ remain **Open**.

## 1. Why a small price space is useful

In the [reviewed prefix count](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` each selector can choose one permutation of a bank of payload bits. I instead use two selector banks. Each selector pair can specify an independent integer, written in many digits. The difficult part is letting the second bank choose **which** linear reading of a shared set of bits supplies that integer while forcing all other readings to zero.

The construction has $t$ first selectors, about $b$ second selectors and $g$ blocks of about $b$ bits each. One block supplies order $\log b$ bits of the chosen integer. This gives order $`tbg\log b`$ bits of face information from order $tb$ price coordinates. The saving in labels comes from sharing the variables used to store the digits across many second selectors.

## 2. Signs with a separate choice of fibers for each row

Fix a positive integer $a$ and write
```math
 k=128a,\quad b=2^k,\quad s=16a,\quad h=4a,\qquad
 \mathcal A=\{j\in\mathbb F_2^k:k/2-a\le |j|\le k/2\}.
```
Here $`|j|`$ is Hamming weight. For large $a$, $`|\mathcal A|\ge b/4`$. A uniform weight has variance $k/4$, so the probability of being more than $a$ from its mean is at most $32/a$. Use symmetry on the remaining interval.

For each row $`j\in\mathcal A`$ let $S_j$ consist of the first $s$ zero positions of $j$. Let $\mathcal S$ denote the distinct sets so obtained. The following two binomial estimates suffice.
```math
 |\mathcal S|\le {k\choose s}\le 4^s(5/4)^k \lt  2^{3k/4},\qquad
 \sum_{\ell=0}^{a}{s\choose\ell}\le 4^a(5/4)^s \lt  2^{s/2}.
```
Both follow by expanding the indicated powers and using $`(5/4)^8\lt 8`$.

Choose a binary $`h\times s`$ matrix such that every nonempty sum of its rows has weight greater than $a$. For independent uniform entries each such sum is uniform on the $s$-cube, and the chance of any failure is less than $`2^{h-s/2}\lt 1`$. Fix it once. For each $`S\in\mathcal S`$ let $P_S$ act by this matrix on the indicated positions in increasing order. It maps $`\mathbb F_2^k`$ onto $`\mathbb F_2^h`$ since its rows are independent.

Write $`\chi_j(x)=(-1)^{j\cdot x}`$. The key identity for $`j,j'\in\mathcal A`$ and **any** real function $r$ on the $h$-cube is
```math
 \frac{2^h}{b}\sum_{x\in\mathbb F_2^k}
  \chi_{j'}(x)\chi_j(x)r(P_{S_j}x)
   ={\bf1}_{j'=j}\sum_{u\in\mathbb F_2^h}r(u).                    \qquad (2)
```
For the diagonal use the common fiber size $`b/2^h`$. For distinct rows, $`j+j'`$ cannot be in the row space of $`P_{S_j}`$. A nonzero member of that space is supported on zeros of $j$ and has weight greater than $a$. Adding it to $j$ would take the weight above $k/2$. Thus some vector in the kernel pairs to one with $`j+j'`$, by elementary linear duality. Translation by it preserves the fiber and reverses the sign. This proves (2).

## 3. Realizing the readings on binary labels at quadratic degree

Use binary labels $`X_i`$ for $`1\le i\le t`$ and $`Z_j`$ for $`j\in\mathcal A`$. Require exactly one from each bank to be one. In block $`l=0,\ldots,g-1`$ use binary digits $`R_{l,S,d}`$ for $`S\in\mathcal S`$ and $`0\le d\lt h`$. They must be zero unless the selected row $j$ has $`S_j=S`$. Choose disjoint sets $`B_d\subseteq\mathbb F_2^h`$ of sizes $`2^d`$. Their sizes sum to $`2^h-1`$.

For every position $`x\in\mathbb F_2^k`$ define linear readings
```math
 A_x=\sum_{j:\chi_j(x)=1} Z_j,\qquad
 D_{l,x}=\sum_{S,d:\ P_Sx\in B_d}R_{l,S,d}.
```
Both are binary under the requirements. Give each $`(l,x)`$ one further binary label $`Y_{l,x}`$, required to equal $`A_x D_{l,x}`$. The functions
```math
 F_{j'}=\frac{2^h}{b}
 \sum_{l=0}^{g-1} 2^{hl}\sum_x\chi_{j'}(x)(2Y_{l,x}-D_{l,x})
```
are **linear** in the labels. For selected row $j$, $`2Y_{l,x}-D_{l,x}=\chi_j(x)D_{l,x}`$. Apply (2) to the function taking value $`R_{l,S_j,d}`$ on $B_d$ and zero on the leftover point. It follows that
```math
 F_{j'}={\bf1}_{j'=j}\sum_{l,d}2^{hl+d}R_{l,S_j,d}.               \qquad (3)
```
Thus any integer from zero to $`2^{hg}-1`$ occurs on the selected row with every other reading exactly zero. Only $`t+|\mathcal A|+g(b+h|\mathcal S|)`$ binary labels have been used.

**One common penalty.** Every requirement can be imposed by a single fixed quadratic score, independent of the desired integers. Start with
```math
 C_1=(\sum_i X_i-1)^2+(\sum_j Z_j-1)^2,\qquad
 C_2=\sum_{l,S,d} R_{l,S,d}\big(1-\sum_{j:S_j=S}Z_j\big).
```
Let $C_3$ sum $`uv-2uw-2vw+3w`$ over $`(u,v,w)=(A_x,D_{l,x},Y_{l,x})`$. For binary inputs this is zero exactly at the product and positive otherwise. $C_2$ is nonnegative given the first requirement and $C_3$ is nonnegative given the first two. They need not have these signs earlier. Choose integer bounds $`M_i\ge\max|C_i|`$ on all words, for instance sums of absolute coefficients. Then
```math
             C=(1+M_3)((1+M_2)C_1+C_2)+C_3
```
is zero exactly on the required words and at least one elsewhere. At the first failure an integer deficit of one dominates the possible negative next term. This ordering prevents invalid selectors from profiting by using nonbinary product inputs.

## 4. Counting different faces after projection

Independently assign any allowed integer $`a_{ij}`$ to every selector pair. Use the score
```math
  -L C-\sum_j F_j^2
    +2\sum_{i,j} a_{ij} X_i F_j-\sum_{i,j} a_{ij}^2 X_i Z_j .       \qquad (4)
```
Fix $L$ larger than the absolute value of the part after $-LC$ over the finite sets of all words and all choices of integers. The same $L$ works throughout. Reduce bit squares to singles and drop constants. This is a genuine price, varying in the span of **one fixed vector** for the first two terms and at most $`2t|\mathcal A|`$ further vectors. Take the columns of $J$ to be a basis of this span.

Before dropping constants every invalid word loses to zero. A valid word selecting $i,j$ with integer $v$ scores $`-(v-a_{ij})^2`$. Each selector pair can attain zero. When two arrays differ at $i,j$, the first array's winning word for that pair loses strictly for the second. Its **projected point** therefore belongs to the first projected face and cannot belong to the second, since both scores come from prices in the image of $J$. This argument does not require the projection to separate all words. We have
```math
            \log_2 N(J^\top C_n)\ge t|\mathcal A|hg .                \qquad (5)
```

Put $`a=\lfloor\epsilon\log_2 n/128\rfloor`$, $`t=\lfloor n/4\rfloor`$ and $`g=\lfloor n/(4b)\rfloor`$. Eventually $`b=o(n)`$, $`h|\mathcal S|=o(b)`$, so the count of labels fits inside $n$. Leave the rest unpriced. As $`bg=\Theta(n)`$, $`h=\Theta_\epsilon(\log n)`$ and $`|\mathcal A|\ge b/4`$, (5) proves (1).

At any price an entire record of strict left, strict right and tied slots determines the circuit's directional derivative in **every** direction. For a support function this derivative is the support of the maximizing face, which determines that face. This applies directly in the projected space. Hence $G_J$ maxima for the projected support require $`3^{G_J}\ge N(J^\top C_n)`$. This is the ternary argument in the cited review. It needs no generic tie-breaking.

## One child and the cost of changing its readings

Return to the unrestricted parent at length $m$ and use $`k_0=\lceil 2\log_2(m+1)\rceil`$ register labels. The child has $`n=m-k_0`$ labels. This $k_0$ is unrelated to the sign dimension $k$ in the construction. Choose $`p=\lfloor n/2\rfloor`$ weighted labels and the probes exposing the completions of the register to their weighted sum. All remaining $n-p$ labels, called the free group, can vary with the weighted labels and register zero among the winners. Every probe thus has zero price on every single and pair within the free group. The empty word wins and changing just the low register bit loses, so the price of that bit is strictly negative. As in the [checked list argument](../tickets/ir-check-lists/review.md) at `c1a800900120086390a9e19579d1fa20d8e64c04`, each probe separately gives a whole derivative for all real child prices.

Reserve one free selector and take $`d=n-p-1`$ free labels for (1) at length $d$. Use only their price block $w$ in the following substitution. Let $P$ be a fixed linear left inverse of $J$, $H$ the positive part, $s$ the selector singleton price and $z$ the low register singleton price. Form
```math
  L_*=H(s),\quad E=H(\min(L_*,H(-z))-L_*),\quad v=Pw,\qquad
  w'=w-Jv+J\big(H(v-E)-H(-v-E)\big).                              \qquad (6)
```
In vector expressions subtract $E$ in every coordinate. On **every parent input** $E=0$, so $w'=w$. Feed one old graph only through this modified block and pass all other prices unchanged. The total excess over the supplied graph is
```math
                 K=4+2q=O_\epsilon(m^{1+\epsilon}).
```
The two maps $P,J$ are fixed raw linear maps and require no comparisons.

Mix operations on their current inputs with unit weight on each probe of a sublist of size $l$ and weight $1-l$ on the base at zero. Use the same direction embedding into the retained prices for all probes. On the child slice $`s=1,\ w=Jv`$ with all other prices zero, the mixed control is $`E=l-1`$ for $`l\ge2`$. Indeed the minimum in (6) gives the first slot at every probe, whereas the tied base minimum gives zero on these inputs. The final control hinge is tied at all centers. Every coordinate hinge in (6) is also tied at every center. Consequently, throughout $`\|v\|_\infty\lt 1`$, both vector hinge outputs vanish, $w'=0$, and the old graph sees a constant input. The mixed graph's signals are all affine on this open box. The true scalar there is $`1+h_d(Jv)`$.

Let $V_0$ contain precisely the span of these computed signals and the raw child coordinates. For **every** other graph computing the exact smaller support let $X$ be the span of its signals and those same raw coordinates. Then
```math
             \dim\big(X/(X\cap V_0)\big)
                \ge G_J=\Omega_\epsilon(m^2\log m).                  \qquad (7)
```
Here $G_J$ denotes the minimum for the section at length $d$. Take right derivatives on the slice at zero modulo linear functions. This is a linear map of signal spaces annihilating $V_0$. Its rank on $X$ is at least $G_J$. In gate order implement a basis of the derivative readings modulo raw directions and substitute all dependencies at every consumer. This yields a single graph for $`h_d(Jv)`$ on **all** directions with at most that rank many maxima. This is [the retained-space test](retained-space.md) at `a01653772a186b41578304cfaf87e71b725326b8` with the smaller price section in place of the full block.

For final correction from fixed mixed signals, (7) forces at least $G_J$ extra comparisons, even with arbitrary signed access to every wire. With full redesign those readings may occupy reassigned slots. If $W$ contains $V_0$ and the scalar and adds $j$ dimensions, the largest generated subspace inside $W$ already contains $V_0$. No extension retaining it can finish with cost at most $`\dim(W/L)+B`$ when $`j+B\lt G_J`$, where $L$ is the raw span. This covers any $`j+B=o(m^2\log m)`$, even if $W$ includes unbuilt signals.

**Signed extension.** The same proof works with the [signed marker](adaptive-markers.md#distinguishing-signed-combinations-on-the-entire-grid) at `793807a20157c764d115624ba8cbbe33c2c5e946` in place of the four control comparisons. Use at most $r$ distinct weights, one center per weight in the specified near-square neighborhoods. The excess becomes $`O(m^{1+\epsilon}+rm\log m)`$. For arbitrary real affine weights except the base or one probe with coefficient in $[0,1]$ and compensating base, the mixed $E$ is positive on the slice and the argument uses the box of radius $E$. No uniform radius is needed. This extension uses the prior signed marker proof and has no independent verdict.

## Record comparison and limit of the result

Start from a minimum of size $M=G(m)$. For $`Q`$ nominal linearizations and final-only repair cost $R$, charging all retained comparisons gives net loss $`Q-K-R`$. For fixed $`0\lt \epsilon\lt 1`$ the ordinary construction costs $`o(m^2/\log m)`$ yet requires $`R=\Omega_\epsilon(m^2\log m)`$ for **all** ordinary sublists of size at least two. This includes the entire controlled range $`Q=\Theta(m^2/\log m)`$ and indeed any $`Q=o(m^2\log m)`$. It does not assume that all large lists are in that range.

To ensure the stated controlled range is reached, use $p+1$ affinely spanning weights with generic probes chosen after the graph. The [harmonic count and first crossing](retained-space.md#a-scalable-test-with-little-excess) still apply. With $`T=\lceil p(n-p)/(4H_{p+1})\rceil`$ for the harmonic number $`H_{p+1}`$, either a single probe on the unwrapped graph already saves $T/2$ maxima, or all individual counts after insertion are below $T$ for large $m$. In the latter case the first crossing gives $`T\le Q\lt 2T`$ and uses at least two probes. At putative strict records tending to zero for $`f(m)=m^3/\log_2^2(2m)`$ the first case would already win since $`M(1-f(n)/f(m))=o(T)`$.

**Escape.** Setting the control to zero internally or just passing $w$ to the old graph costs no comparison. It can change every subsequent reading and defeat this slice test. The inserted part is removable at zero net gain relative to the original representation. An ordinary derivative of the old graph still gives the full smaller support. A successful internal argument must price one complete redesign against [the record margin](../../../SPRINT.md#the-test-at-a-hard-length), including $`Ak_0M/m`$ as a sufficient loss for arbitrarily large fixed degrees $A$ and a uniform fraction of $M$ for the stronger iteration. The large change of span alone provides neither. There is no sum over alternative descendants and no claim for the independent two-lift rate.

## Evidence and scope

The two selector banks, shared digit readings and application to the repair test are supervisor arguments. The face recovery argument is from the linked historical review, and the control and linear cost calculation build on the earlier slice results. Orthogonality of binary characters, the union bound and the quadratic product penalty are elementary ingredients. No disjoint stable Boolean input blocks are assumed. See the [hour-two comparison](2026-12-31-171230-hour-two.md#review-attribution-and-coverage). Priority and independent review are open.

[PriceSection.lean](PriceSection.lean) checks the translation cancellation given its sign and fiber hypotheses, diagonal normalization, product and penalty implications, score and hiding identities. All nine declarations passed on Lean 4.19.0 with no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. The choice of the binary forms, their application, label and face counts, circuit differentiation and asymptotics are hand proofs.

[Finite controls](section_checks.py) use separate small versions of the construction. With six sign coordinates, 35 eligible rows, two digit blocks and 16 possible integers, all 19,600 readings agree, including 19,040 off the chosen axis. With two sign coordinates, two first selectors, two second selectors and one digit block, all 1,024 words were checked. Singleton and doubleton interpolation recovers the price coordinates up to a common translation and 16 different arrays give 16 different maximizing faces. The asymptotic conclusion uses the proof above.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/reports
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/PriceSection.lean")
python3 -B "$d/section_checks.py"
node graph/github_math.cjs "$d/price-section.md"
```
