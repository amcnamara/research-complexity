# Many balanced masks at one fixed exponent

**Countertest for arbitrary placements.** Use [the same model and laws](law.md). The [previous four-position escape](../l3-score-cuts/splice.md) at `34a9657de892d76570b6af5fd5b4a13482c7d69d` groups explicit terms. A growing list of such groups need not multiply the original number of conflicts or the original score length. The following construction also works without listing the terms.

Suppose an arbitrary full residual ordered bank has length $T$, packing $R$ and joint positive producer size $s$, as in [the conflict comparison](conflicts.md). Write $z$ for all marked permissions and $u$ for all other raw bits. Under the conditions below, with $K$ masks, there is a bank with

```math
 T'=2T+O(K+1),\qquad R'\le 2R+O(K+1),\qquad
 s'\le 2s+O((K+1)P^4).                                               \qquad (7)
```

Every producer has its own almost bisecting cut of the marks with **one possible record on the union of both supports**, including all feedback. The tables are unrestricted. Only the final decision is required. There is no claim of a cheap common cut, or of constant records off the supports. The constants in (7) are independent of the growing support size and saving.

## What the construction needs

1. The unmarked data of the laws are in a band recognized by positive flags $`L_0,U_0`$ depending only on $u$, with $`U_0\le L_0`$. On $`L_0=1,U_0=0`$, compute both signs of unmarked bits and recover an ordered list of disjoint pairs of marked positions, in **any** order or orientation, with the remaining positions unused. On the laws exactly one of each pair is enabled, and the unused marks are off. Call this condition legal. Pairs may change with $u$. A block version uses fixed bounded blocks containing the two positions of each pair.
2. There is one positive circuit $F$ exact on promised inputs in that band for **all** $z$, even illegal ones. On legal inputs of every admitted $u$, regard its output as a Boolean function $`f_u(x)`$ of the logical labels $x$, ordered zero then one in each pair. Use its unique multilinear polynomial over the binary field. No list of monomials or way to find its degree is required in the circuit.
3. Assign a fixed binary vector of length $b$ to each mark. Require each nonzero functional's kernel to contain half the marks up to $o(n)$, where $n$ is the number of marks. In each nonzero monomial of each $`f_u`$, collect the colors of **both** marked positions of every participating label. Require that they fail to span the $b$-dimensional space. Take $`K=2^b-1`$. The exact condition is on these spans, even when the total number of participating labels is large.
4. The unmarked processing, pair lookup and the circuit $F$ cost $`O(P^4)`$ each for (7). If their actual positive size is $S$ instead, allow $`O((K+1)(S+P^2))`$ in place of the additive term. Include in $S$ the flags and pair indicators in both polarities on the band. All implementations must stay positive on the entire raw cube.

Useful uniform cases of item 3 follow from a degree bound $d$. With arbitrary pairs take $b=2d+1$. With all pairs internal to bounded blocks take $b=d+1$ and use the same color throughout a block. Distribute colors evenly, by number of marks in the first case and by total block size in the second. In the latter place successive blocks in a currently lightest color. Loads differ by at most the largest block size. Thus $`2^b=o(P)`$ suffices for balance. A label order or a rearrangement of pair endpoints need not be frozen before choosing the colors in the arbitrary-pair version. The same coloring works for all of them. One can also allow **linear** arity when each monomial's sites stay in some color hyperplane, which may be different for every monomial. For example all subsets of each of many fixed half-size kernels qualify at once.

## Reproducing a bit without knowing its interactions

For each nonzero vector $v$ use the cut putting $u$ and all marked positions of color $c$ with $`v\cdot c=0`$ on the local side. Retain a logical label when both its positions are local. Set the other labels to zero by enabling their **first** positions and disabling their second ones in a synthetic word. Supply unused marks as zero. Evaluate $F$ on this word with the original $u$. This is a local positive producer $`p_v`$. The multiplexing uses only unmarked conditions available with both rails, constants and retained local marks. In particular no arm of a multiplexer needs a raw mark from the other side. One may OR over the possible partners of each mark, hardwiring the retention test for each pair. This costs $`O(P^2)`$ gates per mask after unmarked processing. No input complements are being taken for free.

