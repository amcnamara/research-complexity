# Reading almost every individual bit from specified sets

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate extending [the dense comparison bound](blind.md#extra-access-to-almost-all-bit-levels) at `f6a20d21ab213853f5d30e6d08e5a158de8574c4`. The available input positions can differ from edge to edge, and the unread bits can be entirely on one side of the signed name.

## Claim

Use the [registered grid](../../../../MODEL.md) with $`n=3R`$, $`d=\binom n2`$, $`N=2dw`$, and set
```math
       m=\lfloor R^{1/4}\rfloor,\qquad l=\lfloor R/(2m)\rfloor.
```
Fix a numerical comparison library as in [the statement](blind.md#statement), with degrees at most $`\lfloor l/16\rfloor`$ and size at most $`2^{l/32}`$. Also fix a family of at most $`2^{c m}`$ subsets of the $N$ individual bit positions, each leaving at least $`N/m`$ positions unread, for a sufficiently small absolute $`c\gt0`$.

The selector may use the whole numerical sign vector and adaptively query bits. On each input the set of **all** positions read must be contained in one of the specified subsets. Different inputs may follow different paths. Apart from these observations there is no restriction on the processing, and arbitrary assignments of component weights and unused slots remain possible. For large $R$ the number of support positions satisfies
```math
                   P\sum_{j=0}^{\min(m,2b+1)}\binom mj2^j\ge3^m-1          \qquad (1)
```
at cutoff $b$. This addresses the whole selector, not separate observation sets per output position. It includes free inspection of one fixed subset of up to $`(1-1/m)N`$ individual bits. It leaves unrestricted circuits open.

## A layout working for every allowed subset

Use $l$ markers, $`ml`$ microscopic pairs and the remaining labels as fillers. This still leaves at least $`R+2`$ fillers. Permute the labels uniformly, then use the independent sign choices of the dense proof. Conditional on the permutation, its contraction estimate is unchanged. It only uses at least two markers and the stated filler room. Thus with probability tending to one, the chosen layout permits all the comparison signs to be held fixed on the larger box in the extra-access argument.

Write $`t=w-4R^6`$. Independently prescribe a fair padding bit per edge at each level below $t$, copied to **both** fields. For a fixed allowed subset, at most $`2d(w-t)=o(N/m)`$ positions lie at higher levels. By averaging there is one side and one level below $t$ for which at least $`d/(2m)`$ edges have an unread bit there. Fix this side, level and graph using only the subset.

The graph has at least $`c_0 R/m`$ vertex-disjoint four-cycles for some absolute $`c_0\gt0`$. Indeed removing the vertices of one cycle deletes at most $`4n`$ edges. A graph without four-cycles has at most $`n(1+\sqrt n)/2`$ edges, since any two vertices have at most one common neighbor. Counting paths of length two gives $`\sum_i d_i(d_i-1)\le n(n-1)`$, and the mean squared degree is at least the square of the mean. This bound is $`o(d/m)`$. Greedy deletion proves the assertion. Keep just $`\lfloor c_0R/m\rfloor`$ cycles in an arbitrary fixed order and orientation, reducing $`c_0`$ if needed so that in total they use at most $`l/2`$ vertices.

Use the following ordered requirements on four consecutive vertices. The last two should be fillers. The first two should be two markers, a marker and one specified literal, or two specified literals on distinct variables in a specified order. Include all needed choices of polarities. The signs of the desired four-edge changes alternate around the cycle. The first edge has sign positive, negative or positive, respectively. For the chosen side the four padding bits must allow the desired changes by flipping that bit. For instance an increase in decoded value needs a zero bit on the first side or a one bit on the second side. These are four independent fair bit requirements.

For fixed hidden signs, the random permutation makes each polarity class a set of $l$ uniform positions jointly with all the other classes of their specified sizes. When exposing the cycles successively, at least $`l/2`$ members of **each** required nonfiller class and a constant fraction of all fillers remain. Thus for each prescribed requirement each next cycle has conditional success probability at least $`c_1/m^2`$ for an absolute $`c_1\gt0`$, including the padding. The probability of no suitable cycle is at most
```math
                         \exp(-\Omega(R/m^3))=\exp(-\Omega(m)).
```
There are $`O(m^2)`$ requirements per subset. The union bound works over $`2^{cm}`$ subsets for small enough $c$. Distinct requirements use different cycles because the ordered first two label types distinguish them. No independence between subsets is needed. Together with the sign survival event this fixes a layout and padding meeting all requirements.

## Same transcript

Choose the integer center from the dense argument for this layout, using its enlarged scale $`H=2^{w-2n}`$. Round its added coefficients down to multiples of $`2^t`$ as there, and put the prescribed padding in the bottom $t$ levels. This is legitimate because the common digits do not affect the decoded center. Even allowing one more bit flip the change from the original center is bounded by $`(p+2)2^t\lt H\,2^{-2R^6}`$ per field, where $p$ is the tight and cancellation basis size. Thus the whole comparison vector is unchanged.

Run the selector on this center. Choose one allowed subset containing its observations. Use that subset's cycles at its chosen side and level. For each nonempty ternary column take the constant change, all changes of its chosen singletons and all changes of their pairs. The four entries of each change use **only unread bits**. Each changed edge has one bit flipped and no other change. They preserve all row sums. The designated losses are the same signed generator as in the [one-level argument](blind.md#extra-access-to-almost-all-bit-levels) scaled by the value of the level. The proof of genuineness there applies with separate filler pairs. In particular the entire altered family consists of genuine names at this same profile.

Every member therefore returns the same answers along the center's path. By induction it follows the same path and emits the same list. The fixed-list count gives (1). The argument would not justify an arbitrary selection among the specified subsets using unobserved digits. When every subset is available, the union bound no longer applies.

## Checks

Run `python3 -B unread.py`. The [finite test](unread.py) constructs 19 disjoint prescribed cycles, exercises either unsigned side at levels zero, seven and 65 and checks all row sums and 1,296 designated readings, including the empty choice. It supplies matching cycles directly to test the bit identity. The simultaneous selection is a counting proof. [Unread.lean](Unread.lean) verifies the four-edge reading, both field signs and the scalar degree bound for the graph estimate. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The elementary common-neighbor estimate is classical. The layout, signed comparison extension and support conclusion are author proofs with independent review and priority open.
