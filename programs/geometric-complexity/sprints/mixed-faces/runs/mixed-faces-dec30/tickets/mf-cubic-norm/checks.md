# Verification of the cubic counterexample

[Proof](proof.md) at `40e73dee793a93a8fa85f95a9e379fd02d7c3821`. [Lean file](Address.lean) at `a09a6663841786af0cadb348237256974bf0dec9`. [Exact arithmetic replay](address.py) included here. Author checks only. Independent review and priority remain open.

The refuted claim asks for typical bounded recovery for **each given lift** after the choice of one section. Section 1 of the proof rules out concentrating the earlier private sign tables as a way of obtaining the counterexample. Sections 2–4 give a different family with no successful label on any test for any fixed cost bound, eventually along $`p=m=k^{2^k}`$. Section 5 allows unused auxiliaries and quantifies how adding inequalities can change the answer.

## Replay from the checkout root

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-cubic-norm
python3 -B "$d/address.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Address.lean")
node graph/github_math.cjs "$d/proof.md" "$d/checks.md"
```

## Finite adverse tests

* Reverse the summation in (3). Send each scalar separately to every column it reaches, including zero-valued scalars when counting possible inputs. For $`k=2,3`$ check every block pattern, address, digit and both copies for the zero mass, all ones and a prescribed fractional vector with denominator 12. At $k=2$ add each of the 16 unit vectors. The 152 and 48 respective copies pass both signs of every bound and the first row test. Outside a slice there is precisely one possible scalar. The two sets of forced columns cover every column.
* **Deleting a copy fails.** Retain only $c=0$ on both orientations, give the first coordinate of either bank the all-zero address and use one active selector with both words zero. With all scalars zero, change the first mixed entry to one and change the corresponding two residual entries to one. At this address the bounds equal $N+1$ in both blocks. All equations still hold. This point has zero loss with either bank prescribed zero, yet a mixture of true winners with these singles has zero mixed matrix. The extra checks in `check_block` verify the two affected bounds and the column obstruction for $c=1$.
* Count each pattern mask with multiplicity $`(k-1)^{N-|\mathrm{mask}|}`$. The measured mean squared Frobenius errors are exactly $`1/4,1/4,3/16`$ at $`k=2,3,4`$, as in (7). Respectively 4 of 16, 0 of 6561 and 17006112 of 4294967296 addresses meet the sufficient good-address threshold. This threshold is asymptotic. The absence of good addresses at $k=3$ prevents using that finite case to certify the upper bound by this test.
* At $k=16$ the mask requiring positive product on four disjoint triples of signs has exactly 4096 patterns and unnormalized second moment $`I_{16}/16`$. At $k=24$ even substituting the smaller $`k^{12}`$ for $m$ in the width and rank **ratios** gives $`b/(pd)\le17`$, $`E_k/d\le1/4`$ and $`4(1-\delta_k-1/k)\ge1`$. This arithmetic check of the margins uses the formula for the counts. The actual lift requires all $`k^N`$ addresses.

## Formal coverage

Lean 4.19.0 checked the file with trust zero and warnings fatal. The nine `#print axioms` reports contain only `propext`, `Classical.choice` and `Quot.sound`.

| Declarations | What is checked |
|---|---|
| `collapse`, `firstForced`, `scalarForced` | A sum over the pattern type has exactly the distinguished term outside the slice. Every paid scalar is determined by the first row, on every preimage satisfying the zero bounds. |
| `rowForced`, `productForced` | Any payload row is forced outside the slice and two distinct copies force it everywhere for the common opposite means. |
| `residualZero`, `residualForced` | The canonical residual meets the zero bounds and every such pair of copies has that residual. |
| `residualInterior`, `residualSlacks` | The signed residual bounds have exactly the specified support for positive mass, payload entries between zero and one and opposite means between zero and the mass. |

The formal model gives the unused scalar at digit $c$ an arbitrary value subject to the same zero rule. One can always extend by zero there. The first row can itself be taken as a payload row with all coefficients one. Deducing the zero rules from concentrated tables, bounding the scalars on the slice, assembling both banks and the guard, verifying the complete faces, counting, all covariance and trace arguments and the enlargement result are hand proofs. The replay does not enumerate the full projected body or optimize the norm numerically.

## Next decision

First check independently that every slack at a one-selector atom has the asserted support under arbitrary preimages. The most sensitive steps are the common first row in (4), the absence of direct mixed bounds, and the count of only $`o(d)`$ exceptional slots **at one label**. The [conditional selection estimate](../mf-check-stability/review.md) at `4f83bc76d208561bae3ea59f1db0a410f50e2e95` is compatible with this obstruction.

For the cubic width question, a distinct test is to seek many available inequalities whose support has a projection of constant measure on **at least one** bank. Order $d$ such inequalities per successful label at the usual densities would suffice by the incidence count of §5, even with unbounded norm. The adverse slots above already have the full opposite projection. A decisive case to test is simultaneous concentration on **both** banks when the same inequality serves several labels. No necessity of this projection count has been shown here.
