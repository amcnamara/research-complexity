# An exact common mixture with few count classes

**Candidate for a relaxation.** For some fixed integer $D$ and every sufficiently large K3 length, partition the graph bits into $D$ equal classes and a possible remainder class of size less than $D$. A single distribution on increasing rules of those counts reproduces HALF-CLIQUE's rejection fraction and all its single-edge incidences at every graph weight **in expectation**. Each rule uses just one designated large class, the total and the remainder count. In the rare range the mixture concentrates on unusually high counts of the designated class. [The entropy test](cost.md) quantifies the difference from drawing a threshold on the total count alone.

First draw one rule independently of the input and keep it fixed on the entire cube. Use it as the graph vote at the majority root with the original tree votes. This gives all named K3 pins after averaging the rules, including each value and remaining weight and the ignored suffix. The distribution is the same for all biases. A deterministic rule realizing the averages has not been obtained.

## 1. How quickly a quantile can move

Write $`N=\lfloor Q/D\rfloor`$, $`M=DN`$ and $`l`$ for the number of missing edges among the $`Q-M`$ remainder positions. At total missing count $s$ let $`h=s-l`$. With these numbers fixed, the count $X$ in one designated large class is hypergeometric, the number of marks in $h$ uniform draws without replacement from $M$ items with $N$ marks. Write $`P_h`$ for this law and $`m_h=h/D`$ for its mean.

We shall take $`D\ge8`$ sufficiently large and then $w$ sufficiently large depending on $D$. In $`w/5\le h\le9w`$, for $`e^{-3L}\le p\le1/2`$ and any nondecreasing function $`0\le f\le1`$ with $`\mathbb E_h f\le16p`$,
```math
0\le \mathbb E_{h+1} f-\mathbb E_h f
\le C p\sqrt{\ln(e/p)/(wD)}. \qquad (12)
```
The constant $C$ is absolute. Couple by one additional draw for the lower bound. For $`k\le h/2`$,
```math
\frac{P_{h+1}(k)}{P_h(k)}-1
=\frac{(M+1)k-(h+1)N}{(h+1-k)(M-h)}
\le C_1 (k-m_h)_+/h.
```
Here $`m_h\lt (h+1)N/(M+1)`$. The other values under $`P_{h+1}`$ cost $`\exp(-\Omega(w))`$. Indeed for any $`z\ge0`$ expand $`(1+z)^X`$ using the draw indicators. The probability of any $j$ specified marks is at most $`D^{-j}`$, giving $`\mathbb E_h(1+z)^X\le(1+z/D)^h`$. Use $`z=1`$ for the tail. For $`0\le\lambda\le1`$ this also gives $`\mathbb E_h\exp(\lambda(X-m_h))\le \exp(m_h\lambda^2)`$.

Put $`v=\ln(e/p)`$ and $`\lambda=\sqrt{v/m_h}=o(1)`$. Split the expectation of $`f(X)(X-m_h)_+`$ by writing the positive part as at most $`2v/\lambda+(X-m_h-2v/\lambda)_+`$. The first term after weighting costs at most $`32pv/\lambda`$. The second costs at most $`e^{-v}/\lambda`$ by the moment bound and $`y_+\le e^{\lambda y}/\lambda`$. This gives $`O(p\sqrt{m_h v})`$, proving (12). The support of $`P_h`$ in this range is all integers from zero to $h$ for large $w$.

## 2. Upper quantiles on each layer

Keep $`p_s`$ from [the graph growth estimate](growth.md). Fix the constants and a floor
```math
A=1/16,\qquad B=e^{-3L}=w^{-3t}.
```
Choose $D$ so large that the constant $`C/\sqrt D`$ in (12) is at most $`c_0/2`$ from (10). Put $`s_*=\min\{s:p_s\ge A/2\}`$, $`p_*=p_{s_*}`$. We have $`A/2\le p_*\le A`$ eventually by the upper increment bound, using $`p_s=0`$ below the first possible rejection.

