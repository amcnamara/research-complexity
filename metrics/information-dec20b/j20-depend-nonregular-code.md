# Entropy and affine prediction on the complete four-vertex cycle space

DEPEND · j20-depend-nonregular-code · 21 December 2026 · start `cc1e5d62a`. Scoped results by hand, with a required numerical enclosure and partial Lean checks. Independent review and priority open.

## Comparison

Let $C$ consist of the even-degree edge subsets of the complete graph on four vertices. There are eight letters, the empty set, four triangles and three four-cycles. The request is known and fixed, the uniform law $P$ on $`C^n`$. With no observations or shared seed a private encoder sends one of $M$ labels, followed by a private draw from the selected distribution. Each distribution is in the closure of the family proportional to $`\exp L`$ on all $`6n`$ visible bits, with $L$ an arbitrary real quadratic including fields, any cross edges, and no hidden vertices. This costs $`\lceil\log_2 M\rceil`$ bits. Parameters and computation are free. The encoder uses the mixture weights, so simulation and mixing agree exactly. Measure whole-word TV, in particular at tolerance $`1/8`$.

The [earlier mask comparison](j20-depend-linear-support.md#a-strict-gap-in-the-criterion) with its [check](j20-check-linear-support.md) gives the unrestricted lower rate $`3-\log_2((1+\sqrt{57})/2)`$ and upper rate one. The one- and two-copy legal-only face counts are four and sixteen. Prior exposure included these counts and the [four-bit](j20-depend-weighted-parity.md) and [positive](j20-depend-parity-interior.md) order estimates. The initial prediction was a one-bit rate. A larger legal face on a fixed tile or a strict gain via leakage would falsify it. Translations by $C$ and graph symmetries preserve the model. Independent products multiply list sizes and add at most their TV costs. The lower bounds include joint decoders that dispense with any prescribed partition.

**Unrestricted improvement.** At every fixed positive overlap the lower rate is at least $`11/12`$ bits. More precisely, with $`\omega=1-\mathrm{TV}(P,Q)`$ for an $M$-component mixture $Q$,

```math
\frac{11n}{12}\le\log_2 M+\frac{93}{43}\log_2(1/\omega). \qquad (1)
```

**Sharp transfer.** One bit suffices even exactly. Any exponential saving requires violating a prediction condition. On each component, after choosing a vertex per copy, try to recover the three incident edges from all remaining edges by affine prediction. Allow coefficients polynomial in $`o(n)`$ arbitrary real summaries of the word. If the degree is bounded and the mean error vanishes with bounded evaluated coefficient norms, then the rate is at least one. The exact version allows unbounded norms. The statement below gives the coverage threshold and permits subexponentially many different predictors per label.

**Global barrier.** At (12)–(16) even exponentially many independent replicas with all relative differences observed can pass separate conditional fits despite requiring exponentially many true labels. The example distinguishes separate fitting from a common quadratic explanation. The sharp rate for the unrestricted uniform request remains open.

## Entropy with an order cost

Use natural logs, $`h(x)=-x\ln x`$ with $`h(0)=0`$, $`K=\ln2`$. For any law $R$ supported on $`C^n`$ and quadratic component $q$ we prove

```math
H(R)\le \frac{25}{12}Kn+\frac{50}{43}D(R\Vert q). \qquad (2)
```

Assume $q$ positive, passing to limits for finite divergence at the end. Take two independent draws from $R$ and let $S$ be their bitwise difference. At each changed position the two local words are determined up to order by their agreement bits together with the mask. They are also determined up to order by their disagreement bits and the mask. Indeed, for any nonempty $`s\in C`$ only zero and $s$ are supported on $s$, and only zero is supported on its complement. Write $J$ for the list of these unordered pairs.

Under two independent proposal draws, conditional on the mask, agreement and disagreement bits are independent. Crossing edges in the sum of two quadratic scores cancel in sign coordinates. Under the true pair law $J$ is a common function of those two sectors given the mask. Thus $`H(J\mid S)\le2D(R\Vert q)`$ by conditional mutual information and the divergence chain rule.

Reveal $`S,J`$ and then the two words in parallel, letter by letter. At one position let $`P,P'`$ be the two conditional letter laws given their respective pasts alone. They are independent random vectors of the same law, with mean $p$. Set $`u=\sum_j p_j^2`$ and let $s$ now denote the local mask distribution. The local contribution after separating out $`H(J\mid S)`$ and using subadditivity on $`H(S)`$ is at most

```math
H(s)+(1-u)K+\sum_j p_j\mathbb E h(P_j) -\mathbb E\,\mathrm{JS}(P\otimes P',P'\otimes P), \qquad (3)
```

where $`\mathrm{JS}`$ is the average divergence to the midpoint. At equality of the two letters, retain only the two pasts and equality. Their common law has weights proportional to $`P_j P'_j`$, so its cross entropy against $P$ gives the third term after including the event weight. On change retain the unordered pair and the pasts. For each such pair the entropy saving over a fair order bit is exactly its contribution to the last term, by swapping the two weights. The diagonal contributes zero.

### A scalar charge for variable posteriors

For distributions $`P,Q`$, write $`\rho=\sum_j\sqrt{P_j Q_j}`$. The [binary entropy chord](j20-depend-parity-interior.md#two-binary-entropy-facts) gives $`\mathrm{JS}(P\otimes Q,Q\otimes P)\ge K(1-\rho^2)\ge K(1-\rho)`$. For independent copies the expected last expression equals $`K\sum_j \mathrm{Var}(\sqrt{P_j})`$.

For one atom put $`x=\mathbb E P_j\gt 0`$, $`W=\sqrt{P_j}`$, $`w=\mathbb E W`$ and $`d=h(x)-\mathbb E h(P_j)`$. We use

```math
d\le L(x)\mathrm{Var}(W),\qquad L(x)=3-\ln x+2\ln((1+2\sqrt{x})/3).
```

Indeed for $`f(w)=2w^2\ln w`$ the second derivative is $`6+4\ln w`$. In Taylor's integral remainder, Jensen under density $`2(1-t)`$ for $`0\le t\le1`$ bounds the coefficient of $`(W-w)^2`$ by $`3+2\ln((2w+W)/3)`$. This extends to $`W=0`$ by continuity and $`w\gt 0`$. Use $`W\le1`$ and $`w\le\sqrt{x}`$. After averaging, the other term is $`f(w)-x\ln x\le-(\ln x)\mathrm{Var}(W)`$. This proves the bound. The function $L$ is positive and decreasing, as follows also from $`L(x)=3+2\ln((2+1/\sqrt x)/3)`$.

Take $`c=.28`$ and $`t(x)=\min(c,x+K/L(x))`$ with $`t(0)=0`$. Since $`0\le d\le h(x)`$,

```math
x\mathbb E h(P_j)-K\mathrm{Var}(W) \le (x-t(x))h(x)+c\mathbb E h(P_j).
```

Thus it suffices to bound

```math
H(s)+(1-u)K+\sum_j(p_j-t(p_j))h(p_j)\le(2-c)\frac{25}{12}K. \qquad (4)
```

In fact summing (3) then gives $`2H(R)\le2D(R\Vert q)+(2-c)(25/12)nK+cH(R)`$, proving (2).

### An omitted difference

The four largest atoms realize at most six of the seven nonzero differences. Choose an omitted one. Translation by it pairs the top four with the other four. For a pair of masses $`x,y`$, larger first, its contribution to that mask probability is $`2xy`$. Use cross entropy for $s$ with weights $`\alpha=.21`$ on zero, $`\beta=.085`$ on the omitted mask, $`\gamma=(1-\alpha-\beta)/6`$ on each other mask. Write

```math
f_\lambda(x)=x^2\ln(\gamma/(2\alpha))+(x-t(x))h(x)-\lambda x .
```

For each pair it suffices to verify

```math
\ln(2/\gamma)+\lambda+ 4(f_\lambda(x)+f_\lambda(y)+2xy\ln(\gamma/\beta)) \le(2-c)\frac{25}{12}K . \qquad (5)
```

Average over the four pairs using the same $`\lambda`$ and their total mass one. This gives (4), since $`s_0=u`$.

Choose $i$ from zero through nine so the fifth largest mass lies in $`[i/50,(i+1)/50]`$. The [interval program](j20-depend-nonregular-code.py) proves (5) on $`x\ge i/50`$, $`0\le y\le(i+1)/50`$, $`x\ge y`$, $`x+y\le1`$. It takes $`-1000\lambda`$ successively equal to

```math
357,\ 342,\ 327,\ 310,\ 302,\ 302,\ 283,\ 259,\ 241,\ 227.
```

The 41,086 visited boxes include discarded regions. This uses only the [preceding arithmetic helpers](j20-depend-parity-interior.py) with integer endpoints scaled by $`10^{24}`$, outward products, reciprocals and square roots, and correctly rounded Decimal logs with two units of padding at that scale. On each atom interval use a lower bound for $t$ from its left endpoint since $h$ is nonnegative. Near zero the code uses $`0\le h\le1`$ when the interval extends beyond $`1/4`$.

For (1), normalize the pointwise minimum of $`P,Q`$ by its mass $`\omega`$ and extend to the label using the mixture posterior. The density relative to either word law is at most $`1/\omega`$. The resulting entropy is at least $`3nK-\ln(1/\omega)`$, and by the joint divergence chain rule the mean divergence of its label conditionals to the original components is at most $`\ln(1/\omega)`$. Apply (2) and spend at most $`\ln M`$ on the label.

## Sharp rate under affine prediction

Use sign coordinates. At each copy choose one vertex. The three opposite rim edge signs $`x_1,x_2,x_3`$ are free, and the spoke signs are exactly $`x_1x_2,x_1x_3,x_2x_3`$ by the degree conditions. An affine predictor for a spoke uses all $`3n`$ free signs. Its intercept and slopes are polynomials of degree at most $d$ in $k$ real numbers $z$ that can be arbitrary functions of the whole word.

Consider any subset of legal words where the same predictors work. If all predictions are exact, its cardinality is at most

```math
4^n\binom{k+3nd}{k}. \qquad (6)
```

More generally assume the evaluated absolute coefficient sums, including the intercept, are at most $B$ for every row. If all errors have absolute value at most $`\delta\le1`$, and $`j\ge0`$ is an integer with

```math
8^n(B+1)^{3n}\delta^{j+1}\lt 1,
```

then the cardinality is at most

```math
4^n\binom{k+3nd}{k}\binom{3n+j}{j}. \qquad (7)
```

Indeed, each word has an indicator polynomial in the free signs, the product of $`(1\pm x_i)/2`$ with signs chosen for that word. Its absolute coefficient sum is one. In each monomial replace squares by one and any within-copy pair of distinct signs by its affine predictor plus a residual variable for that spoke. Every replacement lowers free degree at least one. After at most $`3n`$ steps along a branch there is at most one free sign per copy. The coefficient degree in $z$ is at most $`3nd`$. With the residuals set to their actual errors the evaluations agree exactly. Under exact prediction keep only terms without residuals. This gives (6) by counting features since the evaluation matrix is the identity.

In the approximate case truncate at residual degree $j$. For each point, evaluate the coefficient polynomials at its own $z$ before bounding the expansion. Each step multiplies the total absolute weight along the expansion tree by at most $`B+1`$, so the discarded terms change each entry by at most $`(B+1)^{3n}\delta^{j+1}`$. The evaluation matrix stays invertible by diagonal dominance, giving (7) by counting retained features. No discretization or bounded range of the summaries is used.

For bounded $`d,B`$, $`k=o(n)`$ and $`\delta=o(1)`$ one can choose $`j=o(n)`$ and both binomial costs are subexponential. The same rate holds if each covered word has mean absolute error $`o(1)`$ over spokes, uniformly on the covered set. Discard copies with some error larger than the square root of the mean bound. Record the exceptional locations and their free signs at cost $`o(n)`$ bits. Pinning those values preserves the remaining prediction format and the row bound. Apply (7) to each resulting set. Exact prediction needs no coefficient bound. In particular any real affine system with full column rank on the spoke variables gives (6) with $`k=0`$ by solving for them. Even rank deficiency $`o(n)`$ suffices by recording the free spoke parameters.

Allow $`\exp(o(n))`$ such descriptions per label with uniform asymptotic bounds. It is enough that the total mixture-weighted mass of legal words missed by their own label's descriptions is smaller than $`\omega`$ by a fixed positive amount. The union of the covered sets must then have target mass bounded below, since the remaining overlap is at most this missed mass. Counting by (6) or (7) gives $`\log_2 M\ge n-o(n)`$. In particular if the mixture has bounded row norms and vanishing mean absolute prediction error on legal outputs, discard words beyond the square root of that bound by Markov. Exponentially cheaper simulation would require violating this coverage test.

For attainment in the exact affine subclass, require each spoke **bit** to equal the ordinary sum of its two incident rim bits. The negative sum of squared discrepancies exposes the four legal letters with at most one rim bit set. Translating by the triangle of all rim edges gives the complementary four. Uniformly choosing one of these faces per copy and sampling uniformly within it realizes the target exactly. The affine equations also hold in signs after a change of constants.

## A barrier for a site-by-site entropy proof

The scalar order method has a strict limitation even if one retains the exact conditional order costs. Replace the third term in (3) by the true entropy of the common letter given the two histories and local equality, weighted by its probability. Call the resulting expression $W$. A proposed sitewise proof of one bit by sorting, as in the positive-parity argument, would use

```math
W-4K\le c(\mathbb E H(P)-2K),\qquad 0\le c\le2 . \qquad (8)
```

This is false for abstract random conditional laws. The same counterexample works with (3).

Let $F$ be the four-letter face used for attainment. Its six pair differences are distinct and the missing difference $d$ is the triangle of all rim edges. Take $`z\in F+d`$. For $`0\lt \epsilon\lt 1`$, use a random conditional law equal to the point mass at $z$ with probability $`\epsilon`$, otherwise equal to a mixture of uniform on $F$ with probability $`1-\epsilon/8`$ and $z$ with probability $`\epsilon/8`$. Then

```math
\begin{aligned} \mathbb E H(P)-2K &= \tfrac18 \epsilon\ln(1/\epsilon)+O(\epsilon),\\[0pt]
W-4K &= \tfrac9{16}\epsilon\ln(1/\epsilon)+O(\epsilon). \end{aligned}
```

Indeed the mean rare mass is $`r=9\epsilon/8-\epsilon^2/8`$. The formerly missing mask has mass $`r(1-r)/2`$ and all other mask cells remain near their positive values. The order cost in (3) is $`O(\epsilon)`$ by coincidence of the two conditional laws except on an event of that order. For the equal-letter term the two common histories still yield equal weights on $F$ and only $`O(\epsilon^2)`$ weight on $z$. Other histories contribute at most $`O(\epsilon)`$. At zero the mask distribution has probabilities $`1/4`$ and six times $`1/8`$, the order budget is $`3K/4`$, and the weighted common-letter entropy is $`K/2`$. This proves both expansions. In particular the skew arises at a positive conditional entropy excess. A single-site comparison cannot charge the seventh mask using only these savings. These histories need not arise simultaneously under a legal quadratic decoder. An argument using compatibility across masks or histories is still possible.

A separate failed restriction argument uses $n$ random binary linear equations on the $`3n`$ free bits. The corresponding kernel $D$ can be chosen with

```math
\sum_{s\in D}|D[s]||D[\bar s]|=O(4^n),
```

where $`D[T]`$ denotes words vanishing outside the indicated edge set. Indeed the expected zero contribution is at most $`1+4^n`$. For a nonzero mask changing $j$ sites, the two ambient shortened dimensions are $j$ and $`3(n-j)`$. Conditional on the mask being in the kernel, the first space contains the mask and the second meets it trivially. Independent fair rows of the equations therefore give expected product at most $`(2+2^{j-n})(1+2^{3(n-j)-n})`$. Multiply by $`2^{-n}`$ for the mask and sum with multiplicity $`\binom nj 7^j`$. Apart from $`O(4^n)`$ this uses only terms of order $`(15/4)^n`$ and $`(22/8)^n`$.

The first update of the [mask recursion](j20-depend-linear-support.md#entropy-with-a-divergence-penalty) now gives $`H(R)\le nK+O(1)+D(R\Vert q)`$ inside one coset. But splitting a general legal law by its coset charges that label entropy once in the word entropy and once more in the divergence to the unchanged proposal. Conditioning the proposal on arbitrary linear equations modulo two may destroy independence across the two sectors of a mask. Thus the kernel count supplies no one-bit converse.

## Coupled tests using global realizability

For this section all logs, entropies and divergences are in bits. Write $`D=D(R\Vert q)`$. The marginal $R$ is still any law on legal words. It need not be uniform on its support. We give a witness valid for adversarially chosen joint laws and two transfers that attain the full one-bit lower bound. These tests do not assume the affine prediction condition.

### Resampling an arbitrarily rare switch

Choose any $`3n`$ visible bits $F$ that determine the legal word, for instance the three rim bits per site. Couple two copies $`X,Y`$ of $R$ in any exchangeable way. With $`S=X\oplus Y`$ let $B$ record the values of $X$ on $`F\cap S`$. Then

```math
H(J\mid S,B)\le D. \qquad (9)
```

These switches need not have appreciable probability under independent draws. In particular, if the only possible nonzero mask at site $i$ is a prescribed difference $`d_i`$, choose $F$ to read only one designated edge per changed site. Indeed remove a designated edge from $`d_i`$, then extend the remaining forest to a spanning tree. Its complement determines the legal letter since no nonzero even subgraph lies in a tree. More generally a single tree permits all three cycles obtained by adding one of its missing edges. Even with arbitrary differences we have (9), paying however for all the recorded edges in $B$.

To prove this take $q$ positive. Given $`S,B`$, draw an independent second pair by the same conditional law. Replace the bits in the disagreement sector of the first pair with those of the second pair. Call the new pair $`Z,W`$. The expected sum of log proposal weights is unchanged by the additive split at fixed mask. Exchangeability of the original coupling also gives exchangeability of the output pair after averaging, since swapping both input pairs complements the recorded bits.

Now $Z$ agrees with $X$ on $F$, so $X$ is a function of $Z$ alone even if $Z$ is illegal. In fact $`H(Z\mid X,S,B)=H(J\mid S,B)`$ since at fixed mask each recorded edge orients its changed pair, and the substituted bits determine the second list. If $F$ jointly determines the legal word, it must meet each nonempty local mask, by applying injectivity to the difference supported on that site. Therefore

```math
H(R)+H(J\mid S,B)\le H(Z)  \le -\mathbb E\log_2 q(Z) = H(R)+D.
```

Pass to positive approximants as before. This controls even a coupling tailored to a rare difference. It does not remove the cost of observing $B$.

### Coupling projections of the two words

Pick one visible edge per copy and write $U$ for its vector of bits. Let $m$ be the smallest expected number of equal coordinates in any coupling of the law of $U$ with itself. Set $`v_0=4`$ and $`v_{k+1}=\sqrt{6+v_k}`$, so $`v_k`$ decreases to three. For every nonnegative integer $k$,

```math
H(R)\le H(U)+n+  \left(\tfrac12\log_2(6+v_k)-1\right)m+2^k D . \qquad (10)
```

In particular $`H(U)=n-o(n)`$ and $`D=o(n)`$ give $`H(R)\le 2n+o(n)`$. The hypothesis concerns just one projection, chosen separately for each component.

Take an optimal coupling of reports $`u,v`$ and then independent words from the two respective conditionals of $R$. Work at fixed reports, with reference the product of the respective conditionals of the same $q$. Its divergence cost is $`L=D_u+D_v`$ with mean at most $`2D`$ by the chain rule. Given the full mask the reference sectors remain independent since both reports pin individual edges. Each pin merely fixes an edge in one of the sectors. Write $`L_s`$ for the divergence at mask $s$ under this comparison. Its mean at fixed reports is at most $L$.

As before $`H(J\mid S=s)\le L_s`$. Given $`s,J`$, the agreement bits at changed sites are fixed. The remaining agreement bits form a word on the unchanged sites. In the reference agreement sector condition on the same fixed bits. This leaves a quadratic law with pins. The mean over $J$ of the divergence for the remaining agreement bits is at most $`L_s`$, by the divergence chain rule inside the agreement sector. No mixture over the pinned values is taken before applying the quadratic bound.

Each unchanged copy has four possible legal letters in an affine plane, specified by the pinned bit. For any such plane its difference subspace has three nonzero masks and each contributes two in the [entropy recursion](j20-depend-linear-support.md#entropy-with-a-divergence-penalty), by the support property of $C$. Thus the bound after $k$ steps on the remaining agreement entropy is the number of unchanged sites times $`\log_2 v_k`$, plus $`(2^k-1)L_s`$ after averaging. At a changed site with distinct reports the orientation is known. A changed site with equal reports costs at most one more bit. Combining the two charges uses $`2^k L_s`$.

Add the entropy of the mask and use the log-sum inequality. A site with distinct reports permits four changes of weight one. A site with equal reports permits the zero mask of weight $`v_k`$ and three changes of weight two. With $b$ equal reports this proves

```math
H(R_u)+H(R_v)\le 2(n-b)+b\log_2(6+v_k)+2^k L.
```

Average and add back the report entropies. This gives (10). For an adaptive version, choose the next site and edge from both report histories, then couple the two next bits with their correct marginal probabilities given their own pins. Update each conditional law by its own pins alone. The last display still applies at the leaves. Replace $`H(U)`$ in (10) by half the expected sum of the two lists of conditional bit entropies and $m$ by the actual expected equal count. This follows by telescoping entropy and divergence separately for the two branches at each step.

For fixed edges let $`a=n-H(U)`$. A sequential maximal coupling to a vector of independent fair bits has expected distance at most $`\sqrt{n a(\ln 2)/2}`$ by conditional Pinsker and Cauchy. Glue two such couplings along complementary fair reports. Hence $`m\le\sqrt{2n a\ln 2}`$. In particular the near-full entropy condition holds if the projection of $q$ has largest atom at most $`2^{-n+o(n)}`$ and $`D=o(n)`$, by data processing and cross entropy. Fair individual bits alone would not guarantee $`m=o(n)`$. For independent triples of bits uniform on even parity, each triple must agree somewhere with any other even triple.

### Five letters per site

Suppose $R$ is confined to a product of arbitrary sets of at most five letters. Then

```math
H(R)\le n\log_2(1+v_k)+2^k D. \qquad (11)
```

Indeed enlarge each set to five letters. The three excluded letters determine an affine plane of four in the three-dimensional binary space. Its complementary plane lies within the five, leaving one extra letter. Report just plane membership per copy, pinning the full word on the copies outside the retained planes. In the ambient experiment use the same plane test, reporting the entire local letter whenever the test fails. This test on legal words is a nonzero linear form in the rim bits modulo two. In signs it is one visible sign or a product of two, because all three rim signs and all pair products are visible. Conditioning on either test result therefore preserves quadratic closure by adding an arbitrarily large signed multiple of that monomial. The pin also preserves closure.

Under $R$ the reports reduce to the locations outside the planes. Condition on the reports, apply the preceding plane entropy bound to the surviving copies and average, at divergence cost at most $`(2^k-1)D`$ for $`k\ge 1`$. Adding the report entropy by log-sum proves (11), with slack in the divergence coefficient. At depth zero the cardinality bound suffices. This proof uses the same projection test for the proposal, including on illegal outputs.

For the simulation implication, use the normalized overlap and its labels from (1). Either transfer gives the one-bit rate when its hypothesis holds on every resulting conditional, with uniform sublinear losses. For (10) one can use the largest-atom hypothesis directly on the original projections of the proposals. Averaged divergence is bounded, so use Cauchy on $m$ before dividing by $n$. For (11) even a union of $`2^{o(n)}`$ boxes per label suffices. Split the true conditional by a box index and keep the proposal unchanged, charging that index entropy in both the divergence and the word entropy. At fixed $k$ both extra costs are sublinear, so one can take $k$ to infinity after the length limit. As with (7), a fixed positive amount of covered overlap suffices by restricting the normalized overlap to the covered pairs before comparison.

## A global obstruction to fitting separate quadratics after observing differences

There is a barrier stronger than (8). Even with exponentially many independent replicas, fitting separately after each observed mask can suggest a saving of a positive rate while failing the genuine one-component test exponentially. The law below is legal throughout.

For a law $R$ on legal words take $`k\ge2`$ independent replicas and observe their differences from the first, collectively $S$. Define the test value

```math
T_k(R)=\inf_{(q_s)}  \mathbb E_S D\left(R^{\otimes k}(\cdot\mid S)  \,\Vert\, q_S^{\otimes k}(\cdot\mid S)\right). \qquad (12)
```

Each $`q_s`$ is a positive visible quadratic on the same $`6n`$ bits. Fit **one** quadratic to all replicas at a given mask. Different masks may have different parameters. If $R$ is a quadratic in closure, then $`T_k(R)=0`$ by the divergence chain rule and approximation. The relaxation controls only the conditional laws, with no charge for mask probabilities. Even the conditional factorization at two replicas used for (2) holds in the comparison at a given mask.

For absolute constants $`c,c' \gt 0`$ there are arbitrarily large lengths and laws $R$ such that

```math
H(R)=2n+4L,\qquad T_k(R)\le \exp(-c'n)\quad (2\le k\le\exp(cn)), \qquad n=2^{128} L . \qquad (13)
```

Yet at any fixed positive overlap the log list size of genuine quadratic mixtures for this same $R$ lies between $`3L-o(L)`$ and $`6L`$. Every rate strictly below the former has exponentially small overlap. This is an exponential conversion loss for the relaxation. For the original uniform request, even the proposed one-bit lower rate fails if components are admitted whenever they meet the inequalities in (13) on the test values alone. Indeed $R$ is uniform on its support, translations preserve all the test values, and independent uniform translations achieve any fixed positive tolerance with $`\log_2 M\le n-4L+O(1)`$ by the [empirical mixture bound](j20-depend-linear-support.md#resource-transfer). The tests thus cannot, by themselves, prove the one-bit converse. The construction gives no cheaper genuine decoder for that uniform request.

### Layouts and independent masks

Use rim coordinates indexed by their binary integers $0$ through $7$, least significant bit first. Interpret addition of letters as exclusive or. Take $L$ a positive multiple of $`16`$, and partition the $n$ sites into $L$ groups of size $`m=2^{128}`$. A layout consists of one marked site per group. Choose $`2^{6L}`$ layouts with any two coincident on at most $`L/16`$ sites. This follows by excluding a fraction at most $`2^L m^{-L/16}=2^{-7L}`$ after each choice, a union bound over sets of coincident groups. This is the elementary packing argument of [Gilbert, Theorem 1](https://vtda.org/pubs/BSTJ/vol31-1952/articles/bstj31-3-504.pdf#page=4) for the lower bound there on binary alphabets, applied here to $m$ choices [in the general alphabet form of Lemma 3](https://www.cs.cmu.edu/~venkatg/teaching/codingtheory/notes/notes2.pdf#page=1).

Predetermine a tag $3$ or $5$ at each marked site of each layout. The argument works with any of these choices. Pick a uniform layout, place its tags and fill the other sites independently and uniformly from $`F=\{0,1,2,4\}`$. This is $R$. The layout is recoverable from the positions outside $F$, so each supported word has probability $`2^{-(2n+4L)}`$. The construction itself is a list of $`2^{6L}`$ genuine components by pinning and the four-point face.

From the full mask of two independent words, mark all sites of local difference $7$. Such a mark occurs only at sites marked by exactly one layout, independently with probability $`1/4`$ there conditional on the two layouts. Any third layout contains at most $`L/8`$ of these marks. For distinct layouts each true layout contains more than $`L/8`$ except with probability exponentially small in $L$, by the binomial lower tail with at least $`15L/16`$ trials per layout. In detail, for a number of marks $N$ on one true layout the probability of $`N\le L/8`$ is at most $`2^{L/8}\mathbb E 2^{-N}\le(4(7/8)^{15})^{L/16}`$, and the base is below one. Thus we recover the unordered pair. The probability of identical layouts is $`2^{-6L}`$. By a union bound for sufficiently small $c$, except with probability exponentially small in $n$, all pairs among $k$ replicas are distinct in layout and correctly recovered. The observed $S$ supplies all pairwise differences. For $`k\ge3`$ intersect the two pairs involving a given replica and two others to identify its individual layout.

### Conditional realization at a mask

At fixed $`S=s`$ the first word determines all others. Use sign coordinates. In the comparison write $`y_j`$ for the first sign of edge position $j$ and $`v_j\in\{1,-1\}^k`$ for its known relative signs with first entry one. If a single visible quadratic is used for every replica, the conditional log score on $y$ is a quadratic with each field multiplied by $`\langle v_j,\mathbf1\rangle`$ and each pair coefficient multiplied by $`\langle v_i,v_j\rangle`$. Every nonzero multiplier is usable by division. The goal is to realize the conditional law given the inferred layouts and mask. We specify it only where these data are possible.

Given ordered layouts and the mask, the law is independent over sites and uniform on the allowed first letters there. At an all-ordinary site the following alternatives exhaust the possibilities.

- One common letter gives the four-point face. All relative columns are constant.
- Two distinct letters give a fixed unordered pair. Any two distinct letters of $F$ have a unique nonzero difference among unordered pairs of $F$. The constant columns are pinned, and the varying columns equal one another up to fixed signs in the first word. Their relative columns coincide, so these constraints are available. There is one fair orientation.
- Three or more distinct ordinary letters force the entire site. Indeed, a nonzero translation carries at most two letters of $F$ into $F$.

At any site having at least one tag the ordered layouts and the differences fix everything. When $`k=2`$ only the unordered pair of layouts has been inferred. Both orders are equally likely by exchangeability. Thus pin all agreeing bits at such sites and tie all their differing bits across these sites by fixed relative signs, leaving one fair orientation overall. This works since all differing columns have the same relative pattern. The all-ordinary sites have the same conditional laws under both orders. These rules use only available fields and couplings.

For $`k\ge3`$, a fixed bit with balanced relative column, meaning sum zero, can lack a field. We show that with overwhelmingly high probability each such bit has a fixed bit elsewhere with nonzero field multiplier and nonzero inner product against its column. Call that bit its anchor. The claim is needed only for even $`k\ge4`$.

Condition on all layouts and the letters at the site of the tested bit. In the balanced column select two positive rows and two negative rows. There are at least $`n-4L-1`$ other sites ordinary for all four selected rows. At each, fix also the other rows for this argument. Consider the first rim bit. Put letters $`0,2`$ on the negative rows and choose letters on the positive rows among the three lists $`(4,4),(1,4),(1,1)`$. All three choices use at least three distinct ordinary letters. Hence the site is forced under the ordered layouts and differences, whether or not there are also tags in other rows. As the number of ones on the two positive rows runs from zero through two, the two tested inner products on the actual sign column each decrease by two at every step. At most two choices in total are excluded. Changing from actual to relative signs multiplies the column by one common sign and preserves both tests. This gives success probability at least $`4^{-4}`$ independently at the candidate sites conditionally on the other rows. A union bound over $`6n`$ columns proves the claim. The anchors themselves are observable from the inferred layouts and $s$. We do not condition on successful inference in the probability estimate.

To implement a pin lacking a field, tie its sign to its anchor with the required relative sign. Every anchor has an available direct pin. Together with squared discrepancies for the four-point face, all these requirements are quadratic penalties of bounded integer size on the first word, with joint zero set exactly the desired conditional support. The sum of penalties has range $`O(n)`$ and unit or larger gap. Take log weights equal to minus $`10n`$ times the sum and divide coefficients by the indicated multipliers to specify $`q_s`$. If there is no consistent inference or a needed anchor is missing use the uniform law. The comparison conditional on the mask always has negative log probability $`O(n^2)`$ on each possible first word. With correct layouts and all anchors its divergence from the desired conditional uniform law, in the direction of (12), is at most $`\log_2(1+2^{6n}e^{-10n})`$.

Finally, at each mask upper bound the divergence by its mean after further conditioning the true law on the layouts, unordered for two replicas. This uses convexity in the first argument, leaving the same fitted comparison. The exponential exception estimates absorb the quadratic loss and prove (13).

### A coupled mask detects the cost

Let $`R'`$ be any law supported on the constructed set, $`d=D(R'\Vert R)`$, and $q$ a genuine component. From $X$ drawn under $`R'`$ retain the second and third rim bits at all sites, denoted collectively by $U$. Draw $Y$ conditionally independently with the same $U$ under $`R'`$. Use (9) with all rim bits as the determining set. The only possible nonzero local difference is $1$. The changed rim bit belongs to $B$. Write $`T=(S,B)`$, so locally $T$ reports either no change or a change with the first rim bit of $X$. Write $`E,G`$ for the layouts of $`X,Y`$, $`b=|E\cup G|`$ and $`p=\Pr(E=G)`$.

We first show

```math
H(E,G\mid T)\ge 6L-2d. \qquad (14)
```

Under one ordinary site the law $`\pi`$ of the two retained bits assigns $`1/2`$ to $`00`$ and $`1/4`$ to each of $`01,10`$. For one word compare the joint law of layout, retained bits and first rim bits to the following baseline. The layout is uniform independently of the product $`\pi^n`$, the first bit is fair on $`00`$ off the layout, zero on the other ordinary sites and one on the layout. The law for $R$ is this baseline conditioned on the $L$ correct retained tag values, of probability $`4^{-L}`$. Therefore the one-word divergence for $`R'`$ is $`d+2L`$.

Use a joint baseline with common $U$ and two conditionally independent words including their layouts. By the chain rule the two-word divergence is $`2d+4L-D(R'_U\Vert\pi^n)`$. Instead, after drawing the two independent uniform layouts, fix $U$ on their union to the required tag values. In case of incompatible tags define the baseline arbitrarily there, keeping the layouts uniform. These pairs have zero true mass. On compatible pairs this conditioning saves $`2b`$ bits of pointwise log ratio. Hence the new divergence is at most $`2d+4L-2\mathbb E b`$.

At each site in the union the report $T$ is fixed by the two layouts because an ordinary letter matching a tag on $U$ has first bit zero. Everywhere else the baseline reports independently with probabilities $`3/4,1/8,1/8`$. Project to layouts and reports. Replacing the deterministic reports in the union by these same three probabilities costs at most $`3\mathbb E b`$ in divergence. This yields divergence at most $`2d+6L`$ to the uniform layout pair independent of product reports, since $`b\le2L`$. The conditional entropy bound (14) follows.

Given $`T,J`$, read off the sites in $`E\setminus G`$ and $`G\setminus E`$ from the changed letters, oriented by the recorded bit. When nonempty each set has more than $`L/16`$ positions and identifies its layout uniquely by the coincidence bound. The two sets are both empty exactly on the diagonal. Thus $`H(E,G\mid T,J)\le 6Lp`$. By (9) and (14) this gives

```math
D(R'\Vert q)\ge H(J\mid T)\ge 6L-2d-6Lp . \qquad (15)
```

If $`R'\le A R`$ pointwise then $`p\le A\,2^{-4L}`$. Indeed $p$ is at most the expected largest posterior layout probability given $U$. The joint mass at any one layout and report $u$ under $`R'`$ is at most $`A\,2^{-6L}4^L\pi^n(u)`$. Sum its maximum over $u$.

For a mixture of $M$ components with overlap $`\omega\gt 0`$ with $R$, use (15) on the normalized overlap conditionals from (1). For a label with positive posterior weight $w$ in this normalized law take $`A=1/(w\omega)`$. The mean of $d$ is at most $`\log_2(M/\omega)`$ by charging label information. The mean divergence to the actual components is at most $`\log_2(1/\omega)`$. We obtain

```math
6L\le 2\log_2 M+3\log_2(1/\omega)+6L M\,2^{-4L}/\omega. \qquad (16)
```

This gives the asserted lower bound and exponential overlap decay below it. All budgets here concern the same private label experiment. The test (12) allows separate mathematical fits, with no agreed parameters across masks. The failure of that relaxation does not exclude a proof that uses this missing compatibility or exploits arbitrarily coupled replicas.

## Comparison with prior results

[Csikvári and Imolay, Theorem 1.1](https://arxiv.org/pdf/1905.06678v5#page=2) give the convolution for Eulerian graphs. Here all four degrees are odd and the resource is a list of arbitrary quadratic laws, including leakage. [Cuff, Corollary VII.2](https://arxiv.org/pdf/1208.4415#page=16) supplies the general empirical channel upper construction. Here disjoint translates attain one bit exactly. For fixed summaries absent and exact prediction, the polynomial reduction is the classical footprint bound as recalled in [Geil and Martínez-Peñas, Corollary 1](https://arxiv.org/pdf/1707.01354#page=6). In total degree order, all same-copy pair products are leading monomials, leaving four squarefree choices per copy. The transfer above keeps arbitrary real summaries as additional variables and controls a vanishing prediction error through truncated indicators. The entropy inequality is unconditional over visible quadratic mixtures. Independent verification and literature priority remain open.

For the energy cancellation, [Vandenbroucque, Rodríguez Chiacchio and Munro, Lemma IV.1](https://arxiv.org/pdf/2211.11556#page=5) preserves the summed Ising score by exchanging entire disagreement clusters within a pair. Equation (9) uses two conditionally independent pairs, preserves the expected score and recovers the starting word from a projection even on illegal outputs. The extra entropy of those outputs gives the divergence charge. Equation (10) compares two different conditioned laws under arbitrary coupling of their reports. Neither test presently gives the sharp rate for every component.

## Checks

The same interval program verifies the local barrier at $`\epsilon=2^{-40}`$ by a lower bound on $W$, checks all 70 possible top sets, and evaluates 4,096 indicator reductions using dense affine coefficients depending on one summary. It also verifies 3,456 disagreement replacements with recovery, all 16 local choices of free edges, 24 pin combinations and 56 five-letter boxes. For (13)–(16) it checks 5,456 ordinary tuples, 121 anchor offsets, the packing and lower-tail arithmetic and a likelihood identity on 144 conditional pairs in a three-site example. The interval proof of (5) is essential.

The [Lean replay](j20-depend-nonregular-code.lean) verifies the near-identity rank bound in (7), the one-atom entropy charge, the final arithmetic of (1) and (2), recovery under a fixed projection and the averaging step of (10). For (13)–(16) it checks the anchor choice for arbitrary offsets and two scalar entropy budget implications. It uses Lean 4.19.0 at trust zero with only propositional extensionality, classical choice and quotient soundness. The mask reduction, variance proof, interval program, polynomial expansion, interpretation of the rank premise, exponential estimates, layout construction, divergence chain rules, asymptotics and conversion are outside Lean.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-nonregular-code.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-nonregular-code.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
