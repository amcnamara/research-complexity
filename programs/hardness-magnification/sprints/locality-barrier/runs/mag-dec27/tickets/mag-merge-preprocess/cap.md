# Constant direct-reader caps change the order of the saving

Use the preliminary model of [the matching construction](matching.md). Let $`a_i`$ count the queries reading raw bits in block $i$ and $`U_i`$ the set of suffixes of its positions missing every preliminary pin. Write $m$ for the number of suffix bits.

**Candidate.** For any fixed $`\varepsilon>0`$ and $`q\le (1/2-\varepsilon)\log_2 n`$,
```math
 \sum_{i:a_i\le q}|U_i|\le (2+3\cdot 2^{2q})L+o(L). \qquad (11)
```
Thus with any fixed cap per block the saving is at most $`O(L)`$. Some fixed cap already gives $`\Theta(L)`$ saving. For example, leave one position per block out of the matching, answer it by an identity query and use the majority variant with samples from distinct blocks. Besides three direct readers for flags and endpoints, there is the identity, at most one orientation sample and, if needed, two constant queries. This limits direct readers to seven per block. The $`\Theta(Ls)`$ saving from leaving entire blocks out uses growing local counts.

## An exact cost core

Consider two distinct prefixes $p,t$ sharing four zero coordinates and at least $`\lceil4\log_2 n\rceil+1`$ common ones. Designate one shared coordinate as $b$, of either desired value. Reserve three other shared zeros $w,y,u$ and $`\lceil4\log_2 n\rceil`$ of the remaining shared ones as $`x_i`$. Let $C$ denote minimum size with every binary AND or OR, unary NOT and constant charged.

For either $`k=s-m-1`$ or $`k=s-m+1`$, there exists a function $G$ on the prefix bits with $`C(G)=k`$ satisfying the following condition. Its value depends on the input $b$ at exactly two contexts, the other prefix bits of $p$ and $t$, and there its value equals $b$.

