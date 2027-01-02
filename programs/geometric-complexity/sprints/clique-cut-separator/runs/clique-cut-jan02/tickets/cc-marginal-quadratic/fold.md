# One shared square per edge suffices

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · author candidate on [the full signed grid](../../../../MODEL.md). At a required binary name one unordered generating measure $q$ must supply the common coordinates by fixed polynomials in its masses of degree at most two. Each private lift sees all decoded pairs, those common coordinates and at most one raw edge. Its remaining variables are private and real. There is no interpretation constraint on other feasible vectors. At a forbidden name **every** vector must fail.

Write $d$ for the number of edges, $`W=dJ`$ for one unsigned field width and $`N=2dW`$. Count physical linear inequalities, including cube bounds when needed, with free affine equations. Let $p$ be the unrestricted price and $`p_2`$ the minimum price under this interface. Then

```math
                  N+1\le p\le p_2\le p+6N\lt 7p .                 \qquad (1)
```

In fact the upper bound uses **only** the $d$ shared coordinates

```math
             z_e=\left(\sum_{A\supseteq e}q_A\right)^2
                 =\sum_{A,B\supseteq e}q_A q_B .                   \qquad (2)
```

These statistics work for **every** generating measure, even when a measure is forced and even at zero. The simulation has a fixed affine system, with no pattern-dependent change of constraints. It gives the same polynomial or quasipolynomial possibilities as the unrestricted price. It does not give either upper bound without paying for an appropriate unrestricted separator.

## The local upper bound

Work on one edge. Its two fields have bits $`p_i,n_i`$ for $`0\le i\lt W`$, low first. The decoded reading is $`x=\sum_i 2^i(p_i-n_i)`$. Use $`H=2^W-1`$. With private real variables impose

```math
 \begin{aligned}
 A_i&\le x,& A_i&\le H p_i,\\[0pt]
 B_i&\ge 0,& B_i&\ge x-H(1-n_i),\\[0pt]
 z_e&=\sum_i 2^i(A_i-B_i).
 \end{aligned}                                                     \qquad (3)
```

At binary inputs $`A_i\le x p_i`$ and $`B_i\ge x n_i`$, by cases on each bit. Consequently $`z_e\le x^2`$. For $`0\le x\le H`$ equality is possible by taking the actual products. There is no subtraction circuit, borrow convention or assumption of a short name. Adding the same large integer on both sides has no effect on the assertion. Only this local block sees the two raw fields of its edge.

## Recovering all the bits privately

One central block sees no raw input. For each edge it starts with $`X_W=x`$, $`Z_W=z_e`$ and $`u_W=0`$. For $`j=W,W-1,\ldots,1`$, put $`C_j=2^j-1`$ and impose

```math
 \begin{aligned}
 |u_j-u_{j-1}|&\le X_j-X_{j-1},\\[0pt]
 |u_j+u_{j-1}-1|&\le C_j-X_j-X_{j-1},\\[0pt]
 Z_{j-1}&=Z_j-C_j(X_j-X_{j-1}).
 \end{aligned}                                                     \qquad (4)
```

End with $`X_0=Z_0=0`$. Each absolute value costs two inequalities. All the $u$ variables are real with **no** bit bounds imposed. The chain alone forces $`x\ge0`$ by monotonicity. For the square it gives the identity

```math
 Z_j-X_j^2=Z_{j-1}-X_{j-1}^2
             +(X_j-X_{j-1})(C_j-X_j-X_{j-1}).                     \qquad (5)
```

Both factors are nonnegative. The initial excess at the bottom is zero. At the top (3) allows only a nonpositive excess. Hence all terms in (5) vanish. Every feasible witness at a binary input has $`z_e=x^2`$.

There are two possible steps. If the first factor vanishes then $`X_{j-1}=X_j`$ and $`u_{j-1}=u_j`$. If the second vanishes then $`X_{j-1}=C_j-X_j`$ and $`u_{j-1}=1-u_j`$. Starting at integer $x$, the states stay integral. The two cases cannot coincide since $`C_j`$ is odd. The unused factor is at least one, so the other absolute-value inequality holds for the indicated bits.

To identify the output, at level $j$ let $R_j$ be the integer given by the remaining $j$ low bits of $x$. The invariant is $`X_j=R_j`$ if $`u_j=0`$ and $`X_j=C_j-R_j`$ if $`u_j=1`$. It holds at the top. The first case of the step occurs exactly when the high bit of $R_j$ equals $`u_j`$. The second reflects and flips when it differs. Thus $`u_{j-1}`$ is that high bit in both cases, with the invariant preserved at the next level. Conversely every integer $`0\le x\le H`$ with $`z_e=x^2`$ has the chain just described, setting $`Z_j=X_j^2`$. This proves necessity and sufficiency. In particular no choice of a fractional private switch can turn a wrong bit into an admissible one.

## One copy of the supplied lift

Take any lifted separator of size $s$, even with unbounded fibers or an affine projection. Keep it entirely in the central block. Equate its input projection to the recovered bits of the positive fields in the original positions, and zero on the negative fields. These are private affine equations. Only the coordinates in (2) cross the boundary of the local blocks.

* Every encoding of a genuine mixture has a canonical name in the required set. Equations (3)–(4) pass at its genuine shared vector and recover exactly this name. Every encoding of zero works the same way.
* A negative entry is impossible by (4). Otherwise the only name seen by the supplied separator represents the original decoded array. Its mass, mode losses, common winner, ties and strict losers have not changed. Any strict negative cut, however small, still excludes all lifts.
* On a nonnegative free point the simulation gives the answer of the supplied lift on the canonical name. It may change an encoding-dependent free answer. The stated promise permits this. There is no assumption of validity on fractional names or preservation of the entire projected polytope.

