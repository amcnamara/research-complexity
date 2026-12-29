# Public addresses, changing the switch order, and using bank space

The [main lower bound](cuts.md) uses disjoint ternary choices inside seven symbols. Here are controls separating the source of that cost from correlations alone and from the behaviour of a particular proposed matching. Use [the same print convention](print.md) unless indicated.

## Known parents

For arbitrary local rules on the fixed alphabet and public parents, transmit all the constant-size tables. This costs $O(r)$ bits. At every prefix choose a canonical allowed positive, pair the other allowed positives in order with the allowed negatives and call the canonical digit the default. In a legal word find the **last** nondefault digit. Switch it to its mate at the same prefix and rebuild the entire suffix using the successive defaults at the new prefixes. If no such digit exists, leave the word unmatched.

The changed digit stays nondefault. Repetition restores it, the original prefix, and then the original suffix of defaults. The suffixes have positive sign and the changed digit reverses sign. The sole unpaired word uses only positive digits, each legal by induction. Add a return to each detached bank edge. This is a global reciprocal matching. There is no need to choose between endpoints of a mixed instance.

With known parent positions the original eligibility flags and the last position take $O(r)$ gates. Compute the new digits in forward order, retaining the old values before the switch. Every default depends on at most one already computed digit. This costs $O(r)$ gates even for a long chain or repeated parents. Include the linear canonical encoding and any colour bits for $x$. If parents are private, sending their addresses costs an additional $O(r\log(r+1))$ bits. Multiplexing earlier digits then gives a general $O(r^2+N)$ physical upper bound. The sharper depth-two price appears in [production](production.md#physical-prices).

## The original five symbols

Use $P_0,P_1,P_2,N_0,N_1$. At state $e=0,1,2$ exclude $P_e,N_{e\bmod 2}$. At state $3$ exclude nothing. The [one-bit rule](../bit-matching-redesign/balance.md#two-controls) uses the high group $g=\lfloor e/2\rfloor$.

| Group | Default | Potential pairs |
| --- | --- | --- |
| $0$ | $P_2$ | $P_1,N_1$ and $P_0,N_0$ |
| $1$ | $P_0$ | $P_1,N_1$ and $P_2,N_0$ |

Every allowed set is its default and whole pairs from the indicated row. If the high group at each slot is constant over legal prefixes, send these $r$ bits. The last nondefault rule works without rebuilding the suffix, since every default remains a default. This includes four-state products with arbitrary correlations in choosing their states. A low group bit may change at a descendant. On a legal word it cannot exclude the unchanged suffix of defaults. A first switch can invalidate an unchanged nondefault.

The stated two-slot control ranges over four initial states, two fixed high groups for the second slot and all $2^5$ low-bit tables on the first symbol. [The check](controls.py) gives 144 of 256 tables with an illegal first-switch result and none with an illegal last-switch result. It checks reciprocity, signs, and the one genuine residual in the latter case. The control and the two numbers were supplied in the assignment.

When high groups can change, leaving the suffix alone need not work. Take first state $3$ and let the second state be $0$ after $P_1$ and $2$ after $N_1$. Starting at $(P_1,P_2)$, the last nondefault is $P_1$. Its switch to $N_1$ would leave $P_2$ excluded. The known-parent algorithm above replaces this second digit by $P_0$.

## A sufficient condition with private addresses

Suppose the message gives one digit $w_i$ per slot, allowed at **every legal prefix** of that slot on this input. Choose positive digits for now. This permits changes of high group, such as arbitrary private dependence between states $0$ and $2$. For the five-symbol rows, whenever each slot can take at most two distinct nonstar states across prefixes, send a positive symbol whose subscript is neither excluded value. This is possible even if a different choice of symbol is needed on each print. If that property only holds on reachable prefixes, producing the message may require extra computation. It is sufficient and easy to check it over each complete local table. The next construction takes boundedly many old-role queries per proposal.

For any complete digit word $v$, let $B_i(v)$ mean that its first $i$ digits are legal. Then $B_0$ holds everywhere. A single role query on the word with that prefix and the remaining digits taken from $w$ tests $B_i$. A bad prefix stays bad, and extending a legal prefix by the successive $w_j$ is legal by induction. At a first failure, the entire allowed set there can be found with one such test per symbol. Pair the excluded symbols by increasing index and switch that failing digit, retaining all other digits. This involution, called $F_i$ here, stays within the words with the same first failure $i$.

There is a fixed involution $G$ on all digit words other than $w$, obtained by pairing the other positives with negatives at each slot, with $w_i$ the sole default, and switching the first nondefault. This ignores prefix legality. Both $F_i$ and $G$ reverse sign on their respective domains.

Use a different bank edge for each $(v,i)$ with $1\le i\le r$. Index these edges by concatenating the digit fields, an index and fixed padding, increasing the constant in $m$ if needed. These indices need not be legal old names. Write $s_{v,i}$ for the bank endpoint with sign equal to that of $v$, and $t_{v,i}$ for the endpoint of opposite sign. Pair every unused bank edge internally. Also pair internally all bank edges indexed by $w$ and leave the genuine old $w$ unmatched. For $v\ne w$ use exactly the following cases.

| Condition | Reciprocal pair |
| --- | --- |
| All $v\ne w$ at the first index | $s_{v,1}$ with $s_{G(v),1}$ |
| $B_i(v)$ and $i\lt r$ | $t_{v,i}$ with $s_{v,i+1}$ |
| $B_r(v)$ | $t_{v,r}$ with the genuine old word $v$ |
| $B_{i-1}(v)$ and failure of $B_i(v)$ | $t_{v,i}$ with $t_{F_i(v),i}$ |
| Failure of $B_{i-1}(v)$ | $s_{v,i}$ with $t_{v,i}$ |

A name $s_{v,i}$ with $i\gt1$ uses the preceding link when $B_{i-1}$ holds and the internal pair otherwise. At $t_{v,i}$ after a legal preceding prefix, use either the next link, the genuine old word, or the first-failure switch. The switched word cannot equal the legal word $w$. All pairs have opposite signs. This proves that all names other than the genuine old $w$ have exactly one reciprocal partner. There is no search for the first failure in an unindexed word. The bank index gives the only two adjacent prefix tests needed, plus the constant alphabet tests when the first failure is here.

Constructing a queried word, its canonical name and the link or sign switches costs $O(r)$ local gates per evaluation, using one-hot index tests and prefix flags. Send the chosen digits, plus $x$ if needed, in $O(r)$ bits. Reading and choosing from constant-size local tables is linear when using the full-table sufficient condition. Implementing each role physically by addressed multiplexers costs $O(r^2+N)$ gates. The message comparison treats only its answer as available. A bank with too few names or an encoding requiring private data to form a padded query would need separate justification.

In the example with states $0,2$, the common positive is $P_1$ even though the high group changes. Consequently a move-order counterexample or hidden addresses on their own cannot prove a superlinear bound. In [the disjoint construction](cuts.md#the-words-and-one-observable), a child with both parent signs possible has no such filler. In particular access to a single common **whole word** does not provide this extension property.
