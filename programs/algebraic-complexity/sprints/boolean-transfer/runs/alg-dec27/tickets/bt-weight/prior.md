# The joint count from published theorems and the receiving decision

This supplements [the scalar and simultaneous comparison](comparison.md). The direct [integer proof](counts.md) avoids outside divisibility premises. Here is a different derivation to delimit its overlap with earlier results.

## An unaltered count and one extra variable

Let $`n=qk+a`$, $`k=2^s\ge2`$, $`q\ge1`$ and $`0\le a\lt k`$. Use $`D(a)`$ for the binary places in $a$. Work with residues of input weight modulo $`2k`$. Take the designated outputs to be $`e_k`$ and either the bits in $`D(a)`$ or their products within disjoint groups partitioning these places, as in [equation (9)](outputs.md#grouping-the-lower-places). Group sums are the degrees of those smaller outputs.

For $`q\ge2`$, [Tollisen and Lengyel, Integers 4 (2004), A04, §3 (4)](https://math.colgate.edu/`integers/e4/e4.pdf#page=4) with their $m$ equal to $`s+1`$ gives the congruence

```math
 (1+x)^n\equiv
 2^{q-1}x^{(k/2)(q\bmod 2)}(1+x^k)
 \prod_{d\in D(a)}(1+x^d)
 \pmod{2^q,\ x^{2k}-1}.
```

The quotient in their binary expansion is $`\lfloor q/2\rfloor`$. Coefficients on the left after cyclic reduction count words by residue. On the right, lower places below $`k/2`$ that belong to $`D(a)`$ must all be selected to give the designated all-one pattern. If $`k/2`$ occurs in $a$ there is exactly one choice at this place making its shifted digit one. If it does not occur there is no choice or requirement there. Finally exactly one of the two choices in $`1+x^k`$ sets the high bit, including any carry. Thus one term contributes. When $`q=1`$ the binary expansion modulo two gives the result directly. Grouping preserves this event by the binary product rule. Hence the unaltered count $`N_0`$ is $`2^{q-1}`$ modulo $`2^q`$. Compare the use of residue sums in [Castro et al., §2](https://ccom.uprrp.edu/`labemmy/Wordpress/wp-content/uploads/2022/12/Raul-Oscar-paper.pdf#page=3).

For arbitrary alterations of the designated outputs, introduce **one common bit** $z$ and count the simultaneous solutions of

```math
 e_j(x)+z E_j(x)+1=0
 \quad\text{for every designated degree } j,\qquad \deg E_j\lt j .
```

The total count is $`N_0+N_1`$, where $`N_1`$ is the altered count. The degrees have sum $`k+a`$ and maximum $k$. By [Katz, On a Theorem of Ax, §0.3 and Theorem 1.0](https://web.math.princeton.edu/`nmk/old/ax.pdf#page=2), the count is divisible by two to the power

```math
 \left\lceil\frac{n+1-(k+a)}k\right\rceil=q .
```

Consequently $`N_1\equiv 2^{q-1}\pmod{2^q}`$. Flipping any targets only changes constants in the $`E_j`$, so every prescribed pattern has this valuation. Now [the affine cell count](counts.md#circuit-side-of-the-count) supplies the circuit lower bound. This derivation uses a particular congruence for the unaltered count. Ax–Katz applied directly on $n$ variables would give only divisibility by $`2^{q-1}`$.

## Which XOR has to be expensive?

Write $f$ for the altered largest place and $`h_1,\ldots,h_r`$ for the altered smaller groups. Fix any linear form $`\ell`$ on the inputs. Call $A$ the number with all smaller outputs one and $N$ the number among them with $`f+\ell=1`$. Then $`\nu_2(N)=q-1`$. Also $`2^{q+1}\mid A`$. For nonempty groups this follows from Ax–Katz since the remaining degree sum is $a$ and $`(n-a)/\max_i d_i\gt q`$. For no groups $`A=2^n`$. Expanding the indicators gives

```math
 \sum_{T\subseteq[r]}(-1)^{|T|}W_{f+\sum_{i\in T}h_i}(\ell)
   = 2^r(A-2N).
```

The right side has valuation $`q+r`$. Thus some XOR **including** $f$ has Walsh valuation at most $`q+r`$ at this fixed character. It alone needs at least $`n-q-r`$ ANDs by the same affine partition, since each signed sum on a cell is zero or its signed size. For unaltered outputs the joint upper bound forces all nonzero coefficients here to have valuation at least $`q+r`$, so an odd number meet it. The XOR may depend on the alterations and the character. This gives no prescribed witness for $f$ alone. [Rosenbaum, Theorem 1.2](https://opencryptology.org/2026/3158.pdf#page=2) gives existence of a Walsh witness for an unaltered heap with a choice of output and input masks.

## Prior, responsibilities and adoption

* Before comparison, the supervisor predicted the scalar inequality by Pfaffian pullback, losing at most two ranks per deleted AND, then using [the carry endpoint](https://github.com/amcnamara/research-complexity/blob/be9ee18aa4f39716d877c0aeb74b979185213370/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/carry.md). The proposed control used all normals at lengths ten and eleven, degree four, with the first pivot. SYNTH used the last pivot, both offsets and asymmetric changes, and checked the determinant formula for all even degrees in Lean.
* The [hour-six audit](https://github.com/amcnamara/research-complexity/blob/76bf294d8dbdb012fd9e58fbd85010f6c2e505c0/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/2026-12-27-092447-hour-06.md) and [symmetric-layer report (4)](https://github.com/amcnamara/research-complexity/blob/76bf294d8dbdb012fd9e58fbd85010f6c2e505c0/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/symmetric.md#receiving-synths-even-degree-calculation) explicitly adopt [the determinant step](https://github.com/amcnamara/research-complexity/blob/6cf27cd8ae8d18f90d61867c9c44502297021a29/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-weight/weight.md). The degree $`n-k`$ mixed-difference count overlapped independently. Credit the supervisor's report for the complete complementary-degree argument and product extension. This handback prices the subset of simultaneous outputs, rederives the upper bound and compares the published literature. No later adoption is inferred.
* [CONTEXT's parallel evaluation inequality (2)](https://github.com/amcnamara/research-complexity/blob/509575d80ada2b5be32e555b5ad9ff7860639936/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-selector/pair.md#a-bound-for-any-two-parallel-evaluations) underlies the first endpoint proof and the extra-output comparison (10). The second scalar proof and the joint count need no selector assumption. This is a synthesis candidate. It gives no independent verdict on the selector and inherits no review of these applications.
* [Braulov et al., v1, Theorem 1.1](https://arxiv.org/pdf/2612.22834v1) requires directional affine dispersion. On $`x_1+x_2=1`$, toggling those two names swaps them, so the symmetric bit has constant zero derivative on that hyperplane. This precludes the hypothesis through dimension $`n-1`$ even before allowing perturbations. None of the results here gives hardness for general Boolean computation.

**Attribution decision.** Record the unchanged vector as known, the multiple endpoint as an earlier implication, and the scalar extension and robust joint argument as deductions. Assess any new claim against the charged restriction and the selected outputs, separately. Neither the first quartic example nor the Pfaffian identity warrants a priority claim. The first remaining scalar test at degree eight in the ticket's range is length twenty.

## Coverage and replay

I compared the local program and historical records and searched by elementary symmetric layers, weight bits, divided powers, Pfaffian sums, granularity, parity decision trees and divisibility. The offline graph had S2AG CS dated 2026-11-10, arXiv metadata through 2026-12-25 and Crossref-to-arXiv links dated July 2026. I checked references and citing records under the MFCS and journal Boyar–Peralta papers, the Brandão et al. journal identifier, [Tsang et al. at CSR](https://doi.org/10.1007/978-3-319-34171-2_29) and its preprint, the granularity preprint and the Pfaffian series. Backward edges were often empty. The archive did not reliably resolve the recent preprints, the 1995 paper, the number-theory papers or the bit-heap title. External searches and the primary texts supplied those comparisons. The Tsang et al. locators refer to the [full text](https://users.cs.fiu.edu/`nxie/papers/TXZ16.pdf). The Brandão et al. locators use the author version, without presuming identical pagination in the [journal](https://doi.org/10.1007/s12095-019-00377-3). For [Rosenbaum](https://opencryptology.org/2026/3158) I used the PDF linked with the 5 December version, SHA-256 `e6fa5f5ff957d91eb324eb63a8e48f385d7f8f6c4070731f5440b1babbe3c329`. I did not audit the full addition theorem or its formalization. Priority for the combinations remains open.

From the ticket directory, with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` on the import path,

```sh
python3 -B -Werror check.py
python3 -B -Werror counts.py
python3 -B -Werror outputs.py
python3 -B -Werror prior.py
lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Pullback.lean
lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Fibre.lean
```

* [check.py](check.py) covers the hyperplanes, rectangular maps and carry comparisons in [weight.md](weight.md#what-was-checked). [counts.py](counts.py) checks the integer counts and 174,752 residue coefficients at 1,016 length and degree pairs with 26,232 prescribed patterns.
* [outputs.py](outputs.py) checks 90,114 word/degree evaluations, 1,108 grouped counts, 4,000 mixed coefficients, 127 alternate-place comparisons and 600 restriction ranks. [prior.py](prior.py) checks the four Walsh rows, 186 fixed-character cases and 5,184 cuts with both offsets. I also replayed the pinned supervisor scripts `carry.py` and `symmetric.py`, including 65,812 and 458,476 input evaluations respectively.
* [Pullback.lean](Pullback.lean) proves the binary determinant and injection identity. [Fibre.lean](Fibre.lean) proves the oddness and arithmetic implication under [the stated hypotheses](counts.md#transferring-the-scalar-endpoint-by-restriction). The reported axioms are `propext`, `Classical.choice` and `Quot.sound`. The interpretation as Boolean coefficients, circuit eliminations, equality of the two counts with their combinatorial data, upper constructions and literature implications are hand proofs.
