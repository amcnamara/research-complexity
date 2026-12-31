# Rank inside one winning region after freeing shared wires

**Supervisor result on [signed reuse](../../../../../OBLIGATIONS.md).** For any valid polynomial-size parity graph, fix any winning word. In a slice near one price there are order $`n^2/\log n`$ independent tied comparisons at a common boundary center. For **every** $j$ of them, even after freeing any $`\lfloor j/2\rfloor`$ wires and dropping their upstream work along those paths, the remaining ancestors have binary rank at least order $`j\log^2 n`$ on walls **inside that one winner**. The changes of the free wires can also be quotiented out. The rank for the full family without cuts is at least $`n^2\log_2 n/2-O(n^2\log\log n)`$.

There is a rational version even for the output-free simple apex wall test. This gives a necessary condition on shared predecessors. **Size remains Open.** The leading half in a global count is already present in [scalar-records](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/blocks.md) and [thin-cells](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/thin-cells/groups.md). The issue here is which physical columns must carry independent changes, allowing cuts chosen after the center.

## Models and measurement

Write $`p(x)`$ for the singles and unordered distinct products of an $n$-bit word. Use a shared graph on prices and zero, with $s$ physical additions and binary maxima in total and $g$ maxima. Allow any depth, repeated inputs, sharing and redesign. Let $N$ be the number of price coordinates.

