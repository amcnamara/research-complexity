# Intersecting local rows at any fixed dependency depth

Here is a positive result on the **original five symbols** with arbitrary high and low dependence and repeated private parents. It works even when a fixed legal filler at an individual child does not exist. It helps explain why the negative example uses two disjoint rows.

## Statement

Use the [masked full print](print.md). Keep a fixed signed alphabet. The parent of each nonroot slot is one earlier slot, with a table depending only on that parent's symbol and the slot's local state. Each row has positive count minus negative count one. Assume the depth of the forest is bounded by a constant $D$, counting edges, with no bound on the number of children. In any one local table assume each pair of rows for reachable parent symbols has nonempty intersection. This is automatic in [the five-symbol system](controls.md#the-original-five-symbols), since two rows together exclude at most two of the three positives. All three positive symbols can still be excluded across different rows.

**A scan can send $O_D(r)$ bits giving reciprocal partners with $O_D(1)$ full role queries per evaluation and a single genuine survivor.** Constants can also depend on the alphabet. The result uses neither a commitment to a preferred matching nor an ability to read private addresses inside the local procedure. It holds on the printed family whose canonical role tests return exactly the word predicate. It does not presume that arbitrary encodings of the same graph allow this predicate to be queried for free.

## Information sent

A slot's type is the list of rule tables on the path from its root to itself, including the root's allowed set. This list includes local states through the tables they induce. It has length at most $D+1$ over a fixed finite alphabet of possible tables. Its proper prefix obtained by dropping the final entry is the type of its parent, wherever that parent is located. Send the type of each slot. A type word fixes the possible symbols at its last slot. Compute this set recursively as the union of the rows indexed by the possible symbols of the preceding type. All such symbols can be realized on the path. Other branches admit some extension since all rows are nonempty.

In particular a legal positive word $w$ is known. In increasing depth choose for every type the first positive in the row given the chosen symbol of its preceding type. Use that choice at every occurrence. A deeper table can use a privately addressed digit but its value in this assignment is determined already. Include $x$ in the message if necessary to make [whole compiled names](print.md#compilation-and-decoding).

## A pair that transmits one bit

Fix a nonroot type $\tau$ and a symbol $c$ to test there. Let $\sigma$ be its parent type. On the reachable symbols $a$ at $\sigma$, write $F(a)$ for the bit saying that $c$ is legal at $\tau$ when the parent is $a$.

If $F$ takes both values there are two **jointly available** choices $a_0,a_1$ at $\sigma$ with $F(a_b)=b$. For a root type all its allowed symbols are jointly available. Otherwise consider the sets of possible symbols in each reachable row of $\sigma$. If every row were monochromatic for $F$, pairwise intersection would make their colours all equal, contradicting nonconstancy on their union. A bicoloured row thus exists. Fix one path to its preceding symbol, which gives a common context in which both choices are allowed.

This context can be used for **all** slots of type $\sigma$ simultaneously. At each strict ancestor type of $\sigma$ use the one chosen path value at every occurrence. A path has just one type at each depth, so the prescription is consistent even when many slots use the same parent. Complete every other type up to the depth of $\sigma$ by a fixed legal symbol given its preceding type. At $\sigma$ itself choose either $a_0$ or $a_1$ independently at every occurrence. No other position at this depth has to depend on those choices.

## Testing an arbitrary prefix

For a candidate digit word $v$, test whether its first $i$ positions are legal. Roots and membership of each indicated symbol in its reachable set can be checked immediately. For nonroots group the indicated positions by type $\tau$ and their candidate symbol $c$. There are constantly many groups. If $F$ above is constant, its value decides the entire group's tests. For a nonconstant $F$ use the following one role query, formed from scratch for this group.

1. Set up the common context at $\sigma$. At every position $k$ of this type in the indicated prefix use $a_{F(v_k)}$. At later occurrences use $a_0$. All parents of the group occur within the prefix, even if depth order and printed order differ.
2. At each tested position put $c$. Every other position at the same depth gets a symbol specified solely by its type, legal under **both** possible values of its parent if the parent type is $\sigma$, or under its one fixed value otherwise. Such choices exist by pairwise intersection. At a tested position $j$ with private parent $p_j$, legality is exactly

```math
F(a_{F(v_{p_j})})=F(v_{p_j}).
```

3. At this depth there are at most two symbols at occurrences of any given type. In particular the tested type can use $c$ and the filler for untested occurrences. Both are reachable symbols whenever the test can pass. At the next depth choose one symbol for each type, available under both possible symbols of its preceding type. All remaining deeper positions can use deterministic choices by type alone. If some tested position was already illegal, extending its suffix cannot make the word legal.

Submit this entire word using its canonical compiled name. The reply is an old role precisely when the group's constraints hold. All other positions were made legal whenever the group passes. Therefore these constantly many role tests give the exact prefix predicate $B_i(v)$, including on arbitrary corrupted digit strings after rejecting symbols outside the alphabet. Different groups can use completely different contexts. The proof uses no consistency across different oracle questions beyond the ordinary role predicate.

Now use [the indexed bank pairs](controls.md#a-sufficient-condition-with-private-addresses). Replace each padded prefix query there by this procedure, also when recovering the allowed set at a first failure. Its global involution $G$ uses the known positive $w$ as the list of defaults. The proof only needs $w$ legal for this part, so the absence of a universal filler for $w$ causes no problem. It leaves exactly that old name, with all bank pairs and all other old answers covered.

## Size and boundary

The scan can extract all tables and parent addresses from their designated fields. In slot order compute the list type, selecting the parent list by a multiplexer. With $D$ fixed this costs $O_D(r^2+N)$ binary gates including an optional full print comparison. The number of different types is bounded in terms of $D$ alone for the fixed alphabet. Their possible contexts, bits $F$ and pairs can all be computed by finite tables. Building every word for one indexed bank evaluation costs $O_D(r)$ local gates, including full compiled names and decoding. To compute each role physically by multiplexing the original addressed fields costs $O(r^2+N)$ more. All gate estimates allow arbitrary reuse. The membership calculations access only the role replies in the message price.

This analysis uses the hypothesis on intersections at **all** depths, including the type used to transmit a bit and the types used to complete a question. With the seven-symbol rows of [the lower bound](cuts.md), the suffix may fail to have any completion common to the two symbol choices. Conversely this positive result rules out such a lower bound on the masked five-symbol family merely from bounded-depth changes of the high group. For growing depth the transmitted lists can grow and the number of role queries can cease to be constant. The argument makes no claim in that regime.