On legal words, each monomial survives in exactly $`2^{b-r}-1`$ masks where $r$ is its collected rank, since this counts the nonzero annihilators. This number is odd under item 3, including for the constant monomial. Therefore with integer $`p=\sum_{v\ne0}p_v`$,

```math
                       p\bmod 2=F(u,z).
```

The criterion is also exact for this identity for **every** legal label vector at fixed $u$. A spanning monomial is lost and cannot be restored by other monomials because the binary multilinear representation is unique. Distinct terms can cancel before the test. For the required answers alone there may be more freedom. In particular one can choose another positive extension on unspecified words.

An even simpler variant uses **no pairing information**. Suppose the law fixes an unmarked band and a positive $F$ correct there with the rank property for its polynomial on the independent raw marks at every $u$ in the band. Set every nonlocal mark to zero and leave the local ones unchanged. The same identity holds on **every** marked word, without any label interpretation, validity checks or lower and upper tests of pairs. This covers arbitrary unknown locations at raw binary degree $d$ with $b=d+1$. A bound on degree only after imposing one-per-pair does not justify that raw substitution.

## Illegal permissions without a multiplication of lengths

Use a constant number $m$ of local lower and upper checks $`L_j,U_j`$ on the band. Divide the marks into four equal classes up to rounding. Assign each pair to the first two-class union containing it and each unused position to the first union containing it. Use all six unions, so $m=6$. Require at least one enabled mark in every assigned pair for $`L_j`$. Detect two enabled in an assigned pair or any enabled assigned unused mark for $`U_j`$. Pair membership, assignment and their opposites depend only on $u$. Implications in a lower check can therefore use the opposite assignment indicator. Each check is positive, all its marked inputs are local, and legality is precisely $`l=m,w=0`$ for $`l=\sum_j L_j,w=\sum_j U_j`$.

For each $j$ use one positive bit $`L_j\lor F`$ and one $`U_j\land F`$. Compute the former by ORing **every input** to the copy of $F$ with $`L_j`$, and ORing its output with $`L_j`$ too. Use AND at both stages in the upper copy. These identities hold on every input, even for circuits with constants. Put the copy on the local side of the check, send its check bit out, and gate every remote raw input on its own side before it crosses back. On legal inputs the flag and all returning values are constant. The check reads no remote raw input. All input occurrences and bypasses are included. Only $2m$ copies are needed, independent of $K$.

The sum of these $2m$ bits is $`t=l+(m-l+w)F`$. Make the single diagonal score

```math
 D=(K+1)\big((2m+1)((m+1)l+w)+t\big)+p.                              \qquad (8)
```

Each weight is just fan-out into the two counts. Use the same bit on both axes for each term. Let $M$ be the sum of the weights, including each $`p_v`$ once, so $`M=O(K+1)`$. The first digits of $D$ recover $l,w$, then $t$, since $`0\le p\le K`$, $`0\le t\le 2m`$. On legal words use the parity of $p$. Otherwise $`m-l+w\ge1`$ and the value of $t$ uniquely determines $F$. Thus **the entire unmarked band**, including words with any number of doubled or absent marks, has no positive and negative sharing a value of $D$. The order requirement on the two equal scores follows. There are at most $M$ disjoint integer conflicts in this band. In the raw variant take $D=p$ directly.

This is why we need the positive bit $F$ on all marks for (8). Copying an arbitrary long original bank here instead and scaling it by $K+1$ would cost order $KT$ slots even within one flag band.

## Both closures, including the other unmarked inputs

Replace every contributing bit $H$ of (8) by $`U_0\lor(L_0\land H)`$ with its multiplicity. These outer flags are always local. Let $D'$ be the resulting sum. Make two copies of the original bank. For the first use $`L_0\lor A_i,L_0\lor B_i`$ and for the second $`U_0\land A_i,U_0\land B_i`$, with the same input and output masking convention. These copies each use one balanced cut of choice with $u$ local, sharing the original gates **within** the copy. Add a unit diagonal copy of each outer flag. The resulting scores have three ranges.

| Outer flags | First score | Second score |
|---|---|---|
| Both zero | $a$ | $b$ |
| Lower only | $`T+1+D'`$ | $`T+1+D'`$ |
| Both one | $`T+2+M+a`$ | $`T+2+M+b`$ |

