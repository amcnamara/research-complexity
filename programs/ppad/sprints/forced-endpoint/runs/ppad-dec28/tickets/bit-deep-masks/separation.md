# A prefix query can cost a permutation even when rematching costs linear bits

Work on the original [five-symbol masked print](../bit-overlap-summary/print.md) and the [fixed detached bank](../bit-paired-agreement/bank.md). The scan sees every printed bit and sends a common message to all invocations. After that a prefix tester sees only the message, its candidate word and length, and at most $h$ adaptive whole old roles. The two proposals in the matching problem instead receive a tagged name and have that same budget per invocation. Local computation is unrestricted in the information bounds.

There is a family at $r=3n$ with the following separation, for constant query budgets large enough for the constructions.

* The exact worst-case message price for **prefix legality** is $\log_2(n!)+O_h(n)$ bits. Just one prefix length suffices for the lower bound.
* **Reciprocal matching** with a single genuine survivor costs $O(n)$ bits. No prefix oracle is used. The proposal construction also applies to a broader class of terminal layers.

In particular an argument forcing the bank to run the prefix algorithm would lose a factor of order $\log r$ on this family. The obstruction applies to direct prefix testing even with arbitrary adaptive questions about *other* complete words.

## Two permutations on a chain

Use $`D_0=\{P_1,P_2,N_1\}`$, $`D_1=\{P_0,P_2,N_0\}`$ and $`D_2=\{P_0,P_1,N_1\}`$. Digit signs are indicated by the letters. Fix the following blocks, each in positions indexed by $[n]$ within its block.

1. Start the chain at $D_1$. Give the next slot $D_1$ if its predecessor is $P_0$ and $D_0$ otherwise. A legal chain consists of an initial run of $P_0$, then possibly one $N_0$ or $P_2$, and then digits of $D_0$. In particular there is at most one $N_0$. Call its index the terminator when it exists.
2. Leaf $j$ in block $A$ reads chain digit $\alpha(j)$, where $\alpha$ is a private permutation. Use state $1$ on $N_0$, state $0$ otherwise.
3. Leaf $j$ in block $B$ reads chain digit $\beta(j)$ for an independent private permutation $\beta$. Use states $1,2,0$ on $P_0$, $N_0$ and the remaining digits respectively.

