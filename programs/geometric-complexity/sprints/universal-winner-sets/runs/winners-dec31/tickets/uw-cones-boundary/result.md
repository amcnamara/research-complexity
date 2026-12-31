# Complete cones determine the crossing directions. Who pays for them?

**CONES · [Faces](../../../../../../OBLIGATIONS.md) · candidate.** The geometric transfer holds on every tie. A polynomial charge for the **projected directions alone** would already be equivalent to a full exponential lower bound on the minimum cost of the cone condition. This cost is open. Even one selected difference per projected crossing can be too expensive to retain in a supplied lift, including after taking positive parts of its payments at one eligible price. There are quantitative necessary conditions after discarding those data as well.

## The precise decision

Use [the published tagged display](../../../../TRANSFER.md#1-polynomial-dimension-and-arbitrary-lists) of coordinate count $`D_n=O(n^5\log(n+1))`$, $`r=\lfloor\log_2 n\rfloor`$, $`k=2^r`$ and $`d=n-2r-1`$ sufficiently large. In [the sprint problem](../../../../SPRINT.md) one fixed pair of nonempty polytopes per length must obey

```math
 R^w=U_n^w+Q^w\quad\text{whenever exactly }k\text{ words maximize }w.   \qquad (1)
```

Both inclusions are required on the entire faces. We count each physical inequality once in $`W(n)=\min(\mathrm{xc}(R)+\mathrm{xc}(Q))`$ with arbitrary real lifts, free equations, affine readouts, unbounded fibers and unrestricted redesign. No optimizer, preimage, basis or tie resolution is prescribed. There is no promise at other prices. The full sum $`R=U_n+Q`$ is a stronger hypothesis. The lower bounds sought are in word length, with no assumption on input bit length, uniformity or a representation of the reals.

Fix a list. The [per-list projection](../uw-cones/cones.md#3-getting-a-full-identity-without-assuming-one-at-the-limit) and [whole-cone argument](../uw-cones/mixing.md#2-a-criterion-for-merging-supports) at `daed91481a9abedefc45f6af4e24ad3a5c002c0e` give $`P(R^u)=K+P(Q^u)`$. Here $K$ is the pyramid with apex zero and base $`b_x=(1,c_d(x))`$ using all singles and distinct pairs, $`C_d=\mathrm{conv}\{c_d(x)\}`$. The proof uses eligible perturbations and continuity of projected supports without imposing (1) at the limiting price. The projected positive body therefore passes the following test even after any redesign.

Set $`N=\{z:z\cdot b_x\le0\ \forall x\}`$. For a nonempty polytope $H$ mark every vertex winning somewhere in $`\mathrm{int}\,N`$. Require its **whole closed** normal cone to lie in $N$, condition (2). Write $`\beta(d)`$ for the minimum cost of this condition. Then $`\beta(d)\le W(n)`$. The full projected identity imposes more. For instance at the highest layer it gives $`C_d+L`$ and $L$ as projected faces of the given pair, where $L$ is the tail projection of the top of $`P(Q^u)`$. Thus $`V(C_d)\le W(n)`$ as well, where $`V(B)=\min_L(\mathrm{xc}(L)+\mathrm{xc}(B+L))`$. We do not infer either sum identity from (2) for arbitrary $H$.

[Exact transfer, (3)](boundary.md#1-exact-recovery) gives, for **every** $`z\in N`$, the normalized outward differences on edges of $`H^z`$ leaving the marked set. They are exactly the $`b_x`$ with $`z\cdot b_x=0`$. Every rise is strictly positive. At zero price their convex hull is a copy of $`C_d`$. The proof uses positive moves at each marked vertex and perturbation within a facet. It survives nonsimple ties, subdivision in the lift and missing adjacency between the two endpoint fibers. It also identifies (2) with the absence of singleton winning faces on $`\partial N`$.

### How strong a charge would suffice?

Let $b$ be the supplied cost of any $H$ satisfying (2). By [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) ([journal](https://doi.org/10.1007/s00454-014-9655-9)) and the vertex simplex,

```math
                 (3/2)^d\le\mathrm{xc}(C_d)\le 2^d .
```

The lower bound also follows from their rectangle argument applied to exact support certificates on any real lift. For each fixed $`p\ge1`$ the following are equivalent as **size inequalities** for all sufficiently large $d$.

```math
 \begin{aligned}
  &\mathrm{xc}(\text{projected normalized hull})\le
    \exp\big(O((\ln(b+d))^p)\big)\quad\text{uniformly over }H,\\[0pt]
  &\beta(d)\ge\exp(\Omega(d^{1/p})).
 \end{aligned}                                                         \qquad (23)
```

Apply the first line at the minimum and take logs. The resulting lower bound on $`\beta(d)+d`$ absorbs $d$. Conversely the second line and the simplex upper bound imply the first. In particular a polynomial charge would settle the exponential case. A weaker sufficient result would be an upper charge strictly below $`(3/2)^d`$ on every putative fixed polynomial budget along arbitrarily large lengths for each budget. A high-cost target by itself supplies none of these inequalities.

## What the adverse tests resolve

| Proposed intermediate step | Exact adverse result | Escape |
|---|---|---|
| Use complete cones, binary base and a full pyramid sum alone | [Two layers, (4)–(5)](boundary.md#3-which-costs-survive) have cost within constant factors and two extra rows of virtual base cost. The odd-component base of [Black, Hertrich, Kober and Loho, v1, Theorem 1.1](https://arxiv.org/pdf/2610.15909v1#page=2) therefore gives polynomial cost and exponential projected hull cost even with unit rises. | This is a different binary base. The correlation question survives. |
| Keep the visible locations across one facet | [Endpoint theorem, (6)](endpoints.md) gives cost $`2^{\Omega(d^2/\log d)}`$ after $`O(d^4)`$ common padding, even for a selection on a dense subset. | The direction on that entire facet is constant. |
| Keep all lifted directions | [Hidden section, (8)](hidden.md) gives cost $`2^{\Omega(j)}`$ even over one projected crossing after $`O(j^2)`$ extra rows with the body unchanged. | A single affine choice eliminates the added variation. |
| Keep one witness on each crossing and just the positive parts of grouped payments | [Single-price test, (18)–(19)](payments.md) forces $`2^{\Omega(d^2/\log d)}`$ for every selection and every fixed partition into groups of at most $s$ physical rows. It holds on a tagged full sum of supplied cost $`2^n+\mathrm{poly}(d,s)`$, superpolynomial separation for polynomial $s$. | Combining all compensating rows, switching to a product lift, or retaining just one crossing per direction discards the forced data. |

The last three tests use the actual correlation base. The bounds use, respectively, [Göös, Jain and Watson, Theorem 1](https://arxiv.org/pdf/1604.07062v1#page=3), [Rothvoß, v4, Corollary 2](https://arxiv.org/pdf/1311.2369v4#page=4), and the first graph bound again. Common additions preserve both inclusions of (1) and preserve a full sum. The examples comparing against an exponential upper budget refute proposed bounds polynomial in that **total** budget. They do not give a polynomial pair. The endpoint and payment obstructions work on unbounded dimensions, all attained by the stated $`d(n)`$ since it tends to infinity and increases by at most one per step.

## What survives after forgetting the locations and the lift

* **One direction witness per column.** [Signed blocks, (9)–(13)](blocks.md) subtracts support slacks. Even allowing arbitrary internal cancellation in polynomially many numerical blocks of ordinary rank $`s=o(\sqrt{d/\ln d})`$, mean total negative part on singleton hits is at least $`1-o(1)`$ at $`\ell=\lceil\sqrt{d\ln d}\rceil`$ labels per side. [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4, (6)](https://arxiv.org/pdf/1204.0957v3#page=10) is the external rectangle input. Threshold sampling and the change of measure give the signed estimate. The signed monomials attain one exactly. [The split test, (14)–(17)](split.md) forces at least $`3-o(1)`$ on supplied physical rows after bounded grouping in a full tagged sum. Combining the same copies by rank erases the entire added mass.
* **Fresh witnesses on every entry.** [Contact test, (20)–(22)](contacts.md) uses actual crossings in the maximizing face on singleton hits. Even if preimages and dual choices change on every entry, polynomially many resulting blocks require one of rank $`\Omega(\sqrt{d/\ln d})`$. Four extra inequalities permit any binary pattern on disjoint pairs as a payment and its opposite. Both disappear with another selection. A selected table's rank therefore cannot be charged directly.

**First missing implication.** Derive from every admissible pair, possibly after redesign and for at least one list, the low-rank threshold events in (21) with coverage at least $`3/4`$ on disjoint pairs and total false positives at most $`1/4`$ on singleton hits. At $`s\le d^{1/2-\alpha}`$, $`0\lt\alpha\le1/2`$, the specified second layer size in that test would require $`2^{\Omega(d^{2\alpha})}`$ events. A bound polynomial in $`W(n),d`$ on their number would give the requested stretched exponential. Alternatively the fixed-gap signed test in (13) would suffice. No such derivation is known here. The complete cones and the full projected identity remain necessary. The tests with common padding respect the original tied faces of the promise. No class conclusion follows.

## Comparison and verification

The published residue separation uses the method of [Eppstein, Goodrich and Hirschberg, WADS 2005, Lemma 1](https://ics.uci.edu/~goodrich/pubs/C-107.pdf#page=4) ([journal](https://doi.org/10.1137/050631847)). With $`2^n`$ words and $`k\le n`$, the prime product exceeds $`(2^n)^k`$. Their residue tests count indicator coordinates. The display adds the bit products, a factor of $`n+1`$ per residue, for the linear gate on the first face. [Maksimenko, 2013, abstract and fixed-neighborliness consequence](https://www.mathnet.ru/php/archive.phtml?jrnid=fpm&option_lang=eng&paperid=1501&wshow=paper) ([translation](https://doi.org/10.1007/s10958-014-2171-x)) gives faces of Boolean quadric polytopes of index $`N'`$ in the fixed range $`s\le3\lfloor(\log_2 N')/2\rfloor`$. Even satisfying that range at $`s=k=\Theta(n)`$ would take exponential index. Neither guarantee controls the paid inequalities after cancellation.

[The transfer comparison](boundary.md#evidence-and-scope) distinguishes the local moves in `common-box-rank/refinement.md`, the cube join in `merged-fan/join.md` and the exact-sum incidence argument in `check-incidence/review.md` from the all-ties apex claim. The closest projection statement is [Borgwardt and Brugger, v2, Lemma 1](https://arxiv.org/pdf/2208.05467v2#page=5), with [Deza and Pournin, Lemmas 3.7–3.8](https://arxiv.org/pdf/1806.07643v1#page=9) for sum adjacency. [The numerical comparison](blocks.md#4-previous-guarantees-and-checks) distinguishes fixed positive semidefinite blocks, capped products and grouped additive shifts. Unless pinned separately, internal comparisons use published `cf7fdb74fdfe721f478585d25111ef4c8641bf33`.

**Priority open.** I checked published program and historical records, semantic matches, the offline academic index and primary statements. Queries covered projected edge directions, zonotopes, discarded vertices, virtual extension cost, graph hulls, unique disjointness and low-rank blocks. The academic index used arXiv 316 with updates through 29 December 2026, the 10 November 2026 S2AG CS sample and July 2026 Crossref links. Citation and reference checks included preprint and publication identifiers where matched. The sample lacks general older references, had no incoming record for the recent virtual separation in the checked slice, and missed the translation DOI for Maksimenko. I used the linked versions, including the external preprint premise [V2](../../../../../../LITERATURE.md), without reconciling every edition or independently verifying the external proofs.

**Author checks.** The six exact Python replays and six Lean files passed. The 25 printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. Each note states its formal scope. The polyhedral arguments, limiting cases, sampling and asymptotic estimates remain hand proofs. This is a parent for review. The [boundary](boundary.md), [endpoint](endpoints.md), [hidden](hidden.md), [block](blocks.md), [split](split.md), [payment](payments.md) and [contact](contacts.md) notes give the detailed checks and countertests.

```sh
set -e
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones-boundary
for f in "$d"/*.py; do python3 -B "$f"; done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in "../$d/"*.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f"
  done
)
```
