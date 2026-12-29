# A two-input test that removes the empty location loops

**Claim.** The printed construction of [bit-blind-padding, two.md](../bit-blind-padding/two.md) at `098bfedf2764c27977cc3dcb255f67dc614680d4` can be made an exact subdivision on its input diagram, up to isolates and the new edge leading into its initial word. There is no blank loop of either colour. This applies to the **slot step** of that construction. The separate four-cycles used in its earlier diagram will not be used here.

## Interface and the old edges

Take words $X$ with a designated primary colour $c$, an origin $`O=0`$ and a parameter $t$ describing the instance. There are local failure tests and partial inverse moves $`f,g`$ with enable bits $`D^+,D^-`$. On legal inputs each enabled move reaches a legal input with its inverse enabled. The origin is a blue source with blue next word and no backward move. The bounded fan-in circuit for individual tests, flags, both moves and colour differences has depth $D$. Disabled outputs may be zero. Require a phase bit or test $p$ that is zero at $O$ and one on other legal words. Every read of $`t_i`$ goes through $`p\land t_i`$ and all behaviour required at the origin is independent of $t$. This gives the zero-preserving shift of the cited construction.

Here is the part of the proof needed to specify the interface precisely. Write $`W(X)`$ for all wires XOR their values at $O$ and $`W_j`$ for levels through $j$, with level zero the primaries and level $`-1`$ empty. Each shifted gate therefore sends all-zero data to zero, even with the external parameter present. The following are the ordinary locations in cyclic order, with one activity bit per location.

```math
C,\ L_{-1},L_0,\ldots,L_D,\ M_D,\ldots,M_0,M_{-1}.
```

There are $`T=2D+5`$ such locations. There is a separate initial location $U$. The intended edges are $`U\to C(O)`$ and, for each enabled $`X\to Y`$,

```math
 C(X)\to L_{-1}(X)\to\cdots\to L_D(X)
 \to M_D(Y)\to\cdots\to M_{-1}(Y)\to C(Y).
```

