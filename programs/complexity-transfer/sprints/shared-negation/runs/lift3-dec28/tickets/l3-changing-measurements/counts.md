# Near-linear positive control of the live prefix residues

**PRIOR · compare · candidate.** For $n$ permissions of total weight in $`[a,a+g)`$ write $p$ for the count in a consecutive block and $f$ for its exterior count. The [previous implementation](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/slots.md#live-counts) spends quadratic size on all unary prefix and suffix thresholds. The [changing image circuit](rolling.md) only needs, at each prefix, which residues modulo $`2g+1`$ of the following counts are live.

```math
                  0\le w\le p,\qquad f+w\ge a.
```

The fixed lower endpoint $a$ is nonnegative. These live counts are exactly the block sizes of subsets of the permitted positions of **total** size at least $a$. In one direction just include all enabled exterior positions. Also $`0\le p-w\le g-1`$ on the promise. All the required prefix outputs together cost $`O(n\log^3(n+2)+ng^4)`$ binary positive gates. This is a separate calculation on raw permissions. Image propagation still uses one sequential transition at a time.

## Exterior thresholds

Use a binary interval tree on the positions, splitting each nonleaf into near-equal halves. At every node of length $m$ sort the raw bits of that node to get all thresholds of $p$. Separately give it the $`m+1`$ bits

```math
                 E_w=[f+w\ge a],\qquad 0\le w\le m.
```

At the root they are constants. If the node has these bits, their number of ones is $`c=\min(m+1,\max(0,m+1+f-a))`$. To give a child of length $l$ its bits, sort the parent's exterior bits together with all the raw bits of the sibling of length $`r=m-l`$. If the latter contribute $s$ ones, take the outputs

```math
                [c+s\ge m+1-w]=[f+s+w\ge a],
                    \qquad 0\le w\le l .
```

Indeed the required threshold on $c$ is between one and $`m+1`$ because $`s+w\le r+l=m`$, so clipping the signed expression never changes that comparison. This constructs the exact exterior arrays including the two saturated cases. Conjoin with the local thresholds $`[p\ge w]`$ and OR live bits of each residue.

For the claimed sorting cost pad by zeros to a power of two. A comparator produces both ordered bits with OR and AND. Recursively sort the two halves in opposite orders and merge. At the start of the merge the ones form a single circular interval. Compare opposite positions, sending the larger to the first half. If at most half the bits were ones, their images modulo half the length are still a circular interval and the second half vanishes. With more ones, apply the same reasoning to the zeros, which are sent to the second half. The first half then consists of ones. Both halves can be merged recursively within themselves, using the same circular interval property. This gives linear work per merge level and $`O(m\log^2(m+2))`$ work per node for its sorts. Summing over the tree gives the first cost term, including the conjunctions and residue grouping.

## From local counts to all prefixes

Use a second downward pass with a Boolean table indexed by the residue of the chosen count in the node and the residue of the total chosen strictly to its left. Initialize the root with any live first residue and zero second residue. From an active pair $`(w,b)`$ use every pair $`u,v`$ of live child residues with $`u+v\equiv w`$. Send $`(u,b)`$ to the left and $`(v,b+u)`$ to the right, reducing indices modulo $`2g+1`$. Use an AND for each permission to send and OR the contributions at each destination. Even enumerating all four residue indices costs $`O(g^4)`$ per node.

Each local residue designates at most one live integer count. The modular condition on three live counts forces **integer** equality. In fact the actual parent count is the sum of the children's actual counts, and each of the three shortfalls is in $`[0,g-1]`$. The difference of the two sides has absolute value at most $`2g-2`$.

Inductively each reached pair has a realizing subset of enabled positions of size at least $a$. To send, retain the exterior of that subset and replace the interior by any subsets with the two specified sizes, possible by liveness. This keeps the exact total and the earlier count. Conversely every such global subset follows a path to every leaf, since all its node sizes are live and its splits are exact. At leaf $i$ output the residue of the sum of the two entries, by OR over pairs. These are exactly the desired residues for prefix $i$ by the subset characterization, even when the total exceeds $a$. At the empty prefix take just zero on the promise.

## Reading a predecessor

A skip or inclusion of $`e=0,1`$ reads the old slot for the destination residue minus $e$. Require live source and destination, active source, and permission when $`e=1`$. The actual newly enabled bit $x$ satisfies $`e\le x`$. For the old and new live integers $u,w$ the difference $`u+e-w`$ is the difference of two shortfalls plus $`e-x`$, so it has absolute value at most $g$. Congruence forces zero. In particular an inclusion into a zero count cannot fire through a wrap. No explicit indication of which integer count was selected is consumed by this circuit. A transition needing constants indexed by that integer would require a separate price.

[Counts.lean](Counts.lean) checks clipping, consistency of child choices, existence of splits and equality from congruence. [schedule.py](schedule.py) enumerates every word and containing interval inside the possible weights through ten positions. It checks all the exterior comparisons used for live counts and every prefix output against integer counts.