Fix the colour bits for the lower bound. Every full-name role is then a Boolean word test followed by a known sign, or is fixed by syntax. This uses the vanishing selected gates and canonical names of [the print construction](../bit-overlap-summary/print.md#compilation-and-decoding). In particular a negative or corrupted reply reveals no trace of an offending leaf. Queries on an illegal chain are uninformative. On a legal chain without a terminator, $\alpha$ has no effect. With terminator $k$, the only datum about $\alpha$ that could matter is $\alpha^{-1}(k)$, and even that can matter only if the $B$ block passes.

For a prefix question $(i,S)$ take a run of $i-1$ copies of $P_0$, then $N_0$, then $P_2$ to the end of the chain. Put $P_1$ in $A$ at positions of $S\subseteq[n]$ and $P_2$ at all other positions of $A$. Use prefix length $2n$ and fixed remaining digits. The reply must be

```math
[\,\alpha^{-1}(i)\notin S\,].
\qquad (1)
```

Sending $\beta$ in fixed-length address fields plus the colour inputs suffices even for all prefix lengths. Verify or complete the chain locally, using $P_2$ after the prefix. Fill absent $A$ slots with $P_2$ and absent $B$ slots with any positives allowed by the known addresses on this chain. One full role now suffices. The address fields cost $n\lceil\log_2(n+1)\rceil=\log_2(n!)+O(n)$ bits.

## Counting the possible replies

Fix a seed if applicable, one message, and any class of pairs $(\alpha,\beta)$ with that message on which the tester answers all questions (1) correctly. Totalize it on arbitrary reply histories. Every question gives a list of fewer than $2^h$ possible probes, counting internal nodes of the binary reply tree. Invalid names may be ignored. The list depends on the question and the message alone.

A listed probe with legal chain and terminator $k$ is **usable** for $\beta$ if all its $B$ digits pass. This ignores $A$ entirely. At a slot $j$ in $B$ the three classes for $\beta(j)$ are

```math
\beta(j)\lt k,\qquad \beta(j)=k,\qquad \beta(j)\gt k,
```

giving states $1,2,0$ respectively. Every fixed digit forbids at least one class, since the three rows have empty common intersection. Consequently if we have a usable probe for every $k$ in a set $I$, the possible values of $\beta(j)$ **in** $I$ number at most two at each $j$. Indeed, among three possible values in $I$ the probe for the middle one forbids at least one of those three values. This holds even though the probes can have different chains and different leaf digits.

### Selecting probes at small description cost

For fixed $\beta$, start with $I$ empty. As long as there is an $i$ for which a uniform random subset $S$ gives probability at least $1/2$ of a listed usable probe with terminator outside $I$, choose the first such $i$. Draw a fresh $S$. Fail this selection procedure if there is no such probe in the list. Otherwise record one such node and put its terminator into $I$. At most $n$ additions occur. Conditional on past success, the next step succeeds with probability at least $1/2$, so completion has probability at least $2^{-n}$.

Use independent subsets indexed by $i$ and the occurrence number at $i$, from a single random array shared across the class. By averaging, fix an array on which at least a $2^{-n}$ fraction of the class completes. There is no assertion of efficient selection. This array is fixed for the counting argument before decoding any pair in this fraction.

The completed selection can be described in $(h+2)n$ bits or fewer. Store the $n$ occurrence counts in unary with delimiters, and for each occurrence in lexicographic order store the chosen node of its list in $h$ bits. Pad to a fixed length. The counts sum to at most $n$. This recovers the probes and $I$ with no need to transmit their chronological order or an index per step.

At completion, $\beta$ and the restriction of $\alpha^{-1}$ to $I$ determine the rest of $\alpha$ within the class. Otherwise two possibilities would disagree at some $i$. Their answers in (1) differ for exactly half the subsets. At this $i$ the probability of **any** usable probe outside $I$ is strictly less than half. For a separating subset without such a probe, all listed replies are identical on the two possibilities, including probes at other terminators. This contradicts correctness. This uniqueness argument needs only the stopping property for the recorded $I$.

### Size of a message class

Put $`s=|I|`$. Choose the $s$ slots of $\beta$ taking values in $I$ in at most $2^n$ ways. They have at most $2^s$ joint assignments by the middle-value argument. Fill the others in at most $(n-s)!$ ways. The inverse restriction for $\alpha$ has at most $n!/(n-s)!$ possibilities. Thus at most $2^{2n} n!$ pairs fit each description. Accounting for descriptions and the retained fraction, the class has size at most $2^{(h+5)n} n!$. There are $(n!)^2$ pairs, so a fixed-length message of $b$ bits requires

```math
b\ge \log_2(n!)-(h+5)n.
\qquad (2)
```

The same calculation loses just $\log_2(1/\delta)$ bits for success on a fraction $\delta$ under the uniform pair law, including a shared independent seed by averaging. Success here requires one seed and message to answer **all** the questions on a successful print. This proof gives no such estimate for a fresh probability of correctness separately per question.

## A different use of the bank

Here is a terminal-layer construction. Suppose the earlier legal words $u$ have a known sign-reversing involution missing one known positive word $w$. Each switch changes one symbol. Append $l$ leaves, each reading any one earlier position by private address with a known table $T_j$ into $`\{0,1,2,3\}`$, where $D_3$ is the full alphabet. Allow repetitions. For the two-permutation family take $l=2n$. On its chain switch the last digit other than $P_2$ within the pair $P_0,N_0$ in state $1$ or $P_1,N_1$ in state $0$. Every later $P_2$ remains legal, so this is an involution missing just the all-$P_2$ chain. In the general construction earlier legality, switches and the leaf rows at $w$ must be supplied or locally computable. The scan can simply send the latter rows.

Use a separate bank edge for each record specified below, with a fixed block tag, digit fields, mode fields, a step index and fixed padding. Unused fields must be zero. A record has a designated sign. Its bank endpoint of **opposite** sign is its entrance and the endpoint of that sign is its exit. A record that fails its stated conditions pairs internally. We give a matching between successive levels using the exits of the first and entrances of the next. This allows pairs within a single side of that interface.

### Signed choices verifiable in parallel

For an earlier word $u$ write $e_j(u)=T_j(u_{p_j})$ for the actual state, with $p_j$ hidden. Give each leaf an alternative alphabet of five modes.

| Mode | Sign | Required positive tests |
| --- | --- | --- |
| $M_e$, $`e\in\{0,1,2\}`$ | $+$ | The two positives other than $P_e$ |
| $H_0,H_1$ | $-$ | All three positives |

A mode is allowed if all its positive tests pass. In a nonstar row $e\ne3$ only $M_e$ is allowed. At state $3$ all five modes are allowed. Thus there is always excess one. In a nonstar row call $M_e$ preferred. At state $3$ prefer $M_2$ and pair $M_0,H_0$ and $M_1,H_1$. For the original digits prefer the first allowed positive and pair the other positives in order with the negatives. In either alphabet all nonpreferred choices now have an opposite-sign mate computable from the actual state.

A whole vector of mode tests on any subset of leaves takes three **complete** roles given legal padding for the remaining leaves. Use the three indicated tests simultaneously, repeating one where only two are needed. The leaves have no descendants. Each passing mode certifies at least two specified legal positives even at a star. Hence if a leaf's state might change from its current value to a particular known state, a common legal positive can be picked from the mode's tests and that state's row. This is the only property needed for padding across a switch.

### Changing a single field

At any interface below all fields except one are held fixed, and the two sides each allow at this field one of the two signed alphabets with its actual state. On the left exits pair nonpreferred choices within that side by their mates. Do the same on right entrances. Connect the preferred exit to the preferred entrance. Fixed fields have a common sign factor on both sides. A preferred symbol always has positive sign before that factor and the entrance reverses sign, so every pair has opposite signs. Both sides can apply the rule if they can test the two actual states at this position. It is enough to be able to form a legal padded question on each side except at the one position. Vary that position over the three original positives. The missing one identifies the row and no missing positive means a star.

### From old words to modes

At $t=0,\ldots,l$ store an earlier legal word $u$, allowed modes for the first $t$ leaves and legal original digits for the rest. Use the product of all signs including $u$. Test the modes in parallel, using those original digits elsewhere. Link the old word to the entrance at zero. Between successive levels apply the one-field rule to the next leaf, changing from original digits to modes. Either record supplies the unchanged fields needed for padding. Use the first test positive wherever a mode is present.

At $w$ disable the record with **all** fields preferred at each level, pairing that bank edge internally. Leave the actual old word with $w$ and all preferred original digits unmatched. This deletes matched links only between successive preferred records and the one link to the old word. Pair the other final exits at $w$ on their first nonpreferred mode using the sent states. A nonpreferred mate stays nonpreferred. All final exits at other earlier words are handled below.

### Transporting modes across a switch

Orient a matched pair $u,v$ of earlier words from positive to negative. Suppose the switched digit goes from $a$ to $b$. Use a second set of bank records at $t=0,\ldots,l$ giving the pair, $t$, and a mode vector $g$. Check the earlier pair and its orientation. Require each mode to be allowed at the following state.

```math
\begin{cases}
 e_j(v)& j\le t,\\[0pt]
 e_j(u)& j\gt t.
\end{cases}
\qquad (3)
```

Use the sign of the mode vector. Connect the final exits at $u$ to the entrances at zero with identical mode vectors. Connect the exits at $l$ to the final exits at $v$ with identical vectors. The latter signs are opposite because $v$ is negative.

For the three checks on $u$, test the modes at $j\gt t$ and pad every $j\le t$ with a positive from the tests of $g_j$ that also belongs to $D_{T_j(a)}$. This works on a valid record since each such leaf is either unchanged or reads the switched position. For the checks on $v$, test the modes at $j\le t$ and pad the others using $D_{T_j(b)}$ in the same way. All six full words are legal on a valid record. Conversely every mode is checked on its own side, so no invalid mode can pass all six checks even if some padding is wrong.

Between successive levels apply the one-field rule from modes to modes, using the state on $u$ for the left side and on $v$ for the right. The padded questions just described permit both sets of substitutions at that field. For an invalid record always use the internal pair. Thus verification and both proposed directions use only constantly many full roles, with no requirement to produce the other word's entire state vector.

The interface rule partitions all the endpoints on each interface. The end links, the pairings at $w$ and the internal pairs on all unused records exhaust the rest except for the designated old word. Its projection is genuine, and the construction works at every allowed cap at least one.

## Printed resources and boundary

Use the fixed template at `a89549076ac04496e30b4ba14af4962949e608e0`. There are $m=\Theta(r)$ bits in a vertex, including the compiled trace, and

```math
N=m+1+2m(6+2\lceil\log_2(m+1)\rceil)=\Theta(r\log(r+1))
```

bits in the full verifier. Choose the fixed padding constant once to accommodate the two record formats in $m$ bits. The bank already has an edge for **every** such index and adds just a tag to names. The prefix lower bound allows this same padding. A whole role is at one compiled name $w_x(z)$, formed with the selected gates forced to zero. Forming or checking the proposed encoding costs $O(r)$ local gates. The only observations of private wiring after the scan are the roles. A nonanswer, including a corrupted name, yields neither sign.

On the chain family the common bits include the colour inputs $x$, fixed tables if needed and the rows for the exceptional word. This is $O(r)$ bits. Each proposal uses a constant number of complete roles, at most twelve for a transport check followed by a step. The other operations use a constant number of parallel passes through fixed-size fields, including first or last flags, one-hot step selection, sign, name coding and the chain involution. These take $O(r)$ local binary gates. The scan, including optional validation against the full template, and a physical implementation of all the roles and both proposals fit $O(r^2+N)$ fan-in-two gates by selecting addressed digits with multiplexers. Reuse is free in this count. The prefix upper bound fits the same gate price. These estimates charge preprocessing and the physical reads inside role evaluations separately from the amount communicated.

For arbitrary depth with **nonterminal** private slots, changing test positives at many positions can invalidate descendants. The argument does not iterate the layer construction at constant cost. Conversely (2) cannot force expensive proposals on these very inputs. It gives no lower bound on a separator or matching circuit observing the full print.