* **Binary.** Use the [original parity requirement](../../../SPRINT.md) at all signed integer prices with exact intermediate values, $`N=n(n+1)/2`$, no bound on the lattice summand. Measure over the binary field. Take the winning word to be zero. To treat another word $a$, use the identity $`p(a\oplus x)=p(a)+T p(x)`$. The map $T$ has integer entries and is an involution since the displayed points span affinely and bit complementation is involutive. Use the corresponding change of price coordinates on the same graph. The constant translation cancels in differences. No input operation is being added.
* **Rational.** Use [SUM's smaller wall test](../tickets/po-sum-centers/sections.md) with one additional apex price. At each generic price where just one word ties the apex above all other words, some physical maximum must have a nonpoint exposed face. Measure over the rationals. Use the apex as the strict winner. This hypothesis requires no output.

Fix integers $`q,b\ge2`$, $`L\ge1`$, $`B=b+1`$, $`m=b+LB`$, with

```math
 q(m+2+\lceil\log_2(m+1)\rceil)\le n,\qquad
 t=\binom q2 m,\qquad r=tb .
```

In a ball around one price fix all fields except the mixed data coordinates defined below. Intersect this slice with the open region of the designated strict winner. Call the resulting convex region $Y$. For every generic crossing of a wall of the common wire fan in $Y$, record one row on the physical maxima. Use their exposed segment lengths in units of a common primitive direction, zero for points. Drop rows whose primitive direction projects to zero on the mixed coordinates in the measuring field. Thus each projected slope change is the entry times the same vector, with the orientation chosen consistently across the walk. Use the [fixed slice](slice.md) convention of excluding accidental wall coincidences. All measurements refer to actual graph slopes.

At a center in the closure of $Y$, use the limiting wire slopes from any one open cell of $Y$ incident to the center. A tied comparison's record is the projected first input slope minus second input slope. Take $j$ of the tied comparisons with independent records. Mark at most $h$ wires anywhere. From both inputs of the chosen comparisons follow **all** predecessors, stopping at a mark even at a starting input. Let $A$ be the union of unmarked maxima so found. A path avoiding the marks can still reach an ancestor behind a mark. Measure

```math
 \rho=\mathrm{rank}[J_H\ J_A]-\mathrm{rank}J_H ,
```

where $J$ is the crossing matrix and $H$ denotes columns for the marked wires. For any wire its column is defined by the same length rule, so inputs have zero columns and additions sum their input columns. No crossing at a different winning word enters this rank.

**Claim.** One fixed slice works for a family of $`(B!)^{tL}`$ centers. Each admits $r$ independent records for every indicated reference cell. For a uniform member, the probability of some cell, some $j$ independent records and some marks with $`\rho\le d`$ is at most

```math
       2^d\binom gj(s+N+2)^h(e/B)^{L(j-h)},\qquad 0\le h\lt j\le r.             \qquad (1)
```

Here $e$ is the base of natural logs. The slice is fixed before choosing the center. The column rank is across the region and counts independent columns.

## Simultaneous faces

Use $q$ groups with $m$ data bits each, selector and payload flags $`s_i,p_i`$, and binary counter $`c_i`$ of the indicated width. Write $`u_i`$ for the data count, $`S=\sum_i s_i`$ and $`P=\sum_i p_i`$. A penalty on words is

```math
 H=(S-P)^2+S(S-1)+P(P-1)+\sum_{i\ge j}s_i p_j+
 \sum_i\big((u_i-s_i-c_i)^2+(1-p_i)c_i\big)+\sum_{\rm spare}x_\ell .
```

Use $-H$ as the common score, with apex zero when present. All terms are quadratic or linear on bits and $H$ is nonnegative. Its zeros are the empty word and the words with a selector in group $i$, one selected bit $a$ there, and arbitrary payload in a later group $j$. The payload counter equals its count. All unused data, counters and flags are zero. These assertions follow by setting the individual nonnegative terms to zero.

The mixed coordinates are the data products between distinct groups. For each of the $t$ rows $`(i,a,j)`$ with $`i\lt j`$, partition the $m$ positions of group $j$ as in [pivot cuts](pivot-cuts.md#prices-with-independently-permuted-blocks). The first $b$ positions are anchors labeled one through $b$. Each of $L$ disjoint further rounds independently permutes these $b$ labels and a blank. A block is the $`D=L+1`$ positions carrying one nonblank label. For label $p$ the cost $w$ of each position is $`(2p-1)D`$, decreased by $`1/D`$ in the first block. A blank costs $`2m+2`$.

Perturb the score by a sufficiently small positive multiple of

```math
 \sum_i c_i^2-S-\sum_{i\lt j,a,h} w_{iajh} x_{ia}x_{jh}+\lambda S .
```

Take $`\lambda=0`$ in the binary model. In the apex test take $`\lambda=2`$ and increase the apex by two times the perturbing scale. The initial strict losses persist. With an active row and payload weight $v$, before the last bonus the score perturbation is $`v^2-1`$ minus the costs of the chosen positions. Taking the cheapest positions minimizes the cost. Between successive complete block sizes $a',d'$ the uncorrected excess over the square is $`(v-a')(d'-v)`$, and the discount is at most one. Blanks cost more than the remaining square increments. Thus the only ties with the designated winner are **all nonempty whole prefixes in every row**. At fixed prefix size all positions are forced. In the apex case the empty word loses strictly.

The projected differences are prefix indicators supported on separate rows. Their span $W$ over either field consists of vectors constant on each block, zero on blanks, independently across the rows. It has dimension $r$. Each tie equation solves for one mixed anchor field after the preceding ones in that row, with unit diagonal. Consequently all centers allow a common small open perturbation of the nonmixed fields. Avoid the finitely many unintended wire equalities by choosing those fields generically and then perturbing free mixed fields separately within each tie space. Indeed after solving the anchors each additional equality is forced, cuts a proper hyperplane of the free fields, or excludes a proper hyperplane of the common fields. Choose the offsets also to avoid accidental coincidences of restricted, distinct wall hyperplanes and any constant zero restriction of a nontrivial slope comparison. Decreasing all mixed prices slightly takes each center into $Y$. Take the ball small enough that initially strict comparisons cannot reverse or tie.

At a center, genericity puts every tied input difference in the real span of the prefix differences. In particular the block equalities and blank zeros hold integrally before reduction. To see that the records span $W$, compare any exposed slope with the reference. Deviations add at sums. At a maximum a change of child adds the recorded difference up to sign, and only a tie can change child locally. For binary records, exposing each target word separately nearby gives the corresponding output slope residue by the [reviewed lattice criterion](../tickets/po-check/review.md). For the rational test refine toward each individual apex contact, penalizing Hamming distance from the required word and adjusting the apex to tie. At a generic such price a maximum exposes a nonzero multiple of that contact direction. Its face lies in the old face for a sufficiently small perturbation. These comparisons establish spanning at the original center. The refinements contribute no rows to $J$.

## Decoding with free marked columns

Fix the $j$ comparison names and the marks, hence the actual set $A$. Start with all marked columns available. Scan maxima in $A$ in topological order and retain a column exactly when it increases rank. This retains $`\rho`$ columns even if some marked wires come **later** in the physical graph.

On open cells of $Y$, record one winning bit at each retained maximum. Resolve identical inputs consistently. On cells with any fixed bit string, each of the $j$ records is a fixed vector plus a fixed linear combination of the marked slopes. To prove this, a visited input has constant slope and sums add expressions. At a retained maximum the bit supplies the input. At a dependent maximum subtract from its slope the column combination of earlier retained and marked slopes. Its projected change vanishes at every crossing, including the omitted rows. The remainder is constant on all cells since a generic polygonal path connects them inside $Y$. This argument uses connectivity of $Y$, without assuming that a bit class is connected. A later marked value is a free variable throughout. No evaluation of a cyclic dependency is necessary.

Consequently the actual linear combination map of the selected records on that class has the form

```math
                    P+ZR ,
```

where $P,R$ are fixed, $R$ maps into at most $h$ coordinates and $Z$ inserts the marked slopes of the particular cell. Independence makes the map injective. Thus $`U=P(\ker R)`$ is fixed, has dimension at least $`j-h`$, and lies in every compatible $W$. This strengthens the [single trace count](pivot-cuts.md#counting-surviving-rows) by charging only independent internal crossing columns, also discounting any changes explained by marked outputs.

In each row classify the $B$ symbols by equality of the anchor coordinate functionals on $U$, the blank having zero functional. If there are $`p_i+1`$ classes in row $i$, then $`\sum_i p_i\ge j-h`$ since these functionals jointly separate $U$. The fraction of compatible permutations in a round is at most $`(B-p_i)!/B!\le(e/B)^{p_i}`$, by the [factorial argument](pivot-cuts.md#counting-surviving-rows). Multiply over rows and independent rounds. There are at most $`2^d`$ strings for any fixed names with rank at most $d$. Taking the union over names and padded lists of marks proves (1). No separate payment for selecting the reference cell is needed.

## Consequences and an adverse test

All logs are base two. With probability at least $`1-n^{-2}`$ simultaneously for all $j,h$ and choices above,

```math
 \rho\ge (j-h)L\log(B/e)-\log\binom gj-h\log(s+N+2)-6\log n .                  \qquad (2)
```

Use the largest integer strictly below the right side when positive in (1) and sum over at most $`n^4`$ parameter pairs. Set $`q=L=\lceil\log n\rceil`$ and choose the largest fitting $b$. Then $`qm=n-O(\log^2 n)`$, $`\log B=\log n-O(\log\log n)`$ and

```math
  rL=\binom q2 m b L=\tfrac12 n^2-O(n^2/\log n).
```

For polynomial $s$ this gives the stated simultaneous rank, including the leading half at $`j=r,h=0`$. In fact the latter bound on the **number of maxima** holds without assuming polynomial size. Either $`g\gt n^2\log n`$ already or the loss $`r\log g`$ is $`O(n^2)`$ and no term involving $s$ occurs for zero marks. The simultaneous rank statement for many free wires keeps the dependence on $s$ in (2).

**Failure tests.** Doubling every input to any supplied wall witness preserves all its nonpoint contacts and rational ranks. Every maximum has even changes. Binary rank is then zero, so the rational hypothesis cannot justify the binary conclusion. Unseen even cushions are allowed in the parity argument because only the *output* slope residues there are prescribed. A matching instance with independent choices does not supply these freely permuted mixed prefix spans.

One patch per prescribed center is also too weak. Reserve one spare bit. At the unperturbed templates, in a fixed row and prefix number $p$, the selector to payload price at a position plus $`2pD`$ times the perturbing scale is positive exactly on the prefix. The scale is a linear reading of input fields. In fact the coefficient of the first counter's low bit in $-H$ is $-2$ and in the perturbation it is one. The coefficient of its product with any data bit in its own group is two and has no perturbation. Their sum gives the scale. Thus the [previous strict masking control](pivot-cuts.md#rates-and-a-failure-test) applies using these readings. For that row and prefix the flags, data selector and counter values are fixed, and membership of each payload bit is given by its strict test. Use the smaller test for a product of two such bits. Mask each relevant price by its test, comparing the resulting word score with zero or the apex. With a common rational perturbing scale of inverse polynomial size small enough to preserve the initial gap, polynomially bounded doubling factors suffice to dominate every field on a smaller open neighborhood. The signed comparisons are represented by the [two-slot identities](../tickets/po-transfer/audit.md). Even separate copies for every row, prefix and field use polynomially many physical gates. These comparisons witness the required local contacts on the indicated patches. No spare coordinate is read, so every generic simple wall with a nonzero spare component is missed. This test never gives global coverage.

For a **sufficient missing premise** allow $`L=\lfloor\sqrt n\rfloor`$ instead. Suppose every size $s$ full witness had a polynomial redesign with a slice of the displayed generic kind where, at every indicated center, some $j$ independent records allow $`h\le j/2`$ marks leaving $`\rho\le j(1+\log(s+2))^a`$ for an absolute $`a\ge1`$. Take $q$ as before. If $`\log(s+2)\le n^{1/(4a)}`$, (2) contradicts this premise for large $n$. Hence that premise would suffice for stretched exponential growth. Its falsifier must survive all permitted redesigns and slices. A large rank in a particular graph is insufficient. No such upper bound follows from the current tests.

## Scope and reproduction

[Earlier work on leading constants](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/blocks.md) already exploits repeated use of labels. This test uses the [two-group roles](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/thin-cells/groups.md), the [slice argument](slice.md), and [permutations with a blank](pivot-cuts.md) at `cafed82d20efa546b252eb9988c7e8fd0aaddd82`. The additional step uses the same internal crossing columns modulo arbitrary marked columns to decode all successful references for each fixed set of comparisons. No conclusion on general real affine circuits, unrestricted pairs, or classes follows. Priority and independent verification remain open.

[Lean](CutRank.lean) checks closure under linear combinations, decoding given the local induction alternatives and connectivity, rank after substitution over either field, the finite union count given the fixed-space bound, and the pair count identity. [Exact replay](cut_rank.py) checks 7,077,888 mode profiles, all 192 local scores for one small permutation row, six combined centers, 1,380 binary subspace presentations on 1,296 assignments, 1,008 injective substitutions and the doubling control. The fan geometry, the graph application, mask costs and asymptotic estimates are written proofs.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/cut_rank.py"
node graph/github_math.cjs "$r/cut-rank.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/CutRank.lean"
)
```
