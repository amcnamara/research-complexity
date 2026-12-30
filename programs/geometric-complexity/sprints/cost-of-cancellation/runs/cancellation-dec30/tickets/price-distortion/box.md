# Sharp radius for the full signed box on the same marks

ROBUST · [Host and narrower prefix slice](host.md) · [Changes of units](maps.md)

**Claim.** For even $`n\ge8`$ put $`h=(n-2)/2`$. Fix an integer $`W\ge1`$. Use the [reviewed normalized readings](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-host/review.md) at `bd8ae21306fee3b65393bfeaf35a3c0badacad3c` and the [all-bit face](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host/faces.md) at `8e1ef549228e75845525898c0b52a5d73d57f770`. Consider every integer correlation price of maximum norm at most $W$. Require integer mark prices meeting both conditions.

1. On **every** assignment with constant directed rows and zero prefixes, the score is twice the given correlation score, up to a common additive constant.
2. No other assignment ties or beats the best of those scores.

The minimum worst-case maximum norm of mark prices is exactly

```math
B_* = hW+1 .
```

One affine substitution achieves it with zero additive constant. The lower bound allows an arbitrary choice of price separately for each input. The result concerns this fixed dictionary and score scale. It does not assume an arbitrary evaluator reveals assignments or even uses these marks internally.

## Upper bound

Write $`r_i`$ for the singleton prices and $`v_{ij}`$ for the pair prices. Each row has $`2h+1`$ directed bits. Choose the middle one as its representative. Give every reciprocal XOR price $`-v_{ij}`$. For constant rows this contributes the intended double product and subtracts $`v_{ij}`$ times each endpoint. Hence the total field to place on the representative of row $i$ is

```math
2r_i+\sum_{j\ne i}v_{ij}.
```

