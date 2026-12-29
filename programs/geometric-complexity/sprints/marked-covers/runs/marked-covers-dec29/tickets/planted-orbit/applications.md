# The supplied cover and signed scores on the printed filling

**Candidate for the planted obligation.** With the [source construction](source.md) and the published plat arguments below, one explicit closed hyperbolic integral homology sphere carries the supplied five-sheeted cover and all alternatives, with mutually inverse maps on labeled actions. Separately, one such sphere per length carries all signed pairwise objectives with every tie and every original fiber size. The two applications have different inputs. No score or supplied action is used to choose the output diagram. The maps act on given actions and do not search for a second action or for an optimizer.

## Exact interface and dependencies

I used the following files together at `40eebda28192ad2c0ecfdea52bb69413700de6cb`. The local contributions here are the [criterion and obstruction](dictionary.md), the [archived input audit and cap attachment](source.md), and the composition and tests below.

| Published input | What is used |
|---|---|
| [MARKS](../based-plat/source.md) and [printer](../based-plat/plat.py) | One torus block, the meridian and ordered longitude identities and, for scores, the chain of blocks with paths and literal words |
| [TWIST](../framed-period/period.md) | Physical path products, cut labels, writhe correction and the inverse for congruent slots |
| [METRIC](../one-filling/proof.md) and [printer](../one-filling/filling.py) | Width stabilization, polynomial literal rows and proof for the actual surgery |
| [CHECK](../check-fibers/review.md) | Independent confirmation of the original response and fiber computation at `a5aaee55e9f1cfc20e8d7f804727ce1673a881d6` only |

Use adjacent caps with inverse geometric labels, a common front basepoint, and $`R(a,b)=(b,b^{-1}ab)`$ at a positive letter. On the archived input, follow the physical strand ending at the first seam port backward to choose the downward top port. This determines the orientation before any colors are given.

**What the geometry must deliver.** For a source of $h$ pairs and $t$ letters, let $`b=\max(h,4)`$ and $`L=t+b-h`$. At each right stabilization from width $j$ add the pair and append one positive crossing at $2j$. Each old action extends uniquely by taking the new top pair $`(v,v^{-1})`$ with $v$ the last old bottom label. Indeed the four last entries $`(u,v,c,c^{-1})`$ become $`(u,c,c^{-1}vc,c^{-1})`$, so bottom closure forces $`c=v=u^{-1}`$. Restricting recovers all old top labels. This is the curl isotopy from METRIC and preserves the preferred peripheral pair at the old cut.

Use the reflected rows of the cited printer with period $P=60$. Their $`4(L+b)-1`$ rows contain one slot for each old letter in its own pair of prefix rows. Every other slot is initially empty. All new signed exponents are congruent to the old ones modulo $P$. The two cuts bounding each **pair of rows** read the old tuple immediately before and after that letter. The remaining rows are included in the closure and longitude. For stabilized signed index word of exponent sum $w$, the actual crossing number of the printed diagram, counting repetitions, is

```math
C=4P(2b-1)(2L+b)+(1-2P)w\le24Pb(L+b).
```

Here $w$ uses letter signs, not the oriented writhe. A literal list with caps, orientation, slope and base port costs $`O((C+b)\log(b+2))`$ bits. The hypotheses used for the geometric conclusion are exactly the following chain in METRIC.

