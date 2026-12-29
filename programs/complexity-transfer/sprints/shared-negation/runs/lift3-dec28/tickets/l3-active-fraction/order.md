# Exact cost of using the two counts

**MERGE · reuse · candidate.** Use the [fixed comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#one-fixed-comparison) and [current targets](https://github.com/amcnamara/research-complexity/blob/483da1b1141c73d59476211223d7516fd7637ba3/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#remaining-work-in-lift3-dec28). Freeze the labelled four-regular Lift2 ordered split family, request order, matching, link trees and singleton charge at the first core vertex. Each of $P=16v$ raw ports enables a four-bit star at one vertex. Accept all of $U$, the upward closure of coherent binary edge assignments. Reject all of $V$, the downward closure of words admitted by common two-entry binary edge tables at the prescribed parities. Other answers are free. Require zero error. Charge each physical binary AND, OR or unary NOT once, including input complements. Constants, inputs, wires, depth and fan-out are free. Use nonuniform circuits with cap $`P^8`$. Write $`\ell=\log_2 P`$ and $`L=\log_2\ell`$.

Use the [reviewed regional pair](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md). It has $`F_+=1`$ on $U$ and $`F_-=0`$ on $V$. Write $`Z=\{F_-=0,F_+=1\}`$, $`X=U\cap Z`$, $`Y=V\cap Z`$. No signs or membership bits are supplied. The statements with $X,Y$ replaced by subsets describe only restricted decisions. The upper conversion needs no hardness premise.

The [supervisor score calculation](https://github.com/amcnamara/research-complexity/blob/c0fad9df6063989ac94b757b4d8c18414b8bd0ec/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-030129-alignment.md#exact-price-for-a-decoder-on-two-scores) also gives the interval price, geometric estimate and an ordered example. Count these once. Here the further question is the minimum number of actual slots for the requested relative hit guarantee, including the terminal positive and arbitrary errors.

## A test by disjoint intervals

Let a raw positive circuit of joint size $s$ give $T$ pairs $`B_i\le A_i`$. Write $`a=\sum_i A_i`$ and $`b=\sum_i B_i`$. There may be hits $`A_i-B_i=1`$ on negatives. Use both counts through all their positive thresholds. The scalar test is

```math
 x\in X,\ y\in Y,\ a(x)\le a(y)\quad\Longrightarrow\quad b(x)\lt b(y). \qquad (1)
```

Take all intervals $(b(x),b(y)]$ in (1). Let $q$ be their maximum disjoint packing size. Let $`q^*`$ be that size after **also** including $(b(x),T+1]$ for every $`x\in X`$. Then $`q\le q^*\le q+1`$. An empty family costs zero. For any integer $`M\ge1`$ define

```math
 u_0=0,\qquad u_{j+1}=u_j+1+\lfloor u_j/M\rfloor . \qquad (2)
```

Assuming (1), there are two exact optima.

* A signed decision from the unary cuts of the two counts needs exactly $`\lceil\log_2(q+1)\rceil`$ NOTs before regional fusion.
* A new positive bank with counts $a',b'$ satisfying $a'=b'$ on $Y$ and $`a'-b'\ge1+\lfloor b'/M\rfloor`$ on $X$ needs exactly $`u_{q^*}`$ slots. The lower bound only requires that $a',b'$ respect the order of $(a,b)$ on the promised inputs. The circuits producing them may use arbitrary raw wires. The upper bound uses the counts alone.

Condition (1) is equivalent to the possibility of a test $`[a\ge d(b)]`$ on these words with $d$ nondecreasing. Take one more than the largest negative $a$ at any veto count up to $b$, starting at zero when there is none. The converse follows by comparing the two thresholds. Allowing arbitrary decisions from both counts gives a more general test below.

**Proof of the upper bounds.** Stab the intervals by repeatedly selecting the smallest remaining right endpoint and deleting every interval containing it. Remaining left endpoints are at least the selected value. The intervals chosen as witnesses are disjoint. Any stabbing set needs a distinct point for each witness. This proves equality of the two numbers, including ties at endpoints.

Use first the original intervals. For cuts $`c_1\lt \cdots\lt c_q`$ produced this way let $r$ count cuts at most $b$. In each of the $q+1$ cells of $r$, every positive has strictly higher $a$ than every negative, by (1) and stabbing. Set $`d_j`$ to the least positive $a$ in cell $j$, or $T+1$ if there is none. Define $`G=[a\ge d_r]`$. No thresholds are selected by advice on the current input. Unary cuts of $2r+G$ at $2j+1$ are

```math
 [r\ge j+1]\lor([r\ge j]\land[a\ge d_j]).
```

Even cuts are thresholds of $r$. Selecting $r$ by the standard padded tree and reading the gated answer gives the first upper bound.

Repeat the stabbing with the terminal intervals included. Cell $`q^*`$ now has no positive, since every positive has some cut strictly above its $b$. For $`j=0,\ldots,q^*-1`$ output $`u_{j+1}-u_j`$ copies of the pair with lower bit $`[r\ge j+1]`$ and upper bit the displayed odd cut, using this new partition throughout. Each copy uses free fan-out. At an input in cell $j$ the negative count is $`b'=u_j`$, and the difference is exactly the prescribed increment on a positive, zero on a negative. Terminal cell inputs have $`a'=b'=u_{q^*}`$. This proves sufficiency, including the last hit even if there are no opposing words after it.

**Proof of necessity.** Order any disjoint packing from left to right. Each original interval yields comparable count vectors from $`x_i`$ to $`y_i`$. Moreover $`b(y_i)\le b(x_{i+1})`$ implies $`a(y_i)\lt a(x_{i+1})`$ by (1). Hence these witnesses form a chain of count vectors alternating positive, negative, positive, negative. A terminal witness, if present, adds a final positive in place of the last pair.

For the original packing, the actual NOT-input word of any signed decoder is weakly increasing on this chain. At a first difference, all earlier complemented inputs are fixed and the next producer is positive. If the word stays equal across a positive followed by a negative, cutting the NOTs to those fixed outputs makes the decision positive there, a contradiction. Each fall therefore consumes a distinct increase. The starting word and $q$ increases require at least $q+1$ values. This part also applies if every supplied input wire respects the witnessed chain.

For a new bank, each next positive must have $`b'(x_{i+1})\ge b'(y_i)=a'(y_i)\ge a'(x_i)`$. Starting at zero, (2) forces $`a'(x_i)\ge u_i`$ at the $i$-th positive, indexing from one. This includes the final terminal witness.

## Arbitrary controlled errors

There is an exact replacement when (1) fails. If both signs occur at one count vector then no count decoder exists. Otherwise keep the coordinatewise order on required vectors. Let $q$ now be the most complete positive-to-negative pairs in an alternating chain starting positive. Let $`q^*`$ be the most positives in such a chain, allowing a final unpaired positive. Use zero for an empty maximum. The same two optima hold. Under (1) these definitions agree with the two interval packings. Indeed a chain gives disjoint intervals with the terminal interval for an unpaired positive, and the earlier argument gives the reverse inequality.

To prove sufficiency on this partial order let $H(z)$ be the greatest length in **points** of an alternating chain starting positive whose last point is at most the count vector $z$. Allow zero. This is increasing, its maximum is at most $2q+1$, and its parity on promised points is the required decision. Otherwise the current point would extend a maximizing chain, including an empty one at a positive. Thus

```math
 r=\lfloor H/2\rfloor,\qquad b'=u_r,\qquad a'=u_{\lceil H/2\rceil}
```

work, with $r$ for the signed selector and the latter two integers for the active bank. To emit positive cuts, use one conjunction $`[a\ge i]\land[b\ge j]`$ per possible count vector $(i,j)$. OR them by $H(i,j)$ and take suffix ORs. This costs $`O((T+1)^2)`$ gates for all cuts combined. The chain lower bounds apply unchanged. This is a promise version of the classical decrease argument with a second, nonlinear price for bank slots. It handles errors individually on both sides without requiring an average error bound.

A concrete reason to allow both coordinates is a pair of profiles $(a,b)=(1,1)$ on a positive and $(2,0)$ on a negative. They can be produced by two raw bits on the incomparable words $10,01$, using $`(A_1,B_1)=(x_1\lor x_2,x_1)`$ and $`(A_2,B_2)=(x_2,0)`$. Equation (1) fails but $b$ alone gives an increasing decision.

## Full decision at the literal price

Let $`m_0=1+\lfloor P/w_0\rfloor`$ and $`k_0=\lceil\log_2 m_0\rceil`$, with the reviewed logarithmic width $`w_0`$. The [regional construction](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost) supplies positive unary cuts of $`2R_0,2R_0+F_-,2R_0+F_+`$ at joint size $`O(P^{7/2})`$, $`R_0=\lfloor|x|/w_0\rfloor`$. Here we have all cuts of $2r,2r+G$, using $H$ in the general case. Use [regional fusion](https://github.com/amcnamara/research-complexity/blob/286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-014629-two-laws.md#from-a-relative-margin-to-the-literal-cap). OR over all splits of a sum cut, using the AND of both lower bounds. Apply cutwise maximum and minimum to obtain

```math
 2(R_0+r)+\big(F_-\lor(F_+\land G)\big).
```

The even cuts let one padded tree select $`R_0+r`$. At each depth OR the midpoint tests gated by their parent flags, complement once, and AND both branch choices with their parents. Select the corresponding odd cut by the leaf flags. The total with $`K=\lceil\log_2(m_0+q)\rceil\le\lceil\log_2(2^{k_0}+q)\rceil`$ NOTs is

```math
 s+O((T+1)^2+P^{7/2}+(m_0+q)^2)+4(2^K-1).
```

The first square includes two triangular counters. Here $`q\le T`$ in the interval case and $`q\le T`$ also in the general case, since $a+b$ increases strictly at each of $2q-1$ transitions on the chain. For $T=O(P)$ and $`s=o(P^8)`$ the total is $`o(P^8)`$ including every comparison. At cost $`s=O(P^c)`$ every fixed degree strictly above $`\max(c,7/2)`$ suffices. No promise membership is tested. The chain optimality concerns the two counts themselves. A full separator can ignore the counts, or exploit additional regional and raw signals.

## Linear and quadratic requirements on the same wires

Set $`1\ll g\le\ell`$ and $`M=\lfloor P/g\rfloor`$. If $a=b$ on $Y$ and $`D=a-b\ge1+\lfloor b/M\rfloor`$ on $X$, (1) holds and every original interval has right endpoint at least $b(x)+D(x)$. Its packing with the terminal intervals thus requires $`T\ge u_{q^*}`$, also directly by the second optimum. Since

```math
 \tfrac12(1+t/M)\le 1+\lfloor t/M\rfloor\le1+t/M,
```

adding $M$ to each term in (2) gives

```math
 M((1+1/(2M))^j-1)\le u_j\le M((1+1/M)^j-1).
```

For a linear number of slots this yields $`q=O(M\log_2(1+g))`$ and

```math
 K\le\ell-\log_2 g+\log_2\log_2 g+O(1).
```

In particular $`g=\ell`$ gives $`\ell-L+\log_2 L+O(1)`$, already better than the upper midpoint. To obtain the midpoint directly it suffices to take $`g=\Theta(\sqrt\ell L)`$. Taking just $`g=\sqrt\ell`$ misses it by an unbounded additive term. The saving is unbounded for every $`g\to\infty`$ in range.

If instead $`D(x)\ge1+(b(x)/M)^2/8`$ on $X$ with zero difference on $Y$, the packing costs $O(M)$ levels. Below $M$ there are at most $M$ left endpoints. In $`[2^jM,2^{j+1}M)`$ their successive distances are at least $`4^j/8`$, yielding at most $`1+8M/2^j`$ per nonempty band. There are $`O(1+\log_2 g)`$ bands. This proves $`K\le\ell-\log_2 g+O(1)`$, reaching the upper midpoint for $`\sqrt\ell`$ and the endpoint for $`\ell`$. Both arguments also apply if only the corresponding lower bound on $a(x)-b(x)-(a(y)-b(y))$ holds for all opposite pairs. These are implications at all orders where the hypothesis holds, with the same conclusions restricted to a subsequence if only those orders qualify.