Place this field with **three** marks. The middle bit has a singleton and XORs with the two distinct prefix bits on either side, all three evaluating to the representative when prefixes are zero. Partition the list of $`2h+3`$ terms (taking the single twice) in advance among three bins of at most $h$ terms. This is possible since $`h\ge3`$. Price each of those three marks by the sum in its bin, of magnitude at most $hW$. Give prefix singles and consecutive directed XORs price $`-B_*`$. All other prices are zero. The substitution is integral and affine, with one fixed offset for the whole box. It uses $`O(n^2)`$ signed terms and wires on $`O(\log(2+nW))`$-bit prices and indices. Its inverse on the face is the [row sum and reciprocal map](host.md#one-affine-price-map-for-the-entire-slice) divided by two.

A nonzero prefix bit can be cleared at a gain of at least one. Its single penalty exceeds the magnitude of the only possibly nonzero incident XOR price. After clearing prefixes, keep the representative and change a broken row to its constant value. With $b$ breaks at most $hb$ positions change. Indeed each nonconstant side of the middle uses at least one break and has only $h$ sites. Only the reciprocal XORs of changed positions can lose score, at most $W$ each regardless of the other rows. The representative and its two prefix XORs stay fixed. The removed penalties give a net gain at least $`b(B_*-hW)=b`$. Thus all invalid assignments lose strictly, and direct substitution on valid ones proves the score identity. No change of host, mark selection after prices or auxiliary witness is needed.

For $n=4,6$ the same proof works at $`1+W\max\{h,\lceil(2h+3)/3\rceil\}`$. No sharpness is asserted there. For the much narrower sign pattern of the finite prefix test [the radius can stay unchanged](host.md).

## Lower bound allowing every auxiliary mark

Take one central row with representative variable $x$. Call its first $h$ neighboring variables $`a_1,\ldots,a_h`$ and its last $h$ neighbors $`b_1,\ldots,b_h`$. The remaining neighbor, at the middle position, has no price. Use the score

```math
W\sum_{i=1}^{h} (x a_i-x b_i-a_i+a_i b_i).
```

These coefficients are within the full box. Each summand before multiplying by $W$ is $`-a_i(1-b_i)`$ when $x=0$ and $`-b_i(1-a_i)`$ when $x=1$. Thus two winners have $`(x,a_i,b_i)=(0,1,1)`$ for every $i$ and $`(1,0,0)`$ for every $i$, respectively. Set the unused neighbor to zero in both. Each yields a valid assignment. By alternating differences on valid words, the price of the unique reciprocal XOR between $x$ and each $`a_i`$ must equal $-W$ at the specified score scale.

Exchange the first $h$ directed bits of the central row between these two winning assignments. Both new assignments have one break. Each occurs on a cover of the same fixed base. Only the following changes survive **in the sum of the two scores**.

* Each of the $h$ affected reciprocal XORs changes from one in each assignment to zero in each, gaining $2hW$ in total.
* The single consecutive XOR between positions $h$ and $h+1$ changes from zero to one in both. Write $q$ for its price.

Every other row is unchanged. The two values of any swapped singleton or XOR with a zero prefix simply exchange places. All other consecutive XORs stay zero. These exhaust the marks. Since both new assignments must score strictly below the original optimum, $`2hW+2q\lt0`$. Integrality gives $`q\le-hW-1`$. Even nonlinear price selection cannot improve the claimed radius. At a cap of $hW$ at least one invalid assignment ties or beats the best valid one.

## Effect on a finite depth test

For any radius $W$ the preceding substitution pulls the host support back to twice the entire correlation support on the box. In the rational notation of [the price maps](maps.md#two-exact-maps), suppose $`Y=TX+c`$ with $`LT=I`$, and $g$ clears $`L^\top`$. Write $`A=\lVert L^\top\rVert_{\infty\to\infty}`$. A uniform scalar error at most $2g$ on the integer $Y$ box of radius $`gA(hW+1)`$ therefore gives error at most one on the correlation box. Remove the known translation and divide by $2g$. The substitution and affine output correction add no maxima. This uses $`n\ge8`$.

For precision, apply the [earlier finite depth candidate](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-192116-depth.md) at `720ed8d2bb853df6ec8e6e18545bbf2205740073` **conditionally**. Suppose the host approximation is an attained positive envelope minus a signed real affine and maximum graph. The envelope is a maximum over one polyhedron of $b$ inequalities with free equations, with slope and intercept affine in its point. Precomposition by the fixed affine price map and positive rescaling preserve that form, including the intercept and attainment. On the graph allow reuse and arbitrary biases. Write $D$ for maximum depth counted from inputs or constants and $`B\ge1`$ for an integer upper bound on the sum of $`\binom{k}{2}`$ over physical maxima of arity $k$. In this paragraph set

```math
\begin{aligned}
j&=1+16(n+1)^2(n(4B+1))^2,\\[0pt]
W&=48(n^2+1)(2+4n+2n^2)4^n j^D,\\[0pt]
m&=n-D\lceil\log_2(4nB+1)\rceil .
\end{aligned}
```

At this $W$, the stated premise implies $`b+2\ge(3/2)^m`$ if $`m\ge1`$. The transfer uses no rounding. The finite depth premise is separate from the [count for approximate values](tube.md). No depth conclusion for an arbitrary negative lift follows.

## Attribution and scope

The field distributions and coupling bounds of [Choi, Theorem 4.2](https://arxiv.org/pdf/0804.4884v1#page=9) and the boundary tests of [Fang and Warburton, Theorem 2.7 and section 3](https://doi.org/10.1007/s11128-020-02681-x) are close comparisons. Especially relevant is [Lobe and Kaibel, v1, Theorem 10](https://arxiv.org/pdf/2302.04162v1#page=15). They require the correct field and coupling sums plus strict improvement to a constant state for any inconsistent chain at fixed outside spins. The upper proof implements this sufficient local condition after clearing prefixes. [Their Theorem 14](https://arxiv.org/pdf/2302.04162v1#page=27) reduces their constraints to cuts with connected sides. A cap on the largest parameter is already their objective. The lower proof here requires no local improvement promise. Here the three specific coincident readings pay for a potentially oversized field. The paired exchange forces one actual price even after arbitrary redistribution over all marks, using two tied global winners for one specified price. This is an author proof, without an independent verdict or priority claim.

## Two tests against weakening the score requirement

**Only preserve the winning set.** For the single displayed witness the least integral radius is still $`h+1`$ if *only* the maximizing assignments need agree. For each $i$ set all neighbors to zero except possibly $`a_i`$. On the four choices of $`(x,a_i)`$ the only loser is $`(0,1)`$. Agreement of the other three scores and strict loss force a positive alternating difference. This is $-2$ times the corresponding reciprocal XOR price, so each such price is at most $-1$. The exchange forces $`q\le-h-1`$. The construction with $W=1$ suffices since scaling the target does not change its winners. This lower bound needs agreement on all maximizing assignments. Recovering just one winner would lose the two-word test.

**Allow score error but no large overestimate.** Even with real mark prices, suppose every valid score is within $`\eta\ge0`$ of twice the prescribed score plus an offset, and the optimum over all assignments is at most that offset plus $`\eta`$. Then

```math
-q\ge hW-4\eta .
```

In fact, let $S$ sum the $h$ left reciprocal prices. Vary $x$ and the common value of *all* left neighbors as two bits, fixing every other neighbor to zero. The four-point alternating difference in the valid mark scores is $-2S$. Terms between two left neighbors depend on only one of the varying bits and cancel. The ideal difference is $2hW$, so $`-2S\ge2hW-4\eta`$. The two original assignments each score at least the offset minus $`\eta`$, and each swapped one at most the offset plus $`\eta`$. Therefore $`2q-2S\le4\eta`$, giving the claimed estimate. In particular the loss is independent of how many reciprocal prices were affected. A value-only guarantee does not promise these valid scores.

**Checks.** Run `python3 -B exchange.py` here. [The replay](exchange.py) compares the full coordinate differences of the swap and the four-point test on six host dictionaries, 3,263 coordinates per test across the dictionaries. It also checks 10,880 directed-row patterns and the two local losing patterns. In [Tie.lean](Tie.lean), `negative` and `exchange` verify the integral implications assuming the displayed score differences. Their axioms are `propext` and `Quot.sound`. The error implication `stable` additionally uses `Classical.choice`. Use the [same Lean command](host.md#adverse-test-and-coverage) with `Tie.lean`. The full mark identities, tied global assignments and median construction are hand proofs.
