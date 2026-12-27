# CHECK of the three-bit restriction test

**(i) Confirmed.** Three bits suffice when the sender knows a linear map $`R:D\to B`$ of finite binary vector spaces and the receiver tests $`W=R|_H`$ given any hyperplane $H$ and linear $`W:H\to B`$. This is a universal upper bound. Some individual spaces need fewer bits.

**(ii) Confirmed.** The ordered-pair task needs exactly three fixed bits for every allowed balanced color. The proof below already applies at powers of two $`N\ge4096`$. A single fixed singleton receiver set suffices for the lower bound.

**Scope.** I reviewed [sb-first-three](https://github.com/amcnamara/research-complexity/blob/ef31cfb99cff70ebb94736a3347a342b72641640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/results/sb-first-three.json) at `ef31cfb99cff70ebb94736a3347a342b72641640`. The default pin has eight ticket files and the result. I read the files with `git show` and checked all nine digests. The [pinned proof](https://github.com/amcnamara/research-complexity/blob/ef31cfb99cff70ebb94736a3347a342b72641640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/proof.md) cites a lower bound outside this set. I supply the converse directly here. The verdict uses one fixed-length binary message, including all control, with arbitrary encoding and decoding, no side channels, free work and public descriptions. The input is fixed before independent public coins. Error is at most $`1/3`$ on each legal input. No claim about a composed chain, priority or unrestricted computation is under review.

**Prior exposure.** Before the pin I recorded my test and thirteen previous reviews in this session through the pathwise table interval cap. I knew related restriction, public-coin, prediction and gate arguments, and had seen program material and searches. I had no identified prior review of this exact statement. The new test targeted rank-one errors, asymmetric two-bit strategies, hidden control and the effect of the color promise when the receiver set is a singleton.

## The upper bound

### A failed probe

Take three independent uniform points of $D$ and one uniform binary functional on $B$. Send the functional applied to the three images under $R$. Test every linear combination whose argument is in $H$.

For a rank-one discrepancy on $H$, the functional kills its image with probability $`1/2`$. Otherwise extend the resulting nonzero scalar discrepancy to $D$. This extension and the normal of $H$ are independent linear forms. Conditional on the vector of three normal bits, the three discrepancy bits are uniform. They must lie in the span of that normal vector for the test to pass. Thus the false pass rate is $`9/16`$ for a zero normal vector and $`10/16`$ otherwise. True passes are certain. Even retaining passes with a probability depending on those three normal bits gives false acceptance at least $`(9/16)(2/3)=3/8`$ if true acceptance is sufficient. This only rules out this probe and retention rule.

### Keep all four completions

As in the pinned proof, publicly sample a uniform linear map $`\pi:B\to\mathbb F_2^2`$ by two independent uniform functionals. The sender computes $`T=\pi R`$. The receiver forms the list

```math
\mathcal L=\{A:D\to\mathbb F_2^2\ \text{linear}\mid A|_H=\pi W\}.
```

Extending a basis of $H$ by one vector gives exactly four choices for its image. In particular the list is formed in the full two-bit codomain even if $`\pi`$ has rank zero or one. The sender uses only the map and the public tape. If the discrepancy $`R|_H-W`$ has rank $r$, then

```math
\Pr[T\in\mathcal L]=4^{-r}.
```

Both functionals have to vanish on a basis of the discrepancy image. Extending this basis to one of $B$ gives the probability, including $`r=0`$. A false proposal has $`r\ge1`$. If $D$ is zero there is no hyperplane. If $D$ has dimension one or $B$ is zero, every legal proposal is true.

### A different decision rule with a rejected label

I kept the projection and tested whether the receiver can use ordinary membership with a single permanently rejected label. Give each projected map its own independent public byte, independently of the projection. Divide the 256 outcomes into eight labels.

| Number of labels | Outcomes per label | Action on receipt |
| ---: | ---: | --- |
| 4 | 24 | Accept if present in the list |
| 3 | 25 | Accept if present in the list |
| 1 | 85 | Reject |

Send the label of $T$ in exactly three bits even in the last case. There is no other control, occurrence threshold above one or final trial. All public tables here are finite.

Condition on the entire projection. A member is accepted whenever its label is ordinary. For an outside map, conditional on its ordinary label of mass $p$, all four independent list entries miss that label with probability $`(1-p)^4`$. With the sum over the seven ordinary labels, member and outsider acceptance are

```math
P=\frac{171}{256},\qquad
Q=\sum_p p(1-(1-p)^4)=\frac{242770477845}{1099511627776}.
```

Here equal masses appear with multiplicity. Thus $`P\gt2/3`$, and the false rate is at most

```math
Q+\frac{P-Q}{4}
=\frac{1462750841151}{4398046511104}\lt\frac13 .
\qquad (1)
```

In fact four-wise independent bytes suffice. Conditional on the sent byte for an outside map, inclusion-exclusion through triples gives the upper bound $`4p-6p^2+4p^3`$ for seeing the sent ordinary label. Indeed for a hit count $j$ between zero and four the indicator of a hit is at most $`j-\binom j2+\binom j3`$. Substitution in (1) bounds false acceptance by $`1428646761/4294967296\lt1/3`$. The independent-byte version suffices for the question.

### Check of the pinned rule

I also recomputed the original rates by grouping the four list labels into their 330 possible histograms. For a label of mass $p$ with multiplicity $j$, its conditional chance of being sent is $`j/4`$ for a member by exchangeability of entry labels. A particular member position may be fixed in advance. For an outside map the chance is $p$. These statements hold after conditioning on the projection, before revealing the label table.

The original rule uses five masses $`5/64`$ with threshold one and three masses $`13/64`$ with threshold two. After multiplying by $`31/32`$, I obtained

```math
P_0=\frac{359718637}{536870912},\qquad
Q_0=\frac{1844102673}{8589934592},\qquad
\frac{P_0+3Q_0}{4}=\frac{11287806211}{34359738368}.
```

The first exceeds $`2/3`$ and the last is below $`1/3`$. A rank-one error attains the last value. A table of independent labels is sufficient. The pinned shorter implementation also has the needed independence. At any designated point among at most five, split the other points into at most two pairs or singletons. Two distinct nonzero binary differences from the designated point are linearly independent. Hence for each group an affine form can equal one at that point and vanish on the group. Multiplying the forms and reducing squares gives a degree-at-most-two isolator. Evaluation is therefore onto, so independent uniform coefficient bits give the required uniform evaluations. This includes the empty product.

### Local factors in the ordered-pair task

For $`k=N^2`$, $`J=[N]^2`$, $`F=\mathbb F_2^{10N}`$, $`D=\mathbb F_2^{[k]\times J}`$ and $`B=F^J`$, the normal sums row $u$ over labels outside $`E(G)`$. It includes $`(1,1)`$ for every $G$ because edges have distinct endpoints. This is a genuine hyperplane. For $`j\in E(G)`$ every $`e_{v,j}`$ lies in it, so the receiver knows the entire proposed tuple at label $j$. The receiver can compute

```math
V_i\bigl[\forall j\in E(G),\ c((W(e_{v,j})_j)_{v\in[k]})=0\bigr].
```

Multiply the protocol output by this bit. A zero factor makes the result exact. A one preserves the error guarantee even for false proposals. The sender's behavior is unchanged. This proves sufficiency for all legal inputs.

## Converse from a singleton receiver set

The parent describes its cited converse for a two-element set. For this test take $`G=\{i\}`$, fix any $S$ of the required size containing $i$, and take $V$ all ones. Every proposal is legal and the local factors always pass. The normal sums **every** wire of row $u$. The color constraint therefore matters even on the repeated output label used below.

### A word in one color class

Write $`j_*=(1,1)`$ and $`\mathcal A=c^{-1}(0)\subset F^k`$. Since $`j_*\notin E(S)`$, this is the required class for that label. For each $`j\ne j_*`$ choose a fixed tuple $`a^j\in F^k`$ of the required color $`[j\in E(S)]`$. Both colors exist. For every $`x\in\mathcal A`$ define the linear sender map by its images on the unit vectors, for all input labels $l$,

```math
R_x(e_{v,l})_{j_*}=x_v,\qquad
R_x(e_{v,l})_j=[l=j]a^j_v\quad(j\ne j_*).
\qquad (2)
```

Thus each required diagonal has its prescribed color. On $H$ the variable output coordinate is

```math
(R_x z)_{j_*}=\sum_{v\ne u} x_v\left(\sum_{l\in J} z_{v,l}\right).
```

The erased row cancels exactly. Every other output coordinate is fixed, and for $`v\ne u`$ any single wire in row $v$ reveals $`x_v`$ on restriction. Hence a word with row $u$ hidden specifies a unique proposal by (2). Equality with that proposal is **equivalent** to agreement at every visible index. A protocol on these instances gives a protocol for this erased word problem with the same message. The receiver is allowed to know the entire visible word.

### Two input experiments

Let $X$ be uniform on $`\mathcal A`$ and $U$ uniform on $`[k]`$ independently. Let $Y$ be the pair consisting of $U$ and all coordinates of $X$ except $U$. Use the following experiments independently of the public tape.

1. Give the sender $X$ and the receiver $Y$. The correct output is one.
2. Keeping $X$ for the moment, choose another uniform index $L$ independently. Redraw $`X_L`$ uniformly among completions in $`\mathcal A`$ with all other coordinates fixed, obtaining $Z$. Give the sender $Z$ and the receiver the **original** $Y$.

The second experiment always uses a valid sender, even if the color depends on only one bit. It can give a true comparison. For fixed $`L=l`$, a nonempty fiber of the deletion map with $m$ words contributes $`(m/|\mathcal A|)(1/m)`$ to the chance of redrawing the identical word. There are at most $`|F|^{k-1}`$ such fibers. Balance therefore gives

```math
\Pr[Z=X\mid L=l]\le\frac{|F|^{k-1}}{|\mathcal A|}
=\frac{2}{|F|}.
```

No completion count is required to be large for every word. A color equal to parity of one selected bit in each coordinate, for example, fixes that bit given the others. The counting bound avoids assuming an independent product of legal letters.

The second comparison is true only when $`L=U`$ or $`Z=X`$, and either condition suffices. For the stated $N$, both $`1/k`$ and $`2/|F|`$ are at most $`1/128`$. Thus the chance of a true comparison in experiment two is at most

```math
\delta=\frac1{128}+\frac{127}{128}\frac1{128}.
```

Let $`a,b`$ be the probabilities of output one in the two experiments, now including public coins. Pointwise correctness and the order of sampling give

```math
a\ge\frac23,\qquad b\le\frac13+\frac23\delta,\qquad
24a-32b\ge 5+\frac1{768}.
\qquad (3)
```

### Each message contributes at most one

Fix any seed. For one message value let $`f(X)`$ be the indicator the sender transmits it and $`d(Y)`$ the indicator the receiver accepts it. Define

```math
r(Y)=\mathbb E[f(X)\mid Y],\qquad
g(X)=\mathbb E[r(Y)\mid X].
```

In the second experiment, independently of $Y$ given $X$, we first sample another erased view of $X$, then a word from the conditional distribution given this new view. Thus $`\mathbb E[f(Z)\mid X,Y]=g(X)`$. Writing the functions without their arguments, this message contributes $`24\mathbb E[df]-32\mathbb E[dg]`$ to the score.

The following identity is pointwise for binary $`f,d`$.

```math
\begin{aligned}
24df-32dg+(2f+4r-8g+1-2d)^2
={}&1+(f-r)(8-16r+16d)\\[0pt]
&+(r-g)(16+32f-64g).
\end{aligned}
\qquad (4)
```

The first product has mean zero conditional on $Y$, and the second has mean zero conditional on $X$. The square is nonnegative. This gives the claimed bound of one per message, without imposing a linear structure on either party or any error guarantee at a fixed seed. It holds for any joint distribution on a word and a view with the indicated conditional redraw.

Sum over the $M$ possible messages and then average over the independent seed. Even mixtures of strategies with highly asymmetric errors obey $`24a-32b\le M`$. By (3) at least six message values are necessary. Two bits allow only four. Three suffice by the upper bound. The exact minimum alphabet size inside three bits is a separate question.

## Verification and replay

I ran [the pinned replay](https://github.com/amcnamara/research-complexity/blob/ef31cfb99cff70ebb94736a3347a342b72641640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/replay.py), [the independent-normal control](https://github.com/amcnamara/research-complexity/blob/ef31cfb99cff70ebb94736a3347a342b72641640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/independent.py), [the count-rule check](https://github.com/amcnamara/research-complexity/blob/ef31cfb99cff70ebb94736a3347a342b72641640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/seven.py) and [the Lean driver](https://github.com/amcnamara/research-complexity/blob/ef31cfb99cff70ebb94736a3347a342b72641640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/verify.sh) on extracted, digest-checked files. All passed. The main replay covered 32,768 label assignments, 28,672 projection cases and 6,884 sets of evaluation points. [Four.lean](https://github.com/amcnamara/research-complexity/blob/ef31cfb99cff70ebb94736a3347a342b72641640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/Four.lean) checks the split-domain extension count, projection bound and original error arithmetic. The [seven-value comparison](https://github.com/amcnamara/research-complexity/blob/ef31cfb99cff70ebb94736a3347a342b72641640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/comparison.md) concerns specified count rules. The [independent-normal construction](https://github.com/amcnamara/research-complexity/blob/ef31cfb99cff70ebb94736a3347a342b72641640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/independent.md) assumes a restriction on the allowed normals. Neither auxiliary conclusion is needed to exclude two bits.

I ran four separate checks for this review.

* [labels.py](labels.py) compares the probe, the pinned rule and the rejected-label rule. It also checks 4,129 cases without first translating the sender to zero, including 2,953 dependent projections and an output space of dimension zero.
* [slices.py](slices.py) models (2) on three rows with binary symbols and four ordered labels. It exhausts all 70 balanced colors, 3,360 restriction comparisons and 17,920 two-bit sender maps. For a fixed message the receiver can accept precisely at views with positive score contribution. The script tests this optimizing rule and its complement against (4). The probability of redrawing the same word can reach one at this small alphabet size. These are checks of the identities only.
* [Residual.lean](Residual.lean) proves (4) after averaging as `identity`. The theorem `fixedSeed` proves the score bound for a finite rational joint law, its conditional kernels, any encoder and binary decoder. `strictGap` checks the margin in (3).
* [Redraw.lean](Redraw.lean) proves the fiber bound `stay` for any finite deletion map and the numerical overlap bound. The embedding, interpretation of the sampling laws, averaging over public seeds, upper probability laws and final bit inference are hand arguments.

Replay the review from the repository root using the project's built packages.

```sh
set -e
here=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-three
python3 -B "$here/labels.py"
python3 -B "$here/slices.py"
pkgs="$HOME/Workspace/math/.lake/packages"
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for unit in Residual Redraw
do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -DwarningAsError=true "$here/$unit.lean"
done
```

Lean 4.19.0 passed. The reported axioms were subsets of `propext`, `Classical.choice` and `Quot.sound`.

## Attribution and decision

The following are comparisons only. Both verdicts follow directly from the arguments above.

* [Bille et al., v1, Lemma 1, p. 5](https://arxiv.org/pdf/1806.03102v1#page=5) and [the conference text](https://www2.compute.dtu.dk/~phbi/files/publications/2018cccolcpC.pdf#page=5) give a one-round membership test. Its forward message lets the receiver decide with no false negatives and a false-positive bound of $`s2^{-m}`$ for a list of size $s$ and $m$ bits. At $`s=4`$ and $`m=3`$ this bound is $`1/2`$. After projection and independent retention of two thirds of passes, this certifies only $`(2/3)(1/4+(3/4)(1/2))=5/12`$. The rejected label instead suppresses individual candidates before matching.
* [Miltersen et al., journal text, Theorems 8 and 12](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/MILTERSEN/JOURNAL/final.pdf#page=9) treat asymmetric membership and a one-sided lower bound for membership in arbitrary subspaces. Here the receiver's sets are affine extension classes for a single missing direction and both errors are allowed. [Jacobs et al., FSTTCS 2025, Corollaries 2 and 32](https://drops.dagstuhl.de/storage/00lipics/lipics-vol360-fsttcs2025/html/LIPIcs.FSTTCS.2025.37/LIPIcs.FSTTCS.2025.37.html) convert plain equality to one-sided error with the two errors added. The redraw comparison has an erased coordinate and needs separate control of both errors.
* [Mitsuya et al., v2, Section 3](https://arxiv.org/pdf/2103.03468v2#page=6) use successive common-prefix comparisons on compressed strings. Such intermediate replies are absent here.

I searched the program, local and public index and academic graph under equality with erasures, partial match, wildcards, one-way membership and hyperplanes. The program search identified the pinned parent and related erased-word work. I used only the pinned set as project evidence. Local and DOI vectors were stale. The discovery graph reported S2AG CS v2 of 10 November 2026 with citing years from 2020, July 2026 Crossref links and arXiv release 316 updated through 25 December 2026.

| Indexed identifier | Citations | References |
| --- | ---: | ---: |
| Bille et al., arXiv and its DOI | 1 | 0 |
| Miltersen et al., STOC DOI | 69 | 0 |
| Jacobs et al., FSTTCS DOI | 2 | 18 |
| Mitsuya et al., arXiv | 7 | 20 |

The Bille conference, Miltersen journal and Mitsuya journal identifiers did not resolve locally. Counts have partial coverage. Priority remains open.

**Decision.** Accept the three-bit value for the first separate message under the chain obligation. The lower bound needs only one receiver set and an arbitrary half-density legal class of words. It gives no lower bound on composing the separate messages for all colors.
