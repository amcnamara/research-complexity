# A uniform bound on the cost of signed lookups

**CHECK · confirmed for the stated query model.** The [pinned construction](https://github.com/amcnamara/research-complexity/blob/52d3832efddadcbab801a26b948cb0cea38712a3/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-address/proof.md) gives $`T(u)=O(u^2/\log u)`$ for **every sufficiently large integer** $u$. For example, with $`L=\lfloor\log_2 u\rfloor\gt 2^{20}`$, the bounds below give at most $`2^{20}u^2/L`$ common readings and at most $`u^3`$ stored scalars. The threshold is only sufficient.

For each size, fix the real linear measurements before either the query or the matrix is known. Each $`a\in\{0,\ldots,u^4-1\}^u`$ determines a single list and real decoder for the whole vector $`W^\top a`$, exact on every real $W$. No randomness, entry access, or information from previous probes is needed at query time. Precision, preprocessing and query computation are uncharged.

**Review limits.** I froze the adverse test and prior exposure before opening this handback. I previously reviewed both geometric transfers and the one-stage query bound in this sprint. I knew the digit and binary extraction methods, the previous loss, related literature and filenames suggesting address work. I had not seen this parent proof. This review independently tests the new quantifiers with substantial exposure to the earlier methods. I verified the SHA-256 of all five files in the default pin at `52d3832efddadcbab801a26b948cb0cea38712a3`, including the [result](https://github.com/amcnamara/research-complexity/blob/52d3832efddadcbab801a26b948cb0cea38712a3/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/results/slq-address.json).

## Can independent slices force a larger table?

Consider a full tile of $`gR_*`$ rows and $`J_*`$ columns. Let $`D_l,v_l,h_l`$ denote the fixed matrix, fixed decoder and query address for a final path. The construction has $`h_l(0)=0`$. The identities on unit queries and unit outputs express every matrix unit as a combination of the $`D_l`$ whose address varies already on zero and a unit vector. Thus at least $`R_*J_*`$ such paths have nonzero matrices, where $`R_*,J_*`$ are the composed row and column counts.

Fix one such path and a witnessing unit vector. On each of $g$ disjoint slices choose either it or zero. The resulting $`2^g-1`$ nonzero measurements for this path have distinct supports, so even identifying scalar multiples cannot merge them. A growing alphabet per slice could indeed be costly. The crucial check is that **only final addresses are stored**. Even allowing every signed integer of magnitude below $`2^f`$ independently on each slice, with $f$ the terminal magnitude bit length, the number of labels per path is

```math
 (2^{f+1}-1)^g \le 2^{(f+1)g}\le 2^L\le u,
 \qquad g=\lfloor L/(f+1)\rfloor.
```

This charges zeros, duplicates and unreachable labels too. All intermediate address calculations use $a$ alone. The disjoint-slice test limits an explicit per-path table schedule, with no implication for unrestricted dictionaries.

## Why all carries and outputs survive

I checked the single-stage formula (4)–(5) by tracing coefficients. Use $`t\ge 2^{16}`$, $`d=\lceil\log_2(2t)\rceil`$, $`m=\lfloor t/64\rfloor`$, $`M=m+2d`$ and

```math
 R=2^m-(2M+2),\qquad J=2^m\binom Mm,\qquad
 N=\sum_{r=m}^M 4^r\binom Mr.
```

* In the local expansion with the parent's entry names, the trace terms are $`afj,bhj,cij,agl,dhk,eik`$. The six excess terms in the order printed there have imbalances $`2,1,1,1,1,2`$. The two fixed weights give total imbalance zero, so every surviving coefficient comes from a trace term in every coordinate. Product five fixes an inner symbol, allowing at most $`2d`$ occurrences. The count includes retained paths that vanish later.
* For each inner word, the two supports have sizes $`2^m`$ and $`\binom{2d}{d}\ge 2^d\ge 2t`$. Choose the vectors $`p_i,q_k`$ independently and uniformly from the binary vectors of lengths $R$ and $t$, respectively, using the same vectors on every support. The union bound over nonzero binary functionals and supports is at most $`J(2^{-2M-2}+2^{-t})\lt 1`$ since $`J\le 2^{2M}`$ and $`32M\le t`$. Fix a successful family once. Odd minors are invertible over the reals.
* The inverses multiply the matrix and output-test factors only. Write $X$ for all signed magnitude bits, $`b_h=2^h`$ for $`0\le h\lt t`$. At column $j$ the trace contribution is $`(z_j b)^\top X U_{:j}=z_j a^\top U_{:j}`$. Each entry $`q_k^\top Xp_i`$ on the address side is integral and has magnitude at most $tR$. A product of local third forms uses at most $`2^M`$ signed entries. Hence the full address has magnitude at most $`tR2^M\lt 2^{\lfloor t/2\rfloor}`$. This covers either sign and all carries, even with fractional inverse entries elsewhere.

On units, contraction gives $`\sum_l h_l(a)D_l(i,j)v_l(e)=a_i\delta_{je}`$. For a further stage, keep the outer path $l$ fixed and feed that stage the entire signed vector $`c_l(r)=h_l(a_{:r})`$. Its contraction on the inner unit gives $`c_l(r)\delta_{se'}`$ for inner output $`e'`$. The outer contraction now gives $`a_{ir}\delta_{je}\delta_{se'}`$. This argument never distributes a digit map over addition. Matrix factors and decoder factors multiply separately. Induction from the identity stage works down to the first magnitude length below $`2^{16}`$, starting at $`t_0=\lceil\log_2(u^4)\rceil`$.

A tile consists of $g$ row slices $`U_r`$ with query slices $`a^{(r)}`$. Store $`\sum_r y_r\langle D_l,U_r\rangle`$ for every label $y$. Take the single label $`y_r=h_l(a^{(r)})`$ for each tile and path. Multiplying by $`v_l(e)`$ and summing over paths gives the correct local output on every matrix unit, hence on every input. The same labels work for all $e$. Sum along row tiles, zero-pad both edges and discard extra outputs.

## An integer bound uniform in the depth

Let $`N_*`$ be the product of the stage path counts. At an active length $`2^k\le t\lt 2^{k+1}`$, $`k\ge16`$, put $`Z=2M+2`$. Then $`d\le k+2`$, $`2^k\le64m`$ and $`2052(k+3)\le2^k`$ by induction from $`k=16`$. These imply $`Z\le2^k`$ and $`2k\le m`$, whence $`2^k Z\le2^m`$.

The first summand in $N$ is $`2^m J`$. Each subsequent summand times $`m+1`$ is at most $`8d`$ times its predecessor, by the adjacent binomial coefficient identity. Summing gives $`(m+1)(N-2^mJ)\le 8dN`$. Thus

```math
 \begin{aligned}
 2^k(N-RJ)
 &=2^k(N-2^mJ)+2^k ZJ\\[0pt]
 &\le 512(k+2)N+N
 \le 513(k+2)N .
 \end{aligned}
```

Define $`B_k=\tfrac12+1026(k+3)/2^k`$. Then $`B_{16}\le1`$ and $`B_k-B_{k+1}=513(k+2)/2^k`$. If the cumulative ratio of entries to paths from the smaller lengths is at least $`B_k`$, appending this stage leaves at least

```math
 B_k\frac{RJ}{N}\ge B_k\left(1-\frac{513(k+2)}{2^k}\right)
 \ge B_{k+1}.
```

Floor halving takes each active bin to the immediately preceding bin, including at its left endpoint. Starting with ratio one on the empty product proves $`N_*\le2R_*J_*`$ for arbitrary depth. Reserving half of the row support at every stage would already cost a factor of at least two at each stage.

The per-stage bounds $`R\le 2^{t/64}`$ and $`J\le 2^{t/16}`$ give $`R_*\le 2^{\lfloor t_0/32\rfloor}`$ and $`J_*\le 2^{\lfloor t_0/8\rfloor}`$ by the same recursion. For $`L\gt 2^{20}`$, we have $`t_0\le4(L+1)`$ and $`L/2^{17}\le g\le L\le 2^{\lfloor L/2\rfloor}`$ because $`f+1\le2^{16}`$. In particular $`gR_*\le u`$ and $`J_*\le u`$. Rounding each tile count up costs at most a factor of two, giving

```math
 s=\left\lceil\frac u{gR_*}\right\rceil
   \left\lceil\frac u{J_*}\right\rceil N_*
 \le \frac{8u^2}{g}\le\frac{2^{20}u^2}{L}\lt u^2.
```

Thus $`su\lt u^3`$ covers the entire table, while only $s$ slots are read. At any smaller size the paid coordinate fallback suffices. A zero query needs no special exception.

## What was checked

* [Budget.lean](Budget.lean) proves the binomial tail and one-stage loss, signed magnitude allowance, uniform product and tile bounds, reading rate and storage cap. `Run` encodes the floor recursion with the sufficient upper constraint $`2^d\le4t`$. The construction chooses the least $d$ with $`2^d\ge2t`$, meeting both constraints. `cap` assumes this count recursion, the two floor inequalities for $g$ and the upper rounding inequalities for the tile counts. Stage existence, the choice of parameters meeting these hypotheses and assembly with the decoder are hand deductions.
* I replayed the parent's `Address.lean` and `test_address.py` from the pin. `nest` and `bundle` give the composition and query-only decoder under their stage and embedding hypotheses. For these and the four printed local Lean checks, Lean 4.19.0 reported only `propext`, `Classical.choice` and `Quot.sound`. The full theorem still requires the hand arguments.
* [stress.py](stress.py) uses two different toy stages with $`(m,d,t)=(1,1,2),(1,2,5)`$. The second includes a basis with absolute determinant three. The test multiplies the decoder by three to clear denominators and leaves the addresses integral. It verifies all $`4\cdot60\cdot60`$ coefficients for each of the $`4^4`$ inputs. At one path two independent slices give 49 labels, with 26 classes including zero after scalar identification. These are algebra tests outside the asymptotic schedule.
* **Negative controls.** With zero-based indices $`(i,j,e)`$ and the same scaled decoder, replacing every intermediate value by its magnitude gives $6$ instead of zero at $`(1,0,30)`$ on $`(0,0,0,1)`$. Preserving the sign but dropping all except the low two bits gives $`-24`$ instead of zero at $`(1,10,40)`$ on $`(0,0,0,3)`$. The actual signed scheme passes both.
* **Size changes.** For $`k\in\{16,17,18,19,20,22\}`$, exact integer counts check both sides of the depth change just after $`\lfloor 2^{(2^k-1)/4}\rfloor`$ and the digit change just after $`2^{2^{k-2}}`$. At $`k=19`$ the depth change takes $g$ from 1 to 3 and $`\lfloor 10000s_{\mathrm{paid}}/u^2\rfloor`$ from 10000 to 4374, including fallback. At $`u=2^{1048577}+1`$ the latter count is 431. This checks counts without materializing the dictionaries.

Replay from the repository root with the local Mathlib build.

```sh
set -o pipefail
H=52d3832efddadcbab801a26b948cb0cea38712a3
R=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31
F=$R/tickets/slq-address
D=$R/tickets/slq-check-address
python3 -B "$D/stress.py"
git show "$H:$F/test_address.py" | python3 -B -
node graph/github_math.cjs "$D/review.md"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Budget.lean"
  git -C .. show "$H:$F/Address.lean" |
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
)
```

## Credits and decision

The [one-stage construction by CONSTRUCT](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/rectangular.md) credits the parallel [TENSOR batching](https://github.com/amcnamara/research-complexity/blob/e45cfb1a888ab3eb8c60c6a2328d052900ef5d57/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md) and [supervisor's fixed counts](https://github.com/amcnamara/research-complexity/blob/6ae900fadaeeff9eb475295df56eeabbefd17285/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-rectangular.md). The table has a sign-only precursor in [RECURSE after (19)](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md). The reviewed parent removes the earlier $`\log\log u`$ factor by re-encoding signed addresses and retaining almost the full row dimension at each stage.

[Schönhage's partial product](https://doi.org/10.1137/0210032) appears in [Coppersmith, first proof, pp. 467–469](https://theory.stanford.edu/~virgi/cs367/papers/copper-rect1.pdf). [Lee v2, Lemmas 5.1–5.2 and (7), pp. 7–9](https://arxiv.org/pdf/2612.07975v2#page=7) directly supplies the fixed weights, pruning and binary extraction with $`(I,K,w)=(R,t,d)`$ before symmetrization. His final parameter selection halves the first support. [Hexagon 2612.03138v1, Theorems 1 and 3](https://hexagonmath.org/pdf/2612.03138v1) gives integral formulas and circuit bounds for thin products. A constant-factor rank guarantee alone leaves both the size of the address coefficients and the accumulated loss unresolved. [Clifford, Grønlund and Larsen, Theorem 3](https://arxiv.org/pdf/1504.01836v1#page=8) charge finite-bit cells over finite fields. [Alman, Nogler and Vassilevska Williams v1, abstract](https://arxiv.org/abs/2612.46974v1) preprocess both factors and request one product entry. Neither model coincides with receiving a whole query vector after real linear storage.

Priority remains open. I checked the program and historical indexes, semantic searches on rectangular products and matrix-vector data structures, public primary texts and local reference and citation records on 31 December 2026. The historical index reported that it was out of date. The local snapshots included S2AG CS v2 from 10 November, Crossref links from July and arXiv 316 with updates through 29 December. The searches included the published Coppersmith and Schönhage DOIs and both arXiv and FOCS records for Clifford and coauthors. Lee lacked a resolved S2AG identifier and the 29 December data-structure preprint was absent from the local citation lookup. I found no direct prior implication in these checks.

The [signed obligation](../../../../../../OBLIGATIONS.md) still needs a lower bound that accounts for reuse. This upper bound is compatible with $`\Omega(u^2/\log u)`$. A useful next test for that lower bound would allow sharing and query-dependent omission of whole paths, which the disjoint-slice argument does not address. The separate geometric transfer can put at most $`O(n^3/\log^2 n)`$ on its right-hand side via $`bT(u)`$. There is no resulting upper bound on circuits or lifts, or class consequence.