1. The reflected prefix and central full twist close all $`(2P+1)^b`$ reflection assignments. This certifies actual bridge number $b$. All box magnitudes are at least four and the wiring preserves a single component.
2. [Johnson and Moriah, Theorem 1.2 and Definition 2.2](https://msp.org/agt/2016/16-6/agt-v16-n6-p08-p.pdf#page=2) with length $`4(L+b)`$ give ordinary disk distance $`\lceil 2(L+b)/(b-2)\rceil\gt2`$. [Jang, Corollary 1.5](https://msp.org/pjm/2014/267-1/pjm-v267-n1-p04-s.pdf#page=4) then applies to the minimal bridge sphere and gives a hyperbolic knot exterior.
3. Use slope $`(1,15)`$ in the positive meridian and preferred longitude basis. It has distance fifteen from the exceptional meridian giving the three-sphere, exceeding eight in [Lackenby and Meyerhoff, Theorem 1.2](https://arxiv.org/pdf/0808.1176v1#page=1). Thus this particular closed filling is hyperbolic. Killing the meridional generator in abelianization and duality give integral homology of the sphere.

These are geometric inputs to the application. No inference of hyperbolicity from colorings alone, numerical volume, a double branched cover, or a choice among several possible outputs is required. If the geometry lemma is withheld, the action conclusions below still hold on the printed integral homology sphere but the hyperbolicity promise would be missing.

## Why the entire action returns

Every $`S_5`$ action of either filling lands in $`A_5`$ by the homology calculation, independently on each side. Its exponent divides 30. In a slot with inputs $a,b$ and $g=ab$, after $2j$ signed half twists the original strand of color $x$ has downward transport $`x^{-j}g^j`$ and label $`g^{-j}xg^j`$. This follows by multiplying the two underpass rules and iterating in either direction, as proved in TWIST. At $j=30$ the transport is the identity on **each** strand. Congruence modulo 60 thus preserves both raw products, their inverses on backward passages, the endpoint permutation and all cut labels. The writhe change is a multiple of 60 because the pair of orientation signs only swaps within a slot. The raw longitude corrected by the meridian to minus the writhe therefore agrees at the chosen seam. In particular $`m\lambda^{15}=1`$ holds on one side exactly when it holds on the other.

The forward map stabilizes as above and propagates the same top tuple on the new word. For the inverse, take an arbitrary output action, keep its top tuple, repropagate on the stabilized old word and remove any new pairs in reverse order. The equal closure and slope tests prove that this always works. Uniqueness of each propagation proves both composites equal identity on labels. The old and new tuples generate the same subgroup since the stabilization entries are words in the old tuple. All steps commute with a common relabeling. For the original written marks, take the corresponding retained cut arc, inverting for a change between geometric and ordinary meridians when necessary. This yields equality of actual permutations in one labeling before taking any trace. No corresponding curve needs to be recognized as a summand longitude in the new manifold.

### Supplied class

For the shifted $2q$-strand braid $`\beta`$ in [the audit](source.md), use

```math
h=q+2,\qquad t=|\beta|+2q-1+30.
```

Print the indicated constant tuple with its active cap, appending the forced last pair if $q=1$. This specifies the first cover on the output. To recover **any** action on the archived presentation, use the inverse above, keep the first $q$ entries, read the seam and the product of the cap triple, and apply the formulas in the audit. An output alternative returning to the supplied orbit would, on applying the forward equivariant map, already have belonged to that orbit. The same argument in the other direction prevents a lost alternative. Equality over the fixed base on each side is preserved and reflected, irrespective of any symmetry exchanging summands. The old trace test for the plant survives on the named top and seam arcs.

Thus the number of connected classes is still $`1+8a_0+b_0`$ on the compiler family, with $`a_0+b_0`$ the original witness count. In particular the supplied second-cover question has exactly the same answer on the new promise. This last identification with the original family uses the archived compiler hypotheses set out in [the audit](source.md). The equivariant dictionary itself uses none of them.

**Witness size.** In the literal diagram encoding, specify the geometric image at the first port of each upper pair by its lexicographic permutation index $0$ through $119$. Reject unused codes. This takes $7b$ bits per cover with the diagram known. A version recording the new under-label at every crossing uses $`7(b+C)`$ bits. The other labels are forced. To verify a tuple propagate, test bottom caps, follow one oriented traversal including the writhe correction, check the slope and check transitivity of the generated action on five letters. Compare with each of the 120 simultaneous relabelings of the supplied tuple. This takes $`O(C+b+120b)`$ fixed-degree operations, plus the literal word lengths for any further evaluations. The promises on the base are certified by the construction. The witness verifier need not recognize hyperbolicity on arbitrary inputs.

### All signed scores on one output per length

For $`n\ge1`$, take $`k=n+1`$, $b=2k+1$ and $L=30k$ from MARKS. Here $w=10k$ so $`C=240(4k+1)(62k+1)-1190k`$. For the same upper odd-port letters $`d_j`$ on both sides use

```math
p_i=d_{2i-1}d_{2i}d_{2i+1},\qquad
h_1=1,\qquad h_{i+1}=h_i p_i^{-1},\qquad
l_i=h_i p_i^5 h_i^{-1} d_1^{-15}.
```

Retain $`l_i`$ for $`i\le n`$ and $`l_i l_j^{-1}`$ for $`1\le i\lt j\le n`$. The last summand supplies parity. Each single has length $6i+24$ and occurs in $n$ marks, so all words cost $`3n^2(n+9)`$ literal letters. Names take $`O(\log(n+2))`$ bits each. No cost here assumes shared subwords. There is no dependence on any objective coefficient.

At a connected action write $`T_i,T_{ij}`$ for these traces and $`D=(5-T)/4`$ componentwise. The original fiber argument and the simultaneous inverse give precisely $`D_i=x_i`$ and $`D_{ij}=x_i\oplus x_j`$ for every binary $x$. Thus $`z_{ij}=(D_i+D_j-D_{ij})/2=x_ix_j`$ and the response hull is the correlation polytope. If $r$ is the least odd integer at least the weight of $x$, the fiber has $`8^{r-1}`$ classes. This includes the unique padding-only class for all zeroes.

For signed integer singles $`a_i`$ and unordered pair coefficients $`b_{ij}`$, let $`u_i=2a_i+\sum_{j\ne i} b_{ij}`$ and $`u_{ij}=-b_{ij}`$. For the full index set of marks $I$,

```math
8\left(\sum_i a_i x_i+\sum_{i\lt j}b_{ij}z_{ij}\right)
=5\sum_{s\in I}u_s-\sum_{s\in I}u_sT_s .
```

Use trace weights $-u_s$ and restore the constant for values or thresholds. Inputs of magnitude below $`2^B`$ give singleton weights of magnitude below $`(n+1)2^B`$ and a constant of magnitude below $`5(2n+\binom n2)2^B`$. Thus $`B+O(\log(n+2))`$ bits per weight and for the offset suffice. Positive rescaling preserves all ties. Reading the coordinates of each maximizing cover gives exactly the maximizing vectors, with the same multiplicities. This is equality of sets and scores, with no requirement to list exponentially many ties in polynomial time.

Independent basing changes would invalidate the computation. With both active longitudes equal to $`(12)(34)`$, conjugate just the second by $`(15)`$. Both singles still fix one letter, but the difference word becomes a 3-cycle and fixes two. The inferred pair coordinate becomes $5/8$ instead of one. Conjugating a **whole** difference word would preserve its trace.

## One diagram for growing degrees

Choose a degree limit $`d=\max(5,\lceil c\log_2 M\rceil)`$ before seeing the marks, with $M\ge2$ the literal unmarked source size and $c$ a fixed positive integer. Use $`P=2\,\mathrm{lcm}(1,\ldots,d)`$ in place of 60. By the dyadic binomial bound in TWIST this is at most $`2^{4d+1}`$. It need not be small as a number for arbitrary degree. The same slot proof now applies simultaneously to every $`S_j`$ for $`j\le d`$, even before the slope is imposed. The output has polynomial literal size in $M$. The old top array together with any forced stabilization entries specifies the same action in either direction. For a permutation of $j$ letters, using an array of images costs $`j\lceil\log_2(j+1)\rceil`$ bits. All group operations and substitutions remain polynomial. For different degrees, a map between the fibers intertwines the actions exactly when it intertwines the old upper generators. All other labels are words in them on both sides. This preserves these maps as well as relabelings. The short-trace test and free-orbit count here are specific to degree five.

## Verification and replay

[Direct traversal](transport.py) expands every crossing of the reflected rows and recomputes the strand permutation. It follows the actual caps, reverses the raw products on upward travel, rebases the longitude at the seam by the prefix on its physical strand, and removes the writhe. It compares the tuples at every retained cut and the bottom, then repropagates on the original braid. [Printer comparison](compose.py) checks the printed list letter by letter against this expansion and also compares the MARKS words and score transformation. In the following table the final column counts only tested classes.

| Shifted input pairs | Output crossings | Top port down | Bits per cover | Tested |
|---|---:|---:|---:|---:|
| 1 | 112,812 | 2 | 28 | 1 |
| 3 | 323,423 | 6 | 35 | 2 |
| 5 | 722,795 | 10 | 49 | 9 |

* The first test starts with the empty two-strand word. It exercises the forced extension from three to four pairs after cap attachment.
* For the [two explicit tuples](source.md) the preferred longitude and meridian both read `21435` at the seam. The actual new writhe is 66,617. Both full walks also pass after interchanging sheets one and five. All 120 sheet changes are tested at the interface.
* The third test holds a **nonconstant** old coloring with trivial longitude fixed. It uses two overlapping reversed-order torus blocks, five bottom curls and the inverse rotation. The old tuple is `52431,14523,45312,13254,21435`. The direct walk checks its peripheral pair before attaching the last block. Conjugating the active cap by the centralizer of `21435` gives eight extensions. Each returns exactly and all eight remain distinct from each other and from the constant-side plant modulo all 120 relabelings on the actual output.
* The separate marked test uses $n=2$, 90 initial crossings, 579,870 final crossings and 132 probe letters. In lexicographic bit order the trace triples are $`(5,5,5),(5,1,1),(1,5,1),(1,1,5)`$. Coefficients $`(-1,1,1)`$ tie the last-bit-only and both-bit responses. Coefficients $`(-1,-1,2)`$ tie padding only and both bits. Zero coefficients tie all four. The computation uses one given action per vector. Multiplicities come from the proof, not the sample.

From the repository root, using Python 3.12 or later and the pinned Lean toolchain, run the following. The two Git comparisons check the external files used by the replay. If those files later change, use the printer versions at the pinned revision.

```sh
t=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets
d="$t/planted-orbit"
rev=40eebda28192ad2c0ecfdea52bb69413700de6cb
git diff --exit-code "$rev" -- "$t/one-filling/filling.py" "$t/based-plat/plat.py"
python3 -B "$d/trace_check.py"
python3 -B "$d/transport.py"
PYTHONPATH="$t/one-filling:$t/based-plat" python3 -B "$d/compose.py"
(cd lean && ~/.elan/bin/lean "../$d/ShortTraces.lean")
```

[Formal coverage](ShortTraces.lean) is limited to alignment and the abstract inverse theorem in [the dictionary](dictionary.md). The finite trace hypotheses are checked by [exhaustive permutation arithmetic](trace_check.py). The computations verify the named samples and the small local facts. The argument on arbitrary plats and the cited geometry are mathematical dependencies. This ticket is an author's transfer argument, with no independent verdict on the composition.

## Closest results and scope of the search

* [Kuperberg and Samperton, GT 22 (2018), Corollary 1.3](https://msp.org/gt/2018/22-6/gt-v22-n6-p10-s.pdf#page=4) already handle existence of a first connected cover on homology spheres. Their [AGT 21 (2021) result](https://doi.org/10.2140/agt.2021.21.1479) supplies the specific meridian family and already remarks on efficient witness correspondence. The [archive](https://github.com/amcnamara/research-complexity/blob/a5aaee55e9f1cfc20e8d7f804727ce1673a881d6/branches/unmarked-icosahedral-fillings.md#L21-L35) already supplies a cap and the second-cover interpretation. Its reference to a first cover is essential. The extra assertion here is the pointed correspondence on the printed hyperbolic filling.
* [Samperton, 2023, Theorem 2, Corollary 3(3), Proposition 10 and §3.4](https://arxiv.org/pdf/2201.00857v4#page=2) already uses periodic inflation on plats for hyperbolic knots, including a meridian coloring count. That conclusion does not specify the image of the supplied orbit of a closed filling. [Eisermann, Propositions 2.5 and Theorem 3.1](https://msp.org/pjm/2007/231-2/pjm-v231-n2-p04-s.pdf#page=9) gives the connected-sum and longitude tools. [Gilmer, Proposition 2.8](https://msp.org/agt/2007/7-4/agt-v7-n4-p04-p.pdf#page=6) already gives exponent quotient invariance under weak congruence. [Stuebner, v1, Theorem 0.1](https://arxiv.org/pdf/2502.06488v1#page=2) treats quotient dimension on hyperbolic examples with icosahedral representations. I use none of these last two as a claim about an efficient pointed dictionary.
* For the separate trace statement compare [Dalla Volta, Gill and Spiga, Definition 2.1](https://arxiv.org/pdf/1705.05150v2#page=2) and [Gill, Lodà and Spiga, v2, §1](https://arxiv.org/pdf/2005.03942v2#page=1). Full subtuple orbits are more information than individual fixed counts in general. The generator hypothesis is material to the separation test. The [earlier internal triple enumeration](https://github.com/amcnamara/research-complexity/blob/a5aaee55e9f1cfc20e8d7f804727ce1673a881d6/branches/marked-twist-certificates.md#L103) treats prescribed edge orders on a restricted family.
* I searched local program and historical text and vectors for planted five-fold covers, second connected covers and involution triples. Public searches used knot colorings, hyperbolic homology spheres, trace separation and relational complexity, checking primary statements and citing records. The academic graph used the arXiv 316 overlay through December 29, 2026, the November 10, 2026 S2AG CS snapshot (citing year at least 2020, both endpoints retained) and July 2026 Crossref-to-arXiv links. I queried both directions under arXiv 1907.05981 and 1707.03811 and their publication DOIs. The December 29 OpenAlex updates returned 13 and 21 incoming records respectively but do not support the requested outgoing refresh. The live Semantic Scholar request for the knot paper was throttled even on retry. The two cached preprints are v1, checked against the journal statements above. Coverage outside the filtered index, other editions and effective imitation variants remains incomplete. Priority is open.

The recommendation for further review is to test the **composed** claim on arbitrary shifted input knots, including closure at the removed cap, the seam, and the two directions on classes. Such a review should be distinct from the original fiber check. This application makes no claim about the cost of optimizing, virtual formulations or a class separation.
