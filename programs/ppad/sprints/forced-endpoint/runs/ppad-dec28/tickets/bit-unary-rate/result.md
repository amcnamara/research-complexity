# Exact signed mass on a fully promised unary image

**Candidate for [mass](../../../../../../OBLIGATIONS.md).** The quadratic logarithmic exponent holds. On every entire promised unary literal image with $m$ vertex bits, let $s$ be the minimum number of literal products modulo two. Write $M$ for minimum exact real absolute mass and $`M_{\mathbb Z}`$ for its integer analogue. Then

```math
 \log_2(1+M)\le\log_2(1+M_{\mathbb Z})
 =O\!\left(\log_2(m+1)\log_2(s+2)\right).
```

For $`m\le(s+2)^{O(1)}`$ and $`s\ge1`$ this gives $`\log_2 M=O(\log^2(s+1))`$. For $`s=0`$ the zero list suffices. The [previous bound](https://github.com/amcnamara/research-complexity/blob/70a970954605cd709d623240c8d68e8a15cdf309/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-total-unary/result.md) had a cubic logarithm in the exponent and used disjoint products. The new proof allows cancellation. It makes no improvement claim for the number of leaves in a partition.

## Domain and price

Fix a size and a printer on independent raw bits. It prints the two unary maps of the [forced endpoint problem](../../../../../../CONTROL.md). Every printed cell is constant or a possibly negated raw bit. A record has one arity bit, a one-based name field and two table bits, so the record width is $`w=\lceil\log_2(m+1)\rceil+3`$ and the print length is $`N=2mw`$. Every raw setting must be valid, with

```math
 P(0)=P(S(0))=0,\qquad S(0)\ne0,
```

and the same first bit on all genuine nonzero endpoints **at that setting**, in every component. The answer may vary between settings. In particular on this whole cube it equals both the parity of red endpoints and the signed count of red sinks minus red sources. These identities follow from the [divergence calculation](../../../../../../CONTROL.md#signed-identity). Neither raw count is the price being minimized.

For each price choose one finite list before the input is seen, exact on the entire image with free values elsewhere. Products may read any printed literals, including fragments of names. Count nonzero products after collection over the binary field, or sum absolute coefficients after collection over the reals or integers. Charge the empty product. There is no output threshold, error, randomness, coefficient precision bound, helper input or shared gate. The lists may be chosen independently. Deleting invisible raw bits leaves at most $N$ variables. A printed product pulls back to a cube or zero. A fixed representative cell for each visible bit lifts every raw product. Thus the minima coincide in both descriptions. The upper estimate for $`\log_2(1+M)`$ also permits a free constant on either side.

## Where the improvement comes from

1. **Two short tests.** With $`u=S(0),v=S(u),t=S(v)`$, pin the records for the first bits of $u$ and $v$ at cost at most $`3w`$ raw bits along any path. The [unary reduction](halving.md#application-to-entire-unary-literal-images) uses $`P(v)=u`$ and $`P(t)=v`$. A failed comparison gives a sink. When both pass, affine closure gives the extra source $`u\oplus v`$. Every coordinate comparison reads at most $`6w`$ bits adaptively. Excluding its failing paths gives clauses. On each branch the answer or its complement is $`C\land\neg D`$ for conjunctions of clauses of width $`h=6w`$ with at most $`L=2m2^{6w}+1`$ clauses in total. This property supplies certificates for both stages after every restriction. The proof does not assume that one short constant face per restriction implies this property.
2. **Which faces contribute.** On a branch restrict one original optimal parity list. For every subface take the alternating sum of the Boolean answer on its free bits. If it is nonzero, at most $`2h`$ products compatible with the pins cover all the free bits. A maximal monomial modulo two meets each remaining clause of the first conjunction, and pinning it suitably preserves a nonzero alternating sum. Repeat, then use the second conjunction. Thus on $n$ branch bits at most $`2^n(s+1)^{2h}`$ faces contribute. See the [cover proof](halving.md#a-maximal-monomial-hits-every-clause-of-the-first-conjunction).
3. **How much they contribute.** Put $`B=(h+\lceil\log_2(L+1)\rceil+\lceil\log_2(n+1)\rceil+4)\lceil\log_2(s+2)\rceil`$. The [dimension reduction](rate.md) bounds each absolute sum by $`2^{420B}`$. A sparse random subset of coordinates shortens the clauses while forcing every possible short cover of that subset to specify almost all the other bits. Split the other bits until only a few remain free, discarding regions where the inner alternating sum vanishes. Even a retained region containing many zero settings contributes just one smaller alternating sum. The logarithmic costs over the successive dimensions sum to $`O(B)`$. No occurrence bound on a printed bit is needed.
4. **Back to one flat list.** Sum absolute alternating sums over all faces and divide by $`2^n`$ to obtain $W$. The [signed reconstruction](faces.md) gives integer mass at most $`W^2\le2^{844B}`$. Multiplying the lists by the disjoint branch masks and adding costs at most a factor $`2^{3w}`$. Since $`B=O(w\log(s+2))`$ uniformly, the bound follows. The random choices in the proof leave a fixed exact list.

## Which comparisons survive

**Overlapping blocks.** The [clock verification](overlap.md) permits repeated and complemented address bits, even contradictory tests. Every setting is promised. For overlapping affine tests of width $`d\ge2`$, counting completed column bases gives $`\log_2 M\le 8(d-1)\log_2(s)/\log_2 d`$ for a nonzero indicator. More generally, if either colour class is affine on each initial branch, the [affine branch bound](bases.md) at polynomial vertex width is

```math
 \log_2(1+M)=O\!\left(\frac{\log^2(s+2)}{\log\log(s+3)}\right).
```

The [disjoint construction](https://github.com/amcnamara/research-complexity/blob/70a970954605cd709d623240c8d68e8a15cdf309/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-total-unary/blocks.md#growth) attains this order with $r$ blocks of $`d=r\lfloor\log_2 r\rfloor`$ bits, $`s=d^r`$ and $`M=2^{(d-1)r}`$. Its answer is already one affine indicator and has a Boolean circuit of size $`O(rd)`$. Hence superpolynomial literal mass can coexist with cheap shared computation.

**Conditional counting.** When the promise holds only on agreement of two tests, values on disagreements are free. The [mixed construction](https://github.com/amcnamara/research-complexity/blob/1e0b9841b4de6db68597632f3439e74ff58ac086/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unary-gap/costs.md) attains $`M=(3^s-1)/2`$ at polynomial width. A short parity list on agreeing rows need not give the value selected by the two successive tests on the rest of the cube. In particular the alternating sums in step 2 would include unconstrained rows. Validity of the distinguished source alone cannot justify that step.

**One image versus all promised descriptions.** The [full unary price](https://github.com/amcnamara/research-complexity/blob/9f3ad14148821d84f471e571108702cde540d124/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unary-accuracy/result.md#comparison-with-a-fully-promised-image) asks for a common list even across coupled choices of records. Here each image can have its own list. If one entire image alone forces $`2^{\Omega(N)}`$ exact mass, even in the larger affine dictionary, our bound forces $`s\ge2^{\Omega(m)}`$ there. This follows by dividing the logarithmic bound by $`\log_2(m+1)`$. The full-domain lower bound by itself gives no such image. This conversion makes no assertion about a new symmetric signed test or about unrestricted separators.

**Next decision.** Can a nonaffine conjunction of overlapping clauses on the [promised clock](overlap.md#why-the-whole-image-is-promised) exceed the disjoint order by an unbounded factor in log mass at polynomial vertex width? A single conjunction already permits arbitrary local tables. The remaining factor of $`\log\log s`$ in the general bound cannot be obtained by varying the overlaps of affine tests alone.

[Verification, replay and prior comparisons](evidence.md) distinguish the hand proof from the formal and finite checks.