All constituent pairs are positive and ordered on the full cube. The three ranges are disjoint and strictly ordered in both coordinates, so within each the old condition or the diagonal condition applies. Cross-range comparisons are hit at the start of the later range. This proves $`R'\le 2R+M+2`$ by shifting the old hitting sets independently in the first and last ranges. The length is exactly $`2T+M+2`$. The score difference vanishes in the middle even on positives. An original zero difference on all negatives is preserved. Positive hit coverage is lost.

The circuit has the price in (7), with all unmarked work and its possible repetitions included. The local outputs of (8) may be implemented using **different placements of the same raw input** for different cuts, one vertex per port in each cut, with unrestricted crossings in the count tables. These are cuts of the individual producer cones. The diagram of all cones taken together need not have any such cut.

## Checking the two installations

For [the earlier four positions](../l3-score-cuts/splice.md#what-the-unmarked-ports-tell-us) reuse the positive weight test $`W(u)=|u|+2\sum_i s_i(u)`$, its next threshold and the unmarked syntax there. The syntax recovers the ordered pairs. For [the tree layout](law.md#installation) use $`W(u)=|u|`$ and the common unmarked weight. In either case write that value as $w_0$. With $S_0$ the positive simulation of the syntax on $`W=w_0`$, take

```math
        U_0=[W\ge w_0+1],\qquad
        L_0=U_0\lor([W\ge w_0]\land S_0).
```

At equality the complement of any unmarked bit is the threshold $w_0$ with just its own raw summand removed, retaining even indirect occurrences. A triangular threshold table per bit costs $`O(P^3)`$ altogether. Use both rails to evaluate a signed unmarked circuit positively at most doubling its binary size.

For the tree syntax, check all unmarked constants, program tags and matching local instructions, including the mandatory zero star at each permission site. Check the first control fails and the second succeeds by the [cubic feasibility calculation](../l3-projected-budget/budget.md#physical-circuit-cost) at unit one. Check that selected blocks form rooted trees on the indicated edges, with both endpoints of each edge agreeing, and that each active block has one ordered pair, the prescribed coefficient paths and representative. Check the expanded tree traversal, supply and sum trees against these instructions. For example one can form the connectivity and directed parent reachability matrices by successively allowing each vertex as an intermediate. Require a unique reachable root per component and the indicated parent toward it. Fixed incidence order determines the tour. Block sizes are bounded, and paths internal to blocks are fixed by their endpoints. There is no need to check that a traversal was sampled with any particular probability. Restrict tree sizes to the stated bound by summing membership flags. These tests and indexing the visited switches in contour order cost $`O(P^4)`$: even following the successor of each directed edge for $`O(P)`$ steps from every root with a dense one-hot update costs this much. The only unchecked raw inputs are the marked permissions.

Here is a positive $F$ on **all** marked words for either syntax. At a switch with input zero, output zero is always possible, and output one is possible precisely if both permissions are enabled. At input one, output zero and one are possible exactly when the corresponding permission is enabled. These are the four choices of $`z_0,z_1`$ in the installed linear relation, including the case $`z_0=z_1=1`$ at input zero. Compose the resulting two-by-two Boolean relations in contour order starting at one. A two-label product on the earlier paths uses the very same composition. Unused coefficients can be zero. Track feasibility of the two possible total parities by convolving the two attainable values per tree with XOR of the value indices, using only AND and OR on their feasibility flags. Accept when zero is attainable. Use identity transitions for missing steps and a zero contribution for missing trees. Distinct trees use disjoint coefficients. The original control and parity proof now gives the exact sign. This last computation takes $`O(P^4)`$ even allowing $P$ padded trees with $`O(P)`$ switches each, selecting endpoints by unmarked pair indicators. This is the extra premise needed for the short score (8), verified here.

On legal labels the earlier rule is one plus the sum of quadratic terms modulo two. The new one is one plus the sum of tree products. Both include the constant for even acceptance. The degree in the latter is at most $`2Ac\ell`$ with the walk constants of [the law](law.md#sampling-a-layout). Use the block coloring. Taking $c$ smaller if needed gives, for example, $`K=O(P^{1/4})`$. Thus the very laws proving (1) to (6) **admit** the transfer (7) for any old bank. They do force the use of many different cuts. Extrapolating (5) without its pool restriction would need an additional argument about all banks, even after an old decision is free to discard every old auxiliary result.
