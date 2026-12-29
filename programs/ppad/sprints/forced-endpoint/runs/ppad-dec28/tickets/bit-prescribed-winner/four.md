# Preserving a batch of replies on the first two levels

Use the [finite model](two.md) and [promotion rule](three.md) with four levels, numbered from one at the bottom. We will get the two indistinguishable completions for $`2^n`$ bigger than a fixed polynomial in $H$. As before all maxima, searches over whole tables and choices of witnesses are part of the finite existence proof.

## A restriction on the singleton row

Keep a product of allowed winner sets, one nonempty subset of each triple. It can be restricted to a singleton on any coordinate. Choices on distinct free triples are independent. They may also be limited by the current ordered list as in the three-level argument. In proving the following lemma the list stays put.

On level one return zero except on triples, where the common table supplies the winner. On level two use the same rule for at most three active words. With four or more, any subset of the active words may receive ones. In the completed pair of worlds we also allow any subset on a large set at the other levels. We can also have **previously recorded** replies on these two levels, with this invariant. For every remaining table they can be realized by legal choices with the stated rules. Indeed with the table specified, the two levels' active sets are determined. On a large set, choices at individual level-two cells are independent.

**Lemma.** Given at most $`q\ge1`$ requested replies on levels one and two which occur together in some remaining world, one can record them with the invariant, fixing at most

```math
D=32q^2(H+1),\qquad C(q)=q(5H+1)+qD(2H+1)+4qH
```

additional table entries. The bound is independent of all earlier recordings. The raw answers are held fixed throughout this lemma.

### Keeping old members

Call the witness world $b$. For every requested level-one answer bind the winner on its triple, if applicable. For each requested level-two code, keep up to four active words in $b$ and preserve their accepting executions by binding the exact level-one triples used in them to their values in $b$. When the old cardinality is three bind its own winner too. Also preserve the path on each requested word. This costs at most $q(5H+1)$ entries. Repeated bindings agree. No former triple can become a different triple, and no former large set can become small. Requested ones are protected since the named words remain active. A triple growing larger permits exactly the replies we wish to keep.

It remains to handle the level-two codes with one or two old members, and we can include empty codes as well. On these all the requested replies were zero. We will keep each such set unchanged or make at least four words active.

### Keeping small sets or making them large

While there are untreated codes, for each such code form the following family under the current restrictions. Take every formerly inactive word that passes in some remaining table and every such accepting execution. Put in its support just the free table coordinates which that execution reads at values different from $b$, together with a special token for that word. The token is outside the table coordinates. The execution can be forced by binding **all** its free coordinates to their observed values. Each support has size at most $H+1$.

If some code has a maximal pairwise disjoint family of fewer than $D$ such supports, take their union. Set all table coordinates there to their values in $b$. For each word token there, bind the values from $b$ used in its former rejecting execution as well. All bindings so far still agree with $b$. The cost at this step is at most $D(2H+1)$ since each selected support has only one token. There can be no newly accepting word on this code. A remaining accepting path of such a word would have had a support before this step. If its word was protected it must still reject. Otherwise maximality gives an intersection at a table coordinate. This was a deviation from $b$ which is now precluded. Remove the code and recalculate the families after the new bindings.

When only large families remain, take $D$ disjoint supports per code. Each member has at most $H$ table reads in total. For each remaining code we want four different words and executions with compatible demands across all the codes. Choose independently four uniform entries without replacement from its family. Any ordered pair of different draws has probability at most $H/(D-1)$ that the second uses a deviation on a coordinate read by the first. This holds even for two draws from one family, since the deviations in a family are disjoint. For fewer than $`16q^2`$ ordered pairs the union bound is strictly less than one by the definition of $D$. Thus one can bind the coordinates of the chosen executions simultaneously at cost at most $4qH$. The tokens keep the four words distinct within each code. This proves the claimed estimate.

All previous recordings remain legal under any restriction of the product. If a new request repeats a cell it agrees by the choice of the witness world. At a cell with a permissive large set and no earlier answer, record the requested bit. This completes the simultaneous preservation proof.

## Applying the lemma one level higher