Define an amplitude $`\lambda_s`$ and a quantile mass $`r_s`$ as follows. Only the rows with $`\lambda_s\gt0`$ need $`r_s`$.

* For $`p_s\le B`$ use $`\lambda_s=0`$.
* For $`B\lt p_s`$ and $`s\le s_*`$ put $`\lambda_s=A`$ and $`r_s=(p_s-B)/A`$.
* For $`s\gt s_*`$ put $`\lambda_s=\max(0,A-(p_s-p_*)/2)`$. While positive put $`r_s=(p_*-B)/A+p_s-p_*`$.

In the active range $`p_s\le p_*+2A\lt1/2`$, $`0\lt r_s\le16p_s`$ and $`r_s\lt1`$. For the last assertion use $`p_*=A/2+O(w^{-1/2})`$. Also $`w/4\le s\le8w`$, so (12) is available even after subtracting any remainder count.

For each possible active pair $`s,h`$ take the increasing upper quantile $`f_{s,h}`$ of mass $`r_s`$ under $`P_h`$. It is one above a threshold, zero below and can be fractional at that threshold. Extend it by one above $h$. For the designated class count $k$ put
```math
H(s,h,k)=p_s+\lambda_s(f_{s,h}(k)-r_s). \qquad (13)
```
When $`\lambda_s=0`$ use $`H=p_s`$. This has average $`p_s`$ at **every fixed remainder count**.

## 3. Order on all inputs

Suppose consecutive layers are active. Write $`\delta=p_{s+1}-p_s`$. The increase of $`r_s`$ is $`\delta/A`$ up to $`s_*`$ and $`\delta`$ afterwards. Thus the old upper quantile has mass at most $`r_{s+1}`$ also under $`P_{h+1}`$ by (10) and (12). This is automatic under $`P_h`$. At either new sample size, the new upper quantile therefore dominates the old one **pointwise**, since upper quantiles are totally ordered and the law has full support there. This holds if the added missing edge is in the remainder, another class or the designated class, where $k$ itself also increases.

Up to $`s_*`$, (13) on the active layers equals $`B+A f_{s,h}(k)`$, including on entry from the floor. Afterwards, while both layers are active, the amplitude drops by $`\delta/2`$. Since $`|f_{s,h}-r_s|\le1`$, the increase in (13) is at least
```math
\delta-\delta/2-\lambda_{s+1}\delta\ge0.
```
If the next layer has amplitude zero on exit, then $`\lambda_s\le\delta/2`$, so the new uniform value still dominates. On the remaining layers order is immediate. The endpoints are zero and one, so every value lies in the unit interval.

## 4. A single distribution and all pins

Choose the designated class uniformly among the $D$ large classes and independently choose a uniform threshold on the unit interval. Reject when (13) exceeds that threshold. Every draw is increasing on every input in the zero convention. The rule uses the tree only later at the ordinary majority root. There are only polynomially many distinct rules since (13) takes at most $`(Q+1)^3`$ distinct values. All probabilities are rational, so a finite mixture suffices. Exact sampling is not being supplied by free bits of the input.

At fixed $s$ the averaged graph rule has mean $`p_s`$. The remainder positions have correct rejection incidences since the mean given their entire pattern is still $`p_s`$. Permuting large classes and permuting within them leaves the averaged rule invariant. Hence all large positions have the same incidence, and their summed incidence is the correct one by subtraction from $`s p_s`$. HALF-CLIQUE has equal individual incidences by edge transitivity. This proves the claim at every rank. For either pin value use that incidence and its difference from the total.

Composition with the two tree votes preserves the graph average and incidences on disagreement, and the votes decide the answer identically on agreement. For a tree pin fix the tree configuration first, then use the graph-layer means. Sum over all configurations of the required weights. The suffix contributes the same convolution to both sides. Complementing bits and output gives the original acceptance convention.

The construction addresses the possibility of hiding information in the direction of a count deviation. The [entropy comparison](cost.md) concerns (13) averaged over the choice of class. Drawing a single rule does not certify the named counts for that rule.
