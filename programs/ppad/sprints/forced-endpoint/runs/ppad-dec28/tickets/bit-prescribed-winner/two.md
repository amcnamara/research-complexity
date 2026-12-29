# Two levels of choice cannot guarantee the prescribed winner

This is a finite lower bound. It allows arbitrary Boolean predicates and renamings at the indicated nesting depth. It does not by itself handle a fixed oracle with arbitrary polynomial clocks.

## Access and claim

A raw row has $`2^n`$ cells. A proposed word is one of their addresses. The public predicate checks the corresponding bit. Fix the proposed address $`x=0^n`$. All other fixed data are independent of the row.

A choice question specifies a printed verifier and a word. It asks if that word is selected. An inactive word must have bit zero. On each exact triple there must be one winner across **all** descriptions of that set at its width. On other sizes impose no requirement except rejection outside the set. In fact the construction below picks nothing on one or two. A lower verifier can use raw bits and fixed data. An upper verifier can additionally use lower questions. Each invocation of a verifier on a proposed word costs at most $H$ direct questions. A deterministic observer asks at most $H$ questions, raw, lower or upper, including setup. Arbitrary deterministic computation between questions is harmless. The lower and upper codes have disjoint syntax, but share the winner table. Width is part of each name.

Allow a previously fixed winner on every triple contained in a set of old names. Include these old names and $x$ in an initial list of at most $H$ names. Assume $`H\ge 1`$ and

```math
2^n\gt 6000000 H^{13}.
```

There are two legal completions giving the observer exactly the same transcript. One raw row has just $x$. The other adds two words and the prescribed choice on that raw triple is different from $x$. This already prevents a guarantee of returning one at the sole member while respecting the prescribed choice on triples. The claim is about arbitrary deterministic redesign of the test, including questions about equivalent presentations.

## Simulating a common transcript

Use the singleton row for raw answers during the simulation. Maintain a growing ordered list $V$, starting with the initial names. Append a word the first time it is proposed in an upper question, before answering. The final size of $V$ is at most $2H$. Also keep a table of **fixed winners**, meaning that the indicated triple will always use that winner. Initialize the table on the old triples. Never change an entry. Reuse the bit of a repeated question.

When fixing a new triple contained in $V$, choose its last name in the list. When fixing a triple meeting the outside of $V$, choose among its outside names a word of least load, breaking ties by a fixed order. Increase that word's load by one. Loads start at zero and are never reset. Only lower questions will use the outside rule.

**Lower question.** Determine the accepting set on the singleton row by unrestricted finite reasoning. Record the first up to four members. If the size is three, fix its winner if necessary and return the corresponding bit. Return zero on every other size. Computing this set in the existence proof incurs no requirement to furnish a list to the observer. Only the evaluations at a bounded number of names will need to be preserved.

**Upper question at $w$.** Evaluate the verifier on all words of its width in the current $V$. Also evaluate it on the other two words of every previously fixed triple won by $w$ when $w$ was outside the list. Freeze this list of evaluations before starting. Use the same procedure to answer the raw and lower questions arising in these computations. The list $V$ cannot change during them.

If precisely three tested words are active, and that triple is contained in $V$, fix its winner if needed. Return one only if precisely three tested words are active and their triple now has $w$ as its fixed winner. Otherwise return zero. In particular, the upper procedure never fixes a fresh winner on a triple extending outside $V$. Earlier wins of $w$ on triples contained in the list require no extra evaluations.

## Why the load stays small

Let $L$ be the number of lower questions, including calls in upper evaluations, and let $b$ be the maximum final load. The number of direct raw and lower calls together during the observer and upper evaluations, excluding the proof's internal enumeration for lower questions, is at most

```math
H+H^2(2H+2b)\le 3H^3+2H^2 b.
```

Suppose $`b\ge2`$ and let $d$ count the names of final load at least $`\lfloor b/2\rfloor`$. Each load increment uses a distinct lower triple, so $`bd\le3L`$. At a name attaining $b$, consider the last $`\lceil b/2\rceil`$ increments. Just before each of them its load is already at least $`\lfloor b/2\rfloor`$. Both partners either belong to the final list or, by the minimum rule, have final load at least that much. No partner pair is repeated. Consequently

```math
b\le 2(2H+d)^2.
```

If $`b\gt H`$, then $`L\le5H^2 b`$, so $`d\le15H^2`$. In all cases $`b\le578H^4`$ and $`L\le1159H^6`$. This count handles arbitrary adaptive concentration on a word that the observer promotes only later.

Let $U$ contain the final $V$ and all recorded lower members. Thus $`\lvert U\rvert\le2H+4L\le4638H^6`$. All fixed triples lie in $U$. For each asked lower verifier preserve its evaluations on all members of $U$ of the relevant width and at the proposed word of that question. Record all raw addresses read in these evaluations in addition to the direct raw addresses already read in the simulation. The total forbidden indices including names in $U$, plus two spare places, is at most

```math
3H^3+2H^2 b+HL(\lvert U\rvert+1)+\lvert U\rvert+2\le6000000 H^{13}.
```

[Load.lean](Load.lean) checks the integer estimates from the late-increment count, total load and call bounds.

## Completing both worlds

Add two different raw marks avoiding all the listed names and addresses for the second world. In both worlds complete the common table of winners on remaining triples as follows. Prefer a word outside $U$, then one outside the final $V$, otherwise use the last entrant to $V$. Resolve any ties in a fixed order. The raw triple has two words outside $U$ and no prior fixed entry, so its winner is different from $x$.

First fill the lower answers. On a queried lower code, membership throughout $U$ is unchanged by deterministic replay. Four recorded members preclude a final triple. With three old members, any final triple must be the identical three, with its fixed winner. With at most two, a final triple must have a member outside $U$, so its winner is outside $U$. A queried proposed word itself need not belong to $U$. Its own evaluation was preserved as well. When the old set has at most three members, a proposed word outside $U$ was inactive and stays inactive. Thus the lower answers are consistent with the completed table. On nontriples keep the recorded bits, filling other cells by zero.

For the upper answers, each tested evaluation now replays. A positive bit certifies membership, and if the final set is a triple it contains exactly the three observed members, with the correct fixed choice. A negative bit at $w$ cannot lose its validity. Suppose the final set were a triple won by $w$. If that choice was fixed before the upper evaluation, all its names were tested. If fixed during or after the evaluation, the outside rule could never again choose $w$, since it was already in $V$. Under the last-entrant rule both other names preceded $w$ and were therefore tested too. The completion rule also cannot prefer $w$ to any later or outside name. Hence in every case all three were tested. The procedure would have given one, a contradiction. This proves consistency. Fill the remaining cells in order of level, with arbitrary legal values on unasked nontriples.

The old word $x$ is a real member in both worlds. A zero there fails on the singleton and a one fails on the triple. Requiring a positive on each two-word predicate as well cannot repair the contradiction. The singleton and triple observations remain the same even when the observer asks the original predicate through the choice interface.
