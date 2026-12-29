# Producer information when the decoder gets just two scores

**Candidate for compare.** Use the [brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc` and the [previous entropy experiment](../l3-weak-cuts/decision.md) at `0290388e5ba7ff4cd88fd8e5ebc6799e9c8cfdf6`. Unless otherwise specified earlier work here is pinned at `77d71c52ed51a82868366351b5d57d7dd562aa7a`. The [fixed graph and three premises](../l3-weak-cuts/host.md#experiment-and-premises) are unchanged. Keep the ordered split Lift2 graph, request matching and order, constants and singleton charge at the first core vertex. For order $v$ write $P=16v$, $\ell=\log_2 P$, $L=\log_2\ell$. A positive in $U$ contains a coherent binary edge row. A negative in $V$ is covered by common two-entry edge tables satisfying local parity equal to charge. Require exact answers on both full closures. Gap behavior is free. Binary AND, OR and unary NOT gates each cost one including complements and shared producers counted physically once. Constants, raw inputs, fan-out, depth and wires are free. The literal cap is $P^8$.

Let $X,Y$ be the two full signs intersected with $`Z=\{F_-=0,F_+=1\}`$ for the [reviewed regional pair](../l3-review-projections/review.md). Its $O(P^{7/2})$ gates and $\ell-L+O(1)$ NOTs alone decide outside $Z$ on the promise. There is no supplied residual bit. Write

```math
 a=\sum_{i=1}^T A_i,\qquad b=\sum_{i=1}^T B_i,\qquad
 D_i=A_i-B_i,\qquad d=a-b ,
```

where $T=O(P)$, the producers are raw positive circuits and $B_i\le A_i$ everywhere. Only the two unary tables for $a,b$ may reach the signed decoder. Even those tables may have **unrestricted communication**. Use the stipulated order condition

```math
           a(x)\le a(y)\ \Longrightarrow\ b(x)\lt b(y)
           \qquad(x\in X,\ y\in Y).                                  \qquad (1)
```

It is an assumption on the representation. For example an arbitrary signed decoder could instead negate a bit of the first count. Mere decodability does not imply (1).

## Conflict count and physical conversion

Take all intervals $(b(x),b(y)]$ for pairs in (1) with $a(x)\le a(y)$. Write $R$ for the maximum number of disjoint intervals. The greedy procedure taking the smallest remaining right endpoint and deleting all intervals containing it gives $R$ hitting points $t_1\lt\cdots\lt t_R$. Indeed the chosen intervals are themselves disjoint, since each surviving interval starts at or above the point just taken. This is the [ordered-sign principle](../../reports/2026-12-28-ordered-signs.md) applied to the scores.

Disjoint conflicts in increasing order give a chain of $R$ falls on the two unary counts. The positive and negative in each pair have both coordinates ordered. Between successive pairs $b(y_j)\le b(x_{j+1})$ forces $a(y_j)\lt a(x_{j+1})$ by (1). Along this chain the word of actual NOT inputs of any decoder is nondecreasing in lexicographic order, with a strict increase on every fall. Until the first differing digit all earlier NOT outputs are fixed and the next input is monotone. With no difference the answer is monotone too. Thus $2^k\ge R+1$ for the decoder, regardless of redesign.

Conversely put $`p(b)=\#\{j:t_j\le b\}`$. For bin $i$ use the smallest $a$ on positives with $p(b)\ge i$, or $T+1$ if there are none. This threshold works in bin $i$. A negative in that bin cannot dominate any of those positives in $a$, since there would either be a violation of (1) or an unhit interval. The resulting thresholds are nondecreasing. Delete consecutive duplicate thresholds, keeping just the bin boundaries where the value increases. Thus there are $r\le R$ boundaries and $r+1$ distinct thresholds $s_0,\ldots,s_r$. Relabel the retained boundaries as $t_1,\ldots,t_r$, and update $p$. In particular the promised answer is

```math
 [q(a)-p(b)\ge1],\qquad q(a)=\sum_{i=0}^r [a\ge s_i],
 \qquad p(b)=\sum_{i=1}^r [b\ge t_i].                                \qquad (2)
```

Use positive prefix counts of the $T$ bits in each bank, at most $2T(T+1)$ binary gates in total by computing the triangular threshold tables. Even and odd cuts of $2p+G$ for the desired bit $G$ are supplied by $[p\ge i]$ and $[p\ge i+1]\lor([p\ge i]\land[a\ge s_i])$. Select the active index by padded binary search with one NOT per level as in the [relative conversion](../../reports/2026-12-29-014629-two-laws.md#from-a-relative-margin-to-the-literal-cap). This costs $\lceil\log_2(r+1)\rceil$ NOTs. For a full decision fuse with the reviewed regional cuts as there. With joint positive producer size $s$ and regional index count $m=\Theta(P/\ell)$ the total is

```math
 s+2T(T+1)+O(P^{7/2}+(m+R+1)^2)
 \quad\text{gates},\qquad
 \lceil\log_2(m+R)\rceil\quad\text{NOTs at most}.
```

Here the maximum combined index is at most $m-1+R$. The extra terms fit at the literal cap if $s=o(P^8)$, or with sufficient explicit slack. A lower bound on $R$ applies to a decoder limited to these counts. Extra raw inputs at the decoder would require their own argument.

## Information on hits

Use the [one-port law pair](../l3-weak-cuts/balance.md) $\mu,\nu$ on $X,Y$. Any fixed positive balance fraction works. For every one of the $2T$ producers choose a **separate** such partition of its physical computation. Record each distinct crossing source at the receiver, including raw bypasses, shared gates and actual feedback. Each raw port has one vertex per analysis. Only the [specified final replies](../l3-weak-cuts/host.md#a-single-choice-of-two-laws) can be omitted, with the two extra lower premises for one-sided monotone filters. Those premises are full-alphabet Index lifting and connected rational Tseitin degree, in addition to induced packing. Count all physical gates regardless. A signal crossing several hypothetical cuts can occur in several information bounds. No physical gate is multiplied by this convention.

For each physical output $F$ let $H_F$ sum its two incoming record entropies given each receiver's own raw data, under $\mu$. For each pair write $u_i=\mu D_i$, $v_i=\nu D_i$ for the expectations. Let $I_i$ sum the four entropies conditioning additionally on the **joint event** $D_i=1$ under $\mu$, with zero contribution for empty events. Write $H=\sum_i(H_{A_i}+H_{B_i})$. Then $H\ge\sum_i u_i I_i$. The [previous tail inequality](../l3-weak-cuts/margin.md#proof) supplies constants $\beta,c\gt0$ uniform over choices and, for each $i$, a cost $S_i$ with conditional mean $I_i$ on hits. Take true conditional probabilities for the incoming predictions. For $0\lt\theta\lt1$ and $t\ge0$,

```math
 u_i-\frac{v_i}{1-\theta}\le
 \Pr_\mu[D_i=1,\ S_i\gt t]+2^{-cP}+(4/\theta)2^{(t-\beta P)/2}.
```

Choose $t=\beta P/2$ and $\theta=2^{-\beta P/8}$. Adding back at most $\theta/(1-\theta)$, summing, and using Markov gives

```math
 \mathbb E_\mu d-\mathbb E_\nu d
 \le\mathbb E_\mu\#\{i:D_i=1,\ S_i\gt t\}+2^{-\Omega(P)}
 \le \frac{2}{\beta P}\sum_i u_i I_i+2^{-\Omega(P)} .                \qquad (3)
```

The same estimate holds with the previous [comparison allowance](../l3-weak-cuts/comparisons.md) adding 40 times the corresponding conditional mean number of comparisons. No union of the different partitions has been taken. In particular **arbitrary correlations** of rare expensive records do not invalidate (3). The expensive hit count is a multiplicity. Its expectation cannot be replaced by the probability that any expensive hit occurs.

### Zero leakage

If $d=0$ on negatives then each $D_i$ separately vanishes there. If every positive has a hit, then except for $2^{-\Omega(P)}$ positive mass **every actual hit** is expensive, by the tail inequality at $\theta=1/2$ and a union bound over cheap hits. This remains true at $t=\beta P-O(\ell)$ with failure any prescribed inverse polynomial after choosing the hidden constant. Thus

```math
 \frac{\sum_i u_i I_i}{\sum_i u_i}\ge \beta P-O(\ell).
```

It follows also by Markov on the conditional lengths. Even a selector choosing just one hit after seeing the input must encounter a long description. To use probabilities conditioned on being selected, fix those predictions separately for each record and apply the original tail bound to hits, then restrict to selected hits. The direction of this restriction uses the absence of negative hits. A menu of $2^{o(P)}$ pairs or cut choices can likewise be tested at a fixed small linear threshold by a union bound, provided each is individually sound on negatives. No such permission follows for an arbitrary hidden partition chosen for every input.

This excludes the entire zero-leakage subclass with sublinear average on-hit information, including when $d\ge1+\lfloor b/M\rfloor$ on positives and $M=P/g$ with $g\to\infty$. More quantitatively $H=\Omega(P\max(1,\mathbb E_\mu b/M))$ in this subclass. If $\mathbb E_\mu b=\Omega(P)$ then average unconditional information per pair must be $\Omega(g)$ at $T=O(P)$. The premise about $b$ cannot simply be inserted.

For this width promise a conflict has $b(y)-b(x)\ge 1+\lfloor b(x)/M\rfloor$. Across disjoint intervals the quantity $M+b$ increases by a factor at least $1+1/M$ at each step, so $R\le\log(1+T/M)/\log(1+1/M)=O(M\log(1+T/M))$ for $M\ge1$. In particular $R=o(P)$ for every growing $g\le P$. Take integer $M$ or round up. With $T=O(P)$, $`g=\sqrt\ell\,L`$ suffices for $R=O(P/\sqrt\ell)$ and $g=\ell L$ for $R=O(P/\ell)$. The tests carry no exponent depending on $g$.

### Common leakage

If $d=c_0$ on every negative and $d\ge c_0+1+\lfloor b/M\rfloor$ on positives, (3) still gives $H=\Omega(P\max(1,\mathbb E_\mu b/M))$. More generally for a positive mean advantage $\Delta$ exceeding twice the exponential remainder, the hit-weighted mean information is $\Omega(P\Delta/\mathbb E_\mu d)$. In particular this excludes sublinear on-hit cost at bounded common leakage and unit gap, or at a fixed fractional gap above the leakage. For growing $c_0$ a unit excess alone gives only order $P/(1+c_0)$ by this first moment argument. Counting a common baseline as zero without proving it consists of removable common indices would overstate the conclusion. The identities of the hits may change on every sample.

If the negative leakage involves the **same indices** everywhere, the conclusion can be sharper. Discard those $c_0$ indices analytically. When $d\ge c_0+1$ on positives the remaining pairs have no negative hits and still cover every positive. The zero-leakage statement now holds on that subbank. No physical replacement of the decoder is assumed.

## A second moment for independently chosen partitions

More generally write $F_1,\ldots,F_{2T}$ for the individual producers. Use predictions given only the local raw data under $\mu$, fixed once per producer. Let $e_i$ be the positive probability that the two incoming lengths for $F_i$ sum to more than $\beta P/4$. Each joint cell for the answers of $F_i,F_j$ is a two-test event, even if the selected bits came from different index pairs. Applying the tail inequality with exponentially small $\theta$ gives a one-sided difference at most $e_i+e_j+2^{-\Omega(P)}$. The complement is the union of the other three cells. Thus absolute differences of joint expectations are at most $3(e_i+e_j)+2^{-\Omega(P)}$. Constants or repeated indices are allowed. No bounds on negative communication are needed.

Let $f=c+\sum_i w_i F_i$ for arbitrary real coefficients, and $`W=|c|+\sum_i |w_i|`$. Expand the square to obtain

```math
 \left|\mathbb E_\mu f^2-\mathbb E_\nu f^2\right|
 \le 6W\sum_i |w_i|e_i + W^2 2^{-\Omega(P)}.                         \qquad (4)
```

Consequently if $d=c_0$ on negatives then

```math
 \Pr_\mu[d\ne c_0]\le 18T\sum_i e_i+ T^2 2^{-\Omega(P)} .
```

Indeed use $f=d-c_0$, integer spacing and $W\le3T$. In particular log range $o(P)$ per producer on positives forces this disagreement to be exponentially small even for unbounded leakage and either direction of deviation. One may also tolerate $\sum_i e_i=o(1/T)$ for an $o(1)$ conclusion. This is a **tail** condition. A sublinear mean length alone need not meet it. The same test handles any affine relation of the scores on negatives, with the corresponding coefficient price and minimum separation.

Equation (4) also bounds separation by a quadratic polynomial of $a,b$ on expanding it linearly in joint cells. The argument does not extend automatically to three arbitrary partitions. Nor does the order condition imply $d\ne c_0$ on every positive when $d=c_0$ on negatives. The decoder can use separated values of $b$ even on the same line.
