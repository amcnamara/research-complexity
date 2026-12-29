# Pricing the supplied bit on the two full closures

**GUARD · reuse · candidate.** Apply [the conditional tie bound](ties.md) and [the single vote](vote.md) to [exactly (1)](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`. Retain the [fixed comparison](../../../../SPRINT.md#remaining-work-in-lift3-dec28) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Put $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$, integral $`16\le g\le\ell`$ diverging, $`M=16P`$, $`N=2M`$, $`h=g`$, $`m=M+2g`$. The mark $t$ is fixed beside $`2M`$ ordinary columns of $B$. Require full row rank of the augmented matrix, nonzero row combinations and nonzero column dependences of weight above $`M/32`$, and on **every** column subset $J$ rank at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$.

## Exactly what the price would buy

For every such matrix take $X,Y$ to be the masks $T$ of weights in $`[M,M+g)`$ and nullity $`|T|-\mathrm{rank}(B_T)\in[g,7g]`$ with $`t\in\mathrm{span}(B_T)`$ or with $t$ outside that span respectively. A price bound $R$ means that on **each pair** of laws over $X,Y$ some paid positive test of size $s$ has advantage $`\delta\gt0`$ and $`s/\delta^2\le R`$. We allow a free raw input as in (19). Choose $`R\ge1`$ polynomial, uniformly over the matrices. By (25) it is enough to supply conditional answers with the indicated mass and displacement hypotheses and $`(1+r)Q=O(R)`$ with fixed slack parameters. The vote fixes all test choices, samples and gates before the word. The exact positive supplier has size

```math
                    S=O(MR+M^2\log^3(2M)).                         \qquad (29)
```

It gets the mask only. Neither sign, validity, ranks, weights, a basis nor any oracle for a conditioning event is provided. We count every physical binary AND and OR and, on the host, each unary NOT once, including input complements, tie processing, votes and shared producers. Inputs, constants, wires, fan-out and depth are free. All circuits are deterministic nonuniform, correct on both signs with zero error, and free in the gap.

Freeze the Lift2 constants, labelled ordered split host, matching, split trees, requests and first-core singleton charge before choosing any circuit. For [the port matrix](../l3-interfaces/columns.md#the-forced-vector) $A$ of height $`4v+1`$, use the column $`c_i e_*+\sum_{e\ni i} e_{e,z_e}`$ at star $z$ of vertex $i$. Any coherent address row sums to the target $`e_*`$ since every chosen edge coordinate occurs twice and the total charge is odd. This remains a witness on every superset. On a covering word the common two-entry parity tables and value one at the target give a linear functional killing every enabled column. It still kills every subset. One span decision thus covers the two **whole** closures with a common output.

Let $x$ be raw weight. Put

```math
       D=1+\lfloor P/g\rfloor,\qquad k=\lceil\log_2 D\rceil,\qquad
       p=P-g\lfloor x/g\rfloor.
```

Compute all raw thresholds by the triangular positive recurrence in $`O(P^2)`$ gates. Pad the quotient selector to $`2^k`$ leaves. At each level OR the active parent indicators ANDed with the threshold $`[x\ge gj]`$ at that parent's midpoint index $j$. There is one active parent. The result is the next bit of $`\lfloor x/g\rfloor`$. Use one NOT of that bit and route both children at each parent. With $l$ parents this costs $`l+(l-1)+1+2l=4l`$ gates. The active leaf enables precisely the first $p$ padding positions by shared prefix ORs. Thus the **actual NOT inputs** read in order are the padded binary quotient even at $`x=0,P`$. All remaining processing is positive. The NOT count is $`k=\ell-\log_2 g+O(1)`$.

## Why one bounded-nullity supplier is insufficient for the direct argument

For the [reviewed direct placement](../l3-review-images/review.md#separate-implication-for-the-full-closures) append $P$ zero columns to $A$. The span is unchanged and the count $`x+p=P+(x\bmod g)`$ is in $`[P,P+g)`$. A **single** exact supplier for this $`2P`$-column instance works. At the empty negative mask the nullity is $P$. At a coherent row of weight $v$ it is at least $`P-v`$ from active zeros alone. Thus the problem already occurs on both required signs. Zero columns also violate the support condition. Adding the units and the $g$ columns of the middle-mask conversion below would increase those nullities. An injective projection on the active span preserves them. Padding with an identity instead still leaves nullity at least $`P-(4v+1)`$ on the all-ones positive input. Thus (1) alone gives no such direct call by either argument.

For the direct application the price lemma can instead use laws on **all required padded inputs** at these two signs. It suffices to have an interval test at arbitrary nullity on fixed matrices of linear height and width $`2P`$ with interval start $P$. Even a price guarantee just on the two images of the host closures under this padding suffices. In either case use (19) with $`N=2P`$. The direct total including the selector becomes

```math
                  O(PR+P^2\log^3(2P)).                              \qquad (30)
```

Consequently $`R=o(P^3)`$ in this extended problem suffices for the **literal fourth power**. A bound $`o(P^3g^2)`$ alone leaves a possible growing factor there. For any fixed $`0\lt\epsilon\le1`$ the stronger $`P^{3-\epsilon}2^{O(g)+o(\log P)}`$ would give $`o(P^{4-\epsilon/2})`$ for $`g=\lfloor c\ell\rfloor`$ with sufficiently small **fixed** $`c\gt0`$, and for all slower divergent widths. This is conditional on the extended test.

## How the original reduction preserves the promise

Use the [middle-mask reduction](../../reports/2026-12-29-044629-masks.md#from-the-raw-word-to-two-intervals) and [the earlier detailed costing](../l3-counted-exteriors/transfer.md) at `63b00d385075cd58aa711ce6c6d967675db74e4c`. Here is the check at (29), including the guesses where an uncontrolled answer would matter.

In $`A_*=\mathrm{diag}(A,I_P)`$ enable $p$ new units and use target $`(e_*,0)`$. Let $U$ denote the enabled set of size $`y=x+p`$, $`R_A=\mathrm{rank}(A)`$ and $`b=\mathrm{rank}((A_*)_U)`$. Target feasibility is unchanged. Kernel vectors on $U$ have dimension $`d_0=y-b`$. The row space supported on the complement has dimension $`d_1=R_A+P-b`$ by projection, including the full identity rank.

For guesses $`q=0,g,\ldots,g\lfloor P/g\rfloor`$ put $`T_q=R_A+q+2g`$. On the complementary mask use a matrix whose kernel is the row space of $`A_*`$. Append $j$ independent fair rows with prescribed right side $`e_1`$ there and zero on the old rows, for grid indices $`j=R_A+2g,R_A+3g,\ldots`$ through $`2P`$. After individual majorities take the suffix OR for $`j\ge T_q`$. Its positive dual on $U$ swaps gates and constants, returning the complement of that OR. This is the guard for guess $q$.

* When $`d_1\le T_q-g`$, injection through row $`T_q-1`$ fails with probability at most $`2^{1-g}`$, and a hit through row $`T_q`$ costs at most $`2^{-g}`$ by union over vectors. Thus every required suffix test rejects at nullity zero except for those errors or conversion errors. An empty suffix passes the guard. When $`d_1\ge T_q+g`$, the last grid point through $`d_1-g`$ lies in the suffix. Surjectivity there fails with probability at most $`2^{-g}`$ by union over nonzero functionals. Success hits at nullity in $`[g,2g)`$ and suffices to block the guess.
* On $U$ append $`l=(q-g)_+`$ fair rows with zero right side following the original target. For feasibility take $`q=g\lfloor(P-b)_+/g\rfloor`$. Its guard must pass and $`q\le d_0\lt q+2g`$. If $l$ is positive, the new rows are onto on the supported kernel except with probability at most $`2^{-g}`$. A feasible solution can then be adjusted and nullity is below $`3g`$. For infeasibility at **any** guess with $`d_1\lt T_q+g`$, $`d_0\lt q+4g`$ and $`d_0-l\lt5g`$. Nullity above $`6g`$ has probability at most $`2^{1-g}`$ since the expected homogeneous count is $`1+(2^{d_0}-1)2^{-l}`$. Appending cannot create a solution. This covers the guard's indeterminate range.

Before conversion the relevant tests have weights in $`[a,a+g)`$ for $`a=P`$ or $`P-g+1`$. Add $g$ enabled columns with zero bottom part and $`K=M-a-g`$ enabled units in fresh top rows, giving independent uniform top parts to the other columns and target. The units absorb these parts. This moves weight to $`[M,M+g)`$ and enabled nullity **up by exactly** $g$, so the needed range becomes $`[g,7g]`$. A uniform map to $m$ rows is injective on the active span with target except with probability at most $`2^{-g}`$ by dimension at most $`M+g`$. Add $`F=2M-2P-g-K`$ independent uniform disabled columns.

For clarity, conditioning only on the unit images being independent, of failure probability at most $`2^{K-m}`$, gives uniform independent top parts on all other columns in adapted coordinates. A union over short nonempty dependences costs at most $`2^{M/3-K}`$. A short row combination on the units and disabled columns costs at most $`2^{m-K-F+M/3}`$ including rank failure. Here the number of short patterns is below $`2^{M/3}`$ by the binomial bound. For each subset remove its units by projection. The remaining top rectangle is uniform, with loss above $`b_*=\lceil3\sqrt M\rceil`$ from its smaller dimension costing at most $`4\cdot2^{-b_*^2}`$ by the subspace count. Sum over at most $`2^{2M+1}`$ subsets, using $`m-K\le P+3g`$. These are checks on the **augmented** matrix. A bad matrix can be replaced by a constant at construction time. The total conversion error at each required word is at most $`3\cdot2^{-g}`$.

Use the least odd number $J$ at least $`16P/g`$ of independent repetitions per index. Per required word and index the majority error is at most $`2^J(8\cdot2^{-g})^{J/2}\le 2^{-4P}`$. This permits fixing all choices by a union over $`2^P`$ words and $`O(D)`$ indices. AND each guard with the respective target majority and OR the results. There are $`O(D^2)`$ actual supplier calls and $`O(D)`$ positive majorities costing $`O(D^2)`$ apiece, with shared suffix ORs and one selector. With the **entire** price (29) the total is

```math
 \begin{aligned}
    O(D^2(S+1)+D^3+P^2)
        &=O(P^3 R/g^2+P^4\log^3(2P)/g^2+P^3).                     \qquad (31)
 \end{aligned}
```

In particular $`R=o(M^3g^2)`$ gives $`S=o(M^4g^2)`$ and $`o(P^6)`$ overall. The stronger power saving from (30) **restricted to (1)** gives $`o(P^{6-\epsilon/2})`$ here for the same choice of $c$. More generally $`S=O(M^6)`$ gives $`O(P^8/g^2)`$ and $`S=o(P^6g^2)`$ gives $`o(P^8)`$. These fit the literal cap eventually with $`M=16P`$. Merely bounding the total by an unspecified constant times $`P^8`$ would be insufficient.

## An actual paid test and the missing saving

The [width review](../l3-review-width/review.md#simultaneous-events-for-one-fixed-mask) at `799403e877bde559ed06c6eb1d52d21765f54b8e` covers [the faster label trial](../l3-dual-images/fast.md) at `7a15697a0edb11ab287dd0b7770cfdbade5a993f`. Use its [individual gate counts](../l3-review-width/review.md#uniform-count-before-restricting-the-width) before outer repetition. For each fixed required input on $n$ columns at linear height the error of one trial is at most $`2^{-16\lceil\log_2(n+2)\rceil}`$ and its positive size is at most

```math
                n^3 E_1(n),\qquad
         E_j(n)=2^{jg+O(\sqrt{\log_2 n})}.
```

It handles **arbitrary nullity**. Use it either at $`n=2M`$ for (1) or at $`n=2P`$ for (30), always centered at total weight $`n/2`$. For every exterior count at equality choose a deterministic trial by averaging its errors against the two **conditional** laws. If both masses are nonzero the conditional advantage is at least one minus twice the error, even if the masses are very different. Missing signs use constants. If desired, mark one exterior bit, restrict that same trial to both values and route the two copies using the bit and its opposite supplied on equality. Only the selected restriction is invoked on its actual mask. The output is positive and the other restriction can be arbitrary there. This is [the paid exterior operation](../l3-counted-exteriors/paid.md#a-single-clipped-choice-after-the-two-laws) with a new trial price. The size bound includes both copies, all raw accesses and counting.

For any fixed $`0\lt\alpha\lt1`$ and $`1\le r\le(1-\alpha)n/d`$, (24) applies with sufficiently small fixed $\theta,\eta$ depending on $\alpha$. Since $\beta_E$ tends to one uniformly, (23)–(27) give one clipped test with

```math
 \delta=\Omega_\alpha((1+r)^{-1/2}),\qquad
        s=O(n^3 E_1(n)),\qquad
        R=O_\alpha((1+r)n^3 E_1(n)).                               \qquad (32)
```

For the advantage statement use the average advantage in the proof of (25) with $`V\ge1-\theta-o(1)`$ and the uniform size bound. For $`r=1`$ one can also choose both levels and a pivot in the averaging argument. The sum of the two cut outputs on a mask is its pivot bit plus the trial answer. A uniform pivot and a uniform cutoff therefore give expected advantage at least $`(1-2\cdot 2^{-16\lceil\log_2(n+2)\rceil}-d/n)/2`$. This uses neither a fixed family covering all input words nor shared amplification between trials.

With $`r=1`$ the entire supplier (29) is $`O(M^4 E_1(M))`$. Even at $`g=\lfloor\ell\rfloor`$ it is bounded by $`M^{5+o(1)}=O(M^6)`$. The resulting grid total is $`O(P^6 E_1(P)/g^2+P^3)\le P^{7+o(1)}`$, strictly below $`P^8`$ at every allowed growing width. Direct placement costs $`O(P^4 E_1(P))\le P^{5+o(1)}`$ throughout. One may let $`r=P^{o(1)}`$ grow in both applications at the cost of the displayed $`1+r`$ factor. Even $`r=P^\lambda`$ up to rounding for fixed $`0\lt\lambda\lt1`$ and $`g=\lfloor c\ell\rfloor`$, $`0\lt c\le1`$, gives at most $`P^{4+\lambda+c+o(1)}`$ directly and $`P^{6+\lambda+c+o(1)}`$ through the grid. Since $`\lambda+c\lt2`$ this fits eight by both routes. This quantifies the price of one paid clipped test followed by one vote. At growing $g$ even (32) at fixed $r$ still carries an exponential in $g$ compared with the desired quadratic factor. It does **not** establish that any such factor is necessary outside the excluded classes.

## Endpoints and scope

With any applicable placement, $`g=\Theta(\sqrt\ell)`$ gives $`\ell-L/2+O(1)`$ NOTs and $`g=\Theta(\ell)`$ gives $`\ell-L+O(1)`$. Any slower divergence saves $`\log_2 g-O(1)`$. For every fixed degree $`a\gt4`$ choose $`0\lt c\le1`$ with $`c\lt a-4`$ and $`r=1`$ or a subpolynomial growing $r$. The direct result recovers the reviewed endpoint for all sufficiently large orders. The grid estimate from (32) gives the same conclusion for every fixed $`a\gt6`$ with $`c\lt a-6`$. The original [three lower inputs](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) are induced packing at the prescribed scales, full Index lifting at $`2^{32784}`$ and connected odd rational Tseitin degree. Under them the reviewed comparison is $`K_a(P)=\ell-L+O_a(1)`$ for $`a\gt4`$. No lower premise is used in the upper constructions. At eight, the upper already rules out either proposed stronger lower target $`\ell-L/2-O(1)`$ or $`\ell-O(1)`$ in this model.

Two other comparisons delimit this implication.

* The earlier [image trial review](../l3-review-images/review.md#probability-and-gate-count) at `ae8e3b973120a86cd4d12ca768dcaa5a0c3fa39a` checked the version at `6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f`. With that version (32) had $`E_2`$ in place of $`E_1`$. The grid estimate alone then needed $`c\lt1`$ at eight for $`r=P^{o(1)}`$.
* [Shared amplification](../l3-shared-amplification/result.md) at `29430da2b56417c05437786e7d5366bf33cabd8d` gives a candidate exact positive decision of size $`n^{15/4}2^{g+o(\log n)}`$ by sharing coded coordinates across versions. Its stated consequence at every fixed degree above $`15/4`$ includes the fourth power. Dividing the joint cost by the number of versions does not supply a stand-alone test at that quotient. The versions use one another's answers. This addresses the full decision by a different method and creates no conflict with the query obstruction. The present comparison carries out no independent review.

No unbounded gain beyond these comparisons is claimed. A restricted version of the price lemma must cover every required call of the chosen reduction, or both padded images for the direct version. A bound supplied only on a subsequence transfers only there. The one-matrix obstruction is against a universal guarantee for the specified query classes. It supplies no lower bound for a different matrix engineered from the particular host.

## A shared producer changes which price is being compared

A further application clarifies the [common-law producer and terminal tests](../l3-common-laws/laws.md#physical-price-of-the-producer) at `d842370f11f12cdda8be34b6606165ffbd541b06`. If a **fixed** positive circuit of price $B$ on $n$ raw bits provides shared signals before either law is specified, it can be paid once in (19). Require $`(s_{\rm private}+1)/\delta^2\le R_{\rm private}`$ for a residual test chosen after every pair of laws. Then exact decision costs

```math
                   B+O(nR_{\rm private}).
```

Use the unit-price version of (19) on the raw words, with access to the fixed signals while evaluating each sampled test. Minimax is on the same pairs and the union is still over at most $`2^n`$ words. No union over the possibly much larger space of formal signal vectors is needed. A producer chosen **after** the laws must instead be charged to each test that needs it unless joint sharing of the sampled realizations is separately established.

For the cited candidate the respective upper charges are $`n^{7/2}2^{3g/2+o(\log n)}`$ and $`n2^{g+O(\sqrt{\log n})}`$ with advantage at least one half. This recovers its stated fixed-mark decision price and, for example, would fit the direct fourth power at fixed $`g/\ell`$ below one third with fixed slack. Even for one outer trial, the first term of that work's accounting (8)–(10), divided by the number of independent outer trials of order $`n/s_0`$ at block length $`s_0`$, still budgets $`n^3 2^{g+o(\log n)}`$. This estimate does not give the desired single-test ratio. Our vote implication permits different test prices and only a pair-of-laws premise. The cited candidate has a pointwise trial distribution of its own. It is separate evidence, without a review verdict here.
