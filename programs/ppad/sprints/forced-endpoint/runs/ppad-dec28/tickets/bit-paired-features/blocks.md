# How much can a paired answer save?

**Sharpness tests for the [general lower bound](proof.md).** A single question made of disjoint pairs can destroy the earlier large-square argument. Even with globally disjoint pairs, the best exponent on a prescribed matching with a crossing requirement is $`k-t\log_2(k/t)+O(t)`$ for $`1\le t\le k/4`$. With at most two uses per record we attain the mixed-rank bound exactly at a sequence of lengths. The cuts can depend on the answers.

## A restricted problem with movable cuts

Use the same fixed wiring. Fix a matching of size $k$ in $H$, with its masks on, other masks off and unmatched data zero. All $`2^{2k}`$ assignments to the remaining individual printed bits are promised. The target on this face is equality of the words at the two ends of the matching. We study the minimum worst bond $D$ for this task alone, through depth $t$, with the same exactness and costs as in [the model](proof.md#costs-and-timing).

Require that **on every path reached by some equal pair** the tree have an edge separating the ends of every matched pair. Use one such edge per path. The side of each end may depend on the path. When we impose a budget of $`tn`$, the sum of the mixed coefficient ranks of all questions along that path must be at most $`tn`$ on this same cut, after the pins. Cuts on different paths need not agree. The condition is material. With no crossing requirement this one matching has a width-two tree at depth zero, by comparing each pair under its own parent and multiplying the answers.

At each chosen cut index both sides by matching order. The input indexed by $`(x,x)`$ is independent of the orientations. For a path $a$ let $`P_a`$ and $`M_a`$ denote its indicator and leaf matrix in its own coordinates. Their entrywise product is diagonal, with ones exactly on the words routed to $a$. Therefore their products sum to the identity over these paths. The off-diagonal indices may refer to different physical inputs for different paths. All the associated product entries are zero.

Apply [the indicator rank bounds](proof.md#price-the-pair-interactions) and count at most $`2^t`$ paths. The first bound applies without the budget. For the second, multiply the per-answer factors $`2+\rho_j`$, pad to $t$ factors by twos if necessary and use the arithmetic–geometric mean inequality under the budget.

```math
2^k \le 2^t D V(k+1,t),\qquad
2^k \le 2^t D (n+2)^t.
```

Here $`V(k+1,t)=\sum_{i=0}^t\binom{k+1}{i}`$. For $`1\le t\le k`$, multiply the sum by $`(t/(k+1))^t`$ and bound by $`(1+t/(k+1))^{k+1}\le e^t`$. This gives $`\log_2 D\ge k-t\log_2(k/t)-O(t)`$. The common diagonal avoided the maximum-mask step. In the main theorem the matching itself must be found **after** fixing a path, so that step remains essential to the argument there.

## What one interaction already breaks

Return briefly to the [origin path and its extracted matching](proof.md#choose-the-matching-after-reaching-a-leaf), before fixing the mask. If it used only $p$ pair summands in total, at most $`2p`$ matched sites can be involved. Keep all parameters at these sites zero. Activate every other mask and use the remaining equality matrix. This gives a fully reached identity of order at least $`2^{k-2p}`$, recovering the affine estimate for one pair per answer.

Suppose instead each shifted answer is affine plus at most one product of two parameters. One may have arbitrarily many linear terms. Freeze a site of one factor of every product by setting its data on both sides and its mask to zero. This costs at most $t$ sites. The remaining path equations are homogeneous linear equations. By the [affine square lemma](../bit-common-trees/fixed.md#keeping-the-matrix-inside-one-adaptive-transcript) on the remaining sites one can fix a mask and obtain a fully reached identity of order at least $`2^{k-3t}`$. More generally the first loss is at most the size of any set of sites meeting every quadratic term, including terms involving masks or two same-side bits.

This is sharp for the square at a specified matching. Use four distinct matched sites per block and ask for

```math
x_1 y_2 + x_3 + y_4
```

on each block, using two disjoint pairs per answer. Consider any fully reached rectangle of the all-zero path, with the masks pinned however desired. Adding its four corner equations gives $`(x_1+x'_1)(y_2+y'_2)=0`$ for every two rows and columns. In a nonempty rectangle either $`x_1`$ is constant across rows or $`y_2`$ is constant across columns.

In the first case $`x_1=\alpha`$ and $`x_3=\beta`$ are fixed and $`y_4+\alpha y_2=\beta`$. Any word shared by the projections of the two sides onto active sites has fixed values at sites one and three when present. Among sites two and four it has at most two choices, by the last relation when both are active. The second case is symmetric, exchanging sides and the roles of sites one and two, three and four. An identity submatrix needs distinct shared projections. Each block thus contributes a factor of at most two to its order even if blocks are correlated. For $`k\ge4t`$ the resulting upper bound is $`2^{k-4t}2^t=2^{k-3t}`$. It is attained with all masks on by letting only the second site of each block and all unused sites vary, fixing the rest to zero. This failure of the affine square applies even to one genuine interaction with two extra linear terms.

## Global disjointness

Return to the face with all $k$ matching masks active and a prescribed orientation. Ask for $`q(x,y)=\sum_i x_i y_i`$ on all $k$ pairs in one question. A fully reached identity submatrix on answer zero must use the same set $S$ of row and column words up to reordering. Every two words in $S$, including equal ones, have dot product zero. Their span lies inside its orthogonal complement, so $`|S|\le 2^{\lfloor k/2\rfloor}`$. This is attained by repeating each successive bit twice and adding a terminal zero for odd $k$. For $`k\ge5`$ this excludes the $`2^{k-2}`$ square from [the affine argument](../bit-common-trees/fixed.md#keeping-the-matrix-inside-one-adaptive-transcript). It does not exclude a large rank.

For the upper bound take $L$ to be the largest power of two at most $`k/t`$, with $`L\ge4`$. Partition $`tL`$ pairs into $t$ blocks of $L$. Ask for the dot product on each block, using $L$ summands per question and no record twice. At a leaf retain exact equality on the $`k-tL`$ unused pairs.

In one block index the $`L=2^a`$ coordinates by the vectors of $`\mathbb F_2^a`$, including zero. Write $`e_i`$ for the unit word at position $i$. Let $`h(x)`$ be the XOR of the indices of the ones of $x$. Assign each word to the center $`c=x+e_{h(x)}`$. This has $`h(c)=0`$. Each such center has precisely the $L$ words $`c+e_i`$ assigned to it, all of parity opposite to that of $c$.

On answer $b$ retain words of parity $b$. There are $`2^{L-1}/L`$ centers for them. Divide each neighborhood into at most two classes by the value of $`c_i`$ at the flipped position. Output one just for two retained words in the same class. Equal words on this path have parity $b$, so they pass. Two distinct words of one class have

```math
(c+e_i)\cdot(c+e_j)=c\cdot c+c_i+c_j=1+b.
```

They are off this path. Thus all reached pairs are treated exactly. Each nonempty class contributes one rank-one matrix, giving rank at most $`2^L/L`$. For comparison the indicator of this answer has rank at most $`L+1`$ and retains $`2^{L-1}`$ diagonal entries.

Multiply these block outputs and the leftover equalities. The rank at the required cut is at most $`R=2^k/L^t`$, and this is also a bound on the whole tree width. Have the two sides supply the factors from this class decomposition. Each side splits into two parts of at most $`\lceil k/2\rceil`$ bits, each supplying its word as a standard basis vector by concatenation in a binary tree. The side root can now implement any factor table. All internal dimensions fit since $`\log_2 L\le L/2`$ implies $`\log_2 R\ge\lceil k/2\rceil`$ by integrality. Attach pinned positions by scalar factors. This proves the stated exponent within $`O(t)`$ even compared with the lower bound allowing unlimited overlap.

## Exact optimum with two uses

Let $`a\ge2`$, $`n=2^a-2`$, $`k=t(n+1)`$, $`t\ge1`$. Under the total mixed rank budget $`tn`$ above the optimum is

```math
D=\left(\frac{2^n}{n+2}\right)^t.
```

The lower bound was proved for arbitrary overlap, adaptive questions and moving cuts. We give an attaining construction using $`2n+1`$ summands per question, with each record used at most twice over the whole path. The queries themselves can be fixed in advance.

### Classes of size exactly the rank charge

For the moment work with $n$ transformed bits. Index them by the nonzero vectors of $`\mathbb F_2^a`$ except for one omitted vector $p$. As above use the XOR label $h$. Take displacements $`d_0=0`$, $`d_i=e_i`$ at available indices and $`d_p=\mathbf 1`$, the all-ones word. Since all vectors in dimension at least two XOR to zero, $`h(d_i)=i`$ for every label. The classes of $`y\mapsto y+d_{h(y)}`$ are the translates of this displacement set by the words in the kernel of $h$. They partition the cube into $`2^n/(n+2)`$ equal parts.

Use the quadratic on differences

```math
F(w)=\sum_i w_i+\sum_{i\lt j} w_i w_j
     = \binom{|w|+1}{2}\pmod 2.
```

Distinct words of one class differ in $`1,2,n-1`$ or $n$ places. Since $`n\equiv 2\bmod 4`$, each such difference has $`F=1`$. The zero difference has $`F=0`$.

### Actual pairs of printed records

There is no permission to transform the inputs before asking a question. Order the $n$ available indices arbitrarily and number them from one. For $`i=2j-1,2j`$ put

```math
b_i=e_i+\sum_{s=1}^{2j-2}e_s,\qquad T w=\sum_i w_i b_i .
```

The matrix $T$ is triangular with unit diagonal. The polar form of $F$ is $`B(u,v)=(\sum_i u_i)(\sum_i v_i)+u\cdot v`$. Each column has odd weight. Two in the same pair meet in an even prefix. For different pairs the earlier support is contained in the later and has odd size. Hence $`B(b_i,b_l)`$ is one exactly for distinct members of a common pair. Write $`\lambda_i=F(b_i)`$. Expansion gives

```math
Q(w)=F(Tw)=\sum_{j=1}^{n/2} w_{2j-1}w_{2j}+\sum_i\lambda_i w_i.
```

For raw words $x,y$ the query uses $`Q(x+y)`$. Each coordinate pair $i,l$ contributes the four products $`x_i x_l, y_i y_l, x_i y_l, y_i x_l`$. Put the linear terms into the corresponding same-side functions. These are four allowable Boolean pair tables. Every record occurs twice. The mixed matrix on these data is a permutation matrix of rank $n$, unchanged by exchanging ends independently at any subset of the matching. The transform $T$ is used to define the class lookup on a side of the tree.

### Moving the cut and splitting the diagonal

Each block contains $n$ payload pairs and one selector pair $s,s'$. Ask the single bit

```math
b=s+Q(x+y)
```

using the selector pair once, ignoring its second member. The leaf may now exchange the first matched payload pair's orientation exactly when $`b=1`$. This changes the physical partition for different answers. Continue to write $x,y$ for the resulting side words. The difference $`x+y`$ stays fixed and selectors contribute no mixed term.

The block matrix outputs one exactly if $`s=s'=b`$ and $Tx,Ty$ have the same center. On an equal input this holds. Conversely if it outputs one on this path then $`Q(x+y)=0`$. Two different transformed words of the same class would give one. Invertibility forces equality. The argument covers the entire reached domain, including all unequal pairs.

Each leaf uses at most $`2^n/(n+2)`$ rank terms per block, one per class with the two selector literals attached. Multiply across blocks. For $`n\ge6`$ we have $`n/2\ge a`$, so $`2^{nt/2}\le D`$ and the binary implementation above works on the payload alone. Attach each selector on its required side by multiplying by its literal with no width increase. For $`n=2`$ there is one class, so these literals suffice by themselves. This completes the upper bound. For example, $`n=6,t=1`$ gives seven matched pairs, thirteen summands, two distinct cuts and exact worst width eight. At this size even the uncapped first inequality gives $`128\le 18D`$, hence $`D\ge8`$ by integrality.

The lower bound also holds under a budget of $`tn`$ crossing pair occurrences along the path, since each contributes at most one to mixed rank. To attain it, pair $s$ with a distinct pinned record on its own side instead of $s'$ in each question, leaving the selector test unchanged. There are ample unused constant records. Exactly two of the four products per coordinate pair cross the cut in every orientation. This gives precisely $n$ crossing and $`n+1`$ local summands per block.

If the selector pair is omitted, the same construction for $n$ pairs on a fixed cut has all diagonal entries on the zero path. Its minimum rank there is exactly $`2^n/(n+2)`$ by the product bound. The other path can return zero. Appending one ignored matched pair and testing its equality at the leaf doubles this rank, giving rank sixteen from 128 at seven pairs. The selector construction instead uses that pair to distribute diagonal entries between the two leaves.

### Scope and costs

Both tree constructions admit explicit storage $`O(2^t(ND^3+N\log(ND)))`$ bits using their respective width bounds, plus $`O(k\log m)`$ bits for the fixed question lists, using the constant-size truth tables from [the model](proof.md#costs-and-timing). The raw matched bits occur in distinct data records. In these examples they may still appear as inputs of the leaf after being observed.

To define exact answers on the full print, let $J$ be the product of the literals specifying the pinned face. Take any Boolean completion $C$ of the full promise. At path $a$ use

```math
J M_a + (1+J) C .
```

Here $`M_a`$ is the restricted construction ignoring the pinned bits. The expression is exact on all promised rows following that path. Its restriction and tested rank on the face are unchanged. A full lookup table can implement the splice on the same tree by passing partial assignments upward, with potentially exponential width. **Only the restricted problem gets the small upper bounds.** For comparison the [general lower bound](proof.md) applies without the crossing requirement on the larger family with selectable masks.

## Pair accounting and controls

On this face each free record varies in just one raw bit. Count a crossing occurrence when a summand names two such records on opposite sides, even if its table ignores one bit. Count every occurrence again if reused. The bound of $`2+\rho_j`$ per factor in [the proof](proof.md#price-the-pair-interactions) can also be capped at $`1+p_j`$ for $`p_j`$ summands, on either the face or the original fixed-mask matrix. Indeed if any term lacks a mixed product the existing bound suffices. Otherwise each term is a binary product plus individual linear terms and a constant. Completing the product absorbs both linear terms in one rank-one matrix. XOR all remaining constants together. This proof allows overlap. In particular if there are $p$ summands in total and positive depth $t$, the product bound with this charge is at most $`(1+p/t)^t`$, padding missing factors by ones. For disjoint questions the number of actual mixed products gives their rank exactly. The separate cover bound in the main proof can be much smaller with shared records.

The [parent controls](../bit-common-trees/fixed.md#failed-tests-and-scope) at `f90992fdf5beb8fc6144fab6c1637ee5170cade1` still apply. The proof uses both colours on single-path graphs and handles every isolated vertex. An extra disconnected path can make an entire subcube mixed, where two completions may have very different ranks. None of those inputs are needed. Extra two-cycles preserve the colour but the cited padding can raise locality to four. Permuting bit positions before choosing a tree leaves the argument intact when the underlying record groups stay fixed. Giving the leaf new joint input coordinates would change the model.

As a separate control, take two perfect matchings on four sites per side given by the identity and the permutation exchanging the first two and last two sites. Use the same graph template with their union, selecting just one matching by the masks. Read one distinguishing mask entry with a constant partner. The next question can use the active matching's dot product, then the disjoint construction in that order. Without the crossing requirement one can stop after the mask answer and directly group the matching at width two. This illustrates why following one matching in advance cannot prove the general claim.

For the proof register, one sufficient missing implication would take **every** full-promise separator of Boolean circuit size $s$ to an exact representation at the same printed length with $`t+\log_2 D=O(\log(s+N))`$. The hard fixed family by itself has a linear-size formula in the vertex length. Restricted-domain simulation at this cost already fails, and paying for unrestricted gates once per use may lose the whole bound. No unrestricted circuit, uniform time or search separation follows.

## Verification and comparison

[Blocks.lean](Blocks.lean) checks the sum of the masked diagonal matrices with separately indexed cuts in `crossing`, the uniform class count for an additive label with arbitrary section in `classes`, and the within-class test in `safe` given separation of the displacements. The explicit choice of displacements, quadratic expansion, budget, translation to tree widths and disjoint example are proved by hand. Use the [pinned Lean environment](proof.md#verification-and-attribution) from the repository root.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-paired-features
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Blocks.lean")
python3 -B "$ticket/blocks.py"
```

The only axioms reported were `propext`, `Classical.choice` and `Quot.sound`. [The replay](blocks.py) checks every input and all path matrices for disjoint blocks $`(L,t)=(4,1),(8,1),(4,2)`$ and for overlapping blocks $`(n,t)=(2,1),(6,1),(2,2)`$ with and without selectors. It checks all words and all within-class pairs at $`n=14`$, all sixteen masks and all nonempty row-type sets of the four-site test, and all 512 inputs of the two-matching control. At $`n=6,t=1`$ the indicator and output matrices each have rank eight on both cuts. These are internal tests.

The product lower bound is related to [Lubetzky and Stav, Claim 2.5, arXiv version of 11 June 2008](https://arxiv.org/pdf/0806.1919v1#page=9), on the product of the minimum ranks of a graph and its complement. Our two matrices may be asymmetric and the diagonal support varies by path. The XOR of position indices is the classical check from [Hamming, 1950, Section 3, pp. 150–153](https://doi.org/10.1002/j.1538-7305.1950.tb00463.x). The disjoint split by the flipped bit and the omitted-label classes with two uses per record are the deductions tested here. See also the [support](proof.md#retain-a-large-diagonal-without-a-rectangle) and [monomial sources](proof.md#price-the-pair-interactions) cited in the main proof.

Searches of program and historical records included transcript rank, fixed wiring, Hadamard products and matching restrictions. Semantic probes included low-degree diagonal rank and Hamming neighborhoods. The historical shard warned of staleness. Literature searches included polynomial support, Croot–Lev–Pach, orthogonality, graph minimum rank and Hamming classes. The academic snapshot used arXiv 316 with updates through 25 December 2026, S2AG CS of 10 November 2026 and Crossref-to-arXiv of July 2026. Citation and reference probes included arXiv `1508.06020`, `1605.01506`, `1708.01646`, `0806.1919` and the journal identifiers [Bishnoi et al.](https://doi.org/10.1017/S0963548317000566), [Croot et al.](https://doi.org/10.4007/annals.2017.185.1.7), [Dvir and Edelman](https://doi.org/10.4086/toc.2019.v015a008), [Lubetzky and Stav](https://doi.org/10.1109/TIT.2009.2023702) and Hamming above. Coverage of older references and journal matches was partial. The index has distinct conference and journal records for Lubetzky and Stav. Claim locators use the linked versions, with no assumption of identical numbering across editions. Priority for this application is open.
