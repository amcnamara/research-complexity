# Only the names need to vary

At locality two the same $`\Theta(m\log m)`$ deterministic adaptive and fixed-list bounds hold with **all arities and truth tables public and fixed at each length**. Even the unknown input names are confined to XOR outputs with two distinct essential arguments. The [binary family](binary.md) at `06b3a91cf764d1d35108027a2ee5f86a530d0f8c` has the desired depth by the [adaptive proof](depth.md), but its inactive rows use constants. Here is the conversion cost.

## Make every varying output an XOR

Let $`m_0=13n+12`$ be the old width. Take $`P_*=2^j`$ with $`j=\lceil\log_2(m_0+1)\rceil`$. Extend to width $`m_1=P_*+n`$ with all new outputs zero in both maps. Use the last $n+1$ new positions, with one-based names $`P_*,\ldots,P_*+n`$, as a pool. For each inactive row choose two different pool positions, privately and independently across rows, allowing reuse. Replace its eight constant $Y,H$ outputs by the XOR of its chosen pair. Keep all other records unchanged. Active $Y,H$ outputs already use XORs of distinct positions. The first input of every sorted pair is essential, as is the second.

Mutuality forces zero padding on both ends, so restriction and zero extension give inverse bijections on mutual edges. The source equations, unique other endpoint and colour are unchanged. On arbitrary probe strings the new XORs really can differ from zero. In particular simply claiming indistinguishability by ignoring padding would fail. The new width is linear in $n$. As before, at larger requested lengths append further public zero coordinates.

## A semantic simulation in both directions

Let $D$ and $D'$ denote adaptive depths on the original and new families at a common $n$, each with its own width. Restricting probes to zero padding gives $D'\le D$. For the other direction fix **any** exact tree of depth $q$ for the new family. We will produce a tree of depth at most $2q$ on the old family, with neither printed access nor advance knowledge of the active rows.

Write $`h=\lfloor\log_2 n\rfloor`$. Only $Y,H$ probes need special treatment. Group all eight such addresses of row $i$ together, across both maps. Use the following rule at each node, recording all pool masks supplied so far for the row.

1. For the first $h$ such probes to a row, give its original map reply on the unpadded vertex. All inactive replies are then zero. For an active row these are exactly the new replies.
2. At the next such probe to that row, spend $h+1$ extra probes **once** on the original family to learn whether the row is active. Give $`X_0=c_6,X_1,\ldots,X_n`$ distinct codes of $h+1$ bits. Use their successive code bits as masks and read just the successor $Y$ bit of the row. There are $`n+1\le 2^{h+1}`$ names. Inactive replies are all zero. Active replies form the XOR of two different codes, hence contain a one.
3. If active, use the old replies as usual. If inactive, fix any two pool positions with the same column across the first $h$ masks of this row. These exist since $`n+1\gt 2^h`$. Answer the current and all later probes to these eight addresses by their actual pool XOR. Every earlier response to the row is preserved.
4. All other probes are public or have the same original response. At a leaf, choose matching pool pairs in the same way for any remaining inactive rows with at most $h$ tests. This last choice only witnesses existence and costs no reads.

For every original instance the entire branch now agrees with **one fixed new instance**. Every query address is determined by earlier replies in the simulated tree, so nothing about future queries is assumed. Even paths with arbitrary inconsistent data must give the original required colour. For every row requiring the extra probes, at least $h+1$ target probes were charged to that row alone, including the current one. Together the extra tests cost at most $q$. All other replies cost at most one old probe apiece. This proves

```math
D/2\le D'\le D.
```

The left-hand simulation is adaptive, even for a fixed list on the new family. The adaptive lower bound already applies to fixed lists, and the universal-set upper bound is nonadaptive. No conversion of this simulation into a list is needed.

## Printed and whole observations on the same family

At these lengths, the printed bit depth is exactly $n$. Read bit $j$ from the least significant end, numbering from zero, in the first sorted input name of each successor $Y$ record. This bit is one precisely on inactive rows because the entire old layout lies below $`P_*`$, and the pool lies in $`[P_*,2P_*)`$. The parity of the complementary indicators gives the colour. Conversely follow an empty-chain transcript with fixed pool choices. In fewer than $n$ printed tests there is a row with none of its eight variable records touched. Activate just that row with any different spare, auxiliary label one and activation label three. Only those records can change, and the required parity flips. This also gives exact fixed-list printed depth. Both entire-record holders in the [communication split](../bit-private-wiring/wiring.md#convention-and-plan) can already see the answer separately. Exactly one bit suffices and is necessary for a common labelled leaf.

Whole replies at one vertex have depth $`\Theta(\log m)`$ on the same family. One whole reply can be simulated by at most $2m$ single-bit tests, giving the lower bound. The fixed distinguishing masks work simultaneously across all outputs, giving the upper bound. No cost of unrestricted processing of the $`N=2m(6+2\lceil\log_2(m+1)\rceil)`$ printed bits is bounded below by these comparisons.

## Verification of the conversion

[Padding.lean](Padding.lean) checks the conversion on the lower-bound scales $`n=2^h`$ with $`h=32(k+1)`$. Instead of paying once at classification, `replay` uses one extra old probe per query. It reads successive index bits on the row, repeating the highest bit when saturated. `detected` proves the criterion for an active row. `existsPair` proves there are enough padding positions. `liftHistory` transports equality of complete histories and supplies one common assignment of different padding names per row. Pairs can repeat between rows. Theorems `lifted` and `halfBudget` give opposite colours through $`k(n/16)`$ augmented probes.

In this experiment an augmented query consists of an old bit probe and an arbitrary pool mask. In an inactive row the answer is the old bit XOR the difference at its two chosen pool positions. To realize a physical probe at a varying output, supply the actual pool bits as the mask. Its old inactive value is zero. For every other old output choose the zero mask. Any additional constant-zero output can be dropped. Thus this experiment covers even adaptive, inconsistent queries. The identification of these probes with the new printed records, the extension of the graph by zero coordinates and the converse simulation are hand arguments.

[public.py](public.py) checked fixed arities and tables, encoding and decoding, classification and the printed name test across the 1,153 chains at $n=4$ using one choice of padding per inactive row. The padded width was 132 and the encoding used 5,808 bits. It also checked all 1,024 and 4,096 lists of two pool masks at $n=4$ and $n=5$, respectively. For each list, a pair matching both early tests could still be separated by a later mask after commitment.
