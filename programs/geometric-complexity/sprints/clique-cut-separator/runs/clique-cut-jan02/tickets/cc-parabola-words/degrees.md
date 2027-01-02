# Keeping polynomial comparisons fixed on a triple test

This is the geometric lemma for [the charge on word differences](returns.md). It extends the fixed **hyperplane** restriction in [DENSE, walls](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/walls.md) at `bf0f05490ae032a6f00f10d51cdaa1f6bcc378cf` to polynomials with arbitrary real coefficients. The induction keeps the whole space of signed triple readings, including the independent constant direction.

## Statement

Take the unit hull of ordinary triple pair readings on $m$ labels. Fix $M$ polynomials of degree at most $D$ in the readings, with
```math
      2s^D u\le m,\qquad M\lt u^{s-1},\qquad s\ge2,\quad u\ge3 .      \qquad (1)
```
There is an affine copy of the entire normalized signed triple hull on $u$ bits on which every comparison has **one fixed sign**, zero included. There is a single substitution of the physical word labels by signed bits and constants such that on the copy the word losses are a common positive multiple of the signed losses. The frozen signs need not be prescribed in advance. No count of regions per sign or assumption on the maximizing body is involved.

The same holds in any prescribed neighborhood of a genuine anchor admitting a partial coloring with $`2s^D u`$ free labels and loss zero at all extensions. In particular the parity and [doubled](doubled.md) anchors allow a linear number of free labels. There is a version with full-support laws and arbitrarily small additive leakage in the word losses.

## The spaces and the first copy

Let $`V_N`$ be the space of polynomials
```math
            Y(x)=y_0+\sum_{i\lt j} y_{ij} x_i x_j
                             \qquad (x_i\in\{-1,1\}).
```
Use the convex hull $`P_N`$ of
```math
      1+\sigma_i\sigma_j x_ix_j+
        \sigma_i\sigma_k x_ix_k+\sigma_j\sigma_k x_jx_k
```
on distinct triples with arbitrary signs. These are four times signed monochromatic indicators. Their mean coefficient is $`y_0=1`$. The span is all of $`V_N`$, by averaging signs and taking each signed pair coefficient in turn. The affine hull is the whole slice $`y_0=1`$. Its compactness as used below refers to $`P_N`$.

