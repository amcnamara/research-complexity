# Transport of a physical tape

Use [the ordered comparisons](order.md), the two conditioning limits $`a,A`$ and the moment cutoff $m$ of [the reading lemma](reading.md). Assume its numerical criterion whenever there are more than $m$ markers in the deterministic stack. We describe the induction for a single physical tape. It applies separately to each tape and also to a projection of the alphabet when the projected actions are determined.

## Invariant

Fix a positive persistent transcript $B$ of at most $`j+1`$ names. At a given time suppose we have one deterministic configuration for comparison. Require the state under consideration and the letter at the head to be forced on supported readings with $B$. For each of the two stacks require length and marker mass to agree with the deterministic stack at **all** positive conditionings containing $B$ of size at most $A$. Require the moments to agree through the smaller total size $a$. A statement about the head is tested at an actual named occurrence. Such a class has conditional mass one. State information can be tested at any root of the row.

At row zero the [machine tests](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) put every head at the first column and all symbols at background. The left stack is empty, the right stack has length $`s-1`$ by conditional row mass, all marker moments vanish, and the state is initial. This holds with any allowed $B$.

The invariant forces both top readings, including absence, by the reading lemma. For a projected tape, it forces the projected letters. The top assertion now holds inside any further supported comparison by **restriction** to its small witness. There is no need to carry the prefix used in its proof to another time. Likewise, any individual positive tag must respect the forced read at each head. To test a tape, adjoin that head by unit mass and use the common row tag. Separate tests suffice since the tag specifies the same indexed instruction in each comparison.

Suppose we have determined the action on this tape, including the written letter and move, and the next state being tracked. They must be common to the supported transitions. We may first extend $B$ by retaining an actual root reading with a selected tag. Earlier equalities persist because the caps are on **total size including** $B$. We prove the invariant at the next time with the new persistent transcript.

## The one-step comparison

A stay only changes the letter at the head. On a move, the stack toward the move loses its top. That letter becomes the new head letter. The other stack gets the old head position as its new top with the written letter. A forced empty stack in the direction of motion precludes that action by the local exit test.

These descriptions hold in a joint observation of any needed tuple, in the following precise sense.

* Include the old head and its destination using the local move and the vertical image. This destination is the head in the next row by the arrival rule and unit mass. On a move it is the image of the neighbour on the side being popped. The image of the old head is the new neighbour on the opposite side.
* Compare each selected cell with these two source positions. Immediacy leaves no intervening cell. Vertical transport preserves these comparisons, every comparison within the tuple, and equality of positions. Only the head writes. Thus the old sides, minus the position being popped and plus the written cell being pushed, correspond exactly to the new sides **on the tested names**. The reverse comparisons use the inverse moves.
* With any one external conditioning fixed, reindex sums over those tuples by the vertical moves. For example, include both a name and its vertical neighbour as indices of summation with their incidence indicator. Summing over the neighbour leaves the old term, and summing over the source leaves the new one by the inverse check. Repeat for each entry, with coincidences allowed wherever the test permits them. Auxiliary first and head readings can be inserted or removed by conditional unit mass. The strips are ordinary adaptive observations. When orders occur in both rows include both sets of strips before taking either marginal.

This proves the needed changes of variables at the **same conditioning**, even if it mentions positions in either row. We do not transfer the conditioning in time.

## Identities for the sums

First, for length and marker mass use single-cell reindexing at every conditioning through $A$. A push adds one to length and adds $I$ to marker mass, where $I$ indicates that the pushed letter is a marker. A pop subtracts these quantities for the removed letter, already forced. The distinguished cell has conditional mass one. Thus the resulting length and marker mass agree with the new deterministic values through $A$.

Now work through $a$. Let $N$ denote the marker count of the **shorter stack** in a push or pop comparison. Write $M$ and $`M^+`$ for the moments on the shorter and longer stacks. For a marker feature $g$ equal to one or to a letter indicator, write $`g_*`$ for its value at the extra letter, taking zero if that letter is background. The required identities are
```math
 \begin{aligned}
 M^+_\ell(g)&=M_\ell(g)+g_*\binom{N}{\ell},\\[0pt]
 M^+_\ell(\mathrm{position})&=M_\ell(\mathrm{position})+M_\ell(1).
 \end{aligned}
```
For an old pivot on the shorter stack all farther choices persist. The extra letter cannot be a farther choice. When counting nearer cells it gives exactly one new option for every such pivot and tuple. That option contributes the constant-one moment, irrespective of the extra letter. For the extra cell as pivot, position is zero. Its indicator contribution uses $`\ell`$ arbitrary distinct markers on the shorter stack. After fixing its reading and relevant heads, successive choices have masses $`N,N-1,\ldots`$ until exhausted, by the already established larger-cap count, giving exactly the binomial factor after division by $`\ell!`$. All identities follow by the tuple comparison above. For a stay the stacks are simply transported unchanged.

The deterministic stack obeys the same identities by elementary counting. For a push use them forward. For a pop first recover the constant and letter moments by subtraction using the **new** count $N$, then subtract the **new** constant-one moment for the position identity. No higher moment is used. This proves the moment invariant at the next time through $a$. Finally the next state is tested by the old instruction and the new scanned letter is forced as described above.

## Reuse and cost

The extra marker tuples for the binomial factors and their strips, with the affected heads and neighbours, add at most $`(m+20)(L+1)`$ retained names to a conditioning of size $a$ when invoking a count through $A$. The remaining comparison work can use the bound in [the order proof](order.md#accounting-for-virtual-comparisons) beyond $A$ with at most $`3m+30`$ selected roots. Thus the stated level $`10a`$ suffices. Common-tag and head tests on different tapes can always be made one at a time.

Over arbitrarily many steps the cost stays the same, except for the explicitly retained choices in $B$. The argument at time $y$ proves identities with a universal quantifier over conditionings. At the next time it uses these identities at the original conditioning for each reindexed sum, with the larger cap available only where a marker count is needed. The support proof for the newly scanned symbol uses the moments anew starting with $B$ and a putative violation. This distinction prevents a loss of level at every step of a long wait or a long scan.
