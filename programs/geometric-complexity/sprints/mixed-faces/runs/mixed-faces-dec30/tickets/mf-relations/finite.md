# The same available supports and column ranks can give different answers

For the [relation test](relations.md) at `c291f0ada24169b6576a95f2fcfc0abb88b35727`, here is an explicit example at $`p=m=2`$. It compares two sections of **one** value-preserving lift. All zero patterns are identical. The numerical ranks of the full available slack matrices on every column subset at every test agree. Both pass the [parent pool inequality (7)](../mf-intersect/shared.md) even with its numerical budget. Only one preserves every mixed dependency. This small example isolates the change of criterion. It has no asymptotic size claim.

## Two choices of three rows

Use [the parent's two-piece price base](../mf-intersect/rank.md) with independent mixed box. There are 64 atoms. Distinguish the following four special atoms, ordered by their right words.

```math
     s=(1,0),\quad x=(1,0),\quad y=00,01,10,11
             \quad\text{in positions }t=1,2,3,4.
```

Use paired copies of each auxiliary box below in $`[0,3]`$, with identical choices within each pair. Specify the lower slacks and set omitted entries to zero. The upper slacks are positive everywhere.

* Use a singleton indicator for every ordinary atom, meaning every atom outside the four.
* Take two ordinary atoms with $`s=(1,0),x=00`$ and $`y=00,01`$ respectively. For each special atom and each of these two ordinary atoms use an indicator of their pair.
* Use three rows supported on all four special atoms. Choose **moments** $`(1,t/4,t^2/16)`$ on the first section and **bits** $`(1,1+y_1,1+y_2)`$ on the second. Each list gives the three entries in column $t$.

These choices are fixed for all tests, including those fixing opposite banks at the two labels.

## Ranks on every subset

Drop the duplicate copies for now. Each ordinary losing column has its own available singleton. All winners are zero columns on both the available slacks and the target readings.

When the first label fixes the left word to $00$, every pair indicator is unavailable. The moment or bit rows are all available. Each triple of their four columns is independent by the Vandermonde determinant or noncollinearity of any three corners of a square. Any other available row restricted to these four columns is constant. Indeed the active weight and both literals at every free-bank bit are positive on some winner, inactive and unused slots vanish here, the left literals are constant, and the mixed box slacks are never available. Thus on any $r$ special columns the available rank is $`\min(r,3)`$ in both sections. It dominates the rank of **all affine readings** vanishing on the prescribed face, since every retained coordinate is affine in the free right word on this set of four.

For a left choice other than $00$, both ordinary atoms used for the pairs lose. For a right choice, at least one loses. In either case each losing special atom has a pair indicator available together with the singleton of its ordinary partner. The difference supplies its own singleton. Consequently the available rank equals the total number of losing columns on every subset in these cases. This proves the asserted equality, including subsets mixing ordinary and special atoms, since singleton rows separate all ordinary losers.

In all cases the auxiliary lower rows alone suffice for the rank comparison before doubling. After doubling, removing $h$ slots destroys at most $`\lfloor h/2\rfloor`$ such rows completely. Thus for the numerical budget outside any pool, the reading rank is at most $`l_j+h/2`$ on subset $j$. For $`k\ge2`$ sum and use $`k/2\le k-1`$ to obtain (7). For $`k=1`$ that inequality includes the entire reading rank on its right. The support budgets follow as well.

## Coefficients

On the bits section the available rows recover all readings in every case. Indeed in the only case without all losing singletons, every affine function of the right bank on the four special columns is spanned by these three rows, which vanish elsewhere. Ordinary singletons take care of all other losing columns, including atoms with zero or two selectors.

On the moments section, fix the first label's left bank to $00$, with any second choice. The coefficient vector $`(-1,3,-3,1)`$ on the special columns, zero elsewhere, annihilates all polynomials of degree at most two in $t$. It therefore kills every available row. Its mixed reading in row order is

```math
             (-2,4,0,0)\ne0 .
```

There are eight such failures among the 64 tests. Even on the bits section the true lifted maximizing face allows arbitrary values in the auxiliary boxes and incorrect mixed outputs. The example separates the three tests of ranks, actual dependencies on one section, and validity throughout the face. The [exact replay](replay.py) checks the finite arithmetic.
