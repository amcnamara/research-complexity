# The physical scan must distinguish a linear number of independent bits

Fix the graph and the change in [the realization](realize.md). Assume a row is missed, and work in that mode alone. Both the placement and sequence may depend on the entire description. We do not suppose that either is efficient to find.

## Wiring before the sequence

Take a bipartite graph on $`n=2l`$ vertices, $l$ on each shore, with $`f=O(n)`$ edges. Require a matching of size $`\Omega(n)`$ across **every** cut with $l$ vertices on each side. The shores are fixed in advance. The cut can split them in any way. The following two choices suffice.

* For existence take the union of 32 independent uniform bijections between the shores. For fixed sets of size at least $`l/4`$ on the two shores, one bijection misses their product with probability at most $`(1-1/4)^{l/4}\le\exp(-l/16)`$ by sampling without replacement. The union bound over $`4^l`$ pairs of sets is strictly below one. At a balanced cut, one side has at least half the left shore, and the opposite side at least half the right shore. Greedily remove the ends of a joining edge until one of these sets has size below $`l/4`$. This gives the required matching without a spectral assumption.
* For explicit polynomial-time printing use $`l=t^2`$ and two copies of the square torus modulo $t$. Between copies use the eight moves in [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65) and eight identity moves. The former are the two shears adding twice the other coordinate, the shifted versions adding one more, and their inverses. Keep multiplicities. If $M$ is the eight-move adjacency matrix, $`P=(I+M/8)/2`$ has norm at most $`\theta=(1+5\sqrt2/8)/2\lt1`$ off constants by the cited spectral upper bound and $`M\ge-8I`$ in quadratic form order. For left and right subsets $A,B$ of size at least $`l/2`$, subtract the means from their indicators. Each remainder has norm at most $`\sqrt{l}/2`$, so $`\mathbf1_A^\top P\mathbf1_B\ge l(1-\theta)/4`$. The count of edges with multiplicity is sixteen times this. Removing a matched pair loses at most 32 edges, giving a matching of size at least $`l(1-\theta)/8`$.

In either construction one may add a star from a left vertex to the entire right shore, afterwards using the original matching. This forces a linear number of occurrences of one $`X_Q`$ bit in the forward change while keeping $`m=11+2n+3f=\Theta(n)`$. Omitting the star gives bounded occurrences and the same conclusion. Unused copied padding above the data fields can fill intervening lengths. It is set to zero on the test words and kept fixed by every map. For example take the largest square size that fits the explicit construction, so the padding is $`O(\sqrt m)`$.

## Cutting even a sequence with repeated names

The physical slots for $x,z$ are distinct and all other positions are fixed on the indicated examples. In particular the observations are actual simultaneous labels. Append ignored reads of any unused positions so each has a first read. This changes neither width nor the set of reread positions.

Cut after the first visits to exactly half the $x$ positions. Place each physical name on the side of its first visit. Choose a crossing matching as above on the $x$ names. For each matched edge $e$, mark the endpoint whose first visit is on the opposite side from the first visit to $`z_e`$. There is exactly one. Keep the more frequent shore of the marked endpoints, retaining $`k=\Omega(n)`$ edges. Only their $k$ marked positions vary. All other $x$ bits are fixed to zero except for a possible common right-shore value specified below.

On each of $`2^k`$ assignments take $`z=\delta x`$ and the corresponding physical word. This gives genuine inputs, all with the same verdict, which can be negative in the conditional-arrow cases. Record

1. the state at the cut, and
2. the values of the $D$ distinct repeated physical positions.

Suppose two assignments $a,b$ have the same record. Splice the two physical words by taking the front names from $a$ and the rest from $b$, or vice versa. Every front read is then from the front input. Every later read is as on the back input, since any earlier name read again was recorded and has equal values. Equality of states therefore gives the old verdict in both splices. The argument works with arbitrary transitions per step and unrestricted numbers of reads at the repeated names.

If $`a\ne b`$, choose a retained edge whose marked bit differs. Its other endpoint is fixed. The mixed edge bit comes from the opposite input to its marked endpoint, so both splices violate that edge's check. No induced matching is needed. For conditional arrows and moving mates this already forces the opposite verdict on a genuine word. The decoded indices are still equal and every physical mixture of the variables has its true fixed suffix.

## Producing a truthful crossing in the required direction

For a band test put $`A'=z\oplus L(x)`$ and $`B'=R(x)`$ in the spliced word. These are the horizontal and vertical $T$ fields. The violating edge implies $`A'\ne B'`$. No other part of the indices differs. Use the [order prescribed for that row](realize.md#four-tests-by-crossing-the-diagonal).

* If the marked bits vary on the left, fix **all** right-shore bits to zero for $`i\gt j`$ and one for $`i\lt j`$. In either splice $`B'`$ is the appropriate extreme. Thus both splices have the required order.
* If the marked bits vary on the right, all left-shore bits are zero. Then $`A'=z`$. On each of the original consistent inputs the two fields are equal. For each position the two opposite splices simply distribute the original two bits between them, separately for the horizontal and vertical fields. In ordinary binary place values this gives

```math
A'_{ab}+A'_{ba}=B'_{ab}+B'_{ba}.
```

The two differences are nonzero, hence opposite in sign. Use the splice in the prescribed order. Only this one must have the correct supplied observations. The scan is free on a corrupted suffix at the other order.

Thus two different assignments cannot give the same record. Counting forces

```math
2^k\le w\,2^D,\qquad D+\log_2 w\ge k=\Omega(m).
```

The width includes the final decision, or one can add a final bit. The same reasoning works for a fixed metadata suffix, since the involution leaves it alone. [Cut.lean](Cut.lean) proves the matching-edge mismatch under the stated opposite-side hypothesis, the sign calculation from mixed weighted fields, and the replay and record bound given one distinguishing splice per unequal pair. Choosing the matching and proving the legal opposite verdict use the hand argument and finite pattern checks.

## A three-input version with every order of mixing legal

For a simpler variant keep the graph and all other changes, leave $`X_T`$ alone, and set $`Y_T^*=Y_T\oplus\delta X_Q`$. This is again an involution, now with row size at most three. In the band tests fix $`X_T`$ to all ones for $`i\gt j`$ and all zeros for $`i\lt j`$, and set $`Y_T^*=X_T\oplus z`$. The only varying positions are $x$ and a fixed bitwise translate of $z$. Every inconsistent pair has the desired order. This yields a complete set of legal inputs for arbitrary physical mixtures in those positions as well. The two-input proof needs the one-sided replay because the wrong order can expose different labels.
