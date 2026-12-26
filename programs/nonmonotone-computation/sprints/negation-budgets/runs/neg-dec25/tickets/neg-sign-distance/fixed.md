# Every fixed exponent below two is exceeded at polynomial price

**SIGN · reuse · candidate.** Assume the [sparse premise](matched.md#the-hard-weight-split-and-its-own-price). Use the same [total-cube gate model](price.md). Write $R$ for minimum cap of positive binary DAGs under input-independent randomization with pointwise success at least $`2/3`$. No bound is imposed on the redesign, fan-out or depth. A lower bound on $R$ applies to exact circuits as well.

Fix $`a\ge1`$ and $`1\lt\beta\lt2`$. There is an integer $D$ and an unbounded sequence of lengths $N$ such that, for every fixed $`E\ge D`$, eventually **every integer**

```math
N^D\le q\le N^E
```

has the following comparison at the same $N$.

* Two increasing guards essential on all $N$ variables have linear gate size, equal numbers of minimal ones, equal numbers of maximal zeros, and equal optimized disagreement price $`P_N=q+1`$. They even agree at this value for [BAND's additive price](#the-additive-price-agrees-too).
* At the first guard, some total increasing output $F$ essential in all $N$ variables has an exact one-NOT source of size $`O(N^a)`$, yet $`R(F)\gt N^{a\beta}`$. When $`a\gt1`$ the source cap can be $`N^a`$.
* At the second guard, **every** increasing output of a size $s$ one-NOT source has exact positive size $`O_E(s)`$.

In particular there is no fixed subquadratic exponent for all linear sources with polynomial price, even allowing the multiplicative constant to depend on the price degree. Take $`a=1`$ and choose $`\beta`$ strictly above the proposed exponent. Here $D$ may grow as $`\beta`$ approaches two. The [paired comparison](range.md) handles lower price degrees with a smaller gap.

## Choosing the scale before padding

Use the [supervisor's constant-depth split, (2)–(3)](../../reports/2026-12-26-070558-linear-tape.md#stop-the-split-at-a-constant-depth) at `394af06e7b32732bdc504957785569f8553e7453`. We give the estimates because an exponentially large **lower floor on the source cap** will be important. Let $`m=2^\ell-1`$ grow and take an increasing seed $f$ of polynomial ordinary size with exact positive size $`M(f)\ge 2^{cm}`$, $`0\lt c\lt1`$ fixed.

For any weight interval $`I=[h,z]`$ let $`f_I`$ be the clip to zero below it and one above it. For width $`d=z-h+1`$,

```math
M(f_I)\le m^{O(1)} V_m(d-1).
```

This is [BAND's subset sharing](../neg-band/barrier.md#relation-to-the-question) at `4ea374e7852e83c010466d04f5c8ce75a1f64b42` in [Kardeş, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). Fix the bits of $S$ to zero and use interval $`[h,z-|S|]`$. At a singleton layer a negative literal is given by counting the other bits. Otherwise a negative literal at a remaining position $i$ is replaced by the clipped state at $`S\cup\{i\}`$. On an in-band true input every absent bit gives a passing child, possibly above its band. On a false input every present bit gives a failing child by monotonicity, possibly below its band. Thus a positive two-sign simulation of the ordinary DAG followed by the two clips is exact. Reuse each state regardless of deletion order. Counting tables and both signs of every gate take polynomial size per state.

Fix $`r\ge2`$ with $`(\beta/2)^r(r+2)\le c/4`$. Bisect the weight range $r$ times, following a child of greatest positive size each time. At depth $i$ let $`L_i=\log_2(m^2+M(f_{I_i}))`$. Then

```math
L_0\ge cm,\qquad L_r\le m2^{-r}(r+2)+O(\log m),\qquad
\beta^r L_r\le cm/2
```

eventually, using $`d-1\le m2^{-r}`$ and the binomial expansion weighted by $`2^{-r}`$. Telescoping the gaps $`L_i-\beta L_{i+1}`$ with weights $`\beta^i`$ gives a step with

```math
L_i\ge\beta L_{i+1}+\rho m,\qquad
\rho=\frac{c}{2\sum_{j=0}^{r-1}\beta^j}.
```

Both children cost at most $`K=2^{L_{i+1}}`$. As in the [weight split](matched.md#the-hard-weight-split-and-its-own-price), their parent $h'$ uses a single NOT of an essential threshold $G$ at the cut and has size $`2K+O(m^2)`$ or less. Hence

```math
M(h')\ge K^\beta 2^{\rho m}-m^2,\qquad
R(h')\ge K^\beta 2^{3\rho m/4}
```

for large $m$. For the second inequality fix a majority of $`O(m)`$ draws simultaneously correct on the $`2^m`$ core words. This costs $`O(mR(h')+m^2)`$ including the positive majority.

Now raise the comparison cap even if the child costs happen to be small. Set

```math
\tau=\rho/(4\beta),\qquad
W=\max\{K,2^{\tau m}\},\qquad
N=\left\lceil(8W)^{1/a}\right\rceil .
```

Then $`W^\beta\le K^\beta 2^{\rho m/4}`$, so $`R(h')\ge W^\beta 2^{\rho m/2}\gt N^{a\beta}`$ eventually. Also $`m\le(a/\tau)\log_2 N`$. This is why we can now prescribe a **polynomial** price while retaining the desired exponent, unlike what one can infer just from $`m=W^{o(1)}`$. Choose any integer $`D\gt 2+a/\tau`$. In particular $`2^m\le N^{D-2}`$. The sequence of lengths and the choice of $D$ are independent of $E$ and $q$.

## A constant number of masks for the control

Use the [boundary arithmetic](matched.md#matching-the-two-boundary-counts) for disjoint supports. Denote the two counts by $`(u,v)`$. Recall that AND multiplies first counts and adds second counts, with the opposite rule at OR.

Set $`B=\lfloor\sqrt N\rfloor`$. For any positive integer $b$ of $l$ digits in base $B$, build $`S_b`$ with counts $`(l,b)`$ on fewer than $`2lB`$ essential inputs as in the [radix construction](range.md#control-at-any-prescribed-price). Begin with the AND of as many bits as the leading digit. At each step OR with a fresh AND of $B$ bits, then conjoin a fresh bit for each unit of the next digit. Dualizing gives $`T_b`$ with counts $`(b,l)`$. All integers used as arguments are at most $`N^E`$, so the digit lengths are bounded in terms of $E$.

Write $`u=u(G),v=v(G)`$ for the hard threshold, and $j,k$ for their respective digit lengths. On the hard side conjoin $G$ with an OR of $k$ bits and with $`j-1`$ individual bits. On the easy side take $`S_v\land T_u`$. Both sides have counts $`(ku,v+j)`$ and length $`O_E(\sqrt N)`$.

Let $p$ be the absolute length difference. Conjoin one additional factor on each side, the OR of two ANDs of disjoint fresh variables.

| Side before filling | Sizes of the ANDs | Added length | Counts |
|---|---|---|---|
| Shorter | $`1,\ 2p+2`$ | $`2p+3`$ | $`(2,2p+2)`$ |
| Longer | $`2,\ p+1`$ | $`p+3`$ | $`(2,2p+2)`$ |

Break a tie arbitrarily. This equalizes lengths, keeping **two** minimal ones in the filler regardless of $p$. Call the new counts $`u_0=2ku`$, $`v_0=v+j+2p+2`$. Thus $`v_0\le N^{D-2}+O_E(\sqrt N)`$.

For the requested $q$ put $`g=\lceil\log_B q\rceil`$ and $`b=q-1-v_0-g`$, positive for all sufficiently large $N$. Its digit length $l$ is at most $g$. Conjoin the same two types of factors on both sides, using $`S_b`$ and the AND of $g$ disjoint ORs of $B$ bits. Both sides now have the same length $`m_0=O_E(\sqrt N)`$ and counts

```math
(u_0 l B^g,\ q-1).
```

Conjoin the OR of the remaining $`L=N-m_0`$ bits. All variables in each guard are essential. The final counts are $`(Lu_0 l B^g,q)`$ with first count at least $q$. By [the essential section formula](price.md#two-ways-to-pad-a-guard), $`P_N=q+1`$ since $`L\ge2m_0+4`$.

On the easy side group $`S_v`$, the filler and $`S_b`$ into one factor. It has $`2kl`$ minimal ones. The remaining factor has $`j+g+1`$ maximal zeros. Thus the [mixed identity](matched.md#the-mixed-control) gives size at most

```math
(3+2kl+j+g)s-1 .
```

The guard uses $`N-1`$ gates. An essential output of linear source size can again be the OR of all variables. On the hard side the guard is $`G\land J`$ with $J$ using only new bits, ending with the long OR. Apply [the essential extension, (5)](matched.md#preserving-the-expensive-output-on-the-entire-cube). The guard needs $`O(m^2+N)=O(N)`$ gates. The full source costs at most $`2K+O(m^2+N)`$ with one NOT, paying for every new variable. Restricting each target draw recovers the original task on $m$ inputs. Consequently $`R(F)\ge R(h')\gt N^{a\beta}`$, as claimed.

## The additive price agrees too

Use [BAND's (8)](../neg-band-distance/transfer.md#an-equivalent-polynomial-test-with-an-additive-charge) at `ab05faa20400f8c36cb2f7fc9d5e143bbebd20bb`. Denote this cost by $`R_{\rm add}`$ here to distinguish it from randomized circuit size. For $C$ take the smaller cost over $`K=C,C^*`$ and nonnegative integers $t$ through $`N+1`$. Charge $`V_N(t)+c_t(K)`$, where the list counted by $`c_t(K)`$ must consist of true words of $K$. Every word with a true subset at least $t$ deletions away must contain a listed word.

In all the prescribed-price constructions the guard is $`C=Q\land\bigvee_{i=1}^L z_i`$, with $`u(Q)\ge q`$, $`v(Q)=q-1`$ and $`L\ge2m_0+4`$ for $`m_0=N-L`$. At $`t=0`$ the best charge is $`q+1`$. For $`1\le t\lt L`$, pair each minimal one $x$ of $Q$ with the all-ones padding. It stays true after $t$ deletions in the padding. Any listed true word under it must have core exactly $x$. This forces at least $q$ entries. For the dual $`C^*=Q^*\lor\bigwedge_i z_i`$, pair each minimal one of $`Q^*`$ with the same padding with just one bit zero. The same argument forces $`q-1`$ entries. Thus the cost in either direction is at least $`N+1+q-1`$. For $`t\ge L`$, $`V_N(t)\ge 2^L\gt q+1`$, since $`q\le2^{m_0}`$. This proves

```math
R_{\rm add}(C)=P_N(C)=q+1.
```

The paired comparison at $`N=2m`$ also has equal additive and product prices. There the height-zero charge is $`m+1`$ and one deletion already costs $`N+1`$.

## How close to a fixed polynomial can the price be?

For every prescribed real function $`d(N)\to\infty`$ with $`d(N)=N^{o(1)}`$, take exactly $`q=\lceil N^{d(N)}\rceil`$. Along an unbounded sequence the same count and price matches give

```math
R(F)\ge N^{2a-o(1)},\qquad
M(F_{\rm easy})\le O((1+d(N))^2s)
```

for the same hard-source cap and **every** control source of size $s$. To see this take $`\beta_i=2-1/i`$, $`i\ge2`$, with the corresponding constants $`D_i`$. For each $i$ choose a length from its sequence larger than the previous length, with $`d(N)\ge D_i`$. In the construction use the actual digit lengths, each at most $`3d(N)+2`$ for large $N$. The support before the final OR is $`O((1+d(N))\sqrt N)=o(N)`$. The estimate on $`v_0`$ with this support bound still gives $`b\ge1`$ and the same section. Thus all size and price checks hold by choosing each length sufficiently large. The hard-source constant is absolute since $`K\le N^a/8`$, $`m^2\le N`$ eventually along each sequence and the new factors are read-once binary trees.

This does not give a **single** bounded price degree for the exponent $`2a-o(1)`$. The distinction is between any fixed exponent strictly below $`2a`$ at a sufficiently large fixed degree, and approaching $`2a`$ along one sequence at an arbitrarily slowly growing degree.
