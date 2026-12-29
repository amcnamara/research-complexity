# How small information per check can coexist with a full decision

**PRIOR · compare · candidate.** On the same [layered law](layers.md), there are cheap monotone checks that accept **every required positive on the whole band** and reject every failure in the test distribution between them. Each check's complete crossing record has vanishing Shannon entropy on the successful law. Moreover **any** full supplier of size $S$ can be put in this form at total size $`S+O(P^3)`$, using the top-weight version below. This is an equivalence for that low-information restriction on this law, subject to the additive price. No existence of the unrestricted supplier is assumed in the obstruction.

## A monotone check on all positive extensions

Choose $`p=\lceil2\ell\rceil`$ optional pairs in [the placement](layers.md#exact-placement). Thus there are $`M=2^p`$ prefix strings, with $`P^2\le M\lt2P^2`$. A group means one set of four alternatives, one auxiliary bit's two alternatives, or one optional pair. The base is the set of constant ones of the placement, including all padding. A test mask consists of the base and one alternative per group. Choose its common weight anywhere in the band. In particular we may use its bottom for additions.

Construct an increasing check $W$ of cost $`O(P)`$ as follows.

1. Accept if any port outside the base and groups is high or if any group has two distinct alternatives high. Use OR and the pairwise ANDs inside groups of size at most four.
2. In parallel compute the layered bit on partial masks. Use two positive wires for possible zero and possible one of each intermediate quantity. Carry out a binary sum by OR of the agreeing and disagreeing input pairs respectively, each pair combined by AND. The common source is one. At a site, an incoming zero yields two zero output digits regardless of its group. An incoming one permits exactly the output digits occurring among present alternatives. Each digit flag thus uses an OR of appropriate present alternatives AND the input-one flag, with the input-zero flag added to the zero output flag. Apply the same rule to the auxiliary bit multiplying the second digit. Test for final sum one.
3. Take the OR of both results. In step 2 the optional pairs contribute zero whenever step 1 has not accepted, because the two equal variables cannot both be one.

With neither an extra port nor a double, fill in all missing **base** positions, keeping the actual group choices. This can only raise the input. It produces a word in $Q$, possibly outside the band. The used local lists are affine even with a missing group. A missing multiplier allows only the all-zero local tuple. Thus the system is now a deterministic partial evaluation from source one. In the case of a missing option and a required input one, evaluation is impossible. To ensure the test detects impossibility one may also AND the final bit with the existence of at least one valid output at every operation. On successful partial evaluations all intermediate flags are the true values. If the test rejects, no evaluation can give the required sum. Odd solutions would give coherent evaluations, so the enlarged word belongs to $V$ and the original cannot be positive.

This verifies positive soundness with **all additions**, even if the extra permissions go to the interior of the layout. Choices at a site are never assumed independent when that assumption could reject a positive. At a test mask the check computes exactly $F$. In particular every tested negative is rejected. Acceptance of other negatives is allowed here.

## Spread the work among rare prefixes

For $`y\in\{0,1\}^p`$ let $`B_y`$ be the OR of the optional ports for the value opposite to $`y_i`$ in pair $i$. Use the checks

```math
 C_y=B_y\lor W .
```

They all pass every positive. If $W$ is zero, there is at most one selected alternative per optional pair. Extend those present choices arbitrarily to $y$. Then $`B_y=0`$. Thus their AND is $W$, including on partial masks. At a tested failure exactly one check rejects. A shared implementation of these answers costs $`O(P+M)`$ by building the mismatch bits along one binary prefix tree and sharing $W$. All gates are positive. This particular implementation need not have small information across the following physical cuts.

Partition the ordinary sites into two almost equal parts by site, put all optional pairs on the left, and distribute the fixed ports arbitrarily. The designated-port split is balanced. Recompute $W$ separately for each check on the right. Send the guard $`B_y`$ and the OR of that guard with each left raw input needed on the right. Use those masked wires for the left inputs of $W$, and OR the answer with the guard. The computation agrees on every word with $`C_y`$. Each separate physical cone has a crossing record consisting only of the guard and masked inputs. All producers of the guard can be on the left. The complete AND costs $`O(PM)=O(P^3)`$, counting all masking, repeated gates, guard wires' producers and final combination.

Conditional on a tested positive the optional choices are still independent uniform bits. This remains a useful bound even if the word is then enlarged arbitrarily within the band, as the probability of a zero guard can only decrease. The record is constant unless that guard is zero. Its entropy is at most

```math
 h_2(1/M)+(P+1)/M=O(1/P),
```

where $`h_2`$ is binary entropy. The calculation conditions first on whether the guard is high. Thus neither a lower bound linear in $P$ on **each** entropy nor a prohibition of many small separate entropies follows from [the summed bound](intersections.md#information-on-successful-inputs-alone). The very long records are paid for physically. There is no small-support or low-worst-case guarantee.

## Add only one copy of a general supplier

Now put the law at the **highest** tested weight $`a+w-1`$ by common padding. Let $H$ require every base permission and at least one permission per group. Throughout the band this is exactly the test-mask condition, because there is room for no further one. For any monotone supplier $G$ of size $S$ use all the $`C_y`$ above and one more check

```math
 C_*=G\lor H.
```

This AND is correct on the required band. On positives every check passes. On negatives with $`H=0`$ the last check rejects. With $`H=1`$ the negative is a test mask with layer bit zero and is caught by the prefix checks. The weights below the test are why $W$ was proved positive-sound even on partial masks. The conclusion concerns the required answers only.

Compute the two local halves of $H$, send the right half to the left, and return $H$ and each left input OR $H$ to the right. Evaluate one copy of $G$ there with these left inputs, and OR the result with $H$. This check has a constant physical crossing record on the tested positives. Thus the total number of gates is $`S+O(P^3)`$ with no extra NOTs. The entropy statement is per check on the law at the top, with all its actual shared ancestors accounted for in that check. It does not claim the same bound on the record of the combined decision or on all possible positive laws. In the other direction the AND itself would be a supplier if correct on the entire promise.

The same construction explains why simply making one test presentation-dependent is not enough for the full upper target. It is the possible negatives **outside** $H$ that still need the unknown decision in $`C_*`$.
