# What fails when lengthening the sparse boundary intervals

There are **two separate tests**. The original list properties can allow a wrong answer on a real boundary at the very first extra weight. A smaller intersection allowance fixes this. Even after that repair, the method of computing an exact positive extension of each supplied signed test encounters a quantitative price. The latter conclusion is about a particular interface. Both tests below use the actual seed.

## The promises and what can supply them

Use [Kardeş v1, Section 3, p. 6](https://arxiv.org/pdf/2612.00464v1#page=6) with the [CKR constants in Theorem 2.19](https://arxiv.org/pdf/2012.03883v2#page=12) and padding at parameter one. Write $`L=\log_2 n`$, $`\ell=\log_2 L`$, $`\tau=\log_2\ell`$. Thus $m$ is the least prime at least $`L^2\ell^3`$, $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log_2 m)`$. The witnesses $T$ are the images of the first $k$ points $`1,\dots,k`$ under polynomials of degree less than $c$ over the field of order $m$, restricted to images with at least $`k/2`$ points. Use only their sizes, nonemptiness of the family and the bound $`m^c\le 2^{(1/2-\gamma)k}`$ on their number for a constant $`\gamma\gt0`$. Put $`\delta(X)=\min_T |T\setminus X|`$. The seed $h$ accepts at deficit zero.

Use [HOST's list and promises](https://github.com/amcnamara/research-complexity/blob/f9795736e442d2361ec0815ded7a59bc8586b841/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md). Start at $`p_0=2k`$, advance from $p$ to $`p+1+\lfloor pL/k\rfloor`$ until exceeding $m$ and let $`p(t)`$ be the last anchor at most $t$. Put

```math
 D=\lfloor L/\ell^6\rfloor,\qquad b_*=\lceil2k/\tau\rceil,\qquad B=b_*+D=o(k).
```

On weight $p$ the signed source $`f_p`$ must accept every true word having a pivotal deletion and reject every false word of deficit at most $B$. We keep this exact promise even when considering wider intervals. Call a source satisfying it legal.

**Source obstruction, credited separately.** [HOST's later result](https://github.com/amcnamara/research-complexity/blob/f21ca43e2cebfdfd13b02edc1e61a321bffb279d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/result.md), using [minimality after restriction](https://github.com/amcnamara/research-complexity/blob/f21ca43e2cebfdfd13b02edc1e61a321bffb279d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md) and [switching](https://github.com/amcnamara/research-complexity/blob/f21ca43e2cebfdfd13b02edc1e61a321bffb279d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md), rules out polynomial ORs of literal signed CNFs at each $`m/32\le p\le m/16`$. Pivotal true words and deficit one already suffice. The list hits this strip since its successive ratios are $`1+o(1)`$. The [partition extension](https://github.com/amcnamara/research-complexity/blob/f21ca43e2cebfdfd13b02edc1e61a321bffb279d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/partition-exchange.md) includes certificates by at most $`\kappa k/L`$ paid CNF answers and a partition with at most $`\beta m/L`$ cells from polynomial lists, with small constants depending on the degree. Thus assuming a polynomial signed CNF cover on all anchors, even without the other slices, would make a positive conditional application empty. Neither result supplies an obstruction for general signed DAGs or all of [HOST's local linear atoms](https://github.com/amcnamara/research-complexity/blob/f9795736e442d2361ec0815ded7a59bc8586b841/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data).

Two further candidate obstructions narrow the local option, under the original sparse tolerance on this strip.

* [The simulation supervisor's alignment](https://github.com/amcnamara/research-complexity/blob/4189372f6f64d0d706454ac1f7e1c004d1ac9f22/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-152218-alignment.md) excludes a polynomial disjunction with at most $`2^{(1/2-\epsilon)c\tau}`$ summary states per term for fixed $`0\lt\epsilon\lt1/2`$. Equality of states must persist under adding a common disjoint set. Each state may select a different polynomial signed literal CNF on the whole input. Requiring rejection at deficits through $c$ suffices.
* [HOST's vector bound](https://github.com/amcnamara/research-complexity/blob/1a78750f926f04c8c3fda22f3469a3058cb4ae4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-residues/vectors.md) allows independent inspection of a small exceptional region in each term, with an arbitrary answer based on that region and additive measurements outside it. Some term needs field rank $`\Omega(m\tau/\ell^2)`$ even after the allowed removal. This version gives no additional arbitrary literal CNF on the entire word.

These statements have different interfaces. A large collection of independent local atoms can exceed both joint budgets. The source lower bounds are credited comparisons, separate from the transfer test below.

For a live comparison assume ordinary size $`n^A`$ for K3 at all sufficiently large lengths. This supplies a legal **signed DAG** at each weight by [restriction](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md) and propagation of both polarities, including a dual gate for every AND and OR. Each unary NOT exchanges wires. This gives no depth guarantee. A polynomial source with the local atoms remains a separate premise. One may expand a local atom in an ordinary DAG by tracking partial residues with one state per residue and charging all transitions on each sign. A fixed number of simultaneous sums uses $`m^{O(1)}`$ states. The guards below use only literals, so they also preserve that larger source syntax if available.

## A distance crossing on the fixed seed

For each integer weight $`2k\le w\le m/16`$ the deficit takes every integer value from zero through $`\lfloor k/8\rfloor`$. Indeed start with a uniform $w$-set. For any particular witness, deficit at most $`\lfloor k/8\rfloor`$ would include at least $`3k/8`$ specified positions after allowing at most $`2^k`$ choices. Its probability summed over witnesses is at most

```math
 2^{(1/2-\gamma)k}2^k(1/16)^{3k/8}\le 2^{-\gamma k}.
```

Some word is farther away. Walk by single exchanges to a padded witness. Every exchange changes each deficit by at most one, hence also their minimum. In particular one can take a step from $`B+1`$ to $B$. This argument requires no typicality of a boundary under a chosen distribution.

## A sharp failure at one extra weight

HOST's test on $`[a,b]`$ is

```math
 [|X|\ge b+1]\ \lor\space
 \bigvee_{t=a}^b\bigvee_{W\text{ listed at }t}\space
 \big([|X\cap W|\ge t-p(t)]\land A_{p(t)}(X\setminus W)\big).
 \qquad (1)
```

Here $`A_p`$ is positive and exact for the signed test at weight $p$. Lists must serve every $t$-word containing $T$ with some mask hitting exactly $`t-p(t)`$ ones and missing $T$. Every mask must meet every witness in at most $`b_*`$ positions.

Choose an anchor $`p\in[m/24,m/20]`$, let $`t=p+b_*`$ and take the interval $`[t,t+D+1]`$. For large lengths $`b_*\le\lfloor pL/k\rfloor`$ so $`p(t)=p`$. At weight $`p+D`$ take a word $A$ of deficit $`B+1`$ and a closest witness $T$. Insert $D$ missing points of $T$ and remove $D$ points outside $T$, obtaining $Y$. The deficit is exactly $`b_*+1`$ by the exchange bound and $T$. Let $W$ consist of $`b_*`$ remaining missing points of $T$. Put $`X=Y\cup W`$. Its deficit is one, since each addition decreases deficit by at most one and $T$ realizes the bound. Thus $X$ and its completion by the last point form a genuine internal boundary edge at weights $`t+D,t+D+1`$.

Append $W$ to an otherwise valid list. This preserves **both** properties since $`|W|=b_*`$. The $p$-set $`Z=A\cap Y`$ has deficit at least $`B+1`$. Add an exact signed indicator of $Z$ to any legal source by OR. This is still legal. The mask passes the count at $X$, and $`A_p(Y)=1`$ by positivity from $Z$, even with unlimited resources for the extension. So (1) accepts the false endpoint. This tests sufficiency of the two list properties for a longer interval. It allows an adversarial legal source and list.

**Repair.** Replace the intersection cap by $`b'=\lfloor b_*/2\rfloor`$. The same probability proof as in [HOST](https://github.com/amcnamara/research-complexity/blob/f9795736e442d2361ec0815ded7a59bc8586b841/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md#restricting-the-possible-erased-positions) works. For $`e=t-p`$ sample with probability $`\theta=e/t\le L/k`$, using the empty mask when $`e=0`$. A prescribed pair is served with probability at least $`\exp(-2ke/p)/(t+1)\ge\exp(-2L)/(t+1)`$ by the binomial mode and sampling without replacement. Failure of the new cap has probability at most

```math
 2^{(1/2-\gamma)k}(\mathrm e k\theta/b')^{b'}\space
 \le 2^{(1/2-\gamma)k-(3/2-o(1))k}
```

since $`\log_2(\mathrm e L/b')\le-3\tau/2+\log_2\tau+O(1)`$. Discard bad samples. At most $`n^{2\log_2\mathrm e+o(1)}`$ independent trials suffice by a union bound over $`2^{m+k}`$ pairs. All choices are nonuniform and charged as distinct bindings.

Now let $`b-a=O(L)`$. The winning endpoint uses a serving mask, leaving a pivotal true residual of the required size. At a losing endpoint $X$ of an internal edge completed into a witness $T$, a passing term with an exact subset extension would give an accepted $p$-set $`Z\subseteq X\setminus W`$. Since $`|X|\le b-1`$,

```math
 1\le\delta(Z)\le |T\setminus Z|\le 1+b'+|X|-t\le b'+b-a\le B .
```

This is excluded. The signed **promise radius** therefore accommodates span $`\Theta(L)`$ after the change. It is essential to check the price of that extension.

## Exact extension even for legal sparse tests

At an anchor $p$ let $`1\le g`$ and $`p+g\le m/16`$. Require a positive template, independent of the supplied signed description, exact at weight $p$ and computing [subset extension (2)](calls.md#the-interface) through weight $`p+g`$, as in the core guarantee of [HOST](https://github.com/amcnamara/research-complexity/blob/f9795736e442d2361ec0815ded7a59bc8586b841/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md). Fix the seed. Even if the descriptions are restricted to **legal** ones of polynomial size, the template needs at least

```math
 \binom{p+g-1}{g-1}=\frac{g}{p+g}\binom{p+g}{g}
 \qquad (2)
```

distinct calls for some upper word of deficit exactly $B$. This holds in the signed DAG setting under the ordinary hypothesis. More generally the argument needs one legal source, its guarded versions below and a common polynomial price covering them. The call sees signed literal ports, even when the source internally computes additional tests. Calls with exposed internal wires fall outside this model.

Take a crossing $`A\to Y`$ from deficit $`B+1`$ to $B$ at weight $`p+g`$. Every $p$-subset of $Y$ omitting the new position lies in $A$, hence is unconstrained. Start with

```math
 f_0(x)=f_p(x)\land\bigvee_{i\notin Y}x_i .
```

It is legal since every subset of $Y$ is false and every forced winner uses an outside bit. For each unconstrained subset $Z$ above take $`f_Z=f_0\lor[x=Z]`$. Apply [the guards and first drop](calls.md#why-the-price-is-at-least-the-multiplicity). The baseline rejects $Y$ under exact extension, and the alternative accepts $Z$. These two targets differ only at $Z$, giving (2). At an upper word farther than $B$ this gives the full binomial. Positive templates are allowed distinct lists for each anchor, gap and upper word, subject to serving its lower words.

In contrast, at an actual **lower endpoint** of a boundary test (a false seed word of deficit one), all its $p$-subsets for $`g=O(L)`$ have deficit at most $`1+g\le B`$. The legal predicates cannot vary there. For a method committed to supplying **every** lower word and guaranteeing one consistent word per active signed table at this endpoint, [the table count](calls.md#what-survives-beyond-universal-calls) still gives the full binomial. Such endpoints exist by the crossing. Neither proof bounds a separator allowed to ignore failing lower words, change its wiring arbitrarily on reading a source, or exploit correctness just on the boundary. In particular for exact agreement with $h$ on the entire slice, the alternative predicates are unavailable.

## Prices and surviving width

For $`1\le g=O(L)`$ the full multiplicity $`M=\binom{p+g}{g}`$ satisfies

```math
 g\log_2((p+g)/g)\le\log_2 M\le g\log_2(\mathrm e(p+g)/g).
 \qquad (3)
```

[The two levels of labels](calls.md#two-levels-of-additive-labels) suffice at size $`M(S+1)m^{O(1)}`$ for a signed DAG of size $S$, including guards and all requested bindings. The call lower bound (2) loses only $`O(\log m)`$ bits. Two scales matter.

* At $`p=\Theta(k)`$ and $`g=\Theta(L)`$ or $`\Theta(L/\tau)`$, the logarithm in (3) per unit is $`(3/2+o(1))\tau`$. A call allowance $`n^C`$ forces $`g\le(2C/3+o(1))L/\tau`$ for this interface. Conversely $`g=\lfloor\alpha L/\tau\rfloor`$ takes at most $`(S+1)n^{3\alpha/2+o(1)}`$ gates.
* At $`p=\Theta(m)`$ and $`g=\Theta(L)`$ or $`\Theta(L/\ell)`$ the corresponding rate is $`(1+o(1))\ell`$. The cutoff is $`(C+o(1))L/\ell`$ and $`g=\lfloor\alpha L/\ell\rfloor`$ costs at most $`(S+1)n^{\alpha+o(1)}`$.

The upper estimates hold for any fixed $`\alpha\gt0`$. Monotonicity of the binomial in $g$ gives the asserted cutoffs by testing any fixed larger coefficient. Even if only the intermediate outputs needed for (1) are built, retaining the guarantee for **every residual through the gap** forces $`\Omega(m\ell/L)`$ intervals. Intersect each interval with $`[m/24,m/20]`$, let $t$ be the first weight there and use its anchor $`p(t)=\Theta(m)`$. If the intersection has $q$ weights, the proof using all such residuals requires gap at least $`q-2`$ for the term at $t$, since the last possible losing endpoint is at the penultimate weight. It suffices to test up to gap $`\min(q-2,\lfloor L\rfloor)`$ when $`q\ge3`$. Sum over the strip. This lower bound concerns the prescribed conversion with that guarantee and a polynomial number of bindings. Raw size for a different score is a separate question.

## Paying the even cuts as well

Here is an upper bound matching the dense scale for **arbitrary positive binary DAGs**. Set $`z=\lfloor\alpha L/\ell\rfloor`$. Use singleton blocks below $2k$ and then consecutive blocks of length $z$ with a possibly shorter last one. For (1) use the repaired lists and extension through $`p+z-1`$ clipped at $m$. For singletons just use the upper threshold. Every block bit vanishes below its block, since passing the count and the extension requires at least $t$ ones, and is one above. Count the thresholds by positive prefix tables in $`O(m^2)`$ gates per binding. Within a block of index $j$ starting from zero, set $`s(X)=2j+B_j(X)`$, where $`B_j`$ denotes its bit. Even thresholds of $s$ are block entry tests, odd thresholds are the bits. Thus $s$ is increasing, starts at zero and rises at all boundary edges. Its span is $`O(k+m/z)`$.

Use [HOST's guard, formulas (1)–(3)](https://github.com/amcnamara/research-complexity/blob/f9795736e442d2361ec0815ded7a59bc8586b841/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/boundary.md#sufficiency-and-finite-price). Set $`j'=\lfloor |X|/z\rfloor`$ and $`\rho=s-h+j'`$. This rank is nonnegative and increasing since $s$ rises at each change of $h$. For all odd and even cuts of $`2\rho+h`$ respectively compute

```math
 \begin{aligned}
 G_i&=\bigvee_l([|X|\ge lz]\land[s\ge i+1-l]),\\[0pt]
 E_i&=\bigvee_l([s\ge i-l]\land C_{i,l}).
 \end{aligned}
```

Use $`0\le l\le\lfloor m/z\rfloor`$. Here $`C_{i,l}`$ is the positive clip of the increasing bit $`[s-h+l\ge i]`$ to the block $`lz,\ldots,(l+1)z-1`$. Use zero below and one above. Its ordinary source needs two thresholds of $s$ and the signed bit $h$. For the clip OR the exact subset extensions for every weight of this block and add the upper threshold. Monotonicity proves soundness within the block and the actual weight gives completeness. In $`E_i`$ the current block gives the right answer. Later clips vanish and any earlier guard suffices since $`s+j'\ge i+1`$ then. The odd formula follows directly from $`\rho+h=s+j'`$.

If $S$ bounds the size of each signed anchor DAG and $`S_h`$ the ordinary seed size, the total including all addresses is at most

```math
 (S+S_h+1)n^{2\log_2\mathrm e+2\alpha+o(1)} .
```

Indeed the list costs $`n^{2\log_2\mathrm e+o(1)}`$, each extension at most one factor $`n^{\alpha+o(1)}`$ above its source by (3) uniformly up to $m$, and even clips pay that factor once more including fresh copies of both score cuts. The number of weights, block indices, thresholds and prefixes contributes only $`m^{O(1)}=n^{o(1)}`$. Unused comparison addresses are constants. The width is $`O(m\ell/L)`$. For exact signed DAGs at **all** weights, direct clips of $h$ and the weight rank $`\lfloor|X|/z\rfloor`$ suffice at $`(S_h+1)n^{\alpha+o(1)}`$. The even cuts are then just weight tests.

This comparison isolates a loss of the conversion. For unrestricted positive depth the earlier [ROOT short bands](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) already give $`O(m\tau/L)`$ width from ordinary size alone. HOST's raw odd circuits have five layers before binary expansion, with width $`O(m\ell^6/L)`$ under the extra source hypothesis. Our positive tables do not preserve those layers.

## Checks

[Anchors.lean](Anchors.lean) checks the discrete crossing, preservation of both requirements by the alternatives, the two deficit calculations given their step bounds and the even guard. [anchors.py](anchors.py) uses one witness on 16 bits. It finds 1, 7 and 28 free alternatives at the tested crossings. For the stated sizes it tests all masks of the prescribed size that meet the count at the losing word. At gaps zero, one and two, respectively 0, 15,120 and 88,200 terms accept a losing endpoint under the old cap. None do with the smaller cap. It also checks 2,228,224 odd and even answers with a deliberately inexact block bit. These finite controls illustrate the hand proofs and do not instantiate the asymptotic seed.
