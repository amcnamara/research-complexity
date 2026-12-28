# Two arbitrary circuits by nesting a comparison

**HOST · compare · hand deduction.** The requested size and NOT bounds follow by composing the comparison in [the earlier mixed construction](https://github.com/amcnamara/research-complexity/blob/405f76f37e1019129044825247b9306123d0d5e4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-ambiguity/merge.md#one-query) with itself. That source states the result with one precomputed list of monotone cuts. Here we compute just the requested inner comparison each time. The address of that comparison uses bits already available while the outer computation is accurate. Incorrect addresses later in the pass cannot affect the decision. This is a deduction from the earlier ingredients, with no priority or independent review claim.

## Statement with a physical price

Take two acyclic circuits on the same $P$ inputs, each with at most $k$ NOTs. The outputs may be arbitrary bits and must be preserved **everywhere**. Binary AND and OR and unary NOT are paid gates. Wires, inputs, constants, depth and fan-out are free. Let $s$ be the total physical size. Let $`B_p,B_q`$ count binary gates in the two output cones, duplicating a shared gate in these two counts if present. Put the cheaper cone second. For $`k\ge1`$ the resulting circuit uses $`k+1`$ NOTs and at most

```math
 (k+2)\big(B_p+(k+1)B_q+4k+(k+1)(34k+32)\big)+k+1
 \qquad (1)
```

gates in all. In particular, even if the cones overlap, $`B_p,B_q\le s`$ gives $`O((s+P)(1+k)^2)`$ when $`k\le\lceil\log_2 P\rceil`$. For $`k=0`$ retain both circuits as given. The construction works with every fixed choice of the four-regular host, labelling and singleton charge. It makes no use of the promise or of any external lifting result.

Order the NOT gates of each cone topologically. Its transcript is the word of **inputs** to these gates, first bit most significant. Append zeros to length $k$. Write $p,q$ for the two corresponding integers and $`N=2^k`$. A pass cuts all NOTs, supplying wires where the NOT outputs would have been. A pass with correct supplies so far computes the next true producer bit. Binary gates are copied once per pass including all internal sharing, and every use of a cut NOT gets the same supply. Padding needs no original gate.

A pair of rails for a bit means wires for its value and complement. A binary AND of bits with both rails uses AND for its value and OR for its complement, and dually for OR. Complementation swaps wires **only where both have already been produced**.

## Inner query

Suppose the $`k+1`$ bits of an integer $T$ and the $k$ bits of an integer $z$ have both rails available, with $`0\le T\lt 2N`$ and $`0\le z\lt N`$. Compute the predicate $`[q+z\ge T]`$ without a new NOT.

1. Produce both rails of the low $`k+1`$ bits of $`T+(2N-1-z)+1`$ and of the carry. This is a ripple addition of $T$ and the complemented zero extension of $z$ with incoming one. The carry means $`T\ge z`$. If absent, accept. Otherwise the low word is $`T-z`$. If its high bit is one, reject. This handles all out-of-range thresholds.
2. Use the complement rails of the remaining $k$ bits of the difference as supplies in a pass of the second cone. Let $u$ be a producer bit in that pass and $b$ its supplied bit. From a tail value $r$ compute the following, folding backwards from a terminal one.

```math
 H(u,b,r)=(u\land b)\lor((u\lor b)\land r).
```

The pair $`(1,1)`$ forces acceptance and $`(0,0)`$ rejection. Opposite bits pass the tail. Up to the first mismatch with the proposed word, the producer is exact. The fold therefore compares $q$ with that word. If $`q+z=T`$ the entire pass is exact and furnishes the original second output as well.

Each full adder uses at most thirty binary gates for both rails. Each parity polarity uses four three-literal products and three ORs, hence eleven gates. Each carry polarity uses a four-gate majority. For the range test, AND the comparison with the complement of the difference word’s high bit, then OR with the complement of the carry. This takes two gates. Together with the fold this costs at most $`B_q+30(k+1)+4k+2=B_q+34k+32`$. The inner module has a definite Boolean value on malformed rails too. Its correctness is required only on valid rails.

## Outer query

Compute $`[p+q\ge T]`$ for a supplied dual-rail $T$ by one pass of the first cone. At step $i$ let $`u_i`$ be its producer. Form $`z_i`$ from the preceding producer bits, then a zero at $i$, then only ones. For the preceding complement rails use the supplies already made. Constants give both rails of the fixed suffix. Set

```math
 b_i=[q+z_i\ge T]
```

by a fresh inner module and supply this bit to the cut. Finally run one more inner module with the full tentative transcript and its supplies as the two rails of $z$. Use its answer as the terminal tail and fold the outer pairs backwards using $H$.

Here is the correctness invariant. Until an equal pair occurs, each earlier supply was the complement of its producer, so the current producer and all previous rails are exact. In this situation $`u_i=1`$ means $`p\gt z_i`$ and $`u_i=0`$ means $`p\le z_i`$. Hence the first pair of ones proves $`p+q\gt T`$ and the first pair of zeros proves $`p+q\lt T`$. In either case arbitrary later computations are masked. If there is no equal pair then the final call has $`z=p`$ and gives the correct answer. This last call removes any need to clip $`T-q`$ outside the transcript range. At $`T=p+q`$ neither forcing case can occur. The outer pass and the final inner pass therefore give **both original outputs**.

Every dependency goes forward. An inner module reads raw inputs, the target rails and only earlier outer pairs. It never reads the current supply or future bits. In particular a shared producer or a bypass around earlier NOTs requires no predictive evaluation. The outer pass and fold cost $`B_p+4k`$ plus $`k+1`$ inner calls. There is no list of $N$ precomputed cuts.

## Extract the total and replay once

Search for $`p+q`$ as a $`k+1`$-bit integer. From most significant to least, set the next proposed bit to one and all following bits to zero after the recovered prefix. Run the outer query at that target. The answer is the actual next bit. Spend **one** physical NOT on that answer for its complement. Induction gives both rails of the total, including zero and $`2N-2`$. Make one final outer query at that exact total, returning the two output wires identified above. This costs $`k+2`$ outer queries and $`k+1`$ total unary gates, proving (1). No complement of either returned bit was assumed. One additional binary AND or OR can combine them if required.

This uses the [addition of exposed ranks](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/combine.md#joint-ranks-add) as motivation and the first-disagreement comparison of [the asymmetric result](https://github.com/amcnamara/research-complexity/blob/405f76f37e1019129044825247b9306123d0d5e4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-ambiguity/merge.md) as the actual operation. Equation (1) replaces the latter's exposed-side hypothesis by repeated traversals. Markov's decrease count alone does not price those traversals.