This is $T$ edges per ordinary move. Location $C$ carries $`W(X)`$ and an origin marker. Each $`L_j`$ carries $`W(X),W_j(Y)`$, and each $`M_j`$ carries $`W_j(X),W(Y)`$. Location $U$ has no local data. Keep all the two-input updates and tests in [the cited rules](../bit-blind-padding/two.md#locations-and-updates), working before the source flip. In particular keep the following requirements.

1. A private triple for each forbidden event $e$ is updated in both proposals by $`(y,u,v)\mapsto(e,y\land\neg v,u)`$. On a mutual pair the middle bit on the first side would have to satisfy $`u=e\land\neg u`$. Applying this on both sides forces both events false and both triples zero. Thus both ends pass the checks for at most one activity, zero inactive data and the conditions on designated full registers. There is no test that one end can escape by proposing a good word at the other end.
2. The successor clears activity at $U$ and sends $U$ or $`M_{-1}`$ to $C$, marking only the former. The predecessor sends a marked $C$ to $U$ and the other enabled arrivals to $`M_{-1}`$. It fixes $U$. The other activities shift along the list, with launches at $C$ gated by their actual flags. The marker in the predecessor output at $C$ is activity at $`L_{-1}`$ AND the complement of its $p$. The two reset bits vanish. A successor load row on those bits writes each true parameter once. The predecessor copies it unless the marker is set, when it writes zero. These rules allow only the indicated location pairs and the pair with neither side active. A disabled launch cannot be recovered from an empty neighbour.
3. Across each ordinary adjacency the corresponding full primaries agree, with both sides copied in opposite directions at the middle. Every nonprimary wire is recomputed from its parents in the other word. Cutoffs differ by at most one, so induction on level forces the full traces at both ends. The other primaries, where present, are regenerated from the sending full trace by the corresponding enabled move with an activity mask. Thus $`Y=f(X)`$ and $`X=g(Y)`$ at the middle, and the same induction forces every partial register. All designated full words pass their individual tests. This also excludes stale traces on the first nonempty layer.
4. Keep the first bit equal to the full input colour on every interior location. The binary tests use its complement field sent from the neighbour. The predecessor launch from $C$ writes this field using $`D^-(C)\land\neg c_C`$, so in particular the return to $U$ leaves no nonzero complement. The global colour XOR changes only at the middle by the stored difference, forcing the colour at each incident $C$ as well. Source initialization is blue. Thus one changing move contributes one crossing between private vertices. No two such crossings share a vertex.

These implications and their converse are unchanged by adding fields that are never read in the original rules. In particular the old proof leaves **two empty loops** because it tests at most one location. At empty activity all local coordinates vanish and the true parameter with either colour can remain fixed. Merely keeping the endpoint list would miss the loops.

## Transport a check for nonempty activity

Number the ordinary locations modulo $T$ from zero. For this check only, give $U$ the same position $`T-1`$ as $`M_{-1}`$. Let $`x_i`$ be the indicator of position $i$, so $`x_{T-1}=a_{M_{-1}}\lor a_U`$ and every other $`x_i`$ is one activity bit. On every allowed location pair, including an empty pair, the head position vector is the forward cyclic shift of the tail vector.

Add $`T^2`$ coordinates $`b_{r,i}`$, for $`0\le r,i\lt T`$. Their intended values are

```math
b_{r,i}=\bigvee_{\ell=0}^{r} x_{i+\ell}.
```

Use the following simultaneous successor updates. The expression $`x_{i-1}`$ in the first rule is implemented directly, on at most two activities.

```math
(S'b)_{0,i}=x_{i-1},\qquad
(S'b)_{r+1,i}=b_{0,i-1}\lor b_{r,i}.
```

Use these predecessor updates, each with two arguments and a fixed constant determined by the indices.

```math
(P'b)_{r,i}=
\begin{cases}
 b_{r,i+1} & a_U=0,\\[0pt]
 [i+r\ge T-1] & a_U=1 .
\end{cases}
```

In the comparison use the representatives $`0,\ldots,T-1`$. The second case gives the array at $U$ for its own backward proposal. No forward step targets $U$, so on a mutual edge only the first case is used. Add a single private triple for the forbidden event $`\neg b_{T-1,0}`$. Its bit is tested at both ends as in item 1.

**Uniqueness on each incidence.** At level zero the successor forces the head array from the tail activities. The predecessor then forces the tail array from that same level at the head. For level $`r+1`$ the successor uses only already forced levels at the tail, then the predecessor fixes the new tail level. By induction every bit on both words is determined. Substituting the shifted position vector gives exactly the indicated intervals. In particular the top bit on both words is true precisely when there is an active position. This is why the same-level predecessor copy creates no circular freedom. Both empty loops fail the new test. Each intended word on any incident edge has a unique extension depending only on its own position, so two incidences at an internal word meet at the same extended vertex.

The intended $U$ passes every check and the exceptional predecessor rule fixes its array. Conjugate both maps by the fixed mask of its activity and its indicated interval bits. This puts the distinguished source at zero and preserves the physical first bit. It does not alter the load rows on the two reset bits. There are $`T^2+3`$ new positions and every new rule has at most two arguments. The new positions are constant in number when $D$ is bounded. No old input position is copied again.

Thus each old edge becomes its displayed path, even for a loop, and the initial edge enters $`C(O)`$. When $O$ starts an existing path the new source can represent $O$ and the additional edge is part of the subdivision of its first edge. Each old isolate has a distinct intended $C$ encoding with no incidence. All unused words are isolated, since every possible mutual incidence was just classified.

## Verification and relation to prior work

[Occupancy.lean](Occupancy.lean) proves the interval recurrence in both directions on any index type with inverse shifts, and proves the top test equivalent to nonemptiness assuming the interval visits all positions. For the cyclic list this follows by taking the forward residue of the difference, at most $`T-1`$. Lean 4.19.0 reports `propext` and `Quot.sound` for `hit`, `exact` and `pass_iff`. The classification of locations, exceptional source proposal, wiring and integration with the old registers are hand proofs.

[occupancy.py](occupancy.py) adapts [the earlier printed checks](../bit-blind-padding/slots.py) at the same pin. It serializes and reparses all records with the new interval rules, top test and source mask. It tries all field assignments left free by the guard, location and recurrence proofs, including the pair with no activity, then checks both complete proposals. The intended arrays are computed separately from cyclic distance. It includes an invalid label advertising both ports. This checks small interfaces conditional on the proved reductions of the enumeration. The full auxiliary cube is handled by the proof.

| Primary bits | Parameter | Width | Free assignments before colours | Edges before | Edges after | Crossings after |
|---|---|---|---|---|---|---|
| 2 | 0 | 4357 | 2505 | 16 | 14 | 0 |
| 2 | 1 | 4357 | 2505 | 29 | 27 | 1 |
| 3 | 0 | 16563 | 54545 | 105 | 103 | 2 |
| 3 | 1 | 16563 | 54545 | 71 | 69 | 2 |

```sh
dir=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-no-detours
python3 -B "$dir/occupancy.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Occupancy.lean")
```

The triple and shifted registers use the approach of [Lee, version 1.0.0, Lemmas 3.1–3.4](https://zenodo.org/records/25293698/files/Main.pdf#page=9). Compare the blank loop in the [agreement review](../bit-check-two/review.md) at `aa590aa95730184a9e502180db0488ef9d6131aa`. That review applies to the earlier endpoint correspondence. Neither its verdict nor any claim of priority applies to the extra occupancy check here.