First take $`N=s^D u`$ and restrict the physical labels to $N$ opposite pairs, discarding spare labels from the prices. Map a pair reading $W$ to its loss on these words times four, denoted $`J W`$. Every generator of $`P_N`$ has an actual physical triple as a lift. The kernel of $J$ is spanned by triples containing an opposite pair. Indeed if an array annihilates these triples, compare two opposite pairs. With within-pair entries $`p,q`$, the two column sums of the rectangle between them equal $`-p`$ and the two row sums equal $`-q`$. Thus $`p=q`$, the cross entries on opposite corners agree, and each rectangle has just one free parameter once $p$ is fixed. The annihilator has dimension at most $`1+\binom N2`$, the rank already accounted for by $J$. This is the [opposite-pair calculation](../cc-parabola-section/weak.md#adverse-test-on-the-exposed-face) at `61f5a64c04869fa19a8d228bf81601e7e651d110`.

Take a normalized strictly positive sum $z$ of all these tight triples and a linear right inverse $T$ of $J$. Subtracting the mass of $`T(Y)`$ times $z$ gives a right inverse with zero mass. For that choice,
```math
                           W(Y)=z+\tau T(Y)
```
is a genuine unit law in pair space for all $`Y\in P_N`$ at a single sufficiently small $`\tau\gt0`$. At each of the finitely many generators, $`T(Y)`$ differs from a physical triple by a fixed signed combination of tight triples. The positive anchor absorbs their negative parts, and convexity suffices for the rest. The word losses are $`\tau Y/4`$. This proves the first copy. For the local version put this entire copy at a small positive weight over the prescribed anchor on the free labels, keeping the partial coloring fixed elsewhere. This changes only the common scale. Pull back the comparisons through the affine map.

## One signed restriction

Suppose $`N=sn`$ with $`n\ge u`$. Randomly partition the $N$ indices into labeled blocks of size $s$ and independently give each index a fair sign $`\epsilon_i`$. Substitute $`x_i=\epsilon_i X_{f(i)}`$, where $`f(i)`$ is the block. Denote the restriction by $`R:V_N\to V_n`$. There is a linear right inverse $L$ taking a fixed representative of each block, with its sign compensated. Then $`L(P_n)\subset P_N`$.

The kernel of $R$ is spanned by the signed triple generators made identically zero through two opposite literals in the same block. To see it, undo the index signs first. A functional on $`V_N`$ has constant value $a$ on the constant basis vector and coefficients $`E_{ij}`$ elsewhere. Its vanishing on the tight triples for $`i,j`$ in one block and any third $k$ gives
```math
                   a-E_{ij}\pm(E_{ik}-E_{jk})=0 .
```
Thus $`E_{ij}=a`$ within a block and the cross entries are constant per pair of blocks. It factors through $R$. This argument also works at size two per block. Restoring signs, the symmetric array with diagonal $a$ must be a block-constant array multiplied by $`\epsilon_i\epsilon_j`$ at position $`(i,j)`$.

For any fixed nonzero functional the probability that it kills $`\ker R`$ is at most $`n^{1-s}`$. Fix a nonzero column of its array beforehand. A proper support must be a union of whole blocks, hence of size $`sj`$ for $`1\le j\lt n`$. Its probability is bounded by
```math
            \binom n j/\binom{sn}{sj}
                \le \binom n j^{1-s}\le n^{1-s}.
```
The denominator counts, in particular, subsets taking $j$ from each of $s$ groups of size $n$. For full support, after fixing the blocks at most two patterns of signs per block work. The probability is at most $`2^{n-sn}\le n^{1-s}`$.

## Degree descent

On $`P_N`$ homogenize each polynomial by $`y_0`$, using its own degree. Omit identically zero comparisons with their signs recorded and likewise record nonzero constants. For each remaining homogeneous polynomial $P$ of degree $d$ fix a point where its gradient is nonzero. Such a point exists over the reals. This gives **one nonzero linear functional per polynomial** before choosing $R$. By (1) and the last probability bound choose one restriction for which none of these functionals kills $`\ker R`$.

Let $A$ range over the strictly positive combinations of all tight generators. They contain a relatively open set of $`\ker R`$ since those generators span it. Expand
```math
             P(A+t L(Y))=\sum_{j=0}^d t^j P_j(A,Y).
```
Each $`P_j`$ is homogeneous of degree $j$ in $Y$ and $`P_d=P(L(Y))`$. At least one coefficient below $d$ must be nonzero as a polynomial on $`\ker R\times V_n`$. Otherwise $P$ depends only on $R$ since every vector is $`A+L(Y)`$ for some $`A\in\ker R`$. Its derivative would then kill $`\ker R`$ at **every** point, contrary to the chosen gradient. This is the reason for retaining the entire quotient when changing labels.

Choose a single positive $A$ so that for each polynomial its first nonzero coefficient stays nonzero as a polynomial in $Y$. The excluded sets lie in finitely many proper algebraic zero sets in $`\ker R`$. A nonzero homogeneous coefficient cannot vanish throughout $`P_n`$ since the positive cone on $`P_n`$ has interior. Recurse on just these leading coefficients, of degrees at most $`D-1`$, with the same bound $M$. For degree zero there is nothing to do.

On the compact copy obtained by recursion, every retained leading coefficient has a fixed **strict** sign. Inductively only identically zero forms were removed. Choose $`t\gt0`$ small enough that after dividing by the leading power, later terms cannot change these signs anywhere on that copy. This uses a positive minimum of each absolute leading coefficient and finitely many bounded later coefficients. Use the actual input
```math
                     \frac{A+tL(Y)}{A_0+t}\ \in\ P_N ,
```
where $`A_0`$ is the constant coefficient of $A$. The denominator is positive and common over the entire copy. Thus normalization respects every homogeneous sign, the map is an affine injection, and the substituted word losses are multiplied by $`t/(A_0+t)`$. This proves (1) after composition. All maps and constants are for a restriction argument, with no precision or generation claim.

## If the comparisons are required in the interior

Take a unit reading $Z$ with an everywhere positive law avoiding all polynomial zeros except for polynomials identically zero on the unit hull. For each comparison expand its value at $`(1-\delta)W(Y)+\delta Z`$ in the parameter $`\delta`$ after the first affine embedding, including the local anchor if used. Retain the first coefficient not identically zero on the initial signed hull. Such a coefficient exists for every nontrivial comparison by evaluation at $`\delta=1`$. Its degree in $Y$ is still at most $D$. Apply the proof just given to this list. Then take $`\delta\gt0`$ sufficiently small, after all the previous choices. The signs are unchanged by the same compactness argument. All laws now admit strictly positive descriptions. The new loss equals the old one multiplied by $`1-\delta`$ plus $`\delta U_Z`$, common across the moving alternatives and bounded between zero and $`\delta`$. The ratio of this leakage to the new common scale can be made arbitrarily small.

## Verification

[degrees.py](degrees.py) checks the ordinary tight spans on three to five pairs, the signed kernel and right inverse for block sizes two and three, 240 polynomial substitutions through degree five and 5,180 proper-support estimates. [Degrees.lean](Degrees.lean) checks the ordinary and signed coefficient identities, a lower-term implication for sums and the strict-sign estimate. Its four trust-zero reports list only `propext`, `Classical.choice` and `Quot.sound`. The polynomial induction, availability of a generic choice, probabilistic bound in general dimensions and final application are hand proofs.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-words
python3 -B "$d/degrees.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Degrees.lean")
```
