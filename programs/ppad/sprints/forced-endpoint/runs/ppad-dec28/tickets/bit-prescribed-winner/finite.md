# Keeping the transcript when the winner changes

A parity calculation on the smaller row removes the depth restriction of the [four-level argument](four.md). It is a device for constructing the oracle. We drop the parity rule level by level before enlarging the row.

## Finite statement

There is one table $F$ on unordered triples of names, with $`F(T)\in T`$. A name consists of a bit string and its width. For this finite argument include all names at the finitely many widths in use. Triples use a common width. Each choice code $c$ describes a Boolean predicate with accepting set $W(c)$. The observer may ask its bit at a proposed name $w$. The bit must be zero outside the set, zero if the size is below three, and on triples exactly the indicator of $F(W(c))=w$. With at least four members any subset of members may have ones. These rules include stronger restrictions at small sizes than are needed for the premise.

Use any finite collection of codes arranged in $h$ levels, with any number of codes per level. The same set may occur at different codes or levels. To test membership at one word a deterministic computation can make at most $`H\ge1`$ adaptive Boolean queries to lower levels, a raw row with $`2^n`$ positions, or fixed data. Fixed data can include frozen choice blocks. The table entries already fixed use only an initial set of names. The observer has at most $H$ direct queries to any of these sources combined. All programs are fixed across the two comparisons, and their deterministic computation between queries is unrestricted. There is no direct table access requirement. Any triple can itself be printed as a constant set.

Start with $`s\in\{1,2\}`$ fixed marks in the raw row. Give the row indices distinct names via an injection $`\phi`$ into a single width. Include the initial marked names in the initial set. Let $L$ bound its total size. Allow all the named triples in the table even if no code explicitly requests them.

Use the following bounds, with $h$ iterations of the update. In each iteration use the current $`q,\ell`$ to compute $v$, then update both quantities simultaneously.

```math
\begin{aligned}
D&=(1+3H)^h,\qquad (q,\ell)=(H,L),\\[0pt]
v&=\ell+(1+3D)q,\\[0pt]
(q,\ell)&\ \leftarrow\ \big(q+Hq(v+4),\ v+3q\big).
\end{aligned}
```

**Claim.** If $`2^n\gt q+\ell+2`$ at the end, there are two legal worlds with the **same** table, the same observer transcript, and respectively the original row and a row extended to three marks. The table winner of the three marked names is a new name. The two worlds need only agree on observed answers and the fixed data. At a fixed $h$ the bound is polynomial in $H+L+1$.

## A calculation on products

A Boolean function on a finite product has width at most $d$ here if it is an XOR of finitely many terms, each depending on at most $d$ coordinates. This is degree with respect to arbitrary one-coordinate indicators over $`\mathbb F_2`$. An XOR preserves the maximum bound, as does complementation. A conjunction adds bounds by distribution. A branch on a bit of width at most $a$ with two continuations of width at most $b$ costs at most $a+b$ since the two guarded branches are disjoint. Thus a deterministic decision tree of depth $H$ on bits of width at most $a$ has width at most $Ha$. The query address may be different at every node.

**Lemma.** Suppose $p$ has width at most $d$ and is one somewhere. There is a single set $S$ of at most $d$ coordinates such that **every** assignment outside $S$ can be extended to make $p$ one.

If $p$ is constant take the empty set. Otherwise two assignments differing in one coordinate $i$ have different outputs, by changing the coordinates one at a time. Write $u,v$ for the two values there. XOR the two restrictions $`p_{i=u}`$ and $`p_{i=v}`$. The result is one somewhere. Each term omitting $i$ cancels and all other terms now involve at most $d-1$ coordinates. Thus $`d\ge1`$ and induction applies. Add $i$ to the resulting exceptional set. With the difference equal to one, at least one of the two choices for $i$ makes $p$ one. This proves the lemma. There is no assertion that a *fixed assignment* on the exceptional set forces the whole transcript. The values on it can respond to all the other choices.

[Difference.lean](Difference.lean) checks this argument, including products, adaptive branching, finite parity and the cost of one triple term below. A common three-element alphabet suffices by mapping it onto each nonempty allowed set of winners, with repetitions if necessary.

## A provisional rule on the smaller row

Maintain nonempty allowed subsets of each table coordinate, initially unrestricted except for the fixed entries. Their product is the space of tables. On the smaller row provisionally fill all levels of interest in increasing order. Write $`a_c(u)`$ for membership as determined by preceding levels. At a cell return

```math
e_c(w)=
\bigoplus_{\substack{T\ni w\\ \lvert T\rvert=3}}
 [F(T)=w]\prod_{u\in T} a_c(u).
```

