# Consistency of projections of actual positive rows

This is an upper bound for a different use of filters. It tests **simultaneous extension to actual positive executions** on overlapping sets of observations. The test may discard an executed history that has the right shape but is false. The conclusions use the fixed K3 family under eventual ordinary size $`n^A`$ at **all** lengths, and [the positive supplier](patch.md#model-and-fixed-seed) when applied to the common trace. No signed CNF availability assumption is used.

## Domains and observations

In each [restricted context](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/transport.md#price-of-observing-all-increasing-column-tests), let $`\mathcal P,\mathcal N`$ be the complete positive and negative domains. These include the start, chosen step, all comparison conditions, partition assignment, labels, guard restrictions, both full replays and the virtual terminal field $V$. Use every allowed choice of the annotation, with minimal truth required on positives and $`V=U`$ on negatives. All inclusions $`V\subseteq X`$ hold and $`h(V)=h(X)`$. Choose an optional ordinary polynomial-size subdomain $`\mathcal A\subseteq\mathcal P`$, taking all of $`\mathcal P`$ by default. It need not be recognized positively.

These are ordinary polynomial predicates on rows of length $u$ polynomial in $n$. Validate the row from its input, actual supplier circuit and indicated alternatives, checking every recorded result and label. Test $h$ by [restriction](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md#direct-restrictions-at-length-n) and minimality by the $m$ deletions. Validity tests on partition assignments and context are as in [the parent](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/shift.md#fixing-the-joint-pattern-and-charging-the-wires). One can also allow a polynomial length auxiliary annotation whose validity has an ordinary polynomial check. Such annotations will be quantified inside the support tests. They are not new free data inputs.

Assign attributes to these positive rows. An attribute can be a block of a named word, a joint projection of several words, or an ordinary polynomial-size function on a complete annotated row. The last possibility allows hidden labels for testing consistency. Fix a polynomial list of sets of attributes, called bags. For each bag $i$ use a positive graph offering strings $`D_i(x)`$ of prescribed length $`b_i`$ on data $x$. On each row of $`\mathcal A`$ it must offer the actual values of the bag, for each allowed annotation. It may offer other strings too. Use the [layered graphs](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/filters.md#which-count-is-charged), allowing polynomially many layers with positive gate guards and fixed output bit strings on transitions. Different paths can emit the same string. A hidden label can just offer every value if its range is polynomial. Its exact value in a positive row is used inside ordinary predicates only.

Give each bag a polynomial capacity $`M_i\ge1`$. For a negative observation $y$, use only bags with $`|D_i(y)|\le M_i`$ in the following mathematical condition. No circuit identifying those bags is supplied.

## The condition on a negative row

Fix an integer $`K\ge0`$ polynomial in $n$. Seek a nonempty subset of offered strings in **each** of the bags under capacity, including bags exactly at capacity. Require all of the following.

1. Each chosen string is the projection of some row in $`\mathcal A`$.
2. For every chosen string and every other such bag there is a chosen string there that agrees on common attributes. Require a **joint** extension of that pair in $`\mathcal A`$ as well.
3. For a string alone and for each matched pair above, require more than $K$ distinct values of the **full** $V$ among the extending rows.

A matching partner can depend on the source string and destination bag. The extending rows may differ. With no bag under capacity the condition is vacuous. Call the event of existence $`\mathcal S_K`$. All quantifiers here range over possible genuine rows in the domain, including rows outside the supports of any test laws. In particular a lower execution under $y$ with a false terminal is never an extending row.

**Claim.** There is a polynomial positive circuit accepting every row of $`\mathcal A`$ and rejecting every negative outside $`\mathcal S_K`$. Thus on any **one pair** of distributions the directed advantage is at least

```math
 \Pr_+[\mathcal A]-\Pr_-[\mathcal S_K] .
 \qquad (1)
```

The circuit can use every bag. Its price does not include a product over the number of bags. The consistency condition is sufficient for possible survival. There is no assertion that the local data glue to one global positive row without a further structural hypothesis.

## Actual extension with a small number of terminals

Fix an exact projected string or a pair on the prescribed bags. Let $`\Gamma`$ be the set of complete $V$ values of extending rows of $`\mathcal A`$, empty for inconsistent pairs. Use the bit

```math
 [|\Gamma|\gt K]\ \lor\space
 \bigvee_{v\in\Gamma,\ |\Gamma|\le K}[v\subseteq X].
 \qquad (2)
```

Here $X$ is the original word of the row being processed. The projection arguments of (2) will come in both signs. Only **positive** bits of $X$ enter directly. On a positive using its own projections (2) holds. On a negative no complete true $v$ is below $X$, so the bit requires more than $K$ distinct true terminal words.

Here is the full ordinary price justification for the data inside (2). The threshold $`|\Gamma|\ge j`$ has a single existential block over $j$ rows of the correct class with the prescribed values, requiring their terminals distinct. Use $`1\le j\le K+1`$. For $`|\Gamma|\le K`$, the sign bits of the $j$-th terminal in lexicographic order have ordinary circuits. For instance require an extending row with that bit, at least $`j-1`$ distinct extending terminals strictly smaller, and no $j$ of them strictly smaller. The last clause is universal over a second list of rows. This description uses only two quantified blocks of polynomial length. Include the existence flag for each requested index. Thus missing entries cannot pass. These are size bounds on nonuniform Boolean functions, with no enumeration of the full support in the gates.

For a predicate of size plus input length $S$ each block of quantifiers costs $`O((S+1)^{2A+2})`$ by [the compatibility graph argument](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/blocks.md#choosing-among-more-than-polynomially-many-contexts), increasing $A$ to at least one. That argument takes a consistent local assignment per ordinary gate, forces parameter bits and pads a graph with $`O(S)`$ vertices to the half threshold. It uses the K3 restriction at eight times the squared padded order. Apply the bound twice. Pay for $`O((K+1)(m+1))`$ flags and signs, their positive duals and all comparisons $`\bigwedge_j(\neg v_j\lor X_j)`$. Call the resulting polynomial bound per string or pair $H$. Ordinary negations on exact projected values are exchanges of the two signs. The construction on conflicting signs is still positive. This does not give a negative wire for $X$.

## Comparing offered values with positive wires

Let there be $p$ bags, and let $`B=\sum_i M_i`$. For each bag use a binary linear label of range $R$ a power of two with $`2B^2\le R\lt4B^2`$. For each fixed negative input the total of the within-bag collision probabilities over the bags under capacity is at most $`B^2/(2R)`$. A pair of different strings collides with probability $`1/R`$ by independence of the columns. Use $`u+1`$ independent lists of maps, one map per bag in each list. By union bound there is a fixed choice such that **at every negative input one list is injective in all of its bags under capacity at once**. The choice is nonuniform. No randomness is used on an input.

For one list use a slot for every bag and label. For each slot compute nonemptiness and each possible sign of every output bit, by asking whether there is a path with the specified label and that bit. At the source activate only the zero label. Along each transition AND the old flag with the positive guard, route to the updated label and OR incoming alternatives. Use fixed additions modulo two of the columns for the bits emitted on the transition. These update indices of wires and are never applied as parity gates on raw inputs. Repeat with a forbidden bit choice suppressed for each requested sign. With $G_i$ counting vertices, edges, guards and their output descriptions, this costs

```math
 O\left(R\sum_i (b_i+1)(G_i+1)\right)
 \qquad (3)
```

gates per list. At an occupied slot containing one output string both signs are exact, even with many paths. At a slot containing a given desired string every literal true for that string is still supplied. A positive circuit using them can only increase its answer.

## One shared circuit for all comparisons

For each slot $a$ initialize $`L_0(a)`$ by nonemptiness AND (2) for that single string. For two slots $`a,b`$ use (2) for both sets of values and equality on common attributes, calling this bit $`E(a,b)`$. Include a test of each desired equality by the OR of the two agreeing sign pairs. Put $`P=pR`$, the number of slots for a list. Form the positive gates

```math
 L_{j+1}(a)=L_j(a)\land\space
 \bigwedge_{i=1}^p \bigvee_{b\text{ in bag }i}\space
 \big(L_j(b)\land E(a,b)\big),\qquad 0\le j\lt P .
 \qquad (4)
```

For this list require a final live slot in each bag. AND the answers of all lists.

For an actual row of $`\mathcal A`$ fix a complete annotation. In every list, select the slots containing its true projections. All unary tests and pair tests pass on these projections and therefore with their supplied literals even if they share slots with other values. They survive all $P$ layers together.

Conversely take the good list for a negative. The live sets decrease and after $P$ layers they are stable, since a strict decrease removes at least one slot and the empty set is stable. If the negative passes, keep only the final slots in bags under capacity. For these bags every used slot is occupied by one exact word. Stability gives a live partner in each such bag for each remaining slot. On exact strings (2) requires more than $K$ distinct true terminals. This proves $`\mathcal S_K`$. Slots in larger bags can only have placed additional demands on the surviving slots. No identification or negative test of the larger bags was needed. This proves (1).

Sharing $E$ across the layers, a bound including (3), all rebinding and the final outputs is

```math
 O\left((u+1)\left[\space
 R\sum_i(b_i+1)(G_i+1)\space
 +P^2(H+\max_i b_i+1)+P^3\right]\right).
 \qquad (5)
```

For $`p=0`$ use the constant one. There is no product of all the individual capacities or uncharged list of actual projections. A separate list of filters computing existence for each bag would not enforce (4).

## What this buys at logarithmic span

### The very same example

Take the **full** restricted positive class of [the common context](regions.md#fixed-distributions-in-one-restricted-context). Every $X$ in the class is contained in $`Q_*\cup B_*`$. Indeed this holds throughout the changing blocks by construction and all other bits are frozen. Every true subset, including $V$, must contain all $`d_0`$ positions in $`B_*`$ by the original deficit. Thus on the first block the true projection of $V$ is exactly $`B_*`$. Every sampled negative omits $`D=3r`$ of those positions.

One bag offers every $`d_0`$-subset of the observed terminal in block zero, by the positive count graph. Its maximum count is $`d_0+1`$ throughout the context, including all negative rows. Take $`K=0`$. No candidate on any sampled negative extends to a genuine positive of the context. This gives advantage **one** on exactly the same pair of laws as [the lower calculation](names.md#two-laws-and-a-sharp-comparison). Here even the AND over $`B_*`$ works. This does not assert rejection of unsampled negatives having all those positions. The availability condition in [the obstruction](names.md#test-family) permits a small common set of names and nearly full intermediate words. The new bag can use the entire positive support and emit only part of a word.

### Arbitrary restricted contexts

In a context with $`B'=O_\eta(r)`$ blocks, put $`a_j=|V^+\cap j|`$, $`b_j=|V^-\cap j|`$ as in [the column count](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/transport.md#how-many-direct-changes-are-possible). Use every bag $S$ of terminal blocks with

```math
 c(S)=\sum_{j\in S}\log\binom{b_j}{a_j}\le C L .
 \qquad (6)
```

Offer exactly the $V$ subwords with the prescribed counts there. Reset a count at each block boundary. For a positive the only word on the bag is its own. For a negative the number is exactly $`2^{c(S)}`$. These $`2^{O_\eta(r)}`$ or fewer graphs, of polynomial size in $m$ apiece, fit (5) with $`M_i=\lceil n^C\rceil`$. Zero-cost blocks may be added for free in (6), paying their signals in (5). For fixed $C$ this can include blocks on which the possible values **over all rows** are superpolynomial. One may instead use any polynomial list of joint bags on the complete observations, with count graphs for full column types or other positively offered words. Hidden attributes and their ordinary prices count too.

Here are three implications separate from the example.

* If any bag in (6) has at most $K$ complete true terminal values per actual projection, every negative fails the test. It suffices even that each negative has its own bag where this holds for each offered projection. Equivalently it cannot suffice for hardness just to have many possible terminals overall. Pair tests give the same criterion for two compatible projections together.
* Suppose the bags cover $V$ and have a tree on which those containing each attribute form a connected subtree. Suppose that every assignment agreeing on intersections and realized **separately** on each bag by members of the class gives a true word on $V$. Then (4) with $`K=0`$ separates the whole context, provided every bag is under capacity and its physical terminal entries are required to be subsets of the observed terminal. Indeed, at a surviving negative select a root value and a matching child value successively. Connectedness makes the assignment consistent even outside tree edges. The combined word is true below a false word, a contradiction. This is the join tree principle of [Beeri, Fagin, Maier and Yannakakis, Theorem 3.4](https://s3.us.cloud-object-storage.appdomain.cloud/res-files/500-jacm83a.pdf#page=10) applied to offered values. The local-to-global truth hypothesis is separate from the tree condition. Hidden labels may occur at tree separators, at the cost of all their possibilities.
* More generally, whenever (1) is at least $`n^{-J}`$ for every pair of laws, with fixed polynomial prices, finite voting gives exact separation. Conversely, under failure of the rank, fix the price exponents and $J$ first. Take [the parent's hard laws](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/filters.md#paying-for-the-full-rank) at an internal exponent covering (5). For every system at those prices **on the same laws**, $`\Pr_-[\mathcal S_K]\gt\Pr_+[\mathcal A]-n^{-J}`$. With $`\mathcal A=\mathcal P`$ this forces simultaneous local compatibility with many genuine terminals on all but $`n^{-J}`$ negative mass. The laws stay fixed as the system varies. The exceptional negative set may depend on the system.

The last claim uses only actual domains. An arbitrary subset of the support of a law might have no small membership test. The additional subdomain $`\mathcal A`$ must meet the ordinary price stated above.

## Strict comparison with isolated projection tests

Here is an increasing **control**, separate from K3. Take $`b=\Theta(L)`$ blocks with two disjoint groups of $`a+1`$ positions in each, $`a=\lfloor\ell^{3/2}\rfloor`$. Fix otherwise unused positions to zero. A low row selects $a$ positions in one group per block. Its group indices are bits, and the true rows have odd parity of these bits. Take the upward closure to define the increasing function. A high row takes all $`a+1`$ positions of one group in each block with even parity. It admits no true low subset.

Every proper set of blocks of such a high row matches a genuine low positive on those blocks in the subset order. Flip an unobserved group index. On all $b$ blocks, there are $`(a+1)^b`$ candidate low subsets under the high row if one uses just the counts. Thus no separate projection onto a set of whole blocks affordable by (6) detects the contradiction.

Attach the ordinary prefix parity bits to a true row, including zero at the start and one at the end. Bag $j$ observes the $j$-th block and the two adjacent prefix bits. The graph offers either value at each hidden bit. Each bag has at most $`4(a+1)`$ offered values at a high row. The local extension bit forces the state to advance by the block index bit modulo two. Even just matching at adjacent prefix bits would enforce a consistent path from zero to one, impossible at an even high row. Thus (4) separates at polynomial size. There is no claim of a lower bound on filters using differently designed outputs. This control isolates the extra consequence of overlap relative to testing (6) one bag at a time.

[Overlap.lean](Overlap.lean) checks the universal witness argument, persistence of a compatible family, partners at stability, the guard on false words and exact signs in a singleton slot. [overlap.py](overlap.py) checks the first-block projection on the 91 regions of [the earlier control](regions.py), 768 local triples over 32 index strings in the increasing control, and 234 finite slot comparisons. The last example includes 48 slots with mixed signs and 198 jointly good map choices counted over the tested inputs. The pricing and uniform bounds on real K3 supports are hand proofs.
