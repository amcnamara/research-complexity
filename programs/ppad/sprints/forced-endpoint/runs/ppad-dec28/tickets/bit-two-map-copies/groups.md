# Charging the misses that still need individual visits

This lemma is about a partition of the **blue heads** in an old locality-two graph. It addresses stretch. It uses neither a count supplied with the instance nor a choice of partition by the printer after seeing the wiring. Use the [mutuality convention](../../../../../../CONTROL.md). Pad the two maps with irrelevant arguments to exactly two names per output. A **hit** is a blue word $x$ with $`P(x)`$ red and $`S(P(x))=x`$. Each old red-to-blue edge gives exactly one hit. All other blue words are misses. Put $`h=2^{m-1}`$ for width $m$.

## Disjoint groups selected by the label

For sufficiently large $m$ use base-two logarithms and set

```math
 r=\lfloor (\log m)/2\rfloor,\quad k=\lceil\log\log m\rceil,\quad B=2^k .
```

Reserve $r$ suffix bits as a selector. Set aside $`2^r`$ disjoint consecutive groups of $k$ other suffix bits. This fits since $`1+r+k2^r\le m`$ eventually. For small widths where the definitions fail or do not fit, take $`r=k=0`$ and $`B=1`$. The selector names its own free group. A block consists of the $B$ words obtained by varying just that group. Blocks partition all blue words.

One encoding of a block index swaps the chosen group with the last group, then removes the last group and the colour. Neither the selector nor any unused suffix position is moved. To unpack labels, insert the requested low word and swap back. A binary tree of prefix indicators decodes the selector in $`O(2^r)`$ gates. Masking and the $k$ reduction trees for the selected bits cost $`O(k2^r)`$ more gates. Thus either direction, increment or decrement on the index and tests for either boundary all fit $`O(m)`$ gates and $`O(\log(m+1))`$ depth. For increment use a binary tree of conjunctions and pass the preceding prefix down to each child, and use the same construction on complemented bits for decrement.

## An inexpensive test for an entire block

List failures in fixed order. First test $`P(x)_1=0`$, then one failure $`S(P(x))_i\ne x_i`$ for each coordinate. Their **syntactic** supports are respectively the two names of $`P_1`$, and index $i$ together with the two names of each of the two predecessor records selected by the names of $`S_i`$. Include even irrelevant arguments. A failure is stable if this list avoids the entire free group. Veto a block if any stable failure holds. A veto guarantees $B$ misses. We call a block without a veto open.

Write $`D_P(v)`$ for the array of the two argument bits gathered from $v$ per predecessor output, and $`D_S`$ analogously. A bank with operand $`(u,v)`$ reads $`(D_P(u),D_S(v))`$. Tables are applied separately. Let $U$ be the free-group mask and $H$ the word with the free bits zero. Let $`J_i`$ be the OR of the two replies in record $i$ of $`D_P(U)`$. Use two operands

```math
    A=(H,P(H)\land\neg J),\qquad B_0=(U,J).
```

Here and below masks act coordinatewise. The first test is stable when $`J_1=0`$. The test at $i$ is stable when $`U_i=0`$ and both entries at $i$ in $`D_S(J)`$ vanish. At these tests the data gathered at $A$ give the exact answers. One OR tree finishes the veto. In particular the computation of the second halves of the operands uses the first halves only. With a pair of replies fixed, the equations that define these operands are acyclic.

The following identity lets one refine a block at a particular $x$ without losing its veto test. For $`V=(x,P(x))`$ we have

```math
                   V\land\neg B_0=A. \qquad (1)
```

For the second half use $`P(x)_i=P(H)_i`$ whenever $`J_i=0`$. The identity holds after gathering too, since each argument just selects a coordinate. One cannot generally replace the masked second half of $A$ by all of $`P(H)`$ in (1).

## Few open misses

There are at most

```math
              h\,\frac{5(2r+1)^5}{2^r} \qquad (2)
```

misses in open blocks. The bound can be loose at small sizes. In particular the number is $`O(h/\log(m+1))`$ and even $`o(h/\log^c m)`$ for each fixed positive $c$.

Fix **all** nonselector bits of a blue word, including the actual values in all potential groups. Consider those selector strings for which the word is an open miss. For each, take the first true failure. Record in order the positions and values of its selector arguments, padding to five slots with a blank symbol. There are at most $`(2r+1)^5`$ records. If two selectors give the same record, each forces the other's failure to be true since the nonselector arguments are fixed. Minimality both ways gives the same first failure. This argument uses the actual wiring fixed throughout the comparison.

Since the block is open, the list of this common failure must meet the selected group. Give also the first place in the list that does so. The old coordinate at this place determines the selector uniquely by disjointness of the groups. This proves injectivity on the slice, hence (2) by summing over $`h/2^r`$ slices. No independence of the selector and the equations was used.

## Stretch consequence

Place one passage on the guaranteed first edge with a visit to each of the $`h/B`$ blocks. Budget $`O(B+\log(m+1))`$ steps per block plus $`O(\log(m+1))`$ per open miss and per **first** hit encountered in that block. Stop this scan at the first hit of each open block. Its total budget is $`O(h)`$ by (2). Give each hit's own old edge the interval up to the next hit or the block end. This costs $`O((B+1)\log(m+1))`$ per such edge even if every point is a hit. The first edge cannot itself be a red-to-blue edge. The argument bounds maximum stretch and does not charge the sum of the costs of all hits to the first edge. It requires a reversible way to begin and end the intervals without guessing the location of a hit. The lemma by itself supplies no such graph.

## Checks

[Groups.lean](Groups.lean) proves the common-failure implication, the injection and the cardinality inequality given the forcing and leaf recovery premises. On Lean 4.19.0 the first two use `propext`, and the last uses `propext`, `Classical.choice` and `Quot.sound`. The supports, token encoding, asymptotic bound and accounting above are by hand.

[partition.py](partition.py) checks all 3,072 valid pairs at width two with both names in coordinate order, plus 60 larger examples up to width 13. It checks the veto against direct supports and all actual failure lists, identity (1), and the absence of any repeated charge on each slice. The 69,984 points comprise 56,874 in vetoed blocks, 10,189 open misses and 2,921 hits. These small sizes exercise admissible choices of groups without testing the rate in (2).

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-map-copies
python3 -B "$d/partition.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Groups.lean")
```
