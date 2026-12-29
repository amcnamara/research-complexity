# Testing arbitrary additions with one parity per extra permission

**PRIOR · compare · candidate.** Here is a monotone decision on a larger positive class than the sampled masks. It covers every [layered instance](layers.md#exact-placement) at once for its fixed graph of wires, with **arbitrary additions anywhere** through a growing interval. It rejects all the required negatives there, including those with no relation to this layout. This gives a controlled escape from the restrictions on successful histories. The supplier for unstructured short paths is still missing.

## A general circuit

Keep [the exact model and margins](failures.md#physical-placement-and-additions). Count every fixed one of the direct installation and require its presence. Work with the binary lists of [the slope construction](recovery.md#the-decision). We may further delete any fixed set of permissions from consideration in these lists. Choose any subgraph of transmitting edges of the socket graph, with a fixed acyclic orientation of arbitrary depth. All other edges are called exterior. Choose a fixed set of exceptional sites with $r$ incoming transmitting incidences in total. In a list tuple distinguish incoming transmitting coordinates $x$, outgoing transmitting coordinates $y$ and exterior coordinates $z$.

Call a permission ordinary if it is discarded from these lists or every exterior label is zero. Thus arbitrary padding at sites where only the zero tuple is kept counts as ordinary. It never contributes a form to be matched. A circuit of size

```math
 O\left(P^2+P\,2^{r+s}(s+1)\log(2P)\right)                       \qquad (1)
```

with zero NOTs has the following properties throughout the interval of $w$ weights.

* It rejects every physical negative there.
* It accepts whenever the fixed ones are present, there are at least $`a+w-1-s`$ ones among the fixed ones and ordinary permissions together, the binary lists have compatible affine choices and **every nonexceptional binary list projects affinely onto all incoming transmitting labels**.

Here $`s\ge0`$ is an integer. Include the threshold as a positive guard, with the fixed-one and nonempty binary-list tests. The threshold costs at most $`P(P+1)`$ by unary counting. The sufficient positive conditions are increasing and impose no extra restriction on added permissions inside the interval.

### Sampling exterior slope bits

Let $b$ be an assignment of dual bits on exterior edges. In the local affine equation the exterior contribution of each tuple is the one bit $`b\cdot z`$, using the incident coordinates of $b$. For an ordinary tuple this vanishes. By the guard at most $s$ other permissions are high. This bounds the number of possibly relevant forms on $b$, even if one extra tuple uses three exterior edges.

Fix a family of $`O(2^s(s+1)\log(2P))`$ assignments to the exterior edges, matching every attainable vector of values on any at most $s$ such forms. Indeed, choose a uniform binary assignment. Any attainable vector on $j$ selected forms has probability at least $`2^{-j}`$ by linearity. There are at most $`(1+2P)^s`$ prescriptions allowing padding, so independent samples and a union bound suffice. Include one assignment at $`s=0`$. Fix the family before the input. No assignment is selected at query time.

### Each check

AND over this family and the $`2^r`$ possible patterns on the incoming transmitting edges at the exceptional sites. At each site, for an outgoing transmitting demand $h$ a candidate incoming word $u$ requires that

```math
 u\cdot x+h\cdot y+b\cdot z
```

be constant over all present binary tuples. Process the sites in reverse topological order as in [the local tests](recovery.md#local-tests). At an exceptional site use the guessed $u$ when its downstream demand is flagged. Else use all directly flagged candidates, for which every other candidate has been refuted by a pair of present tuples. The guessed contribution on each raw tuple is a hardwired index. Pass the check on any flagged local refutation or if the flagged constant terms can sum to zero. All tables have constant size per site, with linear combining cost. The depth can be long because no guesses per layer are used.

For soundness, incompatibility of the affine choices gives [the odd dual witness](recovery.md#what-each-check-tries-to-refute). Match its incoming guesses at the exceptional sites. Match its exterior contributions on all present binary tuples by the preceding family. The assigned exterior bits themselves can differ from the witness. This does not change any relevant local equation. Inductively every available demand and direct flag agrees with the witness on the transmitting edges. If a site has no direct flag this can only remove possibilities. No refutation or even sum is possible on this check. A physical negative with the guards high necessarily has incompatible affine choices, since a compatible binary choice already supplies a direct positive subword.

For completeness, on a positive satisfying the sufficient conditions every propagated demand has at least one candidate by full projection or the explicit guess. Choose one such candidate per site in reverse order. In the absence of a local refutation the resulting constant equations hold on the affine hulls. All edge coefficients agree at their ends, including the exterior ones regardless of sample. On compatible choices the constant terms therefore sum to zero. This check passes. Every check passes, proving (1).

The [group recovery](recovery.md#guess-parities-of-missing-values) can be used on the other sites when a bounded number of layers is available. With $k$ further unknown deficiencies and $t$ layers multiply the nonthreshold price in (1) by $`O(2^{3tk}e^k k\log(2P))`$ for $`k\ge1`$. The same true guesses prove rejection in every coloring and one good coloring suffices on positives.

## The whole layered experiment with additions

Place the [layered masks](layers.md) at the **bottom** weight $a$. Use every routed wire as a transmitting path and discard all but the zero tuple at unused sites. The acyclic direction runs from the source through the layout to the final equality comparing the sum with $t$. The source is the leaf pinned to one. Orient each optional pair from its two unary leaves to its equality site and then to the final parity tree. All used incidences outside the wires have label zero on the test lists. Every one in every sampled mask is now counted by the ordinary guard. In particular the common padding ones remain counted.

Take the final equality and the equality site of each optional pair as exceptional. This uses at most $`r=2p+2`$ guessed incoming bits with $p$ optional pairs. The outgoing branch copies see both input labels, the sums see every input combination, and each multiplier list projects onto its input even when its multiplier is zero. Fixed signs preserve this property. All remaining sites are sources or have the same full-projection property. At $`s=w-1`$ the threshold is just $a$. **Every** extension of a sampled mask in the band therefore meets the count and projection conditions. In particular the circuit accepts every required short-path positive above any such mask, even above an initially negative sample. On the other side **all** physical negatives in the interval are rejected.

Take $`p=\lceil2\ell\rceil`$ as in [the low-information control](escape.md). At $`1\le w\le\lfloor\ell\rfloor`$ equation (1) gives $`O(P^6\ell^2)`$ gates, at most $`P^7`$ eventually, with no dependence on the number of possible complete masks. Both $`\Theta(\sqrt{\ell})`$ and $`\Theta(\ell)`$ are possible at this price. The input does not identify the sampled mask. The circuit only needs the transmitting subgraph, the exception locations and the count condition. It is a different computation from accepting immediately on extra permissions.

## Limit of this sufficient condition

Take a linear-size matching of sockets small enough to fit the fixed margins. Require just the matching row tuple at each of its endpoints and extend the matching by zeros elsewhere. Pad at other sites to the lower weight. If such a row meets the sufficient condition for **any** transmitting subgraph and deletion pattern, the sole permitted tuple at each matching endpoint must be retained. Each matching edge outside the subgraph then consumes two nonordinary ones. Each transmitting matching edge ends at a distinct site whose incoming projection is deficient. Thus a matching of size $m$ requires $`m\le s/2+r+k`$ even with the unknown-defect extension. This failure is independent of the choice of the subgraph or ordering. It concerns the coverage guarantee. A decision for all short paths could use other tests, and a failure of the sufficient condition need not force failure of an individual circuit.