Count $`4dW`$ inequalities in (3), $`4dW`$ in (4) and $2N$ for the external cube. This adds $6N$ to $s$. The reverse bound in (1) simply forgets the meaning of shared coordinates. In particular all paid switching and all free auxiliary choices of the supplied separator stay inside one private lift.

To see the dimensional lower bound, the zero names span all equal-bit directions within corresponding fields. Modulo those directions the pure masks at masses $`2^i`$ span the clique incidence vectors separately at each digit. These vectors span the edge space. If an edge functional vanishes on every mask, swapping two labels shows that the differences of their incident coefficients sum to zero on every $(r-1)$-subset of the other labels. Exchanging one member makes all these differences equal, whence zero. All coefficients are now equal and the mask sum forces zero. The projected set is full dimensional and bounded. In a lift choose an $N$-dimensional affine slice through a feasible point, within its affine hull, on which the projection is injective. At most $N$ inequalities on this slice would admit a nonzero recession direction, by a common kernel or by solving the square independent system for strictly decreasing slopes. This contradicts bounded projection even if the lift itself is unbounded.

There are $O(N)$ new variables, equations and sparse entries, with integer coefficients of at most $`W+2`$ bits. Keep copies of the decoded variables with defining equations so dense substitution is unnecessary. The fixed statistics (2) are specified by the edge inclusion event on two draws. No table on all pairs of masks is used in the lift. The additional sparse description takes $`O(N(W+\log N))`$ bits and can be written in that many bit operations with sequential digit and index generation once the widths are known. The [width rule](../../../../MODEL.md#the-registered-test) uses polynomial-bit integers. Find the least power of two $U$ with $`U^4\ge 2^{d(d+1)}(8H_0)^{4d}`$ and compute the last ceiling by bit comparison. This is polynomial additional work. The supplied lift's cost, precision and generation requirements are retained in full. Arbitrary real coefficients in it do not imply uniformity.

## Why the earlier obstruction stops

[The affine result](../cc-marginal-selected/edge.md) at `444d1c3faa4b2356e69dde18490cc2284ad648cb` conditions a measure on the presence of the observed edge, then averages genuine rigid inputs. The squares at **other** edges gain a variance term. For example use unit masses on $`\{0,1,2\},\{0,1,3\}`$, observing edge $`\{0,1\}`$. Conditioning and sampling produces pure mass-two inputs. At $`\{0,2\}`$ the square of the desired reading is one, while the average square is two. Blocks need the same vector. The old argument cannot impose the desired quadratic readings this way. The central lower and local upper in (3)–(5) use this exact difference.

In [the selected-order simulation](../cc-marginal-coupling/choice.md#allowing-selected-orders-on-the-full-grid) at `40d790857fd93590e367000b2fee15cab73212bc`, the witness alters the distribution on orderings to supply bits. Here no ordering occurs, no reserve on any mask is needed and the shared statistic is fixed by the decoded array alone. Both simulations pay for the given lift. The selected ten-label construction with unordered **affine** statistics still has its restricted coverage on the earlier examples.

## Checks and attribution

[Fold.lean](Fold.lean) proves the entire real chain readout for lists of arbitrary length, including existence, the converse and the two local upper-bound implications. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. The geometric composition, resource count and dimension bound are manual. [fold.py](fold.py) checks all 87,380 pairs of signed fields through eight bits, 1,530 strict interior steps, both parity laws, 3,720 earlier calibrations and 393,216 cut values at the four fixed-mass centers and their four-bit neighbors. It checks the $t=2$ tie on 1,200 masks, the $`-2^{-b}/8`$ loss through $b=2048$ after folding, and the free $t=5/2$ minimum $1/16$. The inherited exact rational check includes $`b=W-20`$ at $`W=23{,}901{,}150`$. It does not instantiate a full lift at that width. The small boundary examples check the recovery and signs, without assuming a compact solution of the full problem.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-quadratic
python3 -B "$D/fold.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Fold.lean")
```

The consecutive parabola reflection is classical. See [Bogomolov, Fiorini, Maksimenko and Pashkovich, v2, Lemma 1 and proof, pp. 3–4](https://arxiv.org/pdf/1401.8138v2#page=3) and [the published paper](https://doi.org/10.1007/s00454-015-9682-1). Compare the mixed-integer Gray itinerary in [Beach, Hildebrand and Huchette, v2, Theorem 2, p. 13](https://arxiv.org/pdf/2011.08823v2#page=13) and [the publication](https://doi.org/10.1007/s10898-022-01184-6), and [the earlier fold calculation](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/folds.md) at `6f12ab9c2d163d8803aa129869ff216da724333d`. The additional arguments here recover the ordinary bits in continuous variables at zero square excess and use only true degree-two readings shared across private lifts.

I searched the shared index for bit recovery, reflected Gray codes and parabolic lifts, and checked both arXiv and publication identifiers above in the offline graph. Coverage includes S2AG CS v2 dated 10 November 2026, Crossref to arXiv July 2026, selected OpenAlex records and arXiv updates through 29 December. Local reference lists are incomplete, including no S2AG references on the first DOI. The locators are for the named preprints. Priority and independent review are open.
