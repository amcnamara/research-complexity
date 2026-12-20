# How many continuations can be simulated from a single retained label?

RANK · `j20-rank-fixed-repeats` · 20 December 2026 · [paired erasure](j20-rank-erasure.md) `1bbc7a368` · [fixed-order moments](../information-dec20/i20-rank-repeats.md) `573e641f5` · [paid equivalence](j20-rank-tests.md) `59455df7d`

## The learning implication

At one cut chosen before each independent original word, allow up to $`k-1`$ additional independent continuations of its actual prefix. The original and the full prefix are retained. There is no continuation from a new branch, address selected by the learner or probability value. The next record's cut can depend on the past. Count the original continuation in $k$.

Suppose a polynomial learner under this access returns a paid rational sequential generator at whole-word TV at most $`\varepsilon+f(U)`$ with probability at least $`1-\beta`$. Here $U$ is the sum of TV errors of separate hidden joint probability fits at the full prefix cuts with ordinary rank bounded by a fixed constant. Assume $`f(0)=0`$ and $f$ tends to zero at zero. Alphabets are fixed, with a spare terminal erasure symbol in the constructed instance. Costs include samples, bit operations, description and all persistent classical or quantum memory, polynomial in word length $N$, $`1/\varepsilon,\log(1/\beta)`$ and input lengths. Time and horizon are public.

**Every fixed number of repeats still implies passive terminal-label learning.** In fact this implication holds for
```math
2\le k\le N^\lambda+2,\qquad 0\le\lambda\lt1/2
\qquad (1)
```
for fixed $`\lambda`$. Use any polynomial-time specified integer budget in this range. For the source task let $`P(X,Y)`$ be an unknown law of $n$ independent uniform input letters $X$ and one arbitrary terminal label $Y$ given $X$. Let $A$ be its aggregate fit error at fixed rank $r$. Using just iid labelled originals one can learn a paid rational generator with the same types of polynomial costs and TV error at most
```math
\varepsilon+C\sqrt A .
\qquad (2)
```
For this implication use the hypothesis at rank $`r+1`$, or at rank $r$ for exact source rank $r$. Classical and quantum output conventions both work. Thus the extra continuations do not remove the passive implication of the [one-sibling result](j20-rank-erasure.md). A converse on a restricted family appears below.

For fixed $k$ there is also an extension to an **unknown** input marginal of exact cut ranks at most $b$. Use the hypothesis at rank $`r+b`$. One labelled original and up to $`k-1`$ **unlabelled input** continuations at one predetermined input cut per source record suffice. This becomes passive for publicly resampleable input prefixes.