Start with $G$ equal to $y$ on $`w=1`$, and on $`w=0`$ equal to $b$ AND the indicator of those two contexts. This costs $`O(n)`$. Use the [earlier saturation argument](https://github.com/amcnamara/research-complexity/blob/f25571e215f71e112dd3110a0556ce45446b5dd7/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/feedback.md#an-exact-size-witness-with-one-unused-input) with different substitutions preserving these exact contexts. On $`w=1`$ the desired form between steps is $`y\lor F(x)`$. To add a conjunction of positive literals on the reserved ones, first substitute $`y\gets y\lor u`$, then $`u\gets u\land x_i`$ for each literal, then $`u\gets u\lor w`$. On that slice the last substitution sets the old $u$ to one. The resulting disjunction has the new term and is independent of $u$. The whole slice stays independent of $b$ throughout.

On $`w=0`$ the indicator includes $`y=u=0`$ and requires every reserved $`x_i=1`$. The first substitution preserves the conjunction $`y=u=0`$. The middle substitutions change nothing on points satisfying the required ones, and cannot repair a missing one. The last is identity on this slice. The two contexts are thus preserved at **every** step.

One shared gate at the input of a minimum circuit suffices for each substitution. All subfamilies of middle-layer conjunctions give distinct endpoints by evaluating at that layer with $`y=0,w=1`$. Their log count is at least $`n^4/(\lceil4\log_2 n\rceil+1)`$, exceeding the [log catalogue bound](https://github.com/amcnamara/research-complexity/blob/584f270cc5aa0108cfe9d90b2cfc9d8d01c32570/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-mixing/lower.md#a-shared-word-on-any-large-set-of-suffixes). Extending a function by unused inputs preserves its cost when nonconstant, by restricting them back and propagating constants. A path to a hard endpoint must hit $k$ exactly.

## A one-point change with both signs

If restricting $j$ essential inputs of a circuit leaves a nonconstant function, at least $j$ gates can be deleted. Keep only gates reaching the output. Count gates with a constant result during propagation as $d$, and those with a constant predecessor and nonconstant result as $e$. The latter are bypassed. Every fixed input and constant gate feeds a successor, giving $`j+d\le2d+e`$ by counting pins. This also covers simultaneous restrictions.

Let $f$ be an extension of $G$ to $`k'`$ new bits, with just one table entry flipped, at a new-bit pattern containing **both** a zero and a one. Then
```math
 C(f)\ge C(G)+k'+1. \qquad (12)
```
Fix all but one new bit of each sign to their matching values, deleting at least $`k'-2`$ gates. Write the remaining matching values as $`i=1,j=0`$. If a circuit of size $`C(G)+2`$ or less sufficed, setting $`i=1`$ could delete at most one gate. Indeed $j$ would remain essential, and setting $`j=1`$ then recovers $G$. Likewise $`j=0`$ could delete at most one. Thus each bit has one reader, an AND for $i$ and an OR for $j$. A NOT or a gate forced by the matching setting would become constant and lose a successor too, since its cofactor is nonconstant. Now set $`i=0,j=1`$. The two distinct readers both become constant. The later reader also loses a successor since $G$ remains nonconstant. This removes at least three gates, a contradiction.

## Three alphabets on a block pair

Use the set $`D=U_p\cap U_t`$. Within each alphabet below every diagonal word is positive and every unequal ordered cross is negative. Only positions from $D$ need vary in these two blocks. All other entries are fixed across the alphabet.

* **At least two ones and two zeros.** Choose the shared $b$ to have value zero, and take $`C(G)=s-m-1`$. For symbol $`a\in D`$ of these weights, substitute $`b\gets b\lor[z=a]`$ where $z$ consists of the suffix bits. The mixed minterm costs $m$ gates by grouping the positive literals and using one negated OR for the negative ones. This changes exactly the entries at $`(p,a),(t,a)`$. For two unequal symbols choose a suffix bit where they differ. In the crossed table that bit is essential, and **either** fixing retains a single change on $`m-1`$ bits with both signs. At least one fixing loses two gates, by forcing a reader and losing a successor. Both cofactors are nonconstant. By (12) the cross costs at least $`C(G)+m+2>s`$.
* **Weight one.** Use $b$ of value one, and $`C(G)=s-m+1`$. For unit vector $`e_i\in D`$, substitute $`b\gets b\land\bigvee_{j\ne i}z_j`$, costing $`m-1`$. Each block changes at the common anchor $0$ and its unit vector. The anchor is fixed across words and need not be in $D$. For unequal indices every suffix bit is essential on at least one of the two blocks. Setting the suffix to all ones recovers $G$ and deletes at least $m$ gates.
* **One zero bit.** With $b$ of value zero and the same size, substitute $`b\gets b\lor\bigwedge_{j\ne i}z_j`$. The anchor is all ones, and fixing all zeros recovers $G$ on a cross. Again unequal indices make all suffix bits essential.

A repeated record of the $`a_p+a_t`$ direct answers on two distinct diagonal symbols would accept their ordered cross by [the two-side argument](patch.md#cross-the-two-orientations). Preliminary outputs are identical since only untouched bits vary. Each alphabet therefore has size at most $`2^{a_p+a_t}`$. Allowing also the two constant suffixes gives
```math
 |D|\le 2+3\cdot 2^{a_p+a_t}. \qquad (13)
```

Group prefixes by their first $`\lfloor n/2\rfloor`$ bits. The groups without the required common zeros and ones together have $`2^{-\Omega(n)}L`$ blocks by the elementary binomial tail. In each other group at most $`\binom B{M+1}`$ blocks with $`a_i\le q`$ can have more than $`M=\lfloor2+3\cdot2^{2q}\rfloor`$ untouched positions. Indeed any shared $`(M+1)`$-subset contradicts (13). Here $`M\log_2 B=o(n)`$, so even over all groups and counting every exceptional block at full size these contribute $`o(L)`$ positions. This proves (11).

The construction uses no search for minimum witnesses. It is a separation by explicit substitutions, counting and gate deletion in the paid basis. It does not extend unchanged to free negations or to a one-step XOR in the inner witness.

## Verification

[cap.py](cap.py) checks 64 endpoints, 768 substitutions on 1,024 assignments each, 35,849 unordered mixed symbol pairs with 279,052 cofactor tests, and 160 anchored pairs for suffix lengths four through eight. It checks the changed positions and necessary dependencies, without computing minimum costs. I replayed [Saturate.lean](https://github.com/amcnamara/research-complexity/blob/f25571e215f71e112dd3110a0556ce45446b5dd7/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/Saturate.lean) for its earlier cost crossing lemma. This context-preserving path, the deletion argument and the alphabet bounds are hand proofs.

```sh
P=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-preprocess
python3 -B "$P/cap.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$P/../mag-merge-feedback/Saturate.lean")
```