The XOR is over unordered triples at the code's width. It is zero for an inactive proposal and for a set of size below three. An exact triple has precisely one contributing triple for its winner. A larger set has no restriction beyond membership. This defines legal answers on every table, including across all equivalent triple descriptions.

Raw and fixed bits of the smaller row are constant as functions of the table. If previous bits have width at most $d$, membership has width at most $Hd$, and a cell has width at most $1+3Hd$. Starting with the loose bound one, $D$ above suffices at every level, however many terms occur in the XOR. For at most $q$ prescribed cell replies the indicator that **all** are realized has width at most $qD$. Prescribing zero uses complementation. These bounds hold after any product restriction by applying the calculation anew. The observer does not have to compute the XOR or find the small exceptional set.

## Audits from the top down

Pick any provisional world on the smaller row and run the observer. Retain the raw reads and all requested cell replies, including every direct query even on a failed attempt. Frozen queries already agree. These requests are jointly feasible in the provisional rule. We will reduce the number of pending levels by one at a time. At all times $q$ bounds the total number of pending requests plus retained raw reads. A growing set of size at most $`\ell`$ includes all names of individually fixed winners' triples, the initial names and all previously protected sets. An outside preference on a coordinate is a restriction, separate from the individually fixed entries.

Suppose level $j$ is the highest pending level, allowing an empty step. For each triple without an individually fixed entry, the earlier preferences require choosing outside each earlier protected set which the triple crosses, meaning it has at least one name outside that set. These sets are nested. Keep the following order of operations.

1. Form $p$ for **all** pending replies in levels one through $j$, using the provisional rule in the current product. It is feasible by induction. Apply the lemma and add to the growing set all names of triples in $S$, and all proposals of pending cells at level $j$. Call this protected set $`V_j`$. Its size is at most $v$.
2. On every triple with a name outside $`V_j`$ require a winner outside $`V_j`$. Such a triple has no individually fixed entry and does not belong to $S$. A name outside $`V_j`$ respects every earlier preference since the protected sets only grow. Choose allowed values on all coordinates outside $S$ respecting this new restriction. Extend on $S$ to realize $p$. Use the resulting provisional world for this step. The arbitrary values just chosen are temporary. Only the new preference and the next explicit bindings persist.
3. For each pending code at level $j$, record its membership executions at every name of the right width in $`V_j`$ and at up to four active names, taking all if there are fewer. Keep all raw reads and all lower requests from these executions. Bind its winner if its active set is exactly a triple, to the value in this world. Include all three names of every such binding in the growing set. The binding respects every preference so far.
4. Archive the replies at level $j$. Keep the older pending requests on lower levels in addition to the newly recorded ones. They are jointly feasible under the provisional rule through level $j-1$ because the current table is a witness. We will require the archived replies in the final worlds, without reimposing their parity formula.

Step 3 needs at most $Hq(v+4)$ additional raw or lower reads and at most $q$ bindings. This proves the stated update. The choice of the four active names uses unrestricted finite reasoning and does not require a short discovery procedure. Crucially, each new preference is imposed **before** recording the evaluations at that level. Lower-level choices can later be changed freely within their restrictions provided the pending replies remain feasible.

## Completion and replay

After the last step take one table satisfying the surviving product restrictions. Exclude every recorded raw index and every index whose image belongs to the final growing set. There are at most $`q+\ell`$ exclusions by injectivity. Add $3-s$ fresh marks to form the larger row. The triple of marked names has no individually bound entry, and every new image is outside every protected set. The old images are inside all of them. Thus a new name wins. With no levels, choose this winner directly.

On **each** row fill choices in increasing level order. At level $j$ the recorded membership executions replay by determinism. All their raw and lower reads have the specified answers. For each archived code compare its old set in its audit with the actual set now.

* The proposal was protected, so its membership is unchanged. The old set survives if it had at most three words. Otherwise at least four old words survive.
* A final set below size three must have come from one below size three and the recorded bits are zero. With at least four final words any recorded ones are at genuine members.
* If both sets are triples they are identical, and the recorded bits use the bound winner. If only the final set is a triple, the old size was at most two. The new triple must meet the outside of $`V_j`$ because membership was preserved throughout $`V_j`$. The table chooses outside $`V_j`$, so every recorded proposal has bit zero as required.

These tests hold simultaneously on repeated requests, since each code was audited in just one world. Assign legal values to the other cells. An exact triple anywhere uses the very same table, even if its presentation was never queried. On a large set the remaining cells can be zero. This completes the upward induction and the observer transcript replays. [Replay.lean](Replay.lean) verifies the local implication from survival and membership to legality, and the final conflict at the original proposals.

The final oracle need not satisfy the temporary parity formula on large sets. Enforcing it there after adding the fresh marks would require preserving information about all active names and is not justified by the audit.