Let $c=1+C(4H)$ and $`B=32H^2c`$. Use the list procedure of [the third level](three.md) with threshold $B$. A direct question at level one or two takes any remaining world and records the answer there, using the lemma. A level-three question maximizes the number of accepting words capped at four over the remaining worlds. Retain the executions of up to four accepting words, giving at most $4H$ lower replies to preserve by the lemma. For exactly three words, also bind their own triple to its value in the same world. This extra binding agrees with the lemma's construction if included at the outset, since the witness still exists. Give the chosen bit on a triple and zero otherwise.

The set of worlds available on the first two levels only shrinks. In particular, the recorded answers on level three stay valid for every remaining world. With less than four retained words a further word would contradict the maximum. On a large set four retained paths still pass. Use a single batch of at most $c$ new entries for each of these direct questions, adding names to the list at its end. At level four use the top procedure of [the third level](three.md). Its own bindings all lie inside the current list.

Let $A$ count direct calls by the observer and in the top executions, including raw calls, and let $M$ be the final list size. Then

```math
MB\le2HB+cA,\qquad A\le H+H^2(M+2(B+c)).
```

Indeed at most $cA$ wins accrue outside the list and each name accrues at most $B+c$ such wins. By `Promotion.costs` in [Batch.lean](Batch.lean), $`A\le16BH^2`$ and $`M\le3B`$.

## Auditing all the way down

Write $U$ initially for the final list with all names of fixed triples, of size at most $M+3(cA+H)$. The old triples use initial names. Start with the at most $A$ direct requests from the simulation, retaining every raw address and every question on levels one through three needed by the observer or a top evaluation. Internal requests of the existence proof need not be included.

1. Add all proposals at level three to $U$. Restrict every free triple meeting the outside of $U$ to its outside names. This respects the ordered list since it contains no such names. Take a provisional world in the remaining product. Evaluate all requested level-three codes throughout $U$ at their respective widths and on up to four active words each. Record all resulting raw and lower calls. The level-three replies in the simulation are legal in this world. Bind the exact triples of the requested level-three codes, and apply the lemma to record the **new** level-one and level-two calls from the audit, using this world as witness. Both steps respect the preference for outsiders of $U$.
2. Form $Z$ by adding to $U$ all names of the now fixed triples, all proposals at level two and the retained level-three members just evaluated. Restrict every free triple meeting the outside of $Z$ to its outside names. This still respects all earlier preferences. Take a new provisional world with the recorded level-one and level-two replies, possible by the lemma. Evaluate every pending level-two code throughout $Z$ at its width and on up to four active words each. Bind its exact triple if any. Record all raw and lower calls of these evaluations, binding the winners for all the resulting level-one triples as well.
3. Add to $Z$ all names of now fixed triples, all proposals at level one, all retained level-two members and up to four active members per pending level-one code. Call this set $Y$. Evaluate the pending level-one codes throughout $Y$ at their widths on the singleton row. Bind any remaining exact triples as in the current table. Complete the table on the remaining free triples preferring outsiders of $Y$ first, then outsiders of $Z$, then outsiders of $U$, then according to the final ordered list.

At each step with $s$ pending requests, a current protected set of size $u$ and at most $f$ fixed triples beyond the initial ones, at most $sH(u+4)$ new requests arise from evaluating on the protected set plus the four witnesses per code. Here $u$ already includes the current proposals. We add at most $s$ own triples and $C(1+sH(u+4))$ entries for lower requests. The size of the next set is bounded by $u+4s+3(f+s+C(1+sH(u+4)))+s+sH(u+4)$. These three steps have polynomial cost in $H$ in terms of recorded raw addresses, names and requests. Enumeration to decide which witnesses to use is unrestricted.

Add two fresh raw marks avoiding $Y$ and all recorded raw addresses. The common completed table chooses a new mark on the raw triple. Replay from level one upwards on both rows. At each audited level all words of the protected set have unchanged activity and up to four active words survive. Any earlier triple that stays a triple keeps its own bound winner. A newly formed triple must contain a name outside the protected set. Its winner is outside that set since all entries fixed before imposing this preference were internal, and all later decisions respected it. This preserves every recorded zero at a proposal. A one on a still larger set is legal by the survival of the proposed word. Earlier ones on sets below size three never occur. Fill unasked cells legally and use the last-entrant argument at the top. This proves the four-level extension.
