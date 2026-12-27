# What independent relabelling hides

**Hand argument, separate from the opening review.** Consider the [table family](BASELINE.md#a-family-attaining-the-scale) for arbitrary positive $t,b$ and $h\ge2$. A supplier has $x\in[h]^t$, an observer has $y=(u,V)$ with $h$ entries of $b$ bits each, and the reader has $z=(u',i,j)$. Require $u=u'$ and $i=x_u$. Write $H$ for the answer $V_i[j]$ and $E$ for the answer $V_1[j]$.

## A restriction on proof methods

Allow a lower-bound method to inspect the labelled domain and two entire partial answer matrices, including every undefined entry. In the first matrix the rows are $x$ and the columns are $(y,z)$. In the second the rows are $(x,y)$ and the columns are $z$. Suppose its numerical conclusion is unchanged under each of these renamings applied independently to the two observations.

* In the first matrix the method may rename the observer table by a bijection depending on $z$.
* In the second it may rename the observer table by a bijection depending on $x,u$.

The permutations act on whole tables and leave every other coordinate alone. Formally the method receives the two equivalence classes of matrices under those actions. The input domain itself is unchanged by either action.

**Barrier.** Any universally valid lower bound on the larger chain message from these data is at most $b$ on $H$. The actual optimum is at least $bh/2$ for $t=bh$.

Indeed, in the first matrix exchange entries $1$ and $i$ of the table. In the second exchange entries $1$ and $x_u$. These are bijections, agree on legal triples and convert the easy answer to the hard one. Thus even complete matrices up to these independent renamings cannot distinguish $E$ from $H$. The easy chain uses lengths zero and $b$. The [fiber lower bound](BASELINE.md#a-family-attaining-the-scale) holds for the hard chain. At $b=1$ the same two observations also miss the gap in [fixed-order bit storage](TRANSFER.md#from-atomic-messages-to-individual-bits), since the two indicated cuts are present. This last application only concerns methods restricted to those two observations.

## The price of implementing the renaming

The observer actually sees neither $x$ nor $z$. Require it to send only $b$ bits and compare two ways of supplying extra information. Keep deterministic exactness and free codebooks. In both cases the reader has all of $z$.

| Who sends help to the observer? | Least possible number of distinct hints | Least fixed bit length |
|---|---:|---:|
| Supplier, from $x$ alone before $u$ is known | $h^t$ | $\lceil t\log_2 h\rceil$ |
| Reader, from $(u',i)$ alone, with a silent supplier | $h$ | $\lceil\log_2 h\rceil$ |

If a supplier hint merges words differing at $u$, fix this row. The report must distinguish assignments to both selected entries. For each differing bit in either entry there is a legal input with the same hint and a reader who asks that bit. Thus at least $2^{2b}$ reports are needed, contradicting the budget. Conversely send the word. With reader help, fix $u'$ and repeat the argument for two indices sharing a hint. Each index is realized by some word and the silent supplier cannot distinguish the cases for the observer. Sending $i$ suffices. These lower bounds permit any local algorithm, even one that never explicitly realizes the permutation.

**With both directions available** let $K$ be the number of supplier hints and let the reader send one of $d$ hints from $(u',i)$ alone, $1\le d\le h$. Keep the same $b$-bit report. Each supplier cell contains at most $d$ values in any coordinate, since two with the same reader hint would give the preceding contradiction. Hence $Kd^t\ge h^t$. In fact there is an exact answer including rounding.

```math
K_{\min}=\lceil h/d\rceil^t.
```

For each coordinate choose the largest preimage of a reader hint at that coordinate. Their Cartesian product contains at least $\lceil h/d\rceil^t$ words. Any two of these words differ in some coordinate but give the same reader hint there, so they require different supplier messages. Conversely, partition the indices into consecutive blocks of size $d$, with a possibly shorter last block. Send the block number of every supplier coordinate, then let the reader send the offset within its block. The observer recovers the required index and sends that table entry. The reader never needs the supplier hint. The lower bound uses that the reader hint does not depend on the supplier message or the bit coordinate.

## Interpretation and limit

One missing label can require an entire word from one side and only an index from the other. A method retaining a common identity for the observer's table across both views falls outside this barrier. So does an implementation with an uncharged early index. The proof does not rule out all cut arguments, all circuit methods or arguments that inspect other bit boundaries.

The next useful test is to find an independently meaningful resource in which input names or states are discarded in precisely this way. Exhibit the permitted transformations, verify they preserve the observations used in an actual proof and price the information needed to reconcile them. No identification with a published circuit or machine obstruction is assumed. See the [literature](LITERATURE.md) for earlier examples of failed substitution and the [frontier](FRONTIER.md) for the transfer criterion.
