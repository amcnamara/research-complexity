# Checking sparse replies by tracking the first call in each visit

The [assigned bound](https://github.com/amcnamara/research-complexity/blob/7e4d062c93aae59d650dee78e2fa4ee44606634d/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-sparse/result.md) holds. I give a direct count of accepting records. The two main tests are a disjoint family of intervals providing actual pivots, and an erasure record that never needs to decide whether two visible prefixes belong to the same submission.

## Claim and conventions

There are $n$ independent uniform pairs $`(x_i,z_i)`$, indexed from zero. The required decision over $`\mathbb F_2`$ is

```math
F=z^{\mathsf T}A x,\qquad A_{it}=\mathbf 1\{i-t\in\{1,2,4,\ldots\}\}.
```

Use the stated fixed finite control, a pausable one-way input with permanent marker and a single initially blank two-way work tape over a fixed alphabet $`\Gamma`$. A transition observes only the control and current symbols with local binary choices. It can write the old work cell, move at most one and consume at most one pair. It can append a bit to the initially empty invisible word, submit and erase it with the reply available on that transition, or leave it alone. There is no access to the word or its length, clock, coordinate, reset, external choices or other side channel. The predicate is stateless, including on the empty word.

At each positive length $m$, designate a bit occurring on $`K_m\le 2^{C m^\nu\log_2(m+2)}`$ words, with fixed $`C\ge0`$ and $`0\lt\nu\lt1`$. Break ties once per length. Any acceptance implies $`F=1`$. Completeness on positives is allowed and unnecessary for the upper bound.

Let $D$ count unit work moves and $L$ count all submitted bits including repeats through the decision. A final abandoned word costs nothing in $L$. Put

```math
\ell=\log_2(n+2),\qquad R=n/\sqrt{\ell},\qquad U=n^{2-\nu}/\ell^{3/2}.
```

I show that some fixed $`a,b\gt0`$ give $`\Pr[\exists\text{ accepting path with }\max(D,L)\le aU]\le2^{-bR}`$ for all sufficiently large $n$.

## A rectangle test using explicit pairs

Split the pair positions between two owners. Suppose $r$ data positions of one owner and $r$ request positions of the other give an invertible square in $A$. Any product of sets of the two owners' inputs contained in $`F^{-1}(1)`$ has mass at most $`2^{-r}`$.

Indeed, fix all bits except the $r$ chosen data bits $u$ and $r$ chosen request bits $v$. Each slice is a rectangle. The rows of the sign matrix $`(-1)^{F(u,v)}`$ are orthogonal with squared length $`2^r`$. For distinct $u$ the cross matrix gives a nonzero linear functional of $v$ in the row difference, so the signed sum cancels in pairs. If $s$ rows agree at value minus one on $j$ columns, their sum has squared norm at least $`js^2`$ and exactly $`s2^r`$. Thus $`sj\le2^r`$. Average over the fixed bits.

### Stopping at a change of density

Write $`d=\lfloor\log_2 n\rfloor`$ and $`N=2^d`$. Suppose the density $p$ of owner zero among the first $N$ positions lies in $`[1/8,7/8]`$. Use $`\delta=1/(4\sqrt d)`$ for $`d\ge1`$. Bisect the leading interval recursively. At a nonsingleton node, stop if the two child densities $u,v$ satisfy $`|u-v|/2\ge\delta`$. Otherwise recurse in both halves. Singletons contribute nothing.

On a stopped block of length $`2q`$ pair each position in its first half with the position $q$ places later. Keep the pairs with distinct owners. There are at least $`q|u-v|`$, hence at least a $`\delta`$ fraction of the block length. The stopped blocks are disjoint.

To count the pairs write $`V(p)=p(1-p)`$. On any block of height $h$ and density $p$, the number of kept pairs divided by its length is at least

```math
4\delta\left(V(p)-h\delta^2\right).
```

At a leaf $`V(p)=0`$. At a stop use $`V(p)\le1/4`$. Else average the two inductive bounds and use $`V(p)=(V(u)+V(v))/2+(u-v)^2/4`$. This proves the estimate. At the root $`V(p)\ge7/64`$ and $`d\delta^2=1/16`$. Thus at least $`3N/(64\sqrt d)`$ pairs survive. [Stops.lean](Stops.lean) verifies this count.

Keep the more numerous orientation of the owners from earlier endpoint to later endpoint. Take columns at earlier endpoints, rows at later ones, ordered by block and then by offset. Inside one block the diagonal lag is $q$ and every lag below the diagonal is strictly between $q$ and $`2q`$. Its square is unit upper triangular. Rows from earlier blocks see no columns of later blocks. The full square is block lower triangular and invertible. This gives

```math
r\ge 3N/(128\sqrt d)\ge 3R/256 .
```

## Turning one path into two owners

Drain unread input silently at the verdict with no tape movement or word actions. This merely extends the record of who consumes each input. Associate each step to its departing work cell, including all simultaneous actions. Let

```math
g=\max(1,\lceil\log_2|\Gamma|\rceil),\qquad
w=\lfloor N/(128g)\rfloor,\qquad k=N/2 .
```

Use large enough $n$ that $`w\ge1`$ and $`N/8`$ is integral. Sort the departing work coordinates of the first $N$ input advances, with repetitions. Let $l$ and $u$ be the $`N/8`$-th smallest and largest. Among any $w$ work boundaries some boundary has at most $`D/w`$ crossings, since each move crosses exactly one boundary.

* **Spread.** If $`u-l\ge w`$ choose a cheap boundary between $l$ and $u$ on the whole path. The owners are the two halves of the tape and a visit ends at each crossing. Both consume at least $`N/8`$ leading positions, so the preceding rectangle estimate applies.
* **Concentration.** Otherwise choose a cheap boundary from each of the $w$ boundaries immediately left of $l$ and immediately right of $u$. The strip between them contains $`[l,u]`$ and has at most $`3w`$ cells. Cut the prefix through the advance to cursor $k$ into visits at those crossings. Owner zero gets the interior prefix visits. Owner one gets the exterior prefix visits and the entire suffix as one further visit. Record the strip contents once at the stop, after that advance and its work write. At most $`2(N/8-1)`$ among the first $N$ advances lie outside. Hence owner zero consumed a set $`S\subseteq[0,k)`$ of size at least $`N/4`$. Columns $S$ and rows $`k+S`$ give a unit upper triangular square as before. Here $`r\ge N/4`$.

In both cases record the geometry, visit owners and the ordinary configuration at visit boundaries, including initial and final endpoints. This consists of state, work coordinate, input cursor and held pair or marker. Combine a crossing and temporal stop on the same step. End the last visit at termination. Empty continuations are harmless. The number of visits is at most $`2D/w+2`$. The cursor intervals determine the input split. Between two boundaries a visit can see its own consumed positions and possibly the still-held symbol at its end. Recording every boundary symbol covers repeated pauses, including visits with no consumption.

## An erasure record using first submissions

Number the visits in time order. Record for each whether it submits at least once. **Track exactly the first submission in every submitting visit**, even a local or empty one. Write its reply in the record. No other replies have to be recorded.

Suppose the submitting visits have indices $`j_1\lt\cdots\lt j_h`$. For the first submission in $`j_i`$, concatenate the following pieces in order.

1. If $`i\gt1`$ use the appends **after the last** submission in $`j_{i-1}`$.
2. Take all appends in the intervening visits with no submission, starting at the beginning of the path if $`i=1`$.
3. Take the appends **before the first** submission in $`j_i`$.

Record the length of each piece, including zero. A visit contributes at most two such fields. No action after the last global submission supplies a length. A visit that never submits and has no later submission supplies no field. These rules work even if one visit submits once in one history and a million times in another.

The resulting lengths $`m_1,\ldots,m_h`$ and the owner of each bit slot are now fixed. Since each tracked word is an actual, separately erased submission,

```math
h\le 2D/w+2,\qquad \sum_{i=1}^h m_i\le L .
```

### Classifying one projection

At a tracked positive length $m$, fix the split of the slots. List the distinct owner-zero projections of the designated sparse words in lexicographic order. Log the index of the actual owner-zero projection if on that list, and one default symbol otherwise. This uses an alphabet of size at most $`K_m+1`$. An empty submission needs no index.

Given two paths with identical records, including these indices, mix the owner-zero slots of the first with the owner-one slots of the second. A nondefault index reproduces the second path's word exactly. With a default index the mixed word and the second path's word both lie outside the sparse set and have the same reply. This also handles an empty sparse set, a change of sparse polarity, and any number of returns to an earlier owner while a word is in progress. Classifying a projection is a counting argument. The machine has no access to this list.

### Why the product of input projections is sound

Fix any realized record and two accepting paths with this record. Use **one donor per owner for all its visits**. Combine the input pair positions accordingly. First regard the chosen visits as scripts with prescribed actions and expected replies. The layout formula for first submissions applies to the combined script purely by concatenation. It gives exactly the mixed slot words above. Their replies agree with both donors' expectations. Every later submission within the same visit follows an erasure in that visit, hence uses only the donor's own bits. [First.lean](First.lean) verifies the erasure and length facts for arbitrary such scripts.

Now execute the prescribed visits. Induct from the blank tape and initial configuration. An owner sees its own region contents at each return, since writes are always to the departing cell. At the switch to the entire suffix in the concentration case, the exterior contents are already the second donor's and the snapshot makes the interior agree too. The ordinary fields align control, heads and held symbols. Follow each visit's private choices in order. Up to a first putative deviation the pending word follows the script. Its only possible effect is a submission, and the script argument gives exactly the expected reply even on the submitting step. The other local observations agree as just shown. Thus no deviation occurs. The end of the combined script is an acceptance.

This argument does not assume that a continuation is unique given a projection. Visit durations, private choices, local call counts and the abandoned tail can all vary. Recomputed cuts or costs on the combined path are irrelevant. Soundness on every input places the entire product of the two projections in $`F^{-1}(1)`$.

## Counting the records

Fix $`0\lt a\le1`$ for now and consider paths with $`D,L\le aU`$. For all sufficiently large $n$, $`aU/n\ge1`$ because $`\nu\lt1`$. Also $`w\ge n/(512g)`$. The visit count is at most $`Q=(1024g+2)aU/n`$. Coordinates have magnitude at most $`n^2+2n`$ and every logged length is at most $`n^2`$. All ordinary fields, lengths, flags and reply bits, including the number of visits, together admit at most $`2^{O(Q\ell)}`$ possibilities. The concentration case adds at most $`3wg`$ bits for one strip. Durations and unsubmitted lengths are absent.

For any fixed such record the logarithm of the number of additional projection-index tuples is at most

```math
\begin{aligned}
\sum_{i:m_i\gt0}\log_2(1+K_{m_i})
&\le Q+2C\ell\sum_i m_i^\nu\\[0pt]
&\le Q+2C\ell Q^{1-\nu}(aU)^\nu .
\end{aligned}
```

The last estimate uses concavity, with zero contribution from an empty list. Since $`\ell U/n^{1-\nu}=R`$, the logarithm of the total count in either case, apart from the strip, is at most $`HaR`$ for a fixed positive $H$ independent of $a,n$. This count includes all possible positions of the split. No union over nondeterministic choices or running times is necessary.

Every accepting input under consideration belongs to at least one of the positive products just bounded. The union bound gives

```math
\Pr[\exists\text{ cheap acceptance}]
\le 2^{HaR}\left(2^{-3R/256}+2^{3wg-N/4}\right).
```

Take $`a=\min(1,1/(256H))`$. Then $`3wg-N/4\le-29N/128\le-29R/256`$. The right side is at most $`2^{-R/256}`$ for sufficiently large $n$. This proves the stated claim including equality at the cost cutoff.
