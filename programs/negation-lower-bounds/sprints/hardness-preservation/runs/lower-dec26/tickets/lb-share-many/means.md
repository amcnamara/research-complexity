# One ordered array on a fixed number of classes

Use [the fixed K3 family](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output) and [the interval notation](https://github.com/amcnamara/research-complexity/blob/a4825d5274eb9911d8eb0c3d4e0fad4bdbfd9bcb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-interval/layers.md). Let $`Q=\binom w2`$, $`V=100w`$, $t$ be the minimum number of tree zeros needed to defeat one branch and $`L=t\ln w`$. Thus $L$ is polylogarithmic and $`L/\ln w\to\infty`$. At graph missing-edge total $s$ write $`p_s`$ for the actual fraction of graphs rejecting HALF-CLIQUE. Put
```math
\lambda=e^{-8L},\qquad \sigma=\max\{s:p_s\le\lambda\},\qquad
r_s=(1-\lambda)(p_s-p_\sigma)_+.
```

**Real array lemma.** For all sufficiently large fixed integers $D$ and all sufficiently large lengths depending on $D$, take $D$ classes of size $`N=\lfloor Q/D\rfloor`$ and, when $`b=Q-DN\gt0`$, one more class of size $b$. There is one increasing real array $f$ on their counts through total $V$, taking values in $`\{0\}\cup[w^{-9},1]`$, such that for a uniform graph zero set $Z$ of size $s$ and **each** graph position $e$,
```math
\mathbb E_s f=r_s,\qquad
\mathbb E_s[\mathbf1_{e\in Z} f]=(s/Q)r_s. \qquad (1)
```
This is an input to a deterministic integer construction. No random choice will be made when the final circuit is evaluated.

## 1. The two estimates to compare

The needed graph estimate is unconditional. There is an absolute $`c_0\gt0`$ such that
```math
p_{s+1}-p_s\ge c_0 p_s\sqrt{\ln(e/p_s)/w},
\qquad \lambda\lt p_s\le1/w. \qquad (2)
```
Use [the growth proof (10)–(11)](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/growth.md) in the range [of (44)](https://github.com/amcnamara/research-complexity/blob/a4825d5274eb9911d8eb0c3d4e0fad4bdbfd9bcb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-interval/smooth.md#4-an-unconditional-upper-bound-on-the-jump). For clarity, here is the input to its use. In the missing graph let $W$ be the independence number, $`k=\lceil w/2\rceil`$. Then $`p_s=\Pr_s(W\lt k)`$. Nonzero $`p_s`$ requires $`s\ge w/2-O(1)`$ since $`W\ge w-s`$. At $`s=8w`$ a union bound on independent sets of size $k$ gives $`p_s=1-o(1)`$. In this range generate the sample by the first $s$ steps of sampling by swaps. Changing one independent swap choice permutes at most three labels, hence changes the final set by at most one exchange. By the one-sided product estimate (11), the probability outside rejection that some one choice could move inside is at least
```math
p_s\big(\sqrt{\ln(e/p_s)}-1\big)/\sqrt{2s}.
```
It requires $`W=k`$. Except on a set of probability $`e^{-\Omega(w)}`$, there are linearly many isolates, so adding a uniform remaining edge joins two isolates with probability bounded below, causing rejection on that level. This proves (2) because $`e^{-\Omega(w)}=o(\lambda/w)`$. The argument uses no specified quadratic rate.

For a fixed remainder pattern of weight $l$ put $`h=s-l`$. In a uniform $h$-sample of the $`DN`$ large-class positions, let $X$ count hits in one specified class. Its law is
```math
P_h(i)=\binom Ni\binom{(D-1)N}{h-i}\bigg/\binom{DN}h .
```
For $`w/3\le h\le9w`$, $`D\ge4`$ fixed and any step function $`0\le g(i)\le1`$ with mean $`q=\mathbb E_{P_h} g\ge e^{-O(L)}`$,
```math
\mathbb E_{P_{h+1}}g-q\le C q\sqrt{\ln(2/q)/(hD)} . \qquad (3)
```
Here $C$ is absolute and the length threshold may depend on $D$ and the constant in the lower bound. This is the single-coordinate option of [the quantile drift comparison (18)](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/extremes.md). We give a direct proof to track the dependence on $D$.

Write $`m_0=h/D`$. For $`0\le i\le h`$ the ratio minus one is
```math
\frac{P_{h+1}(i)}{P_h(i)}-1
=\frac{(DN+1)i-(h+1)N}{(h+1-i)(DN-h)}.
```
On $`i\le h/2`$ it is at most $`8(i-m_0)_+/h`$ for all sufficiently large lengths. The remaining upper tail under $`P_{h+1}`$, including its new endpoint, is $`e^{-\Omega(h)}`$. Indeed expansion over subsets of marked draws gives
```math
\mathbb E_{P_h} e^{z(X-m_0)}
\le \exp(m_0(e^z-1-z))\le e^{m_0 z^2}
\qquad (0\le z\le1).
```
In that expansion any $j$ specified draws all hit the marked class with probability at most $`D^{-j}`$. Apply the bound at $`h+1`$ with a small fixed $z$ for the tail. Under the law weighted by $`g/q`$ the exponential moment of $`(X-m_0)_+`$ is at most $`2e^{m_0z^2}/q`$. Taking $`z=\sqrt{\ln(2/q)/m_0}=o(1)`$ and using Jensen bounds its weighted mean by $`2\sqrt{m_0\ln(2/q)}`$. This proves (3), absorbing the tail for each fixed $D$.

## 2. A quantile at each graph total and remainder count

Choose a common amplitude $`A\in[1/(4w),1/(2w)]`$. For $`r_s=0`$ use the constant zero and for $`r_s\ge A`$ the constant $`r_s`$. At every other total define $`g_{s,h}`$ as the upper quantile of mass $`q_s=r_s/A`$ under $`P_h`$. It is zero below a boundary, one above it, and takes the unique interpolating value at that boundary. Extend it by one above $h$. All the relevant $h$ are in the range of (3), since $`\lambda\lt p_s\le1/w`$ and $`b\lt D`$. For counts $`x_1,\ldots,x_D`$ and remainder weight $l$ set
```math
f(x_1,\ldots,x_D,l)=\frac A D\sum_{i=1}^D g_{s,h}(x_i),
\quad h=\sum_i x_i,\quad s=h+l . \qquad (4)
```
When $`b=0`$ omit the last coordinate and take $`l=0`$.

Uniformly in the quantile regime $`q_s\ge c_1p_s`$ for an absolute $`c_1\gt0`$. Indeed if $`p_s\ge2p_\sigma`$ this is immediate. Otherwise [the graph bounds (12)](https://github.com/amcnamara/research-complexity/blob/a4825d5274eb9911d8eb0c3d4e0fad4bdbfd9bcb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-interval/lift.md#1-graph-estimates-used-for-the-lift) give $`p_\sigma\ge c\lambda`$ by deletion at $`\sigma+1`$, then $`p_{\sigma+1}-p_\sigma\ge c' p_\sigma/w`$. Divide by $A$ and use monotonicity. Thus $`\ln(2/q_s)\le C_1\ln(e/p_s)`$ with an absolute constant.

For two consecutive quantile totals, (2) implies
```math
\frac{q_{s+1}-q_s}{q_s}
=\frac{p_{s+1}-p_s}{p_s-p_\sigma}
\ge c_0\sqrt{\ln(e/p_s)/w}.
```
Choose $D$ once with $`C\sqrt{3C_1/D}\lt c_0`$. By (3) the old quantile has mean at most $`q_{s+1}`$ under $`P_{h+1}`$. Since upper quantiles on the support are totally ordered, the new quantile dominates the old at each common argument. Every atom from zero through $`h+1`$ is positive here. An addition in a large class increases one argument and leaves the others unchanged. An addition in the remainder keeps the law and arguments unchanged, while the prescribed mass increases. Both preserve order in (4). The constant regimes join in order since quantile outputs lie between zero and $A$.

The mean conditional on **every** remainder pattern is $`r_s`$. Conditional on that pattern the large labels are transitive and their incidences sum in expectation to $`h r_s`$. Thus a large label has conditional incidence $`h r_s/(DN)`$. A remainder label has conditional incidence either $`r_s`$ or zero according to its bit. Average over patterns at fixed $s$ to obtain (1), using $`\mathbb E_s h=DNs/Q`$.

## 3. One amplitude avoids all tiny entries

For any candidate boundary $i$ let $a$ be the probability strictly above it and $p$ the boundary atom under $`P_h`$. A boundary fraction in $`(0,w^{-6})`$ requires
```math
a\lt r_s/A\lt a+p w^{-6}.
```
At the top atom $`i=h`$ this cannot occur since $`P_h(h)\le D^{-h}\ll q_s`$. Else
```math
a/p\ge\frac{(N-i)(h-i)}{(i+1)((D-1)N-h+i+1)}
\ge c_D/w .
```
Taking reciprocals shows the forbidden amplitudes inside the given interval occupy relative length $`O_D(w^{-5})`$ per candidate, since their endpoint ratio is at most $`1+O_D(w^{-5})`$. There are $`O_D(w^2)`$ triples $`(s,l,i)`$. Hence an amplitude exists simultaneously. In (4) any positive entry is now at least $`A w^{-6}/D\ge w^{-9}`$. This use of the common amplitude replaces rounding each quantile to its support, which in [the earlier precision estimate](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/precision.md) incurred nonzero error.

### Optional balanced partition without a separate remainder

One can instead take $D$ classes of sizes $N$ and $`N+1`$. For each larger class leave aside one position, using these $b$ positions as the remainder in (4). Average the **real** arrays over all such choices before the lift. Each has (1) and is increasing on labeled sets, so the average has both properties. Invariance under all within-class permutations gives a count array. Every positive entry is at least $`w^{-9}(N+1)^{-b}\ge w^{-9-2D}`$ eventually, still a fixed inverse power. Both versions will work.
