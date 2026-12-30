# The projected rank can be sharp even with all the weighted tests

**Author control for a relaxation.** Take $`t=p=q=m\ge2`$, $`N=m^2`$, an integer $`2\le L\le m`$ and any $`0\lt\theta\lt 1`$. Compare the [supervisor's binary packing estimate (5)](../../reports/2026-12-30-082327-binary-packing.md) at `3d09dd07652d38b3fa65768b52fa40952a18f76f`. Its comparison family has the necessary distances. The following gives the same order of projected rank in a **single numerical payment system**. It also permits tests of arbitrary real matrices chosen after seeing that system.

There are $`r=\Theta(NL)`$ slots with all of the following properties.

1. They pay the exact Hamming distance on every ordered pair. All products have complete supports. Every product except $O(N)$ of them is a positive multiple of a directed cut. In the notation of [(15)](exceptions.md), the exceptional sum $H$ satisfies

```math
 \mathrm{rank}(P H P)=O\left(\frac{N}{L}\ln(2L)\right).             \qquad (21)
```

2. Two groups of $q(t+p)$ cut slots pay precisely $`\theta`$ on each edge, and give **actual** signed maps for every odd-distance pair as in [the parity construction](mixing.md). They give zero at even distance.
3. Separate cut slots pass [(17)](rank.md) for the **whole** target for all real weights, with repetitions. They also pass all these tests for just the remaining even-distance target, even if we require two disjoint lists, one per parity, and allow signed rows and columns of each list only at that parity. This reserves the previously specified odd maps unchanged.

The even-distance assertion is only a family of necessary tests. The argument does not supply simultaneous signed directions there. In particular, simply combining the projected-rank test with all of (17) cannot yield the desired gain. At $L$ comparable to $`\log m`$, (21) matches the supervisor's lower bound in order for the patterns given by the cuts. Indeed these cuts alone meet [(16)](exceptions.md) by the single-pair tests, and the projected Gram identity gives their projected rank exactly. This application of the lower bound uses the masks and does not require an assignment of the missing directions. No sharpness for the **number** of exceptional products is inferred.

## Select a short list of parities from one circuit

Use the binary linear encoder proved in [the rank comparison](rank.md#paying-for-all-the-masks-at-once), with padding as there. It uses $O(N)$ XORs and every nonzero input has at least a quarter of its output bits set. Sample

```math
 w=\left\lceil 128(N/L)\ln(2\mathrm e L)\right\rceil
```

of its output coordinates independently with replacement. For any fixed nonzero input the sampled weight $Z$ obeys

```math
 \Pr[Z\le w/8]\le 2^{w/8}\mathbb E[2^{-Z}]
 \le 2^{w/8}(7/8)^w\le\exp(-w/32).
```

There are at most $`(\mathrm e L)^{N/L}`$ inputs of weight at most $N/L$, by weighting the binomial expansion by $`(1/L)^j`$ at weight $j$. Thus some fixed sample has weight at least $w/8$ on all nonzero such inputs. No randomness is used at evaluation.

Make a list with $L$ copies of each raw input bit and $`\lceil 8N/w\rceil`$ copies of each sampled output. Remove constant outputs. Distinct inputs differ in at least $N$ list positions. For changes of weight at least $N/L$ use the raw bits, otherwise use the sampled outputs and linearity. The list has at most $NL+8N+w$ positions. Only the sampled coordinates can have nonzero projection, in dimension at most $w$.

For each position use both orientations of its cut. Use two copies of this collection. By [(18)](rank.md) with $`d=N=q\max(t,p)`$, one copy alone pays the rank tests on the whole target. To test the remaining target, split the weighted block matrix into two diagonal blocks by parity. Apply (18) to each with the corresponding restricted lists. The off-diagonal blocks are zero and ranks add. These tests therefore fit even within the two restricted collections. This last statement allows the additional parity restrictions on the **signed maps**, keeping the nonnegative payments unchanged.

## Account for every product of the encoder

Merely bounding the cost of the circuit does not by itself bound (21). An extra directed cut in a distance factorization can raise the projected rank. The following construction specifies every product.

Use a separate binary tree for total parity, with a single occurrence of each input bit. Its two oriented groups are the ones in [the signed construction](mixing.md#the-signed-rows), each paying $`\theta/(q(t+p))`$ per slot where active. These are the only signed rows and columns fixed in advance. Reserve a small amount $`\delta\gt0`$ times bit distance per position of the two lists, paying $`\delta`$ in each applicable orientation. Repetitions incur the corresponding number of physical slots.

In the XOR circuit for sampled bits, remove any gate taking a zero input or two identical linear forms, substituting its other input or zero as appropriate. Discard gates not used. The remaining gates, including those of the parity tree, each have two independent binary linear forms as inputs. All four input states occur on the original cube.

Propagate demand back through the finite acyclic circuit, summing demand at each output over every use. At an XOR with output demand $`u\gt0`$ place demand $`(1+\epsilon)u`$ on **each** input. Use four products, one for each row state $s$ of its two inputs. The row factor indicates state $s$. At column state $s'$ the column factor is

```math
 u\left((1+\epsilon)d(s,s')-
   {\bf1}_{\mathrm{parity}(s)\ne\mathrm{parity}(s')}\right).
                                                                    \qquad (22)
```

For $`\epsilon\gt0`$ this is positive exactly off $s$, and it takes both positive values $`\epsilon u`$ and $`2(1+\epsilon)u`$. Each of these products has complete supports and is a noncut. Summing the four products gives the two input demands times their bit distances minus the output demand times its bit distance.

Choose $`\epsilon`$ sufficiently small for the parity tree alone to use strictly less than one unit at every raw input. Indeed its demand there is $`\theta(1+\epsilon)^{\mathrm{depth}}`$. Now choose $`\delta`$ sufficiently small for the remaining circuit and raw copies to fit strictly inside the remaining budget at every input. All their demands are finite multiples of $`\delta`$. Pay each unused raw balance by its two directed cuts. Telescoping gives the exact Hamming equations, and all noncuts come from $O(N)$ XORs. No additional factors are hidden in equations or changes of sign.

The cut columns project into the span of at most $w$ sampled outputs and one parity. All raw and complementary raw bits project to zero. Hence (15) proves (21). The system works for arbitrarily large ratios in [(13)](mixing.md) and for arbitrarily small positive payments on the reserved lists. It accommodates **all** Hamming intervals. Its small projected rank cannot be attributed to disregarding the cost of computing its parities.
