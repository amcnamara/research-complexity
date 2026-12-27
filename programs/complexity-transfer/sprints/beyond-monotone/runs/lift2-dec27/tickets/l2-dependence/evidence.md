# Dependence between NOT gates on the two closed port classes

**SYNTH handback for the circuit obligation · candidate, 27 December 2026.** It remains open whether the literal size cap can always be preserved. For size at most $`P^8`$ and $`k\le\ell=\lceil\log_2 P\rceil`$ I obtain at most $`m=2^k-1`$ parallel NOTs at size at most $`P^9`$. The converse costs $`O(P\log P)`$ extra gates with at most $k$ NOTs. The shared rank selector transfers within its original budget. Predicting a supplied transcript even just one-sidedly can cost $`\Omega(P^9/\log P)`$ binary gates in the producers alone, although the *same promise* then admits a cheap parallel separator. The remaining scalar issue is joint computation of monotone tests separating the two required sets at each rank boundary, with no obligation to keep the supplied ranks or continuation.

## One experiment and the results at eight

Keep the [fixed labelled choice](conversion.md#fixed-experiment) of [HOST](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md) at every sufficiently large integer $v$, with $`P=16v`$, $2v$ edges and the first core vertex alone charged. Use one fixed set of admissible constants throughout, $`J_0=1000\Delta`$, consecutive skeleton zones and sorted adjacency lists before further ties, and lexicographic minimization before choosing any gate budget. The saving of eleven NOTs holds for every fixed choice of the remaining local orders. The [later tuple-first specialization](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/ordered.md) is listed separately. The conversion and scalar proofs work for every fixed choice. No step moves between different host orders.

A legal positive contains a coherent tuple row of some global assignment of edge addresses. A legal negative is contained in a **single** column given by two table cells per edge, one selected by the incident address, with incident addressed values summing modulo two to the charge at each enabled tuple. The private lengths are $2v$ and $4v$ respectively. The answer must be exact throughout both closures. Other values are free. Pay once per physical binary AND, binary OR and unary NOT, including all input negations and shared producers. Inputs, wires, constants, depth and fan-out are free. No solver or uniform implementation is assumed.

Let $`C_k,A_q`$ be the minimum total sizes at unrestricted and parallel NOT counts at most $k,q$, and $`K_a,Q_a`$ the corresponding minimum NOT counts at literal size $`P^a`$. Use infinity if infeasible. Parallel producers may be any monotone binary DAG with arbitrary physical sharing. For the common ordered choice and all large orders the comparison at eight is

```math
\begin{aligned}
\log_2 P-\log_2\log_2 P-O(1)&\le K_8(P)\le\ell-11,\\[0pt]
\Omega(P/\log_2 P)&\le Q_8(P)\le 2^{\ell-11}-1.
\end{aligned}
```

The lower sides use the three premises below. The upper sides use [ESCAPE's grouping](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md) and the [shared selector conversion](conversion.md#specialization-to-escape-with-no-cost-increase). The rank bound gives size $`O(P^7)`$. [CHECK](https://github.com/amcnamara/research-complexity/blob/bc46dd502386253e31b5fd769f95f5da3387b2df/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-cap/review.md) confirmed the underlying savings of six and eleven NOTs for arbitrary request matching and the ordered matching, respectively. Even when an arbitrary starting separator is supplied, discarding it gives a literal equal-cap simulation for every $`k\ge\ell-11`$ here. Without the ordering use $`\ell-6`$ for any matching with the stated core constant or [the supervisor bound](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) $`\ell-5`$ for the general grouping. This changes no conclusion for $k$ below the appropriate threshold.

If ties are fixed from the start as in [the tuple-first case](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/ordered.md#cost-and-scope), the same parallel calculation gives $`Q_8\le2^{\ell-16}-1`$ and $`K_8\le\ell-16`$ with size $`O(P^6)`$. This later hand proof uses its specified constants and local order. [The separate review on split trees](https://github.com/amcnamara/research-complexity/blob/de55634e3846fbf18b511be095f06b05d4f2645f/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md) concerns a different prescription. The review leaves the case of unspecified local order at the previous bound. **Subsequences only.** For $`2^{j-1}\lt v\le(3/5)2^j`$ the [original two ESCAPE bounds](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md#all-orders-other-caps-and-rounding) improve by one. For $`2^{j-1}\lt v\le(3/4)2^j`$ the tuple-first result gives seventeen. The corresponding parallel budgets are again one below the power of two at the improved count. None is an unbounded saving.

| Finding | Price and limit |
| --- | --- |
| [Opening bypasses](conversion.md#a-gate-by-gate-upper-bound) | Charge $`2^{\lvert S_g\rvert}`$ once per marked binary gate reached by a nonempty set of cuts. Keep the final computation once. A joint inverter gives the reverse direction. |
| [Prediction on both legal signs](obstruction.md) | At $`\ell-11\le k\le\ell-4`$ the stated ordered choice admits sources costing at most $`P^8`$ for which even unrestricted new test DAGs satisfying (6) cost $`\Omega(P^9/\log P)`$. A paired legal slice witnesses this with every proper vertex subsystem consistent. Saved branching and whole-cube output are separate controls. |
| [Adaptive rank tests](prefix.md) | If the next actual input to a NOT has one-sided inequality certificates using up to eight ranks chosen from a bounded menu of bounded-group partitions per prefix, the overhead is $`O(P^8/\log P)`$. One common bounded-group rank suffices for $`O(P\log^2 P)`$ extra. Literal caps need the corresponding slack. |
| [Scalar redesign](scalar.md) | One indexed decision and monotone tests between adjacent choices characterize the two minima within additive $`O(P\log^2 P)`$. All choices may change. Opening all decisions is unnecessary. Two balanced layers suffice at $`O(P^{8.5})`$ with $`O(\sqrt P)`$ NOTs. |

## The exact remaining implications at fixed degree

For the general conversion, write $`k=\ell-t`$, $0\le t\le\ell$. From $`C_k\le P^a`$ with fixed $a\ge1$ the direct bound gives

```math
A_m\le(1+2^{k-1})P^a+3m
=O(P^a+P^{a+1}/2^t),\qquad A_m\le P^{a+1}
```

for large orders. Use the original monotone circuit at $k=0$. The last literal estimate uses that $P$ is a multiple of sixteen. The [exact gate sum](conversion.md#literal-caps) is often smaller. If a growing saving exists at eight, this argument gives $`Q_9=o(P)`$ with $`o(P^9)`$ size, with no claim about $`Q_8`$ from that argument. Conversely $`Q_8=o(P)`$ gives growing savings at **each** $`8+\epsilon`$ for fixed $`\epsilon\gt0`$ and at literal eight if the added gates fit. [Equation (3)](conversion.md#converse-at-the-exact-not-count) is one explicit sufficient slack test. The converter at the optimal vector NOT count uses $`s-q+O(q\log(q+1))`$ total gates and $`\lceil\log_2(q+1)\rceil`$ NOTs from a parallel circuit of total size $s$ with $q$ NOTs. This is optimal in unary count for inverting independent bits. No claim of size optimality or of necessity for a separator follows.

For general fixed $`a\gt1`$, on the **same host orders** we have

```math
\begin{aligned}
K_a\le\ell-t &\ \Longrightarrow\ Q_{a+1}+1\le 2^{\ell-t},\\[0pt]
Q_a=q=O(P)&\ \Longrightarrow\ K_{a+\epsilon}\le\lceil\log_2(q+1)\rceil .
\end{aligned}
```

Thus $`\ell-K_{a+\epsilon}\ge\log_2(P/(q+1))-1`$ in the second case. For $a\le1$ port sensitivity forces $P-1$ binary gates and the checked lower comparison eventually forces more than one NOT, so the cap fails under those premises. For upper bounds at any fixed exponent the [rank window](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md#all-orders-other-caps-and-rounding) with fixed width $w$ fits for $`a\gt w+2`$ and gives at most $`\lfloor D/w\rfloor`$ parallel NOTs when there are $D$ crossing incidences. The [ceiling on guarded recursion](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/ceiling.md) needs $`2^k\ge D/8`$ at eight, so that particular method cannot yield a diverging saving with $D=\Omega(P)$. Arbitrary decisions in (9) are outside the scope of that lower bound.

Consequently, with **one fixed polynomial degree for a whole family** but allowing a change of degree between assertions, the following are equivalent on this same family.

1. $`\ell-K_a(P)\to\infty`$ at some fixed $a$.
2. $`Q_b(P)=o(P)`$ at some fixed $b$.
3. Some fixed polynomial cap admits $o(P)$ serial NOTs in the immediate-predecessor model.
4. For any chosen fixed integer $h\ge1$, some fixed cap admits $`o(P^{1/h})`$ NOTs in $h$ parallel layers.
5. The advantage under ordered pairs of laws below is $`\omega(1/P)`$ at one fixed polynomial test size.

For the third assertion use the [serial price](https://github.com/amcnamara/research-complexity/blob/a008163babec2de9964666206a30ca70b4a580f5/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-serial/transfer.md) of $`2j-1`$ parallel NOTs for $j$ serial, and $`\lceil(q+1)/2\rceil`$ serial for positive $q$ parallel, both at linear overhead in total size. A bypass to a later producer violates the serial hypothesis. For the fourth use [the batch price](scalar.md#an-intermediate-number-of-layers). In particular for any fixed $`\epsilon\gt0`$ the forward degree change is at most $`\epsilon`$ when $h\gt1/\epsilon$. All statements remain equivalent **on any common unbounded subsequence** with limits along it. In particular an unbounded limsup of the saving corresponds to a liminf of zero for the parallel fraction, after changing exponents as displayed. It does not produce a diverging saving at every order. Having a separate exponent for each fixed saving is also insufficient.

## A quantitative test using distributions, without fixing the rank

Let $`\mathcal A_s`$ contain all raw monotone tests of binary size at most $s$. Set $`\Delta(T)=\mathbb E_\mu T-\mathbb E_\nu T`$ for laws on $U,V$ respectively. Define

```math
\eta_s=\min_{\mu,\nu:\ \Delta(T)\ge0\ \forall T\in\mathcal A_s}
                 \ \max_{T\in\mathcal A_s}\Delta(T).
```

The minimum exists by finiteness and compactness. Top against bottom is feasible. For integer $k\ge0$ set $M=2^k$. Two quantitative implications are

```math
\begin{aligned}
C_k\le s&\quad\Longrightarrow\quad\eta_s\ge1/M,\\[0pt]
\eta_s\ge1/M&\quad\Longrightarrow\quad
A_{2M-1},\ C_{k+1}\le O\left(PM^2(s+\log^2(PM+2))\right).
\end{aligned}
\qquad (11)
```

**Forward.** For a circuit with $j\le k$ actual NOTs let $r$ be the integer of their inputs. With each proposed rank $u$ fixed, use the [HOST comparison sweep](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#extract-from-disjoint-pieces-without-paying-for-copies-of-a-gate). Freeze the complements, use one OR on the cut producer and tail at a zero guess for its input, one AND at a one guess. Use the old answer as tail to get $`D_u=[r\gt u]\lor([r=u]\land F)`$ or constant one as tail to get $`T_u=[r\ge u]`$. Here $F$ is the true answer. Each test costs at most $s$ binary gates because it replaces $j$ unary gates by at most $j$ binary gates. Pointwise

```math
\sum_{u=0}^{2^j-1}D_u-\sum_{u=1}^{2^j-1}T_u=F.
```

The gap of $F$ is one. The subtracted gaps are nonnegative on the ordered laws, so some $D_u$ has gap at least $`2^{-j}`$. This uses individual prices only.

**Reverse.** Adapt the [serial signed-margin proof](https://github.com/amcnamara/research-complexity/blob/a008163babec2de9964666206a30ca70b4a580f5/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-serial/margin.md#converse-including-the-equality-case), allowing one extra NOT to reduce sampling cost. For arbitrary laws let $`a'=\max_T\Delta(T)`$, $`b'=\max_T(-\Delta(T))`$ in this class. Add mass $b'$ at the top and bottom respectively and divide by $1+b'$. Every nonconstant monotone test now has gap $`(\Delta(T)+b')/(1+b')`$. Constants have gap zero. Thus $`a'+b'\ge(1+b')/M\ge1/M`$. By finite minimax there is a distribution on pairs of tests with mean functions $p,q$ such that

```math
p(x)-p(y)-q(x)+q(y)\ge1/M \qquad (x\in U,\ y\in V).
```

Indeed against a law on legal pairs the best pair of tests earns exactly $a'+b'$ on its marginals. Sample $`n=512 M^2(P+2)`$ independent pairs. With positive probability all empirical means approximate the two true means simultaneously to within $`1/(16M)`$ on every word. Hoeffding and the union bound give failure probability at most $`4\cdot2^P\exp(-4(P+2))\lt1`$. Fix one such list nonuniformly. Its signed difference for every legal pair is at least $`3/(4M)`$.

Divide the second empirical mean into $2M$ consecutive bins of width $`1/(2M)`$, including each left endpoint and placing one in the last bin. Within a common bin the first empirical mean is strictly larger on every positive than on every negative. One threshold on its count suffices per bin, with constants for missing signs. Evaluate all samples once, then sort each list by a padded positive bitonic network with $`O(n\log^2 n)`$ binary gates. Use the $2M-1$ monotone thresholds of the second count for the boundaries and select the corresponding first-count comparison. Either negate all boundaries in parallel or select by the balanced tree with $k+1$ NOTs. This proves (11), including all producers and deterministic correctness at execution.

In particular $`\eta_{P^5}=\omega(1/P)`$ would give $`K_8\le\ell-\omega(1)`$ and $`Q_8=o(P)`$ **literally**. Take the smallest power of two $M\ge1/\eta_{P^5}$, so $M=o(P)$ and the cost in (11) is $`o(P^8)`$. More generally use test size $`P^b`$ with fixed $b\gt0$ for a sufficient cap $`P^{b+3}`$. In the other direction growing savings at eight imply $`\eta_{P^8}=\omega(1/P)`$ at the unchanged test cap. The gap in these test sizes matters. The required advantage on this host remains open.

## Premises of the lower comparison

Retain the [checked claim](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) and its exact three inputs.

1. [Simultaneous induced packing](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md) gives at each large $n$ a single simple graph of constant maximum degree $`\Delta`$. At every integer $`\lceil\log_2 n\rceil\le t\le n`$ disjoint sets of size $t$ cover at least $`\rho n`$ vertices and each induces expansion at least $h$, with constants $`\rho,h\gt0`$ independent of the sizes.
2. McGuire's [fixed-alphabet Index lift](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L9-L19) at [alphabet](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L29) $`2^{32784}`$ takes any size $S$ binary rectangle DAG on the full odd-charge product to a polynomial-calculus derivation of one over the rationals of degree at most $`d=256\lceil\log_2(2S)\rceil`$. Count all physical nodes including sinks with arbitrary reuse, overlap and enlargement and covering children.
3. The [connected rational Tseitin degree bound](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) excludes that derivation on a simple connected source of order at least four when every set in the inclusive middle third has more than $3d$ boundary edges.

Together [the pinned proof](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#all-scales-on-that-host) gives $`\log_2(2C_k+1)\ge c(\log_2 v+v/2^k)`$ for a fixed $`c\gt0`$. At $`C_k\le P^a`$ this forces $`2^k\ge cv/(a\log_2 P+2)`$. To apply it to $q$ **arbitrary** parallel producers at size $`P^a`$, invert jointly and use, for instance, cap $`P^{a+1}`$ when $a\gt1,q\le P$. Then

```math
2(q+1)\ge 2^{\lceil\log_2(q+1)\rceil}
\ge \frac{cv}{(a+1)\log_2 P+2}.
```

For $q\gt P$ the asymptotic conclusion is immediate. This proves $`Q_a=\Omega_a(P/\log P)`$ for this fixed family. The structural transformations and counterexamples given the requisite graph and baseline use none of the three lower premises.

[Weighted CHECK](https://github.com/amcnamara/research-complexity/blob/1063951c8501038bbc426cb69ebc92985f84bd4a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-weights/review.md) under the last two inputs gives a different result on **every** four-regular expander at fixed expansion and degree of the polynomial, even with $`O_{\alpha,a}(v^{1/10}/\log v)`$ arbitrary exceptions with sufficiently small coefficient. There the remaining producers are individual nonnegative real linear comparisons on the whole cube and their number is $`\Omega_{\alpha,a}(P/\log P)`$. Global weight cuts are a still smaller class. Sorting arbitrary monotone tests does not turn them into weighted comparisons of raw ports. This verdict alone neither applies to all the new producers nor proves a linear lower bound.

## Which comparison was received

I recorded the starting revision `52f2ea95c35bb11e2220b39e7069261cb8eb9f12` and forecast at 17:11:48 UTC, before comparing circuits. My forecast was $`O(2^k s)`$ by freezing, with the reverse near-linear in the number inverted. The adverse test was a shared expensive cone reading every previous NOT through bypasses. The [prior ESCAPE construction](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bounds.md#a-fixed-total-extension-and-a-growing-budget) predicted polynomial affordability for each fixed saving with degree depending on that saving. By 17:17:34 I had also recorded the receiver's assigned test of equal scores on coherent supersets and subsets of a single column, with idle components and empty blocks. I had no separate prediction from the receiver that an unrestricted conversion would preserve the cap.

The [direct grouping](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md) supplied the shared selector used in the comparison. The explicit [ESCAPE response](https://github.com/amcnamara/research-complexity/blob/af686a76aa49bc666b7b97768c3ff778afc47d3c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/adaptive.md#L92) cites the opening bound, accepts the selector specialization and uses the cut at **actual** producer prefixes for the certificate argument. It declines to assume certificates at fictitious settings. The [supervisor report](https://github.com/amcnamara/research-complexity/blob/76ade5f30716fcf83726aa5f753b6155c06051d0/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-174842-hour-three.md) records this uptake. [Prefix completions](prefix.md) respond to the distinction by imposing correctness only at reachable promised nodes. No receiving decision is claimed for that follow-up or for the later scalar formulation.

## Attribution, tests and remaining decision

* [Fischer, Theorem 4.1 and Corollary 4.2](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=19) gives the Markov budget for inverting a vector. [Beals, Nishino and Tanaka](https://epubs.siam.org/doi/10.1137/S0097539794275136) supply the fast converse at that optimum. [Morizumi and Suzuki](https://www.jstage.jst.go.jp/article/transinf/E93.D/2/E93.D_2_257/_pdf#page=2) obtain linear size at a different unary allowance. The [local serial proof](https://github.com/amcnamara/research-complexity/blob/a008163babec2de9964666206a30ca70b4a580f5/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-serial/transfer.md) and [prescribed dependency count](https://github.com/amcnamara/research-complexity/blob/394d174e12ece181467d934db8d51f9d86337a91/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-synth/contexts.md) supplied the earlier path comparisons.
* [Amireddy, Jayasurya and Sarma, Theorems 1.1 and 4.3](https://arxiv.org/pdf/2301.00136#page=17) treat monotone query depth and the adaptive freezing construction. [Kardeş, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10), the [supervisor rank argument](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) and ESCAPE supply the interval method. [REVERSE](https://github.com/amcnamara/research-complexity/blob/c8baaf23259b856a29b93f099421feed0055a27c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/rank.md) already prices an optimized DAG exposing all decisions. Compare also the [single-prefix bound](https://github.com/amcnamara/research-complexity/blob/cbd7efb2520e767995b9eb0a97c1aa3348e1530e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-residual/counter.md). My scalar comparison keeps one controlled decision under both optimizations.
* The signed transcript, minimax and binning method goes back here to [Artsemyeu's signed comparison](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SignedTranscript.lean#L317-L347) and [converse](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SignedMargin.lean#L213-L245), with the ordered-law simplification in [the earlier serial analysis](https://github.com/amcnamara/research-complexity/blob/a008163babec2de9964666206a30ca70b4a580f5/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-serial/margin.md#why-one-direction-of-comparison-suffices). Equation (11) uses one more unrestricted NOT and shared sorted counts to give an explicit fixed-degree comparison. Its proof is included. No external formal project was rebuilt here.
* I compared the scoped program index, historical text, local lexical and semantic literature searches, citation and reference records, and public papers on 27 December. Topics included negation-limited inverters, inversion complexity, monotone decision trees, frozen circuits and shared monotone tests. Historical vectors were stale. The November 10 S2AG CS snapshot limits citing years to 2020 onward. It listed one citing record for the preliminary Beals paper, four for Fischer, twelve for [Blais and colleagues](https://arxiv.org/abs/1410.8420) and one for the monotone-query record. The last record also had outgoing references and potentially mismatched identifiers, so I used the arXiv text for the theorem. The journal inverter identifier and Kardeş did not resolve to S2AG corpus IDs there. Crossref to arXiv coverage is from July, arXiv metadata through December 25 and the December 26 OpenAlex snapshot listed five citations for Kardeş. These searches are partial. No priority claim follows.
* Replay `python3 -B gates.py`, `python3 -B ordered.py`, `python3 -B prefix.py` and `python3 -B scalar.py` in this directory. The four notes give the case counts, proof boundaries and the [pinned Lean command](obstruction.md#verification) for `Ordered.lean` and `Scalar.lean`. Printed axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`. No asymptotic proof or independent review of this ticket is claimed from these checks. The general conclusions, including (11), are hand arguments.

**Next decision.** The paired examples have cheap scalar redesign and expensive ordered prediction on the very same legal words. For a direct upper bound try changing the decision as well as its tests in [(9)](scalar.md#one-controlled-decision-and-a-problem-at-every-split). The exact target at eight is one common raw representation of cost at most $`P^8-4m+k`$, sufficient even without slack. An independent falsification test should first allow nonnested tests on all reachable and unreachable prefixes, then try shared circuits for many split problems at once. For the opposite direction an ordered pair of laws with every gap $`O(1/P)`$ at the full test cap would rule out a diverging saving by (11) at that cap. Neither side has been established. The circuit obligation remains open.
