# The raw ballot at the intermediate budget

**SEPARATION · [Extract](../../../../../../OBLIGATIONS.md) · candidate.** I get a quantitative necessary condition on **every** redesign and a sufficient condition giving a polynomial circuit. A universal argument by increasing a rank on new incompatible rejects would already prove polynomial removal of the last NOT. Whether every extended raw ballot has polynomial size at $q$ remains open.

Use [the assigned extension](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/ballots.md#including-an-arbitrary-seed-in-the-same-test) on a bipartite pattern of $t$ edges and induced matching number $r$. Put $`q=\lceil\log_2(r+1)\rceil`$. Count all binary AND and OR gates and unary NOT gates once, with free wires, constants, inputs and reuse. $`S_j`$ is the unrestricted minimum total cost on the original cube with at most $j$ NOTs. The block length is $m$ and $b$ counts the binary gates in the supplied extended seed.

## What remains when all raw inputs are available

The unextended control has a direct positive formula of size $O(tm)$. For the extension let $f$ be the retained seed on $l$ bits, with lower cofactor $A$, and let $`T_0`$ OR the original votes $`A(x\lor y)\lor f(x\land y)`$. Unless $f$ is constant one, [switch masking and restriction](extraction.md#removing-the-controls-without-losing-the-budget) give, for **every** budget $j$,

```math
S_j(T_0)\le S_j(T)\le S_j(T_0)+2tl+t(m+b+3).
```

The constant case is positive directly. Thus the original color and switch coordinates can be removed at a linear cost per edge. They do not remove the problem of computing the overlapping votes. When a bound uses the old seed count $`b_0`$, one may restrict the supplied extended circuit to the seed slice, so $`b_0\le b`$. Its lower cofactor and guard are exactly $A,G$ there. Its upper cofactor can be $`B\lor G`$ in place of $B$, which still produces $f$ with the true NOT and suffices for the cover tests. When constructing examples from an old seed, the other direction costs $`2b_0+s+9`$ binary gates with $s$ color bits.

| Allowance | Bound for the padded parent patterns | Reason |
|---|---|---|
| $q+1$ | $`S_{q+1}(T)\le t(2m+2b+2)+2t(t+1)+6\cdot2^{q+1}+q+1`$ | Count the two summary lists since $`t\lt2^{q+1}`$. |
| $q$ | $`K\gamma^L\le(n+2)(S_q(T)+1)`$ | One positive cut of a completely redesigned circuit, as explained below. |
| $q-1$ | $`S_{q-1}(T)\ge S_0(f)`$ | Keep an induced matching, extract from disjoint copies and identify the two endpoint blocks. |

## A lower bound that survives arbitrary guards

Use [the parent projection](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/forcing.md#setting-the-budget) from a monotone separator problem on $n$ bits of positive size $K$. Yes words mark a packing of $L$ private edges. No words leave room to add a packing of more than $`2^q-1-L`$ edges apart from all the marks. Take the parent's 32-copy construction.

Fix any distribution on rejecting seed words. At price $`P=S_q(T)`$ let $`\gamma`$ be the **least** probability that a positive circuit of size at most $P$, accepting every seed positive, also accepts the bitwise meet of 896 independent draws. [Inequality (2)](extraction.md#a-quantitative-implication-for-every-raw-circuit) holds for every such distribution.

One independent rejecting word is shared per conflict between private positions. Fill each position to 896 draws and take its meet. Conflicting positions have rejecting joins, while each packing sees independent inputs. At each fresh edge, an odd transcript cut of the raw circuit must accept every positive of the seed. On a rejecting draw passing this cut, the guaranteed transcript level advances. The probability of all $L$ advances is at least $`\gamma^L`$. One fixed even cut, repeated on enough fixed projections, then separates the original inputs. The unused extension on a no word prevents false positives. Every circuit gate and every copy of the cut is charged.

Thus a universal polynomial bound for the raw ballot would supply a polynomial-size positive cover of $f$ that rejects an inverse polynomial fraction of these meets for **each** law. With the sparse matching theorem the fraction can be a fixed positive constant. The circuit may depend on the law. Conversely, hard covers at that accuracy would give an actual one-step raw lower bound via [the parameter calculation](extraction.md#instantiation-and-comparison-of-adjacent-budgets).

[The singleton-tag control](laws.md) shows why a one-draw hard distribution cannot simply be reused. Even on maximal rejects, all small covers may accept nearly every single draw while an OR accepts only $`N^{1-D}`$ of the meets of $D$ draws with $N$ labels. This leaves the choice of a **different** law open.

## A construction and the obstruction to making it universal

[The construction (5)–(7)](order.md#a-positive-comparison-suffices) uses a positive cover of the seed. On the false positives that survive, suppose a positive two-word test orders two words in one direction precisely when their join accepts, and the order is transitive. Compute longest chains by positive gates. A genuine accepting meet sees the entire height among the incompatible active meets. A false candidate can be inserted into any such chain, so it sees strictly less. The height is at most $r$. The resulting cost at $q$ is polynomial in the supplied parameters and the two positive test costs, with their full gate counts in (6).

Two converse tests delimit this approach.

* [Five apart positions](order.md#the-limit-of-demanding-exact-comparisons) suffice to show that universally cheap positive flags avoiding a five-cycle of incompatible rejections would imply polynomial last-NOT removal. This permits global flags and an orientation chosen for free after seeing the input. Under the [reviewed fixed-loss premise](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md), the flags can cost $`N^{2a-o(1)}`$ when unrestricted raw cost at $q$ is $`O(N^a)`$.
* [The two-vector test (9)–(11)](tags.md) allows a positive override, arbitrary global positive flags and an increasing rank on **all** raw coordinates. Require a rise when a new active reject has accepting join with every old active meet. Either the flags already yield a small positive circuit for $f$, or one raw rank threshold costs at least the parent's separator size. This also handles the extra crossed meets. The universal polynomial form of this growth rule is equivalent to polynomial last-NOT deletion. A general raw circuit can split off the programmable tag at cost $`4kt`$ for $k$ positions at every budget. On the rejecting raw inputs of the test, there is no fall that forces its own transcript to rise.

**Next decision.** A lower-bound route needs a law hard on intersections, or a coupling with rejecting joins on conflicts and hard independent marginals on each packing. An upper-bound route must justify how to ignore some join incompatibilities or pay for the seed extraction. Neither the summary lower bound nor its raw growth-rule analogue can be applied to all redesigns as it stands.

## Prior work and coverage

* [Fathi, Lemma 7, pp. 8–9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) supplies the frozen transcript cuts. I checked the [indexed text](https://github.com/amcnamara/research-complexity/blob/a0c085a892990f78055937572ae33cc6a1eea0d3/metrics/2026-12-25-circuits/documents.tsv) after the live PDF failed. [Cruz, Lemma 1 and Theorem 2](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2) gives the disjoint extraction used at $q-1$, also proved in [the earlier restriction](https://github.com/amcnamara/research-complexity/blob/954653de3735552acba24b24df26657d4e188391/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-four-corners/patterns.md#restricting-an-arbitrary-redesigned-circuit). Here conflicts share random labels **before** deterministic projection. The output circuit is deterministic.
* The separator input uses [Cavalar et al., v2, Theorem 1](https://arxiv.org/pdf/2507.16105v2#page=1), with [STOC publication](https://doi.org/10.1145/3798129.3800824). The fixed-fraction improvement uses [Cslib Frontier at the prior pin](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L82-L107). I checked its nonuniform host statement and did not rebuild that library.
* [Fulkerson and Gross, Theorem 7.1](https://msp.org/pjm/1965/15-3/pjm-v15-n3-p11-s.pdf#page=20) characterize interval graphs by consecutive incidence with maximal cliques. [The interval test here](order.md#when-is-such-an-order-possible) derives the order directly on maximal rejecting words. Circuit cost for comparing intervals is separate. [Kardeş, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) saves a fixed number relative to log input length. The block length can grow independently of $r$ here. [Cslib's adjacent transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) allows a decrease in the attached function.
* I searched the program, history and paper indexes for repeated inputs, raw guards, one-sided approximation, rejection covers, comparability and disjoint negations. Local vectors were stale. The academic graph includes the November 10, 2026 S2AG CS snapshot, July Crossref links, arXiv metadata through December 25 and selected later updates. I inspected available citations and references under both matching identifiers, the Kardeş preprint and the Fathi and interval-graph DOIs. The last two yielded no identifier matches in the citation graph. Live and indexed text supplied the statement checks. Priority and independent review remain open.

## Replay

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-raw-ballot
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d"/*.md
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Raw.lean" &&
 "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Paths.lean")
```

[Raw.lean](Raw.lean) checks the masking implication, the flag dichotomy and the old and new tag intersections, then forces the common cut given the stated growth assumption. [Paths.lean](Paths.lean) checks chain insertion, the height comparison and the good-history count for a discrete uniform list with repetitions. Lean 4.19.0 uses at most `propext`, `Classical.choice` and `Quot.sound` on the printed declarations. The full circuit accounting, probability argument for arbitrary laws, matching input, interval characterization and application of the projections remain hand proofs or cited premises.

[checks.py](checks.py) checks 83,968 ordered block pairs across 82 descriptions, 983,040 ballot cases on two-by-two patterns, 65,536 slot markings on 4,096 patterns including 3,840 crossed comparisons, all 1,024 five-vertex graphs, 2,720 packing marginals and 15,024 singleton-tag samples. These are finite controls.
