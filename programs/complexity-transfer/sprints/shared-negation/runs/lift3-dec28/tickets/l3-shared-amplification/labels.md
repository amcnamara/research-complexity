# Keeping the linear label cost during a change of projection

**WINDOW · circuit · separate improvement.** The [sharing theorem](change.md) already gives a physical degree strictly below four at a fixed positive fraction of logarithmic width. This note uses an additional idea from [PRIOR's later fast image scan](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/fast.md), including the affine transforms and digit routing credited there to [MERGE](https://github.com/amcnamara/research-complexity/blob/e2488cde874f5f95b55186d63201a9a51e646cd2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-nullity-guards/labels.md). The additional question is whether those operations remain safe on **short data from different projections** while decoding an extra coordinate. They do, under the changed guarantees below. The resulting total bound is
```math
                  n^{15/4}2^{g+O(u/\log_2 u)},
               \qquad u=\lceil\log_2(n+2)\rceil.                  \qquad (6)
```

## Require reliable data only at good labels

Keep the [common sequence](codes.md), the [one-step scan](scan.md) and [all-label transfer](change.md). Set the dimensions uniformly, including at original and intermediate states, to
```math
 d=2f+6,\qquad q_0=g+d+2f+6,\qquad
 q=q_0+\lceil\log_2(4q_0)\rceil .
```
All earlier kernel bounds under their rank hypotheses are at most $`g-1+d+2f=q_0-7`$. Each list still has its own good majority of $`t=16u+1`$ maps. Assert the upper bound and exactness at the true state only for **good individual maps** of a good version or a good intermediate system. Complete rows there identify true pairs. At a bad individual map even presence can be wrong.

A skip or dependent inclusion into a good map copies from a good map because the rank index and equation system stay fixed and the old zero fiber is contained in the new one. The boundary at that rank is unchanged. For the post-update activation guard at a **single** list take, for each name, the majority over its maps of the bit saying some label is present. AND these votes over names and then OR over lists. The bound $`\rho_i\le r+g-1`$ is available before this guard by the count tests and the certified dependence branch. Thus the good map majority applies, passing a list still proves the rank bound, and an onto list passes on the true path. Membership already votes in the necessary order.

## Affine addition with short observations

In any fixed slot and version or path stage, every stored coordinate for a mathematical pair is a linear function of the pair. This includes the sender's encoded bit throughout a translation and the extra boundary coordinate of a genuine extended row in the original increment. After gating by complete presences, fix one data coordinate and view its flags as a set of length $`q+1`$ words consisting of label and bit. Presence alone uses length $q$. To add two such sets take the affine hull of their binary sumset, with empty hull for an empty set. The resulting flags are bounded above by the true flags for the sum fiber. Indeed the true label-bit image there is affine or empty, and contains the sumset. On exact inputs from an onto list the true sum fiber is attained by the usual subtraction argument, so equality holds. At a good map a complete row is still that of just one true pair.

For clarity, in dimension $k$ form the two flags for each linear form taking either value on each of the two input sets. Sum those value flags for each form, then accept an output word when **every** form admits its prescribed value. This gives the specified hull by affine separation, with the zero form handling emptiness. Each first transform costs $`O((k+1)2^k)`$ by recursion on the two slices of the last word bit and OR with a shift of the value by the last coefficient. For the final transform, fix each possible last output bit in turn and AND the requirements for the two last coefficients with the corresponding shift. Recurse in one fewer dimension. This has the same price. All forms and shifts are public constants. Therefore one addition on rows of length $l$ costs $`O((l+1)(q+1)2^q)`$ binary positive gates. This argument needs the affine **upper** set on the actual input. Flags of an arbitrary mixture of input histories need not themselves form an affine set.

## The common difference space for each move

Fix the two lists and one filtered branch before ORing any guesses. At a good source map all surviving complete records on that branch satisfy the relevant old equations. They have zero old auxiliary value and leave with one fixed new auxiliary value. The difference of any two surviving records, both before and after the move, is the same mathematical pair $`(Y,0)`$ in the following subspace.

* For an input rank increment it has $`Y\in W_i`$ with $`(P_jCY)_{[r+1]}=0`$. Translation by $`\lambda A_{i+1}`$ cancels in the difference. The old and new observations of this difference use different boundaries.
* For a projection replacement it has $`Y\in W_i`$ with both old and new equation systems zero on $CY$. The correction for the one dropped row was fixed before filtering. The unchanged-row case uses the same system twice. The sender's encoded coordinate stays the same linear observation throughout the move.

Call the indicated subspace $D$. It embeds in both zero fibers. In particular $`\dim D\le q_0-7`$. Although the visible coordinates or equations can change, the old and new label functions restricted to these mathematical differences are injective for good endpoint maps. There is **no requirement** that the observation in one version encode the full observation of another version. The new address can be computed from the data actually present. A rank increment uses the supplied fresh coordinate. An intermediate change uses the unchanged short boundary.

## Protect the route between two labels

Choose independent uniform invertible $`q\times q`$ binary matrices $U,V$ for mixing the old and new addresses. Reindex the old cells by $U$ by wiring. Carry the new address mixed by $V$ and the new record, all on both flags. Replace one address bit at a time by the corresponding bit of this carried key, with two possible outgoing wires per old cell and ORs into the receiving cells. Undo $V$ at the end by wiring. All records are gated by complete survival and presence. The hybrid key at step $h$ consists of the first $h$ mixed new bits and last $`q-h`$ mixed old bits.

For a nonzero difference in $D$, the two mixed labels are independent uniform nonzero words. The probability that this hybrid key is zero is
```math
                 \frac{(2^{q-h}-1)(2^h-1)}{(2^q-1)^2}\le 2^{-q}.
```
Union over differences and intermediate steps costs at most $`q2^{q_0-7-q}\lt1/64`$. A successful routing cannot merge different pairs on this branch and gives exactly the direct routing of the surviving rows. Use $t$ independent routing choices and vote on **each resulting bit before OR over the guessed coefficients**. Then vote over old maps, then OR over old lists. Thus at good destination maps the ordinary upper and exactness arguments hold.

For each version give its own original increments fresh routing choices. For each ordered pair of versions give the stages their own fresh choices. Share choices within such a family over names and branches. Failure of a majority of the routing choices costs at most $`2^{-2t}`$ per fixed pair of good endpoint maps and indices. The subspaces above are determined by mathematical equations and prefixes, independently of received records. Union over all prefixes, ranks, lists, maps and stages within one family costs at most $`(n+1)^2(2\Lambda+2)t^4 2^{-2t}`$. With the earlier error estimates the per-family bound remains below $`n^{-10}`$ eventually. Version conditions still concern independent choices given the common sequence. Pair conditions still concern independent fresh choices given all endpoints. This keeps the [incoming exception count](change.md#why-most-incoming-paths-work) valid.

Finally the **receiving map** for a requested complete old row is good whenever we rely on that reply. It uses exactly the receiving equations and boundary function on the last translated table, regardless of which sender's encoded bit is retained. Thus for each reliable path the requested flag is below the true coded bit, and is exact at the true state. Decoding still gives the required fresh coordinate on every relied-upon row. This closes the simultaneous induction under the weaker individual-map guarantee. A post-update guard reading one arbitrary map, or combining different corrected branches before digit routing, would lack that proof.

## Effect on the prices

Each protected routing costs $`O((q+1)(l+q)2^q)`$ per basis pair on rows of length $l$, including the carried bits, with polynomial factors in $u$ for votes, lists and label maps. All unfiltered additions and all filtered redistributions in the long scan and in each short change now use this linear label cost. There are still $`2^{d+1}`$ choices of auxiliary value and coefficient. Encoding, decoding, activation and row selection fit $`2^{g+O(\sqrt u)}`$ times the previous factors in $n,s,p$. This proves (6) by the same total as in [the physical count](price.md#total).

Consequently [the two full prices](transfer.md) become $`P^{23/4}2^{g+o(\ell)}/g^2+O(P^3)`$ through (2) and $`P^{15/4}2^{g+o(\ell)}+O(P^2)`$ directly. At $`g=\lfloor\ell\rfloor`$ these exponents are at most $`27/4+o(1)`$ and $`19/4+o(1)`$ respectively. With $`g=\lfloor c\ell\rfloor`$, any fixed $`0\lt c\le1`$ with $`c\lt a-15/4`$ now suffices for the direct degree $a$. The earlier endpoint below degree four and the earlier full-width eighth-power comparison are independent of this last improvement.
