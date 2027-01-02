# What a hidden low rank diagonal buys on the clique–cut grid

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · author candidate · [registered test](../../../../MODEL.md#the-registered-test)

**Polynomial size suffices for all genuine rank-one completions, and for any sum of individually genuine products whose factors span a plane.** There is no bound on the factor ratios and no decomposition, diagonal or partition supplied. For general real rank $h$ there is a bound polynomial in $k,W$ times $`(k+1)^{\mathrm{poly}(h+b)}`$ if some completion has its positive diagonal entries in at most $b$ dyadic bins. This is quasipolynomial for polylogarithmic $h+b$. Negative and zero diagonal entries have no scale cap. Several extensions below allow arbitrarily many positive scales.

**The same price from rank alone remains open starting at two,** even for a genuine sum of two nonnegative products when only their sum is known to be genuine. The full separator decision remains open. The obstructions below apply to specified tests and decompositions. They permit other real lifts and optimization over every admissible positive shift.

## What changed

The [previous result](../cc-marginal-exchange/result.md) at `63d018f987a269c5c91eaf36670ec80cd3d303cc` used a hidden invariant component and a genuine residual of small singleton-diagonal rank. A [single-pivot family](../cc-marginal-exchange/compare.md#a-one-pivot-obstruction-to-a-single-decomposition) needed large parameters for any one such description. But several fixed views together already handled it. This left two questions, how to use low rank directly and what can actually defeat the shared quadratic readings.

| Argument and revision | Conclusion |
|---|---|
| [First omission](prefix.md) `1d438a85de3bac4dca4797f5842d0858dc4775db` | In a product, a negative minimum skipping a large label would breach a conditional two-moment bound by more than the error of replacing a hidden set with a sorted prefix. Test the remaining bounded cases directly. This covers the whole rank-one promise. |
| [Hidden plane](pencil.md) `1afd9076ea7c656580ce598da1cb7a688d704a39` | Allow unknown real product directions, including any two individually genuine products. A strengthened skip and a quadratic remainder bound exclude a stretched full binary tree of depth seven on short parameter intervals. Test the resulting arcs by exact endpoint comparisons. Missing diagonal witnesses reduce to a product tail after at most two exceptions. |
| [Constant sharing](circle.md) `60ae84b678553d16428889109aa1034f5339eade` | Redistribute part of the constant loss across directions. This escapes the first plane obstruction. Three cuts on a new family preclude **any** distribution of constants, even with a unique rank-two completion, positive entries, distinct rows, linearly many scales and full support. An observed list of uniform columns still works there. |
| [Several scales](bands.md) `816fcc04bc5ffeac936b2e12d58f6c9ba3289599` | Disjoint pivots and bounded affine comparisons find the uncertain labels. A list from upper facets pays for hidden union inequalities with a one-sided rounding error. The rank limits the number of large steps per bin, even for indefinite completions. |
| [Many levels](tiers.md) `df67f2b8aba40f11d42243405a7b66c8bc488557` | Two nonnegative products can require linearly many bins in every fixed-rank completion and have exponentially many exact zero cuts. A rank-four perturbation splits every transposition class. |
| [Reusing partial cuts](profiles.md) `312f9ec34ff095f26f7e377115269b4b2e3755d9` | Merge partial cuts with identical effects on the remaining labels. Charge the occupied bins locally, subject to a global rank cap, tail control and retained count. This covers both preceding geometric families. |
| [Balanced choices](balance.md) `d4a0be73ae515e278ae19b0f1b634202618b86ff` | Even two individually genuine products can force $`\exp(\Omega(\sqrt k))`$ distinct extendible profiles at a single exact projected score for every balanced split of whole pairs. Short disjoint contrasts also give a paid escape, including in higher dimension when each product can be isolated. |
| [One reading across many views](views.md) `7e54d68169084cb0a298873bfe5b1c5e29500f5e` | A single negative quadratic reading works in **every** view too far from the designated mask, even with full core conditioning and higher exterior moments. This limits the actual display, beyond its earlier proof by invariant laws. |

### The many-view obstruction in detail

For exterior square degree $t$, if each proposed view requires at least $`M_t=\max(2,32(t-1)^2)`$ exterior membership changes to approximate a particular mask by a union of cells, the [common display](../cc-marginal-exchange/counts.md#the-display-of-moments) fails on its pure input. At $t=1$ the threshold is exact in the strengthened model. The failure persists on the explicit positive rank-one arrays, with normalized loss at most $`-1/(2^{17}k^6)`$ at zero allowance. It is the **same quadratic functional** on the cut bits, with possibly different higher moments in each view. The number of views does not reduce its margin.

For sublinear combined cell and core count and $`t=o(\sqrt k)`$, an input-independent catalog needs exponentially many views. A selector returning a quasipolynomial list needs at least order $k$ output bits distinguishing lists. This does not bound the gate cost of an arbitrary selector from below by a superpolynomial. The largest singletons actually find the designated set on the positive family. The missing implication for a general adaptive test is a bound using the specific views computed from every genuine input or an obstruction surviving those choices.

## One physical lift and its promises

Take $k=3r$, $`d=\binom k2`$, field width $W=dJ$, $N=2dW$. Subtract the original unsigned fields on each pair before testing. Keep all encodings of zero, reject any negative entry. On a nonzero nonnegative array use unnormalized loss $`F(S)=m-p(S)+Y(E(S))`$, with mass and singletons read from the original pairs. On a mask this equals $`(j-1)(j-2)/2`$ at $j$ hits. Every component test is sound on **all** inputs it accepts. Thus OR the deterministic tests, including direct cut checks for bounded sizes. No success flag is supplied by the hidden law.

For [the grouped variant](profiles.md#statement-and-parameters) the price before paying for candidate groupings is $`\mathrm{poly}(k,W,P)(Lk+1)^{\mathrm{poly}(h+b+u+g)}`$ with the stated local bin, tail and size caps, resolution $1/L$ and actual profile cap $P$. Generate the indicated groupings from the input and count all trials. A failing cap rejects that branch. The interval lists in the plane argument and the bounded-bin branch each have the separate costs proved there. None of the real choices used in the completeness proofs are free input wires.

Optional column tests can be pooled in the **same** lift. Let $f$ be the forced Boolean OR of the deterministic accepting bits. Require the column weights to represent $`(1-f)Y`$, computed by bit gates on the original fields. If $f=1$ take all weights zero. If $f=0$ the columns have nonnegative entries, positive mass and nonnegative losses for **every** cut. This suffices by linearity even for columns that are safe without a proved law. Use [the bit gates](balance.md#escaping-by-disjoint-contrasts) for normalized coefficients cleared by a common denominator and masses bounded by $`d(2^W-1)`$ times validity. For $G$ AND gates, $C$ slots and coefficient width $B'$ the price including the input cube is at most

```math
                       2N+4G+(2+4dB')C .
```

Purely Boolean branches can omit the slots and force the accepting bit by equation. The list generation, coefficient and denominator bits, padding and sign comparisons are included. Random choices are confined to finite stress tests.

On any accepting path the actual mixture has nonnegative readings at every original word, including the common winner. A single negative reading suffices to exclude that name from all branches. No tie on the covered genuine families is rounded, and the free gap may receive either answer. This is a one-sided separator for the stated restrictions of the required set. It makes no claim about a canonical representation being compulsory for a general real design.

## Control replay and nearest points

* The two parity laws have the same pairs and different triples. They are covered for arbitrary admissible size by the bin branch with $h=4$ and $b=2$ using the sum of the four mask squares. The zero rows, two-mask laws with extreme weight ratios and pure inputs need no advice about their presentations.
* At $r=5$ the tie at $t=2$ has a uniform law on 1,200 masks. The strict neighbor of weight $`2^{-b}`$ toward $t=3/2$ has loss $`-2^{-b}/8`$ through $b=W-20$ in the [earlier replay](../cc-marginal-selected/edge.py) at `444d1c3faa4b2356e69dde18490cc2284ad648cb`. At $t=5/2$ the minimum is $1/16$ and a noninteger block count would have zero variance. The bounded cut test includes this free point.
* The four-bit trade keeps total mass fixed. The earlier replay checks 393,216 cut readings over the negative, tie and positive cases at $k=15$. The named unnormalized losses are $-1,0,1$. For the growing fixed placements with at least three markers and $r+2$ fillers add [the explicit four-cell columns](../cc-marginal-exchange/compare.md#boundary-and-common-controls) at `63d018f987a269c5c91eaf36670ec80cd3d303cc`. Uniform count columns on each listed partition realize the positive neighbors and ties. Negative neighbors are excluded by the original loss.

[boundary.py](boundary.py) also checks the closest strict point **on the entire segment** toward $t=3/2$ in mixture weight. In within-first, cross, within-second order use

```math
        v=(15,18,10),\qquad d'=(-225,-54,110),\qquad
        u=(7,12,9)=\frac{43v+d'}{60}.
```

The normalized segment has coordinates $`(24v+\lambda d')/3600`$. Each integer triple on its positive cone is $`nv+ju`$ for integers $n,j$, since $`v\times u`$ is primitive, by crossing first with $v$ then with $u$. Strict movement has $j\ge1$ and $`\lambda=24j/(60n+43j)`$. Set $`H=2^W-1`$ and $`n_*=\lfloor(H-12)/18\rfloor`$. With $j=1$ this fits and has 15 units of common cancellation room at $W=23901150$. The cross field bounds $`18n+12j\le H`$. For $j\ge2$ it gives $`n/j\lt H/36\lt n_*`$, so no smaller positive weight fits. The normalized first-block loss is $`-3/(60n_*+43)`$.

For a separate Hamming check start at $v$ with two units of common cancellation per edge. A one-bit increase on one cross edge changes $20F$ from zero to $-3$. Increasing one second-block edge as well changes it to $-1$, the closest possible negative value of this integer. Nine exact signed trials include both directions and equality. These distance claims use their respective stated metrics only.

## Evidence and attribution

The [sprint checks](../../../../controls.py), earlier edge replay and nine local Python files passed. They include 5,120 word identities, 87,380 ordered reflection pairs, 3,720 calibrations, the boundary and trade checks, 32,768 subset comparisons for the rounding lemma, 200 balanced splits and 16,384 parameter histories. Three tied indefinite tests miss the exact largest score yet satisfy the proved error bound. No complete large circuit has been instantiated. The tests are finite evidence.

The seven Lean files prove **34 supporting statements** with Lean 4.19, warnings as errors and trust zero. The printed axioms were `propext`, `Classical.choice` and `Quot.sound`. Each argument above links its proof and script with replay commands. Existence of the lists, their combined coverage, the general constructions and the physical costs remain hand proofs. Independent verification is open.

The individual notes distinguish the classical two-moment inequality, zonotope geometry, frame scalability and single-cube square-degree bounds from the proposed deductions. The shared semantic and literature searches included diagonal completion, residual moment tests, upper facets, symmetric quadratic roots and scalable frames. The [offline sources](../../../../../../../../graph/knowledge/README.md#academic-graph) included S2AG CS v2 of 10 November 2026, Crossref to arXiv through July 2026, arXiv metadata through 29 December 2026 and selected updates. Local semantic coverage depends on the snapshot. A stale local index and an interrupted broad graph query limited coverage. Identifier checks and the linked primary statements were used instead of inferring priority from misses.

For the probability comparison the original Dawson–Sankoff text was unavailable in the checked copy. The cited later exposition and a direct proof suffice. Its original DOI lacked a local citation seed. The later preprint and publication returned three incoming and no outgoing S2AG links. The Lee et al. preprint returned eight incoming and no outgoing links, with no separate local publication seed. The Kurpisz et al. records returned three incoming and 52 outgoing links. For the planar comparison the Kutyniok et al. preprint returned eight incoming and no outgoing links with no separate published seed. The Chen et al. records returned nine incoming and no outgoing S2AG links plus one Crossref citation. These are incomplete overlapping snapshots. Priority remains open.

```sh
S=programs/geometric-complexity/sprints/clique-cut-separator
D="$S/runs/clique-cut-jan02/tickets/cc-marginal-diagonal"
python3 -B "$S/controls.py"
python3 -B "$D/../cc-marginal-selected/edge.py"
for file in prefix bands views tiers profiles balance pencil circle boundary
do
    python3 -B "$D/$file.py"
done
for file in Prefix Bands Views Profiles Balance Pencil Circle
do
    (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/$file.lean")
done
```

The first unsupported implication is a general way to choose and pay for compatible tests from a low-rank completion when the number of scales, distinguishable partial readings and directional deficits are all unrestricted. The circle example specifically leaves open shared changes of the **linear** terms or using additional directions outside the plane. Neither that example nor the common-view obstruction rules out a different polynomial lift on the full promise.