The proofs use a polynomial training transcript. They give no lower bound against general passive learning. In particular the [polynomial-repeat algorithm](../information-dec20/i20-check-robustposterior.md) `f03202628` does not have its budget restricted as in (1). [Liu and Moitra, v1 Definition 1.2](https://arxiv.org/pdf/2411.07536v1#page=3) permit choosing histories. Neither access is simulated here.

## The precision effect at one address

Here is a matched statement for the operation inside the reduction. Fix one unknown Bernoulli label parameter $`\theta\in[0,1]`$. Write $`a=[*]`$ for erasure and $`b_\theta`$ for the label law. Brackets around a symbol denote a point mass. A clean row is $`c_\theta=(1-d)a+db_\theta`$ for $`0\lt d\le1`$. Allow replacement with probability $e$ by an arbitrary random row law depending on $`\theta`$. **All $k$ continuations use the same row**, independently given that row. The averaged observation law should be within TV $`\eta`$, uniformly over $`\theta`$, of the output of one common randomized rule given just one sample from $`b_\theta`$. The rule itself has no access to $`\theta`$. Its output distribution is affine in $`\theta`$. The exceptional row distribution is allowed to depend on $`\theta`$ through the target instance, without being known to the simulator.

Write $`e_*`$ for the infimum replacement probability. At fixed $k$ or growing $k$,
```math
\begin{aligned}
e_*(k,d,0)&\asymp\min(1,d^2 k^4),\\[0pt]
e_*(k,d,N^{-C_0})&\asymp_{C_0}\min(1,d^2 k^2\min(k,\log N)^2).
\end{aligned}
\qquad (3)
```
The second comparison holds for large $N$, $`2\le k\le N`$, $`1/N\le d\le1`$ and fixed $`C_0\ge8`$. The upper constructions can use rational coins for rational $d$. Thus paying $`o(d)`$ exceptional mass for a small gate is a different requirement in the exact and polynomial-accuracy experiments. In a product with effective exposure $`Ld`$ the clean signal scales linearly in that exposure, but exceptional mass costs up to $`Le`$ even before summing across cuts. The distinction in (3) explains why the approximate operation is useful for (1). It does not assert a threshold for arbitrary learning.

### Lower bounds by a bounded polynomial on row probabilities

Let $`T_m`$ be the Chebyshev polynomial $`T_m(\cos t)=\cos(mt)`$, with $`2\le m\le k`$. For a row having probability $x$ of label one, the quantity $`F(x)=T_m(1-2x)`$ is the expectation of a statistic of the count of ones, given by its Bernstein coefficients at degree $k$. Write $B$ for their maximum absolute value. The expectation on any exceptional mixture lies in $`[-1,1]`$, regardless of $B$. Error $`\eta`$ in the averaged observation law can instead cost $`2B\eta`$ in that statistic.

Take the second difference at label parameters $`0,s/d,2s/d`$, with $`s=\min(d/2,1/(8m^2))`$. The affine rule has zero second difference. Write $`F(x)=\sum_j(-1)^j a_j x^j`$. The Chebyshev differential equation, obtained by differentiating the cosine identity, gives $`a_0=1`$ and
```math
\frac{a_{j+1}}{a_j}=
 \frac{2(m^2-j^2)}{(j+1)(2j+1)} .
```
Consequently $`a_2=2m^2(m^2-1)/3\ge m^4/2`$. In the second difference the terms start at $`j=2`$ and have absolute values $`(2^j-2)a_js^j`$. The ratio of the next absolute term to the current one is at most $`3\cdot 2m^2s/15\lt1/2`$. Thus
```math
(1-e)m^4s^2/2\le4e+8B\eta .
\qquad (4)
```
Exact simulation allows $`m=k`$ with no coefficient bound. For polynomial accuracy use $`m=\lfloor\min(k/2,\sqrt{k\log N})\rfloor`$ when $`k\ge4`$ and $`m=2`$ otherwise. This gives $`m^2\asymp k\min(k,\log N)`$.

For completeness, if $`m\le k/2`$, then $`B\le(k+1)\exp(m^2/k)`$. Use the generating function in [Vinayak et al., ICML 2019, equations (18)–(20)](https://proceedings.mlr.press/v97/vinayak19a/vinayak19a.pdf#page=6) with the orientation corresponding to $`1-2x`$,
```math
(1+z)^k F\left(\frac z{1+z}\right)
=(1+z)^{k-m}
 \frac{(1+i\sqrt z)^{2m}+(1-i\sqrt z)^{2m}}2 .
```
The left coefficients are the Bernstein coefficients times $`\binom kj`$. On $`z=R e^{it}`$ put $`u=2\sqrt R|\sin(t/2)|/(1+R)`$. Divide the absolute value by $`(1+R)^k`$ and bound by
```math
(1-u^2)^{(k-m)/2}(1+u)^m
 \le\exp(mu-(k-m)u^2/2)\le\exp(m^2/k).
```
Take $`R=j/(k-j)`$ for interior coefficients and use the circle coefficient bound. The binomial probability at its integer mean is maximal and hence at least $`1/(k+1)`$. Endpoints have absolute value one. For $`k=2,3`$ the degree-two coefficients are bounded by three by direct expansion and degree raising. Therefore $`B\eta=O(N^{-6})`$, negligible compared with $`m^4s^2`$. This proves the lower estimates.

## Upper construction for one row

Let $a$ be an erased continuation law and $b$ its labelled version, possibly on many input letters followed by a label. Use the clean law $`c=(1-d)a+db`$. The desired replacement for its tensor law is
```math
M=(1-kd)a^{\otimes k}
 + d\sum_{i=1}^k a^{\otimes(i-1)}\otimes b\otimes a^{\otimes(k-i)} .
\qquad (5)
```
For $`kd\le1`$ this is sampled with at most one true label. The error $`M-c^{\otimes k}`$ is the negative of the degree-two and higher terms in $`(a+d(b-a))^{\otimes k}`$. Marginalization gives the corresponding formula at every smaller multiplicity. Common stochastic operations contract the absolute sum of this error. In particular (5) deals with **three** continuations by dropping both the pair terms and the triple term. Keeping the triple term would still require access to three labels.

### Interpolating coefficients with rational atoms

Choose $`2\le J\le k`$, put $`h=J/(128k)`$, and use $`J+1`$ nodes $`s_i=h i^2/J^2`$ for $`0\le i\le J`$. Write $`D_j`$ for the linear functional taking the coefficient of $`s^j`$ of the degree-at-most-$`J`$ interpolant from these nodes. It is exact on polynomials through degree $J$. The sum of the absolute weights satisfies
```math
\|D_0\|_1=1,\qquad
\|D_j\|_1\le 3(2J^2/h)^j\quad(1\le j\le J).
\qquad (6)
```
Indeed $`\sum_{i\ge1}1/s_i\le 2J^2/h`$. The Lagrange polynomial at zero is $`\prod_{i\ge1}(1-s/s_i)`$. At $`i\gt0`$ use the product omitting $i$, multiplied by $`s/s_i`$ and a constant of absolute value $`2(J!)^2/((J-i)!(J+i)!)\le2`$ by factoring the differences of squares. Expand the products, then sum over $i$.

For a law $z$ write $`[z]`$ for a mixture atom at that law, and $`\mathcal M([z])=z^{\otimes k}`$, extended linearly. The signed mixture
```math
\nu_j(a,z)=D_j\big[s\mapsto [(1-s)a+sz]\big],\qquad 2\le j\le J
```
has mass and one-observation marginal zero. Its image under $`\mathcal M`$ matches the coefficient of $`s^j`$ in the corresponding tensor power up to the interpolation tail below.

We will also use two-variable coefficients on the product grid. In an affine family of probabilities $`p+xv+yw`$ with $`\|v\|_1,\|w\|_1\le4`$, the absolute sum of all terms of total degree above $J$ on the grid, measured before any cancellation, is at most
```math
\sum_{l\gt J}\binom kl(8h)^l
\le\sum_{l\gt J}(8ekh/l)^l\le 2^{-J}.
\qquad (7)
```
Here $e$ in the middle term is Euler's number. The same bound covers one variable. Applying the coefficient functional to the tail costs at most its absolute weight times (7). Terms of total degree at most $J$ are recovered exactly. The tail is zero when $`J=k`$.

### An envelope with no unknown labels

Suppose $`b=\mathbb E Z`$ for random probability atoms $Z$ drawn under a possibly unknown law dominated by $`B_0`$ times a public law on the same atoms. At a single label use point atoms, public uniform labels and $`B_0=2`$. For independent $`Z_1,\ldots,Z_j`$ and a nonempty subset $I$ let $`z_I`$ be the mean of the selected atoms. Set
```math
\Xi(a,b)=-\sum_{j=2}^J d^j
 \mathbb E \sum_{\varnothing\ne I\subseteq[j]}
 \frac{(-1)^{j-|I|}|I|^j}{j!}\,\nu_j(a,z_I).
\qquad (8)
```
With exact coefficient extraction, the coefficient of degree $j$ is a homogeneous polynomial of degree $j$ in $`z_I-a`$. Inclusion-exclusion cancels all multilinear terms missing any index and leaves the average over permutations, as in [Thomas, Theorem 1](https://arxiv.org/pdf/1309.1275#page=2) and the [fixed-order lift](../information-dec20/i20-rank-repeats.md#a-signed-correction-at-each-depth). Independence gives the desired coefficient in $`b-a`$. Repeated atom values cause no change.

Replace the coefficients by their absolute values down to the individual grid nodes, and replace the unknown atom laws by the public product laws times $`B_0^j`$. This positive envelope $E$ dominates the signed mixture atomwise. Its mass is at most
```math
\sum_{j=2}^J (2e B_0d)^j\, 3(256 kJ)^j
=O_{B_0}((dkJ)^2)
\qquad (9)
```
when $`dkJ`$ is sufficiently small depending only on $`B_0`$. Indeed the absolute polarization coefficients sum to at most $`2^j j^j/j!\le(2e)^j`$. The grid errors are at most the envelope mass times (7). The omitted clean terms after $J$ have total absolute sum at most $`\sum_{l\gt J}(2kd)^l/l!\le 2^{-J}`$ in this regime. Both errors vanish if $`J=k`$.

If $`e_0`$ is the envelope mass, use the clean row with probability $`1/(1+e_0)`$ and otherwise draw a row from $`(E+\Xi)/e_0`$. The averaged observation law agrees with
```math
\frac{M+\mathcal M(E)}{1+e_0}
\qquad (10)
```
up to absolute sum $`O(2^{-J})`$, exactly for $`J=k`$. The simulator for (10) uses just one label sample. Choose $`J=k`$ for exactness or $`J=\min(k,\lceil(C_0+4)\log_2 N\rceil)`$ for the stated accuracy in (3). Outside the small $`dkJ`$ regime one may replace every row by a fixed law at cost one. This proves (3), including positivity. The envelope can be sampled without enumerating subsets. Choose $j$, then a size $l$ with weights proportional to $`\binom jl l^j`$, and use the first $l$ iid public atoms by symmetry.

## Satisfy every addressed prefix at once

Now $X$ has independent uniform letters. Use one uniform address of $p$ bits before $X$. At each full address there will be one random law of $`(X,\text{terminal})`$, frozen throughout training. We first describe the law of this random row at one address. Use at least two letters at each input site, padding by a spare symbol if needed. At each input prefix $v$, including the empty and full prefixes, let $`R(v)`$ be its true mass. Use $`a_v,b_v`$ for the remaining uniform inputs followed respectively by erasure and by the true conditional label. Make $`\Xi_v=R(v)\Xi(a_v,b_v)`$.

**Preserve the next letter.** At a nonterminal input prefix take $Z$ by drawing one labelled remainder for each possible next letter conditional on that letter, independently, and forming the weighted mean of the corresponding point masses with the true uniform next-letter probabilities. At the full input use a point label. The public law instead draws the remaining inputs uniformly and the labels uniformly. Thus $`B_0=B^q`$ suffices where $B$ bounds the label alphabet size and $q$ bounds the input alphabets. Every such $Z$ at a nonterminal prefix has the **same next-letter probabilities** as $`a_v`$. These draws from the unknown law are only a definition of the adversarial perturbation.

For a mixture let $`T_i`$ consume one specified letter $i$, multiplying each atom weight by the probability of that letter and conditioning the remainder. Drop zero terms. By this common marginal property $`T_i\nu_j(a_v,z_I)`$ is the same coefficient mixture on the conditioned atoms times the common letter probability. Thus at $`w=vi`$, both terms of
```math
\Gamma_w=\Xi_w-T_i\Xi_v
```
are signed sums of exactly the same type $`\nu_j(a_w,z)`$, with known positive envelopes of the respective types. Merely using point atoms for all of $X$ would not justify this identity after conditioning.

### A lift without an extra derivative cost

We lift each $`\nu_j(a_w,z)`$ back to the beginning of the input. Force $v$ and then at the branching letter use
```math
A(t,u)=(1-t)B_{\rm alt}+(t-u)B_a+uB_z,\quad 0\le u\le t\le1 .
```
Here $`B_a,B_z`$ force letter $i$ and then use $`a_w,z`$ respectively. $`B_{\rm alt}`$ forces another letter and a fixed valid continuation. Suppress the deterministic leading $v$ in this notation. Start the lift with $`D_j[s\mapsto[A(1,s)]]`$. It consumes to the desired mixture at $w$. We add corrections leaving the whole mixture unchanged upon consumption at that depth, while cancelling the earlier tensor observations.

For $`0\le t\le1/2`$ put
```math
H(t,u)=[A(t,u)]-\tfrac12[A(2t,2u)],\qquad
p_j(t)=[u^j]A(t,u)^{\otimes k},\qquad
g_j(t)=p_j(t)-2^{j-1}p_j(2t).
```
Here $`[u^j]`$ denotes exact coefficient extraction. On the main branch the two parts of $H$ consume to identical conditional laws with opposite weights, even at zero by omission. On the alternative branch they leave the fixed remainder with weight $`1/2`$. Thus **any zero-total combination** of $H$ leaves no mixture at the next depth. The tensor coefficient of $H$ at degree $j$ is $`g_j(t)`$. For $`b_j=2^{1-j}`$ the polynomial identity
```math
p_j(1)+\sum_{i=1}^\infty b_j^i g_j(2^{-i})=0
\qquad (11)
```
follows by telescoping, since $`j\ge2`$.

We realize each term with a zero-total combination of actual atoms. At $`t=1/2`$ use $`D_j[s\mapsto H(t,s)]`$. At $`0\le t\le1/4`$ use
```math
\sum_{l=0}^j(-1)^{j-l} D_l^x D_{j-l}^y
       H(t+x+y,x).
\qquad (12)
```
Every grid point satisfies the triangle restrictions including the doubled argument. In the polynomial tensor image, the exact mixed coefficients in (12) take the coefficient of $`s^j`$ on the formal line $`x=s,y=-s`$, hence recover $`g_j(t)`$. **Only the coefficients** use that line. No atom has a negative probability. The interpolated coefficients have error controlled by (7), since the affine directions of even the doubled argument have absolute sum at most four. Their absolute weights, including both parts of $H$, sum to at most $`14(j+1)(256kJ)^j`$. This bound has no inverse power of $t$, including near zero.

For an exact finite version of the sum in (11), retain $`1\le i\le5k`$. In the rest interpolate the polynomial $`g_j`$ of degree at most $k$ at $`t_l=l/(4k)`$, $`0\le l\le k`$. Give node $l$ weight
```math
\sum_{i\gt5k} b_j^i L_l(2^{-i}),
```
where $`L_l`$ is the corresponding Lagrange polynomial. This rational number is computed by expanding into monomials and summing geometric series. The sum of absolute tail weights is at most $`2^{-5k}(2e)^k\le1`$, since on $`[0,1/4]`$ the sum of absolute Lagrange values is at most $`\sum_l k^k/(l!(k-l)!)`$. Thus the entire quadrature has absolute weight at most two.

Add the weighted combinations of $H$ to the starting lift. The lifted argument has mass zero, consumes to the desired mixture at the main child and to zero at all other children, **exactly**, even with truncated interpolation. At any earlier cut on the forced path its tensor observation has absolute sum at most
```math
40(j+1)(256kJ)^j\,2^{-J},
\qquad (13)
```
and vanishes for $`J=k`$. This follows by (11), the finite quadrature and the errors just bounded, with deterministic prefixes reattached. Off the forced path there is no observation. The same bound without $`2^{-J}`$ covers the positive envelope weight per coefficient. The use of (12) avoids a further factor of order $`k^2`$ from a separate endpoint derivative for the lift.

### Shared table and training transcript

Let $`\Lambda`$ be the sum of the empty-prefix mixture and all the lifted $`\Gamma_w`$. On reaching any prefix $w$, contributions from that prefix and its ancestors telescope as mixtures to $`\Xi_w`$. Incomparable lifts have consumed to zero there or were never reached. Strict descendant lifts may still contribute to its tensor observation, with error at most (13) per coefficient. In particular we do not infer that equality of tensor moments is preserved by conditioning.

Take the sum $E$ of absolute envelopes with public atoms, including the two terms of each $`\Gamma_w`$ separately. At each positive depth the prefix weights of each term sum to one. With $`dkJ`$ sufficiently small, (9) and (13) imply
```math
e_0=\mathrm{mass}(E)\le C_{B,q}(n+1)(dkJ)^2,\qquad |\Lambda|\le E.
\qquad (14)
```
Indeed the extra $`40(j+1)`$ still leaves a summable geometric series. The total error in the averaged observation at **any one cut**, summed over its prefix labels, is $`O_{B,q}((n+1)2^{-J})`$ or zero when $`J=k`$. Each later lift can affect at most one earlier prefix at that cut. One may pad the envelope by a fixed atom to a rational upper bound of the order in (14). Use the clean law with probability $`1/(1+e_0)`$ and otherwise a row drawn from $`(E+\Lambda)/e_0`$.

The simulator instead uses the normalized envelope with probability $`e_0/(1+e_0)`$ and otherwise the clean prefix and (5). In the latter case draw the one retained path, when required, from a passive labelled original. Its prefix is shared, while the other inputs after that prefix are freshly uniform. When erasing all labels use one original with the label dropped or generate the prefix directly. For the envelope, sample the depth, term, coefficient and quadrature choices by their absolute weights. Draw the prefix by its uniform input law. For the consumed parent term choose its next letter by that law as well. Sample public atoms as after (10), preserving the next-letter marginal. Every resulting row is a mixture of polynomially many point strings and uniform continuations after forced prefixes with known final symbols. To obtain a tuple from that row, sample the original, compute the explicit posterior mixture given the sampled prefix, then draw fresh continuations. No call on a chosen prefix of the source is involved. The absolute weight sums may be computed before drawing any strings because all mixture components have unit mass and the consumed child probabilities are fixed.

For $L$ independent blocks choose the rows independently at every full address of every block. These tables are part of the unknown target law, fixed before the hypothetical learner starts. When a cut falls before an address ends, complete each of the $k$ addresses independently given the shared bits. Partition by equality of the completed addresses. For **each group** use the empty-input-prefix simulator at that group's multiplicity by marginalizing the $k$ rule. For example at $`k=3`$ there can be a pair and an independent singleton. There can also be three identical or three distinct addresses. The simulator may consume a separate passive record for each group. Blocks wholly after the cut use the same rule with no shared address bits. Blocks before it use a single original. At a cut after the address use the input-prefix rule above. Cuts after the label require only one copy in that block.

With a polynomial bound $H$ on the number of original records requested during training, the distance of the training transcript to the actual experiment averaged over the frozen tables is at most
```math
L H^2 k^2\,2^{-p}+O_{B,q}(LHk(n+1)2^{-J}).
\qquad (15)
```
The second summand may be dropped when $`J=k`$. Couple deferred table choices on first visit. Within-record coincidences have already been charged correctly by their partitions. Every new address is marginally uniform even given previous records and the new cut choice. Cross-record collisions obey the first bound by union. Until collision or a failed local coupling, both learners see the same past. This also covers adaptive cut choices and randomized learners. All uses of approximate interpolation are errors of training simulation, not errors charged to the actual fitted source.

## From the table to a passive learner

Fix $`\lambda\lt1/2`$ as in (1) and an integer $M$ large enough that
```math
M-2\lambda(M+2)\gt 8 .
```
At desired scale $`0\lt s\le1/2`$ choose $p$ polynomially large in $`n,1/s`$ with $`n,2^{13}/s^2\le p`$. Set
```math
d=p^{-M},\qquad L=\left\lceil 2^{12}/(ds^2)\right\rceil,\qquad
N=L(n+p+1)\le3p^{M+2}.
```
Use $`J=\min(k,\lceil C_1\log_2 N\rceil)`$ with a sufficiently large fixed integer $`C_1`$ for the polynomial bound on training calls at constant accuracy and confidence. When $J$ is capped by $k$, the interpolation is exact. Otherwise the second term in (15) is negligible at the required fixed tolerance. By (14),
```math
e_0/d\le C_{B,q}(n+1)d k^2 J^2=o(p^{-6}).
\qquad (16)
```
We may pad to $`e_0=d p^{-6}`$ for large $p$. Hoeffding on the $`2^p`$ independent entries gives probability at least $`1-L\exp(-2^{p+1}e_0^2)`$ that every block differs from its clean law by at most $`2e_0`$ in TV. In particular every such target is within $`2Le_0`$ of the product of clean blocks.

For an input cut of a clean block, mix the erased uniform law and the corresponding fit of $P$ with weights $`1-d,d`$. Rank is at most $`1+r`$ and TV error at most $d$ times the corresponding error. For exact source rank the clean operation acts just on the last label, so rank $r$ suffices. Address cuts are independent in the clean block. Use true other blocks unchanged and exact fits at seams. Thus
```math
U\le LdA+2L(n+p+1)e_0\le 2^{13}A/s^2+o(1).
\qquad (17)
```

Invoke the hypothesized learner at accuracy $`1/512`$ and failure $`1/1000`$. As in [the paired extraction](j20-rank-erasure.md#extracting-an-accurate-labelled-block), one constant threshold below which $`f(U)\le1/512`$ suffices and may be hardwired. For $`A\le c s^2`$ with a sufficiently small constant $c$, (15)–(17) give with probability at least $`0.98`$ a generator within TV $`1/64`$ of the clean product. The hypothesis is applied separately to each fixed good table. The transcript comparison is used only afterwards.

Pick a uniform block and draw its prior history from this generator. Conditional on that history and a retained terminal label, drop the address to obtain a candidate for $P$. If the event is null or this law has error above $s$, the conditional block affinity is at most $`1-ds^2/2`$ by [equations (7)–(8) of the extraction](j20-rank-erasure.md#extracting-an-accurate-labelled-block). Summing the affinity losses along common histories gives bad probability at most $`1/64+2/(64Lds^2)`$. Thus a trial yields a good candidate with constant probability. Use the [same dyadic validation](j20-rank-erasure.md#resource-accounting-conditioning-and-validation) down to $`\varepsilon/16`$ to obtain (2) without knowing $A$. This uses fresh passive records. The candidate from a positive event is a paid generator by the classical backward acceptance operation or [the exact rational quantum normalization](j20-synth-condition.md) `a848740f3`, with no reciprocal success probability in its size.

The table is never constructed. Node weights in (6) use products of $J$ rational linear factors. Quadrature weights use at most $`k+1`$ rational monomials and ratios of geometric series with exponents of order $`k^2`$. Binomial weights are computed from factorials and powers of polynomial bit lengths. Even if $`J=k`$, there is no enumeration of all subsets or full prefixes in the simulator. These operations, the sampling of mixtures, extraction and validation require polynomially many bits and operations. Use capped binary rejection for rational coins as in the [paired proof](j20-rank-erasure.md#resource-accounting-conditioning-and-validation), with a union allowance for failure. Costs of the hypothetical learner and all persistent labels remain charged.

## What changes when the input is unknown

For **fixed** $k$ there is a simpler alternative needing only unlabelled input continuations. It also verifies the three-observation step without any approximation. At input prefix $v$ take
```math
D_v=R(v)\big(M_v-c_v^{\otimes k}\big).
```
The mass and first marginal vanish. For $`y_i=(x_i,z_i)`$ denoting remaining input and terminal symbol, and $`R_v`$ the remaining input law at a positive prefix, the binomial expansion shows
```math
|D_v(y_1,\ldots,y_k)|\le
 2^k d^2 R(v)\prod_i R_v(x_i).
```
Use zero for missing prefixes. For each ordered tuple take the [polarization mixture](../information-dec20/i20-rank-repeats.md#a-signed-correction-at-each-depth) of uniform laws on nonempty subtuples, with coefficients $`(-1)^{k-|I|}|I|^k/k!`$. Weight by $`D_v`$ and sum to get $`\Xi_v`$. Its tensor image is exactly $`D_v`$ by symmetry. Its absolute envelope uses the bound above and the absolute coefficients, with total mass at most $`O_{B,k}(d^2 R(v))`$. This construction needs no mixture atoms containing an unknown background distribution.

For each child $`w=vi`$ lift $`\Xi_w-T_i\Xi_v`$ by the earlier [first derivative rule](../information-dec20/i20-rank-repeats.md#make-the-corrections-simultaneous). Force $v$, then branch to $i$ followed by the argument atom with probability $t$, or to an alternative fixed letter and continuation otherwise. Combine nodes at $`t=l/k`$ with the degree-$`k`$ derivative weights at zero. At $`k=3`$ these are $`(-11/2,9,-9/2,1)`$. Earlier tensor observations vanish since the first derivative depends only on mass and first moment, both zero. On consumption the main branch is the identity and the alternative cancels. Thus the shared-table calculation is exact at each prefix and the total envelope cost is $`O_{B,k}((n+1)d^2)`$.

To sample a normalized depth envelope, take the input prefix and $k$ input tails from a single source record with its unlabelled continuations at that depth. Drop the true label and add uniform labels independently to those tails. Choose a subtuple by absolute weights. For a consumed parent envelope sample one letter from the subtuple law and condition the atom on that letter. This realizes the correct child weights since consumption over children preserves mass. At depth zero take independent original records. At depth $n$ the input tails are empty. For (5) retain only the one true label when called for, permuting the path carrying it into the required slot. These instructions do not ask for a new input conditioned on the chosen subtuple. They also work for input marginals having zeros. The [paired argument](j20-rank-erasure.md#simulating-training-without-the-tables) now applies with the collision partition above and no interpolation error. Mixing the input fit of exact rank $b$ and the labelled fit of rank $r$ gives rank $`r+b`$ in (17). Extraction and validation give (2).

## A converse on perturbed products

Fix the uniform-input case, rank $r$ and one budget from (1). Fix the preceding integer $M$. The following are equivalent in either paid model.

* Exact rank-at-most-$`r`$ terminal-label laws with uniform independent inputs admit a passive polynomial learner at whole-word TV $`\varepsilon`$.
* For **some** integer $`a\ge1`$ there is a polynomial robust learner under that repeat budget for the following family. Supply $`n,p,L`$, $`p\ge2`$, with $`d=p^{-M}`$, $`n,Ld\le p^{1/a}`$. There are $L$ independent blocks, each within TV $`\rho=d p^{-4}`$ of the same clean addressed erasure of one of the exact laws above. Measure $U$ by the actual sum of full-cut rank-$`r`$ fit errors on the perturbed word. Perturbations need not agree across blocks.

From the second statement use (15)–(17) with $`n,2^{13}/s^2\le p^{1/a}`$, possible by polynomial padding. Good tables lie within the stated radii by (16). This gives the first statement. Conversely choose $a$ large enough that the passive algorithm at confidence $`0.99`$ and accuracy $`1/t^2`$, $`t=\lceil p^{1/a}\rceil`$, needs at most $p$ samples for all large $p$. On fresh training words use the first block when its label is retained. Conditional TV from the clean labelled law is at most $`2\rho/d`$. Coupling the training inputs costs at most $`2p\rho/d`$ failure. At most $`\lceil16p/d\rceil`$ trials supply the desired number of acceptances except with exponentially small failure by a binomial tail bound. The generated clean product, using the learned law only on the retained branch, has error at most $`L\rho+Ld/t^2=O(p^{-1/a})`$. Charge the branch label and reset between blocks.

As in the [paired converse](j20-rank-erasure.md#a-converse-on-the-same-family-of-perturbed-products), validate also against the [one-sibling algorithm](../information-dec20/i20-rank-sibling.md) at the same rank using just one of the available repeats. This is necessary here to control arbitrarily small actual $U$. Repeated constant-confidence trials and validation by candidate comparison sets give
```math
\mathrm{TV}\le\varepsilon+
 O\!\left(\min\!\left(p^{-1/a},p^{(M+2)/2}\sqrt U\right)\right)
\le\varepsilon+O\!\left(U^{1/(a(M+2)+2)}\right).
```
Indeed the second candidate costs $`O(\sqrt{NU})`$ in addition to its chosen tolerance, and split at $`p=U^{-a/(a(M+2)+2)}`$ or use the second alone if $`U=0`$. For bounded $p$ increase the implicit constant on the first term. The learner need not know $U$.

## Scope and prior exposure

The pair transfer and the earlier fixed-order construction with discarded prefixes suggested the first test. Here training has **all** the prefixes. The comparison is of simulated raw transcripts with repeated observations of frozen rows. It includes simultaneous constraints at every possible chosen depth, within-query coincidences and high-probability generation. A lower bound only for [bounded expectation queries](j20-rank-linked.md) would not give this transfer. Conversely the address lower bound (3) only constrains universal simulation of the specified local operation from one Bernoulli sample. It leaves unrestricted estimators and other simulations open.

The constant-order prediction, polynomial-order extension, triangular lift and separation between exact and approximate local costs were recorded at successive stages. The comparison with the Bernstein coefficient calculation of Vinayak et al. preceded the matched logarithmic scale in (3). Their observation model has repeated flips for each coin and estimates a population distribution. The proof here uses their polynomial basis calculation in a second difference forced by the one-label simulator. No priority claim.

A broader learner equivalence would require an operation outside this perturbed-product family, for instance the whole-word discriminator in [the cut packing theorem](j20-rank-tests.md). The same proof of that theorem accepts multiple siblings if the discriminator may access them. An unconditional polynomial learner with fixed repeats, or its exclusion for raw samples, remains open.

## Reproduction

[Python](j20-rank-fixed-repeats.py) uses rational arithmetic. It verifies 91 grid and finite-quadrature rules and six triangle lifts, checking consumed mixtures atom by atom and earlier tensor errors by all multinomial cells. The two truncated tests have strictly positive error within (13). A full three-continuation example has 6,570 signed atoms after consolidation. It uses different local decompositions at the parent and children to force nontrivial corrections and verifies all 270 cells at the three prefixes. A further 464 checks use exact Bernstein coefficients and endpoint second differences. These are finite controls, not a simulation at the asymptotic learner budgets.

[Lean](j20-rank-fixed-repeats.lean) verifies partial sums of the dyadic recurrence, the consumption identity of one difference, the three-observation derivative and the scalar lower bound from a contaminated second difference. The four declarations use `propext`, `Classical.choice` and `Quot.sound` at trust zero. The tensor, endpoint, statistical, resource and learner arguments are hand proofs. Independent verification remains open.
