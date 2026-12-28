# Loading an address at the quantitative bound

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · [Predicate ceiling](count.md) · [Lean](Bank.lean) · [Replays](bank.py)

Let $`D(t)=(t\log_2 t)^{2/3}`$ for $`t\ge2`$ and take $`\lambda`$ from [equation (1)](count.md). With a specified first input symbol the following table fits **every** $b$-bit string, including leading zeros, in

```math
 b/\lambda+O(D(b))
 \qquad (8)
```

literal bits. Listing and loading both take polynomial time in $b+1$. The input stays unchanged with its head at zero. Exactly one path reaches the fixed continuation. It receives the bits on an initially fresh work tape, head at zero, terminated by blank. All other paths stop unsuccessfully. Additional bank tapes can contain old writes, with heads on blanks. The continuation uses stationary blank triples there. This is a passive bank convention, with no promise to clear those tapes. The full continuation is charged.

The gain over [the earlier construction](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/capacity.md) comes from keeping position and large-symbol choices out of a cross product of controller states. Three ingredients suffice. A short family of masks places read symbols on many tapes at once. Blank intervals retain the extra deposits that this requires. Two intersecting masks test a single large write without a separate row for each position and value.

## Blocks of triples

Use the [same unary costs](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/capacity.md#literal-costs). Take $K$ a power of four within a fixed factor of $`(b\log_2 b)^{1/3}`$, for example the largest with $`K^3\le b\lceil\log_2 b\rceil`$ for large $b$. Take $`h=\log_2 K`$, $`n_0`$ the least power of two at least $h$, and $`H=\log_2(K/n_0)`$. For each level $`0\le l\le H`$ partition the ordered bank of $K$ tapes into consecutive groups of size $`n_l`$. Use

```math
 n_l=2^l n_0,\qquad t_l=\lceil h/(l+1)\rceil,\qquad
 s_l=16t_l,\qquad J_l=32(l+1).
 \qquad (9)
```

In particular $`H+1\ge h/2`$, $`t_H\le2`$, and $`t_l\le2t_{l+1}`$ when the next level exists. In a block of $K$ triples use reads $u$, writes $v$ and displacements $`a\in\{-1,0,1\}`$. The literal move index is $a+1$. A triple costs $`4+u+v+a`$. Require

* $`0\le u,v\le J_H`$, with $v=0$ if $a=0$.
* In **each** level $l$ group, at most $`t_l`$ reads exceed $`J_l`$.

Under the independent projected weights of [the count](count.md#projected-weights-and-very-long-fields), these conditions cost at most a constant factor of mass. Indeed $`x^{J_l+1}\le2^{-28(l+1)}`$. The probability of at least $`t_l`$ oversize reads in a particular group is bounded by

```math
 \binom{n_l}{t_l}2^{-28(l+1)t_l}
 \le 2^{-25(l+1)t_l}\le 2^{-25h}.
```

Use $`n_0\le2h`$ and $`\mathrm e n_l/t_l\le 2^{3(l+1)}`$. There are at most $2K$ groups. The chance of any read or write above the final cap is at most $`2K\,2^{-14h}`$. Thus the admissible weight sum is at least $1/2$ eventually.

For each total cost $W$ let $`C_W`$ count admissible tuples at that cost. Choose a positive count maximizing $p/W$, where $`p=\lfloor\log_2 C_W\rfloor`$, breaking ties by least cost. This uses integers only. Since $`3K\le W\le(5+2J_H)K`$, some $`C_W x^W`$ is at least inverse polynomial in $K$. The maximizing choice consequently satisfies

```math
 \lambda-O(h/K)\le p/W\le\lambda,\qquad
 p=\Omega(K),\qquad W=O(Kh).
 \qquad (10)
```

Use the first $`2^p`$ tuples in lexicographic order. Rank and invert by counting completions of each prefix, as in [Cover, Propositions 1–2 and inversion](https://isl.stanford.edu/~cover/papers/transIT/0073cove.pdf#page=1). To see polynomial bit cost, at a level $l$ group store the total weight index and counts above thresholds $`J_l,\ldots,J_H`$. Combine two children by adding costs and the counts for thresholds still needed, multiplying multiplicities and summing equal entries. Enforce the level quota. At the bottom aggregate individual triples by the same additions within the group, dropping any partial count already over the first quota. Force the specified prefix by restricting its leaves. The retained vectors of counts are nonincreasing with length $O(h)$ and entries at most $h$. There are at most $`\binom{H+1+h}{h}=2^{O(h)}`$ possibilities. Costs are polynomially bounded, multiplicities have $`O(K\log(h+2))`$ bits and even repeated scans are polynomial. Concatenate fixed-width ranks of $`m=\lceil b/p\rceil`$ blocks, padding on the right and then truncating to $b$. A short chain gives the ordinary binary numeral of $b$ to the controller. Small bounded lengths can use a literal chain directly.

## Masks for proposing reads

A mask is a fixed subset of bank tapes. Its deposit operation writes a **common** value on the selected tapes and moves them one cell right. All others stay on blank. We need a schedule such that the **last** value deposited on each tape is its proposed read. The values of previous deposits are immaterial.

Work within one group at level $l$, writing $N=n_l$, $s=s_l$. Construct $`O(s(l+1))`$ masks. For each active set $S$ of size at most $s$, all but at most $`t_l`$ elements can be isolated, meaning some mask meets $S$ in just that element. At the top require every element isolated. These are selector operations. Compare [Cicalese and Vaccaro, Lemma 2, Theorem 4 and the deterministic construction](https://arxiv.org/pdf/1010.1024#page=9). The following argument specifies the subset enumeration and its bit cost for (9).

When $`N\le s`$ take all singletons. Otherwise list all pairs $`(S,T)`$ with $`T\subseteq S`$ and $`|T|=t_l`$, or $`|T|=1`$ at the top. A mask hits a pair if it isolates some element of $T$ in $S$. Independent inclusion with probability $1/s$ hits with probability at least

```math
 \frac{|T|}{s}(1-1/s)^{s-1}\ge 1/96 .
```

Here $`t_H\le2`$. There are at most $`2^s(\mathrm e N/s)^s`$ pairs by the binomial sum bound. Their log count is $`O(s(l+1))=O(h)`$. Indeed $`N/s\le 2^l(l+1)/8`$ and $`t_l(l+1)\le h+l+1`$. Enumerate by size and combinations, with no enumeration of the entire power set when $N$ is large. Choose one mask at a time by fixing its bits so the conditional expected number of newly hit pairs does not decrease, breaking ties to zero. For each pair a fixed prefix has either already isolated one member of $T$ subject to all remaining $S$ bits being zero, or needs one such member and no others, or has failed. These rational probabilities have a common denominator dividing $`s^s`$. Thus each step removes at least a $1/96$ fraction of remaining pairs in polynomial bit time. Covering all pairs proves the claim.

Start with every tape active. At level $l$ use the active set at the start of that level within each group. For every isolatable active tape with proposed value at most $`J_l`$, record one isolating mask and its proposed value. Use least available indices and tape order. Retire those tapes. Initially $`n_0\le s_0`$. By the group quota and isolation property, at most $`2t_l`$ tapes per group remain after the level. Two children supply at most $`4t_l\le s_{l+1}`$ tapes to their parent. At the top none remain.

Execute the list in **reverse**. Every tape has a last deposit with its required value, because its first recorded mask isolates it among all then-active tapes. The list has exactly $K$ entries, although a tape can receive many deposits. Recomputing the same masks and schedule given the proposals is deterministic and polynomial for the fixed controller. The constructor and controller can use the same tie rules. No free description of the masks is given to the table.


## One lookup

In addition to the stationary input, the $K$ bank tapes and a constant number of work tapes, use $`w=\lceil\log_2 m\rceil`$ index tapes. State zero starts the program. Reserve states one and two for the data row's source and target. Only data rows leave state one. For each block number there is exactly one data row with its binary index, including leading zeros. Work tapes have marked origins and can be parked on a reserved blank next to a marked boundary, returning to stored strings after lookup. Index tapes are blank with heads at one between lookups. Standard fixed work routines can store the loop counters, lists and ranks.

On entry to one block every bank tape has a blank interval $`[A,B]`$, head at $A$, with $`B-A\ge16K+32`$. Initially take $A=0$, $`B=m(16K+16)+32`$. The following procedure does not need to read an origin mark on these tapes.

1. Propose the whole read vector and the displacement vector on ordinary work tapes, using one fixed-width bit path per possibility. Reject invalid values and failed quotas. The proposed directions **only** place centers and determine later checks. They do not control the actual data moves.
2. Follow the deposit schedule above. On a given tape, the $j$-th deposit uses fresh position $`A+16j-8`$, except that a **last** deposit with proposed left displacement uses $B-8$. Call the last position $c$ on this tape. The controller knows all these positions. Move participating heads individually to their prescribed positions over blanks, leaving other heads on blanks. Before a last deposit, visit $c-4$ and $c+4$ from $c$ and put a guard of index one at each, returning to $c$. The spacing leaves all required cells free. Then the mask deposits its common symbol and moves right, so every head again sees blank. Earlier writes are left in place. Now every head is at its own $c+1$.
3. Prepare the index bits using indices zero and one at cell two on each index tape, returning to one. Park work heads on blanks. Move bank heads one left and index heads one right in one row, entering state one. A wrong proposed read tuple has no matching row. For a correct tuple the data row reads all its specified fields. The input stays fixed. Work heads stay on blank. Index tapes erase and move left. Each bank tape writes its actual $v$ and moves by the actual $a$. The head sees blank even on a stay, since that case has $v=0$. The next state is two.
4. Check each proposed displacement $g$ individually. Use $`e=-1`$ for $g=-1$ and $e=1$ otherwise. Walk $`4-|g|`$ steps in direction $e$ requiring blank departure cells. Require a guard at the arrival cell, erase it, and return two steps towards the center. Indeed the inspected offset is $`a+4e-g`$, which is nonzero and in $`[-5,5]`$. It is a guard position exactly when $a=g$. A nonblank center cannot counterfeit it. A correct check parks the head at $c+2e$, with blanks on both sides. An opposite guard can remain at $c-4e$.
5. On stays record write zero. For motion, use the test below to recover $v$ on each tape, returning all heads to their parking positions. Rank the completed tuple, rejecting an invalid rank or an unused tuple.
6. The new common blank interval is $`[A+16K,B-16]`$. If $e=1$ then $`c\le A+16K-8`$ and all deposits on this tape were on the left. If $e=-1$ then $c=B-8$ and any earlier deposits were at most $`A+16(K-1)-8`$. In both cases the parking cell has a blank path to the new left endpoint. Walk there one tape at a time. This proves the interval invariant for the next lookup. The shrinking interval pays for every retained deposit and guard.

Only the checks in steps 3 and 4 can use a guessed read or direction as if it were correct. Step 4 either fails or verifies it before any use of the new interval. The schedule before step 3 is legal for every allowed proposal. Wrong guesses cannot obtain a different block.

### Testing a single write

Arrange the bank as a square grid of side $`\sqrt K`$. Let the target tape be at row $i$ and column $j$ with $`e=a\ne0`$. Every other head is parked with two blank neighbors. Move just the target from $c+2e$ to $c+e$. Propose $`z\in[0,J_H]`$ once using fixed-width binary choices. Use the following literal operations.

* On the complement of **column** $j$, write $z$ and move by $e$. This lands on blank and leaves a dummy at the old parking cell.
* On **row** $i$, move by $-e$ from blank. Immediately read $z$ on that whole row, restore $z$ and move back by $e$. Only the target within the row has no dummy. It reads its actual center. All tapes outside the row are on blanks.
* On the complement of column $j$, move by $-e$, check and erase $z$ and stay. Return the target to its parking cell.

These operations succeed exactly for $z=v$, including zero. They restore all tape contents and positions. The two internal rows of any operation with a nonblank intermediate scan are adjacent with a private intermediate state. In particular there is no dispatch step that has to read a mixture of unknown symbols.

Induction proves one successful path with the correct address. At its end copy the $b$ bits, rewind using a length counter and enter the fixed continuation with banks passive. Every controller loop is bounded by its declared iteration count or by the size of an explicitly constructed array or string. All coordinates are polynomially bounded, including the initial right endpoint. Failed guesses terminate in polynomial time as well. Index zero is blank, and an input bit zero has symbol index one.

## Full charge

The controller may invoke a finite list of elementary actions by writing a unary action number on a work tape and dispatching along a chain of that many states. The chain has one state per possible index, with a terminating branch to each action. It uses only stationary blank bank scans. A fixed work routine computes action numbers by the same list order used in construction. Each action takes constantly many rows before returning to that routine, except for the separate data lookup. Ordinary work tapes have a fixed alphabet on their own cells. A bounded number of cases per action suffices for their scans. A long walk on one tape can repeat a one-step action at polynomial cost.

* Singleton blank motion and guard operations use $O(K)$ rows and states in total. A guard can be written on departure and read on the step immediately after reaching it. Index preparation adds $O(w+1)$ and the chain for $b$ adds $`O(\log(b+2))`$.
* At level $l$ the total number of deposit masks is $`O((K/n_l)s_l(l+1))=O(K2^{-l})`$. Include a distinct action for **every** value up to $`J_l`$ per mask. Summing $`O(K2^{-l}(l+1))`$ gives $O(K)$ rows and states. A row in that level has at most $`O(K(l+1))`$ triple bits, so the total triple cost is $`O(K^2\sum_{l\ge0}2^{-l}(l+1)^2)=O(K^2)`$.
* The grid operations use only a row number **or** a column number in each action. Both directions and all values cost $`O(\sqrt K(h+1))`$ rows with $`O(K(h+1))`$ triple bits each, again $`O(K^2)`$ total.
* Dispatch rows, fixed work and continuation routines have a bounded alphabet on the ordinary tapes, with passive bank triples. There are $O(K)$ auxiliary rows and states altogether. Both unary state names on every auxiliary row, and the header counts for states, alphabet and tapes, fit in $`O(K^2)`$. Use a single accepting halt last, renumbering auxiliary states as needed. The bank alphabet only has to reach $`J_H`$ in addition to fixed requirements.

Each data row pays two small state fields, a row-count bit, the input triple, $w$ index triples and the fixed number of ordinary triples, in addition to $W$. Charging the header and **every** row gives, by (10),

```math
 \begin{aligned}
 mW+O(m(w+1)+K^2)
 &\le b/\lambda+O(bh/K+Kh+K^2)\\[0pt]
 &= b/\lambda+O(D(b)).
 \end{aligned}
 \qquad (11)
```

Here $`m=O(1+b/K)`$ and $`w=O(h)`$. All mask, rank and controller computations have polynomial bit time with one absolute exponent for the fixed continuation. The table contains every triple literally. No dynamic addressing of physical tape positions in the list of fields has been assumed.

## Consequence and verification

Reject inputs without a leading zero. Otherwise load the address, compare the next $b$ bits with it and reject any mismatch or missing bit. This fixed continuation distinguishes all addresses of the same length at one common polynomial deadline on words of length $b+1$. Taking $`b=\lfloor\lambda n-C D(n)\rfloor`$ with sufficiently large constant $C$ gives

```math
 \log_2 P(n)=\lambda n-\Theta(D(n))
 \qquad (12)
```

by [the upper bound](count.md). The implication from loads to predicates here uses this explicit continuation.

[Bank.lean](Bank.lean) checks the guard offset, safe dummy positions, spacing, the quota merge and the last deposit given a reversed list. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` in union. [bank.py](bank.py) tests small mask construction on 1,607 subset pairs, prefix-count aggregation on 13,125 admissible tuples in 16 cost classes and 324 supplied lookups with 243 extra deposits. These replays used 253,989 simultaneous bank steps with explicit blank checks and unary triple charges, including all displacement vectors on four tapes. They test selected parts of the construction, with smaller quotas and synthetic mask levels. They do not compile the full work controller or establish the asymptotic estimates. The proof of (8) and (12) is by hand.
