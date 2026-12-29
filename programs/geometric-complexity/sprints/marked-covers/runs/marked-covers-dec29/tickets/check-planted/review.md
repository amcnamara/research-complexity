# The supplied five-sheeted cover and the other classes

**Confirmed for the assigned statement.** On the preferred $1/15$ filling $X$ of $`K\#T(3,5)`$, a constant restriction to $K$ distinguishes exactly one connected class over the base. Every other allowable labelled restriction has eight or one extensions according as its preferred longitude is trivial or nontrivial. Under the surjectivity hypothesis the number of connected classes is $1+8a+b$. One printed hyperbolic integral homology sphere carries the whole correspondence, with the asserted crossing and witness bounds.

I reviewed [planted-orbit](https://github.com/amcnamara/research-complexity/tree/f292bed5d71d7bc09ded8f9fc13ea1a0b175c131/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/planted-orbit) and its [result](https://github.com/amcnamara/research-complexity/blob/f292bed5d71d7bc09ded8f9fc13ea1a0b175c131/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/results/planted-orbit.json) at `f292bed5d71d7bc09ded8f9fc13ea1a0b175c131` under the default pin. I had already checked the original fiber counts, the conditional geometry and the signed period in this run. I knew the proposed ingredients and had seen descriptions of the transfer. The frozen tests included a longitude in the wrong part of the centralizer, nonfree relabeling on the old factor, the outside return, the removed cap, narrow width and the inverse on the actual output. Before opening the pinned proof I computed the six ordinary-closure counts below and predicted the stabilizer correction.

## A longitude test using signs of lifts

For a knot group the meridian normally generates and generates its abelianization, while the preferred longitude dies there. The filling relation $`m\lambda^{15}=1`$ thus kills the abelianization. All images in $`S_5`$ are even. The possibilities for a nonidentity meridian in $`A_5`$ have orders two, three and five. In the last two cases its even centralizer is cyclic of the same order by cycle type, so $`\lambda^{15}=1`$ would force $m=1$. The trivial meridian gives just the trivial map. The remaining meridians are double transpositions. An exterior map with such a meridian already lands in $`A_5`$ by normal generation.

For a restriction to $K$, the centralizer in $`A_5`$ is a Klein four. Here is a check of the stronger assertion $`\lambda_K\in\{1,m\}`$ independent of the parent's matrix lift.

Use five pairwise anticommuting real linear operators $`e_i`$ with $`e_i^2=1`$. For instance on basis vectors indexed by subsets $S$ of five letters, toggle membership of $i$ and multiply by $`(-1)^{|\{j\in S:j\lt i\}|}`$. Put $`v_{ij}=(e_i-e_j)/\sqrt{2}`$. This squares to one. Conjugating the five operators by $`v_{ij}`$ acts as minus the transposition $(ij)$, by expansion. Thus either sign of $`v_{ij}v_{kl}`$ for disjoint pairs acts by the permutation $(ij)(kl)$. Reversing an edge or interchanging the two orthogonal factors only changes a sign.

Cut the knot at the based meridian. Start with one signed lift of its label as above. In traversal order conjugate the incoming lift at each underpass by a lift of the known over-label, using the Wirtinger sign. Only the projected over-label matters for this conjugation. Consequently the resulting lifts satisfy all relations of the cut diagram, even when the over-arc is visited later. The two end meridians agree by the redundant closing relation in [Eisermann, Theorem 3.1 and the following paragraph, p. 319](https://msp.org/pjm/2007/231-2/pjm-v231-n2-p04-s.pdf#page=16). We get a representation into the operator group. Its action by conjugation on the $`e_i`$ recovers the original representation.

Take $m=(12)(34)$. The longitude lift must commute with $`v_{12}v_{34}`$. Either other nonidentity element of the Klein four would exchange these factors, reversing either both edges or neither. This negates their product, which is impossible. This rules out both unwanted longitude values. The same test works on the torus summand.

## Counting extensions before and after relabeling

Use the common-meridian amalgam and multiply preferred longitudes in travel order, as in [Eisermann, Proposition 2.5, p. 312](https://msp.org/pjm/2007/231-2/pjm-v231-n2-p04-s.pdf#page=9). Write $J=T(3,5)$. With $m$ fixed the $J$ side has one constant option with longitude $1$ and eight transitive options with longitude $m$.

For a short verification, use the [three-strand calculation](https://github.com/amcnamara/research-complexity/blob/40eebda28192ad2c0ecfdea52bb69413700de6cb/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/based-plat/source.md) with $p$ the product of the three input labels and $`u=p^2m^{-1}`$. Closure is equivalent to $`u^3=p^5`$. The labels are $`(m,p^{-2}mp^2,pmp^{-1})`$ and the longitude is $`p^5m^{-15}`$. If the common power is nonidentity its even centralizer is abelian, so both generators commute and the representation is constant. Otherwise $p$ has order five and $u$ order three, since $m$ has order two. Squaring permutes the five-cycles. The product $`p^2m`$ must fix two letters, so each edge of $m$ occurs in the cycle $`p^2`$ in one of two directions. Starting at the remaining letter, order the two blocks and orient each independently. This gives eight choices. They are transitive since they contain a five-cycle. [fibers.py](fibers.py) instead checks all $`15^2`$ pairs completing $m$ by propagating the ordinary braid and reading underpasses.

After imposing the slope exactly one longitude must equal $m$. Van Kampen gives just the slope quotient, so matching the labelled meridian exactly introduces no further gluing choice. When $`\lambda_K=1`$ all eight compatible caps are transitive. When $`\lambda_K=m`$ only the constant cap works. In that case the image of $K$ is perfect since its normally generating meridian lies in the commutator subgroup. A nontrivial perfect subgroup of $`A_5`$ must act transitively, as an intransitive one lies in a point stabilizer or preserves a split of sizes two and three, both solvable. This proves connectedness and exhaustion in both cases.

Fix a labelled restriction $`\rho`$ to $K$. The full orbits meeting its extension set correspond exactly to orbits of $`C_{S_5}(\mathrm{im}\,\rho)`$ on that set. Any relabeling between two extensions over $`\rho`$ fixes $`\rho`$, and conversely. The action on the extensions is free. An element centralizing a full image must fix the unique fixed letter of $m$, hence all letters by transitivity. In particular the eight extensions of the constant restriction form one class because the stabilizer of a double transposition has order eight. A representative uses constant old labels $m=(12)(34)$ with the ordinary cap tuple

```math
\big((12)(34),(23)(45),(15)(34)\big).
```

**The general count.** Above a transitive restriction the stabilizer is trivial by the same fixed-letter argument. An intransitive nonconstant restriction cannot have a common fixed letter, since all its meridians would then lie in the commuting Klein four on the remaining letters and agree by conjugacy. Its orbit sizes are therefore three and two. Evenness determines the two-letter action by the sign of the three-letter one. The image on three letters is transitive and contains a transposition, hence is $`S_3`$. The centralizer on all five letters has order two, since it preserves both orbits and only the swap on the smaller one is free to vary. Such a restriction necessarily has trivial longitude by the preceding perfectness argument.

Write $`a_T,a_I`$ for the transitive and intransitive nonconstant restriction classes with trivial longitude, and $b$ for those with nontrivial longitude. Thus

```math
\#\{\text{connected classes over }X\}=1+8a_T+4a_I+b .
```

Surjectivity implies $`a_I=0`$ and gives the requested formula. For the trefoil the eight labelled choices above one nonconstant restriction give four classes. This is why the labelled calculation by itself cannot justify multiplying every class by eight.

## Checking the actual composition

Write $s=2q$ and take the first strand under the second at a positive letter. Downward geometric labels transform by $`R(x,y)=(y,y^{-1}xy)`$ and the negative crossing is its inverse. Use ordinary based Wirtinger paths on the viewing side. An adjacent closing pair has product one.

**Outside return.** Append $`(1,2,\ldots,s-1)`$ to the input $`\beta`$. This moves the first strand behind every other one. The last adjacent bottom cap now joins the old last strand to that return, which can be slid outside behind the other caps. Its endpoints and the rest of the braid are fixed during the slide. If the old lower labels are $`u_1,\ldots,u_s`$, propagation sends them to

```math
(u_2,\ldots,u_s,H^{-1}u_1H),\qquad
H=u_2\cdots u_s=u_1^{-1}.
```

The last identity holds even before testing closure because $R$ conserves the ordered product and the top caps make it one. Thus all shifted bottom equations reappear exactly, including for $q=1$. At the seam the label in position $s-1$ is $`u_s`$. Using an arbitrary old top label instead can fail.

**Insertion and inverse.** Add two pairs at the right and insert

```math
(1-s,\ s,\ s-1,\ -s-1,\ s+2,\ s+1)^5
```

below the rotation. Indices here are signed letters. This replaces the last bottom cap by a knotted arc. On its six strands the substitution $`j\mapsto (-(2j-1),2j,2j-1)`$ sends a return under the two downward strands and back into its lane. See [Cavicchioli and Lambropoulou v2, equation (1) and Theorem 3.2](https://arxiv.org/pdf/2308.07291v2#page=5). The ordinary closure is $`(1,2)^5`$ on three strands. A sphere around the new arc meets just the two old strands at the seam. Closing either side restores the removed cap on that side. This is the desired connected sum.

For an arbitrary action closing at the bottom, the first $q-1$ old pairs are untouched after the rotation and already close. The product of all $s$ old entries there is one. Cancellation forces the omitted pair to close, furnishing precisely the first cap of the new block. This works also when the prefix of $q-1$ pairs is empty. Restriction therefore recovers both old actions. Conversely keep the $q$ old top labels and append just the second and third downward labels of the ordinary torus triple. The [return calculation](https://github.com/amcnamara/research-complexity/blob/40eebda28192ad2c0ecfdea52bb69413700de6cb/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/based-plat/source.md) accounts for every upward strand. At a replaced ordinary letter the return multiplier is $`x^{-1}v`$ for old and new first labels $x,v$ of that pair of lanes. It is the change in their running prefix product ending on that lane. These multipliers telescope to one on an ordinary closed tuple. Conversely closing the return pairs from left to right forces the ordinary outputs to equal their inputs. This gives both composites on labels and on the based longitude.

Choose the seam port as common meridian, following the orientation of the sum. Reversing travel inverts the peripheral pair and preserves the slope. If the prescribed orientation enters from the other side, the torus knot is invertible by simultaneous complex conjugation on the unit three-sphere in $`\mathbb C^2`$. One may also read the same diagram in reverse, using inverse ordinary meridians and reversing the order of the longitude factors. The evaluated meridians here are involutions or identities and the two longitudes are powers of the same meridian. For an original common path at a different port, take the underpass prefix $D$ on $K$ to the seam. It changes $`(m,\lambda_K)`$ by $`D^{-1}(\,\cdot\,)D`$. Conjugate the whole attached tuple by this same word and undo the change on return. Explicit whiskers are carried as words. The choices involve only paths in the given diagram.

**One hyperbolic output.** I checked the composition against [the geometry proof](https://github.com/amcnamara/research-complexity/blob/40eebda28192ad2c0ecfdea52bb69413700de6cb/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/one-filling/proof.md), [the actual printer](https://github.com/amcnamara/research-complexity/blob/40eebda28192ad2c0ecfdea52bb69413700de6cb/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/one-filling/filling.py) and [the signed period proof](https://github.com/amcnamara/research-complexity/blob/40eebda28192ad2c0ecfdea52bb69413700de6cb/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/framed-period/period.md) at `40eebda28192ad2c0ecfdea52bb69413700de6cb`. Set

```math
h=q+2,\qquad t=|\beta|+2q-1+30,\qquad B=\max(4,h),\qquad L=t+B-h .
```

Only $q=1$ needs a new top pair. Append one positive crossing at $2h$ after the insertion. This is a curl on the right. The final four labels change from $`(u,v,c,c^{-1})`$ to $`(u,c,c^{-1}vc,c^{-1})`$, so closure forces $`c=v=u^{-1}`$. The extra label is obtained by propagation and deleted in the inverse.

Each of the $L$ letters occupies its own even-index then odd-index pair of rows with all other slots empty. Add a center of $4B-1$ rows and the reflected prefix with empty slots. Replace each prefix entry $`e\in\{-1,0,1\}`$ and its reflected partner by $240+e$ and $120e-240$. Use $-120$ in the center except for $-240$ on the middle row. Every residue modulo $60$ is correct. There are at most $B$ slots per row and $360$ crossings per slot. Thus the literal crossing count satisfies

```math
C\le 360B\big(4(L+B)-1\big)\le1440B(L+B).
```

Here are the geometric hypotheses behind the application.

* Even changes preserve the knot wiring. Reflection colors modulo $121$ at a crossing update by $`(x,y)\mapsto(y,2y-x)`$. Its $j$th power adds $j(y-x)$ to both entries. The reflected partner undoes its prefix slot since the sum is $121e$. In the center $-120$ acts as one positive crossing per slot and the merged row acts as two. The unmerged center consists of two positive reversals of the $2B$ strands, each pair crossing once per reversal. Their composite conjugates each label by the total product, which is one on top cap assignments. Hence all $`121^B`$ reflection assignments close. A $j$-bridge sphere gives $j$ meridional generators by the two trivial tangles, so there are at most $`121^j`$ such maps. The displayed sphere realizes bridge number $B$.
* The $4(L+B)-1$ physical rows start and end on even indices. All magnitudes exceed three. [Johnson and Moriah, Theorem 1.2 and Definition 2.2](https://msp.org/agt/2016/16-6/agt-v16-n6-p08-p.pdf#page=2) with length $4(L+B)$ give disk distance $`\lceil 2(L+B)/(B-2)\rceil\gt2`$. The minimal sphere therefore meets [Jang, Corollary 1.5](https://msp.org/pjm/2014/267-1/pjm-v267-n1-p04-s.pdf#page=4), which includes hyperbolicity of the knot exterior.
* The exceptional meridian $(1,0)$ gives the three-sphere. Its distance from the preferred slope $(1,15)$ is $15$, greater than the bound $8$ in [Lackenby and Meyerhoff, Theorem 1.2](https://arxiv.org/pdf/0808.1176v1#page=1). This particular closed filling is hyperbolic. Trivial first homology and orientable duality give integral homology of the sphere.

**All actions and words.** On either filling the image lies in $`A_5`$ of exponent $30$. For a two-strand slot with product $g$, a positive full twist conjugates both labels by $g$ and appends $`x^{-1}g`$ to the downward raw path on strand $x$. Iteration telescopes to $`x^{-j}g^j`$ for $j$ full twists, also for negative $j$ by cancellation. At $j=30$ each raw product is one. Both travel directions therefore agree through corresponding slots. Each change in writhe is a multiple of $60$ since the product of strand directions is constant inside a slot. The preferred correction, port labels and slope test agree.

Copy the stabilized top tuple, then propagate. Conversely propagate the output top tuple on the short word, undo the forced curl, and split at the seam. Every step is invertible on valid tuples, including the trivial one. The original generators and the new ones are words in each other under these maps. Thus image and transitivity agree. All steps commute with one simultaneous sheet change, so the maps preserve and reflect equivalence over each fixed base and carry the supplied orbit and its full complement.

For each original diagram arc print its name at a retained cut above or below the corresponding letter, with the orientation sign. The original outside cap uses its old port. A torus arc can use the downward port immediately before or after its three-letter replacement. Other specified basings use the same translated conjugators throughout. Every mark therefore has its actual permutation in a common labeling. With $W$ literal input letters including paths and separators, even repeating a seam path per letter costs $O((W+1)(t+B+1))$ letters. The diagram itself depends only on the unmarked input. Strand and cap data count in the literal input size, including on an empty shifted braid. Each action scan is linear in the diagrams in fixed-degree group operations. The $B$ top permutations have lexicographic indices $0$ through $119$, costing exactly $7B$ bits with the output diagram known. Reject unused codes, check the caps, slope and transitivity, and compare all $120$ simultaneous relabelings for equivalence. This is a witness size and verification bound.

## Prior results and coverage

The [archived argument](https://github.com/amcnamara/research-complexity/blob/a5aaee55e9f1cfc20e8d7f804727ce1673a881d6/branches/unmarked-icosahedral-fillings.md#L13-L35) already has the involution filter, the local torus counts and the planted class on the original surgery. The general peripheral obstruction is classical. Compare [Kurlin and Lines, Theorems 1.4 and 1.5, p. 722](https://kurlin.org/projects/homomorphs_link_groups.pdf#page=4) and [v2, p. 3](https://arxiv.org/pdf/math/0509514v2#page=3) on commutation and the Pontryagin product. The operator proof above computes the exclusion directly.

[Kuperberg and Samperton, 2018, Corollary 1.3](https://msp.org/gt/2018/22-6/gt-v22-n6-p10-s.pdf#page=4) concerns existence of a connected cover on a homology sphere. Their [knot theorem, v1, Theorem 1.1](https://arxiv.org/pdf/1907.05981v1#page=1) includes a smaller-class promise on special inputs. The statement checked here takes the braid as given, without invoking that reduction. [Samperton v4, Corollary 3 and Proposition 10](https://arxiv.org/pdf/2201.00857v4#page=9) uses periodic plat inflation for invariants. [Gilmer, Propositions 2.8 and 2.12](https://msp.org/agt/2007/7-4/agt-v7-n4-p04-p.pdf#page=7) gives the unmarked exponent quotient mechanism for common rational surgery labels. The specific additional test here is the pointed identification on one printed hyperbolic filling, with an inverse on all labelled tuples and a common dictionary for marks.

On 29 December 2026 I compared local semantic history, the published program index, scholarly and external searches on planted covers, longitude images, knot colorings and peripheral obstructions. I checked the cited primary statements. The shared snapshots were arXiv 316 through 29 December, S2AG CS v2 of 10 November 2026 with citing years from 2020, and Crossref to arXiv of July 2026. I checked incoming and outgoing records under preprint and journal identifiers for Eisermann, both Kuperberg–Samperton papers and Samperton. For example, Semantic Scholar returned $13$ citations and $56$ references for the first cover paper. OpenAlex had $21$ and $13$ incoming records for the two Kuperberg–Samperton journal identifiers. The Kurlin–Lines v2 refresh returned five incoming records and lacked outgoing coverage. The filtered snapshots, unreconciled editions and possible effective imitation results leave priority open.

## Reproduction

Run from the repository root with Python 3.12 or later. The printer comparison ensures the version imported by [seam.py](seam.py) matches the dependency. The Lean replay uses the pinned Lean 4.19.0 toolchain and built mathlib commit `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math checkout.

```sh
set -e
t=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets
d="$t/check-planted"
git diff --exit-code 40eebda28192ad2c0ecfdea52bb69413700de6cb -- "$t/one-filling/filling.py"
python3 -B "$d/fibers.py"
PYTHONPATH="$t/one-filling" python3 -B "$d/seam.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Orbit.lean"
)
node graph/github_math.cjs "$d/review.md"
```

* [fibers.py](fibers.py) gives $1,5,9,2,13,2$ connected classes for the unknot and $T(2,3),T(2,5),T(3,5),T(2,15),T(3,-5)$ respectively, each with the added $J$. In the mixed case the nonconstant restriction orbits give four and eight classes.
* [seam.py](seam.py) reads the literal printer output. It first checks each run on all $225$ ordered double-transposition pairs for both endpoint labels, both corrected paths and the physical permutation. It then contracts these runs and tests **every** double-transposition top tuple of the output with fixed seam $m$, before imposing any old closure equations. The accepted tuples match exactly those from the shifted input and ordinary torus closure. The script independently reads all literal crossings for one representative of every class and the trivial map, checking both orientations, intermediate cuts and the witness encoding.

| $q$ | Shifted braid $`\beta`$ | Printed crossings | Tested at $m$ | Accepted at $m$ | Connected classes |
|---|---|---:|---:|---:|---:|
| $1$ | Empty | $112812$ | $3375$ | $8$ | $1$ |
| $1$ | $(-1,-1,1)$ | $123011$ | $3375$ | $8$ | $1$ |
| $2$ | $(-2,1,3)$ | $126014$ | $3375$ | $40$ | $5$ |
| $2$ | $`R_2^{15}`$ followed by inverse rotation | $175105$ | $3375$ | $104$ | $13$ |
| $3$ | $`R_2^3R_4^5R_4R_3R_5R_4R_2^2`$ followed by inverse rotation | $241224$ | $50625$ | $16$ | $2$ |

The third case has $32$ accepted tuples with the seam color absent from the old upper tuple. In the last test I initially expected nine classes in error. The nonconstant restriction has nontrivial longitude, so only the constant cap fits. Both independently computed sets gave two classes including the supplied one.

[Orbit.lean](Orbit.lean) proves the stabilizer criterion `same` and the exact cardinality factor `count` for equivariant restriction with a free full action. Both print `propext`, `Classical.choice` and `Quot.sound`. The group facts, peripheral interpretation, diagram argument and geometric application are human proofs. I also ran the pinned parent Python checks and Lean file with the cited printer revisions. No premise failed for the assigned statement. The separate compiler, short-trace criterion and optimization claims are outside this verdict. A further test would ask whether a supplied orbit can still be distinguished if the designated old ports are forgotten.
