# Independent check of the two facet trace bounds

I checked the [complete pinned parent](https://github.com/amcnamara/research-complexity/blob/818a7b2b4290e21e407b4fead4c8ea82230b19ee/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/results/cv-micro.json) `cv-micro` at `818a7b2b4290e21e407b4fead4c8ea82230b19ee` for the two claims in [steps.md, lines 78–110](https://github.com/amcnamara/research-complexity/blob/818a7b2b4290e21e407b4fead4c8ea82230b19ee/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-micro/steps.md#L78-L110). The new freeze records my earlier `cv-check` review of the transfer note and exposure to the opening assignments. I had seen neither the rank argument nor a verdict on it.

* **Uniform rank cap confirmed.** For every prescribed edge, one nonzero $`w_0`$ fixed before either lift suffices. If the least mixed selecting ranks of all eligible relative facets are at most $r$, then $`(1+r)\log_2^3(1+m)=\Omega(n)`$ with an absolute constant.
* **Number of distinct traces confirmed.** For fixed $`p\gt2`$ and $`m\le n^p`$, at least $`2^{\Omega_p(n/\log_2^2 n)}`$ distinct eligible traces have $`s_Y=\Omega_p(n/\log_2^3 n)`$.

Here $`C_n`$ is the hull of the vectors $`p(x)`$ of singles and unordered pair products of binary words. Both statements use one real pair $`R=C_n+Q`$ for all objectives and ties. The lifts of $Q$ and $R$ cost $a$ and $b$ original inequalities respectively, with $`m=a+b`$, free equations and possibly unbounded fibers. The results apply anew after arbitrary redesign. They give no upper bound on these ranks for general presentations.

Take any finite $`T\subseteq Q^{w_0}`$ meeting $`Q^w`$ whenever $`C_n^w=e`$ in the prescribed open neighborhood. Fix $`c\in e`$ and one paired column of preimages for each $q$ and $`c+q`$ throughout. A relative facet of $`R_0=R^{w_0}`$ is eligible when its target summand contains $e$ and its trace on those columns is nonempty. A selector is any subset of rows from either or both lifts whose simultaneous tightness picks out exactly that trace. The minimum $`s_Y`$ charges the rank on the paired hidden differences $H$ defined below.

## First adverse test

On the binary cube, take paired columns with visible coordinates $q$ and $`c+q`$ and no hidden coordinates. Then $`H=0`$, yet choosing subsets of the coordinate lower bounds on $q$ gives $`2^d`$ different intersections in dimension $d$.

Next let $`q=(x,y,z,t)`$ range over the binary four-cube and append the same hidden entry $`u=xy`$ on both sides. A mixed second difference in $x,y$ at fixed $z,t$ gives a pure diagonal hidden direction. It spans $H$ since the two hidden entries always agree. Slacks $`u+z`$ on one side and $`u+t`$ on the other, undoing the visible translation, agree on hidden differences. Either alone misses a condition required for their simultaneous zero set $`u=z=t=0`$.

These tests concern the row reduction only. A basis on $H$ alone can lose the trace. The parent takes a basis on the **whole span of paired differences** after combining the selected rows. The key input that makes this affordable is the large affine dimension of the terminal trace.

## From terminal traces to facets

Write $`D=n(n+1)/2`$. For an exposed face $X$ of the sum, its inverse image under addition is the product of the exposed summand faces $`C_X`$ and $`Q_X`$. Each summand has a nonnegative support gap and their sum must vanish. Thus inclusion preserves inclusion of the summand faces. For a face $X$ of $`R_0`$ retaining $e$ in its target summand, the trace $`T_X=\{q\in T:c+q\in X\}`$ equals $`T\cap Q_X`$ for every fixed $`c\in e`$.

Suppose there are $N$ distinct nonempty terminal traces on faces $`X\subseteq R_0`$ retaining $e$, each of affine dimension at least $`D-K`$. I verify this input below. Since $`c+T_X\subseteq X`$, each $X$ has relative codimension at most $K$ in $`R_0`$. Inside the affine hull, a basis of the relative facet normals tight throughout $X$ recovers $X$ by intersection of the corresponding facets. Consistency at a point of $X$ recovers all other tight equalities in the affine hull. This uses at most $K$ facets, or none for $`R_0`$ itself. Each contains $X$, hence is eligible, and their traces intersect to $`T_X`$. The trace of the root is $T$.

Every such facet has a selector. It is a face of $R$, exposed by a small perturbation of $`w_0`$ within the objective space. Its preimage is a nonempty face in the positive lift, determined by the inequalities tight at a relative interior point. Their common tightness selects exactly the required columns even with lineality. For the fixed list the minimum rank depends only on the subset selected.

Fix an integer threshold $`u\ge0`$. Let $F$ count **distinct** eligible traces with minimum rank above $u$. Record each above-threshold trace used in a terminal intersection by its index among these $F$. For the remaining facets take any selectors of rank at most $u$ and pool their original indices from the two disjoint row lists.

Let $L$ be the span of all paired differences. On $L$ the two visible maps coincide with one linear map $P$ since $c$ cancels. So $`H=\ker P`$. Each projection of $H$ onto one side gives its full observed hidden subspace, by taking the same coefficients on the paired differences. The joint kernel need not be a product. For the pooled slack difference map $M$ on $L$, subadditivity gives $`\mathrm{rank}(M|_H)\le Ku`$. All differences within $`T_X`$ lie in $`\ker M`$, so $`\dim P(\ker M)\ge D-K`$. Rank-nullity gives

```math
 \mathrm{rank}\,M
 =\mathrm{rank}(M|_H)+\mathrm{rank}\,P-\dim P(\ker M)
 \le Ku+K.
```

This pays the visible loss once. Retain a basis of the pooled rows on $L$. Subtracting any terminal column, where every pooled slack is zero, makes the linear dependencies valid for the affine slack values on the entire list. Hence the basis suffices to recover the pooled zero set. Intersect it with the recorded traces. The result is exactly $`T_X`$, with no need to know which facet used which rows. Repeated traces and repeated indices need no extra labels.

With $`B(v,j)=\sum_{i=0}^j\binom vi`$, this gives the parent's (12) and the simpler bound

```math
 N\le B(m,K(1+u))B(F,K)
 \le (1+m)^{K(1+u)}(1+F)^K. \qquad (1)
```

## Why the terminal input holds for the given list

I used the two-position case of [shallow.md](https://github.com/amcnamara/research-complexity/blob/818a7b2b4290e21e407b4fead4c8ea82230b19ee/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-micro/shallow.md#L47-L129) with the [trace modification in ranks.md](https://github.com/amcnamara/research-complexity/blob/818a7b2b4290e21e407b4fead4c8ea82230b19ee/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-micro/ranks.md#L5-L41). The change from a whole maximizing face to a finite list matters in the next two checks.

### Fixed objective and boundary ties

Bit complements and permutations act affinely and invertibly on the display. For endpoints differing only at bit $j$, first toggle every other bit by $`x_j`$. The product of two toggled bits becomes $`x_ix_l+x_j-x_ix_j-x_lx_j`$, and a toggled bit times $`x_j`$ becomes $`x_j-x_ix_j`$. The resulting affine map is an involution since the displayed words of weights zero, one and two affinely span the ambient space. This makes at least two bits differ for large $n$. Transform $`C_n,R`$ affinely and $Q$ by the linear part, preserving the sum, the kernel on differences and the row lists.

Write the endpoints as $`(1,0,A),(0,1,B)`$ on bits $`(s,d,z)`$. The score $`-sd-s\,d_H(z,A)-d\,d_H(z,B)`$ has a nonzero $`sd`$ coefficient and ties just these words with the base $`s=d=0`$. Here $`d_H`$ is Hamming distance. Pull back its linear part for $`w_0`$. For affine scores on the base use $`J=1-s-d`$ for the constant and $`\beta=p(z)-s p(A)-d p(B)`$ for the coordinates. These extensions vanish at the endpoints. Linear parts suffice for objectives.

Every objective in the open neighborhood retaining both endpoints is a limit there of objectives exposing just $e$. Add a vanishing positive multiple of an objective exposing $e$. A constant subsequence of representatives from finite $T$ yields a maximizer at the limit. Each successive small perturbation below can keep all strict losers out on all three visible polytopes by finiteness of their vertices. Hence traces stay nested. This works even if $T$ has extra points or consists of nonvertex representatives.

### Obstruction on a trace

Take the least positive $g$ with $`(3/2)^g\gt 2b+1`$ and $`k=g(g+1)/2`$. At a test price $w$ let $`V=\mathrm{span}(T_w-T_w)`$ for $`T_w=T\cap Q^w`$. Consider linear combinations of $`\beta`$ annihilating $V$. The required obstruction is that, after the indicated base restrictions keeping both endpoints, these forms cannot read $k$ free raw bits up to a common constant vector on every surviving base word.

Indeed, suppose they did. On binary triples $`ij-2iv-2jv+3v`$ is nonnegative and vanishes precisely at $`v=ij`$, by the two cases for $v$. Label $g$ slots by single bits and the others by pairs. Imposing zero total penalty on these triples leaves at least one base word for every assignment of the $g$ single bits, with the remaining slots equal to the pair products. On these words the vector of readings is $`X=p(x)+d_0`$ for a common offset $`d_0`$. Pinning bits and imposing the zero penalties both use scores normalized to have base maximum zero and extended as above. Call the restricted price $`w'`$.

For nonempty $`I\subseteq[g]`$, let $`\eta_I`$ sum its singles minus twice its internal pairs. The increment

```math
 \eta_I(X)-(1+\eta_I(d_0))J
```

vanishes at both endpoints and equals $`-(1-j)^2`$ at the surviving base words, where $`j=\lvert I\cap\mathrm{supp}(x)\rvert`$. Its sufficiently small positive perturbation still has a negative-side maximizer in $`T_{w'}`$. On that list $X$ is constant because $`T_{w'}\subseteq T_w`$ and the readings annihilate $V$. For $`1+\eta_I(d_0)\ge0`$, any one representative minimizing the linear part of $J$ on this list works for the entire class. For the negative sign use a maximizer instead. Either works at zero. Constancy on the entire negative face would be unjustified.

Within each sign class, add its common representative to one surviving base word per $x$, and take fixed positive lift preimages. These auxiliary columns only test the positive lift. They never replace the paired columns used for selection. The support gaps divided by the perturbation size are $`(1-j)^2`$. Each supporting gap is a nonnegative combination of the original $b$ slacks on the equation space. Indeed, at a point of equality the objective restricted to the equation directions lies in the cone of active normals. Separation from that finitely generated cone would give a small feasible improving displacement. Equality fixes the constant. This argument allows unbounded fibers.

**External premise.** The parent cites the valid-set bound in the corrected Kaibel–Weltge v6 proof of Theorem 1. I checked the required rectangle consequence by the following argument using only the pinned statement. Each slack and its multipliers give a nonnegative term of rank at most one, hence a rectangle of positive entries, possibly empty. Over the two sign classes and the extra all-ones row indexed by the empty set, at most $`2b+1`$ rectangles cover all $`3^g`$ disjoint pairs and avoid singleton intersections.

For one such rectangle, delete the last element and let $`D_{00},D_{10},D_{01}`$ be the projected disjoint pairs of the indicated last-bit types. The latter two sets are disjoint, since crossing their lifts of a shared pair would give intersection size one. Each of $`D_{00}\cup D_{10}`$ and $`D_{00}\cup D_{01}`$ is the disjoint part of a singleton-avoiding rectangle on one fewer element. For the first union allow either last row bit and fix the last column bit to zero, and reverse the roles for the second. Their sizes sum to at least the sum of all three original sizes since the two overlaps with $`D_{00}`$ are disjoint. Induction from one pair at size zero bounds the original count by $`2^g`$. This contradicts the choice of $g$ and checks the exact premise used here without relying on the stronger whole-face reading.

### Simultaneous restrictions and the dimension count

For a vector of the permitted readings quadratic on $v$ free raw bits, the nonconstant coefficient rank is at most $`9vk`$. A star consists of the coefficient vectors of the quadratic terms involving one specified bit. Here is my check of the simultaneous restriction in lines 47–65 of `shallow.md`.

* If the bound fails, $`2k`$ successive stars of incident pair coefficients can each add at least $`6k`$ dimensions. Stopping sooner would give at most $`2kv+6kv`$ pair dimensions from the chosen stars and the remaining stars modulo them, plus at most $v$ singles.
* Mod out the internal pairs and singles of the chosen indices. The total decrease in successive increments telescopes to at most $`2k^2+k`$. Each decrease from at least $`6k`$ to below $`2k`$ costs more than $`4k`$, so at least $k$ good stars remain.
* Keep $k$ good indices and pin the other chosen ones to zero. For each kept star, modulo the internal space and all preceding stars, at least $`2k`$ outside columns are independent. Of all outside bit assignments, at most a $`2^{-2k}`$ fraction make its effective linear column zero, by conditioning on the other bits. Since $`k2^{-2k}\lt1`$, one common assignment avoids every failure. The last nonzero term of any dependence would contradict this condition. Internal quadratic terms are gone, so a left inverse would read $k$ free bits up to translation, already ruled out.

Use $`t=\lfloor n/2\rfloor`$ selectors, $`\rho=\lceil\log_2(t+1)\rceil`$ count bits and $`h=\lfloor(n-3-t-\rho)/2\rfloor`$ two-position blocks. Assume $`k\le h/2`$. In the first base restriction of [shallow.md, lines 83–101](https://github.com/amcnamara/research-complexity/blob/818a7b2b4290e21e407b4fead4c8ea82230b19ee/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-micro/shallow.md#L83-L101), switch zero forces all payload bits off and leaves every selector assignment with its representable count. Switch one forces count zero and exactly one selector on. The second score leaves the former mode unchanged. In the latter mode the two single-position choices score zero and minus two respectively, and the empty and full prefixes score zero. Thus each block allows precisely the prefixes of its chosen order. The $`2^{th}`$ order arrays can use common perturbation sizes since the family is finite.

Fix the direction space $V$ of one resulting trace. The annihilator of $V$ within the mixed selector-payload forms has a reduced row basis. For one selector its pivots meet at most $`k-1`$ blocks. Otherwise retain that selector alone in payload mode and the two adjacent prefix lengths straddling one pivot per chosen block, pinning all other bits consistently. The pivot columns give the identity on $k$ freely varying bits, with offsets from fixed positions. These are exposed base restrictions keeping the endpoints. This violates the trace obstruction.

Prices with the same $V$ differ only by a mixed form annihilating $V$, since the perturbation sizes agree. If the arrays agree on the pivot blocks, their difference has zero pivot entries and thus vanishes. The mixed coefficients are independent by restriction to the unrestricted base and distinguish the orders. There are at most $`2^{t(k-1)}`$ arrays per $V$. Different directions require different traces, giving at least $`N=2^{t(h-k+1)}`$ traces.

Intersect $`V^\perp`$ with the span of the selector pairs, mixed pairs and payload pairs from distinct blocks. The discarded dimension is at most $`E=D-\binom t2-2th-4\binom h2`$.

1. In the selector-only mode the coefficient projection to selector pairs has rank at most $`9tk`$ by the simultaneous restriction above.
2. In its kernel take a pivot basis of the cross-block coefficient projection and lift it back. With one selector active choose independently one of the two positions per block and retain the adjacent prefixes around it. The varying bits are free. Only pairs of chosen positions contribute quadratic terms. Each pivot survives with probability $`1/4`$ and surviving pivot columns remain independent. Each restriction has at most $`9hk`$ such columns, so the projection rank is at most $`36hk`$.
3. The mixed remainder has dimension at most $`2t(k-1)`$ by the pivot test.

Consequently the same traces counted above have dimension at least $`D-K`$ with

```math
 K=E+9tk+36hk+2t(k-1).
```

## Rates and quantifiers

Put $`\lambda=\log_2(1+m)`$. The positive image contains a translate of the full-dimensional target, so $`b\ge D`$. Indeed, on the equation directions every common kernel direction of the positive rows generates a feasible line through a feasible point. Bounded image forces its projection to vanish. This gives $`\lambda\ge\log_2(1+D)`$ and the minimal $g$ above gives $`k=O(\lambda^2)`$ with absolute constants.

**First bound.** If $`k\gt h/2`$, already $`\lambda=\Omega(\sqrt n)`$, which suffices even at $`r=0`$. Otherwise $`t,h=\Theta(n)`$, $`\log_2 N=\Omega(n^2)`$ and $`E=O(n\log n)`$ since $`t+2h=n-O(\log n)`$. Hence $`K=O(n\lambda^2)`$. Use $`u=\lfloor r\rfloor`$ so $`F=0`$ in (1). This gives $`\log_2 N\le K(1+r)\lambda`$ and proves the absolute bound without a polynomial budget.

**Second bound.** If $`m\le n^p`$ then $`k\le h/2`$ eventually and $`K=O_p(n\log_2^2 n)`$. Set

```math
 u=\left\lfloor\frac{\log_2 N}{2K\lambda}\right\rfloor-1 .
```

For sufficiently large $n$ this is positive and $`\Omega_p(n/\log_2^3 n)`$. The first factor of the upper bound in (1) is at most $`\sqrt N`$. Hence $`\log_2(1+F)\ge(\log_2 N)/(2K)=\Omega_p(n/\log_2^2 n)`$. This forces the claimed number of distinct traces, each with minimum rank above $u$. Multiplicity of facets over one trace cannot increase this count.

## Verification boundary

I verified the hashes of all nine pinned files and replayed [Micro.lean](https://github.com/amcnamara/research-complexity/blob/818a7b2b4290e21e407b4fead4c8ea82230b19ee/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-micro/Micro.lean) and [Steps.lean](https://github.com/amcnamara/research-complexity/blob/818a7b2b4290e21e407b4fead4c8ea82230b19ee/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-micro/Steps.lean) from the pinned Git blobs on Lean 4.19.0 with `--stdin --trust=0 -DwarningAsError=true`. All nine `#print axioms` reports listed only `propext`, `Classical.choice` and `Quot.sound`. Relevant formal coverage includes the two-map rank bound, compression given a common zero and counting given injective labels. The joint label argument, trace geometry, rectangle application and rate estimates above are hand checks. The other parent claims are outside this verdict.
