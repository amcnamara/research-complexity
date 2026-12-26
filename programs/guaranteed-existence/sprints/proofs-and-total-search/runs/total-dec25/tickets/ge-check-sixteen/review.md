# Independent check of unrestricted real mass on the regular three-block formula

**Confirmed.** I find no missing implication in [equation (16) of the linked result](https://github.com/amcnamara/research-complexity/blob/0ae1ab01ce111df557488fa171a840027eccaefa/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-regular-mass/result.md) at `0ae1ab01ce111df557488fa171a840027eccaefa`. For every integer $`n\ge512`$ on that same input, put

```math
R=6728,\qquad K=13312R,\qquad q=\left\lfloor\frac{n}{32K}\right\rfloor .
```

Then the minimum real mass satisfies

```math
L_{\mathbb R}\ \ge\space
\frac{1}{\max\{54\,2^{-n/2},\ 432\cdot64R\exp(-q/(64R))\}} .
\qquad (16)
```

This is a bound on **one finite real vector** with pointwise sum one on the entire Boolean cube. Each column fixes a clause violation and may fix arbitrary further literals on any input variables, including helpers. Remove conflicts, collapse repetitions, collect identical cubes and charge the sum of absolute coefficients. There is no support, precision or degree restriction, no added proof variables and no error. Boolean and twin side equations vanish pointwise. No expansion at the competing degree is used.

At $q=0$ the second entry in the maximum is greater than one, so evaluation on any assignment suffices. In fact the displayed bound first exceeds one at $`n=23{,}498{,}644{,}167{,}065{,}600`$. Its exponential rate is positive but very small. As $`q\ge n/(32K)-1`$, both entries decrease exponentially in $n$ up to constant factors. The earlier integer upper bound on this formula and $`L_{\mathbb R}\le L_{\mathbb Z}`$ then give both minima of order $`2^{\Theta(n)}`$.

## Scope, exposure and exact dependencies

I reviewed the earlier regular construction and the earlier real bound before regularization. I also knew about the correction to a finite mismatch example on the shrinking chain. This is a returning review with material prior exposure. I froze my adverse test and exposure before reading the new evidence. My test was to extract a long raw pattern with redundant or overlapping helper readings, including readings in blocks other than the violated one. I checked the signed test in the pin and used a different pairing calculation for the wide range, reverse exposure at the terminal link and a level count for pyramid isolation.

* The input is the direct construction in [simultaneous.md](https://github.com/amcnamara/research-complexity/blob/d4337517778b933262517898188bfa71777b55a6/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-three/simultaneous.md), [split.md](https://github.com/amcnamara/research-complexity/blob/d4337517778b933262517898188bfa71777b55a6/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-three/split.md) and [four.md](https://github.com/amcnamara/research-complexity/blob/d4337517778b933262517898188bfa71777b55a6/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-three/four.md) at `d4337517778b933262517898188bfa71777b55a6`. The underlying links and interval pyramid are those of [product.md](https://github.com/amcnamara/research-complexity/blob/0678f4e969e162e882d25e0ae2932376702c2740/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-simultaneous/product.md) at `0678f4e969e162e882d25e0ae2932376702c2740`. No order of positions, clause, helper or occurrence is changed. The large parameter $K$ enters only the signed test.
* I rely on the [earlier regular review](https://github.com/amcnamara/research-complexity/blob/b013d5cfb2037c12dfa4676bfb46210b08a179e0/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve/review.md) at `b013d5cfb2037c12dfa4676bfb46210b08a179e0` for explicit construction, $`N=\Theta(n^3)`$, $4N/3$ distinct triples with four uses per variable and the upper proofs. In particular the integer upper mass is $`2^{O(n)}`$ on **all** assignments, including inconsistent copies. The prior checks of width-six Resolution in $`O(n^2)`$ steps, degree-15 unary Sherali–Adams with $`O(n^2)`$ units including slack, and degree-15 binary integer Nullstellensatz with twins, $`O(n^3)`$ terms and $`O(n^4)`$ bits include the applicable side terms and names, with input charged separately. Those upper statements are inherited. The previous support-or-mass alternative does not imply (16).
* For the low marginals I use the definitions in [count.md, (5)–(7)](https://github.com/amcnamara/research-complexity/blob/fbc855ab75ebca642c8c15cd997e08b90a68e724/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-real/count.md) and [joint.md, (9)–(11)](https://github.com/amcnamara/research-complexity/blob/fbc855ab75ebca642c8c15cd997e08b90a68e724/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-real/joint.md) at `fbc855ab75ebca642c8c15cd997e08b90a68e724`. I reconstruct the required bounds below. The earlier high-moment completion for the two-bit formula is unused. The old example with both first steps descending is not a mismatch. The tests here specify the opposite bit on the right.
* I checked the local [pyramid](https://github.com/amcnamara/research-complexity/blob/0ae1ab01ce111df557488fa171a840027eccaefa/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-regular-mass/pyramid.md) and [sign-layer](https://github.com/amcnamara/research-complexity/blob/0ae1ab01ce111df557488fa171a840027eccaefa/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-regular-mass/window.md) arguments at the result pin. Their bytes agree with the revisions cited there, `18253667396f2648d4c55da34d9e6e5059194aa4` and `763378805aed2cb040caff37d6d7b5bb844f2852` respectively.

The rest concerns only the new unrestricted lower bound. The key is to estimate every column against one fixed signed functional, including a cube that prices one violation while testing many helpers from the other two components.

## Low marginals on the raw product

Assume $`q\ge1`$. For a signed law, variation on observed coordinates means the sum of absolute values of their marginal cell weights. Merging cells by forgetting information cannot increase it. For disjoint blocks with product law, variation multiplies. Throughout, the observation sets are fixed before the signed average.

### Shrinking chain

Each layer $i$ has $2n$ activity bits with formal sum $`c_i=n+2^{-i}`$. Left and right port totals on link $i$ are the preceding layer plus $n$ constants, and twice the new layer. The initial preceding total is $n+1$. The final link has the last layer on the left and $n$ ones on the right. The two copies on a doubled list are separate ports with the same activity. All cuts are private, from activity to zero, one step per opposite port. The forbidden patterns are ascents and opposite steps disagreeing on descent.

Use independent layers with inclusion moment $`(c_i)_r/(2n)_r`$ on $r$ distinct bits, where parentheses denote falling products. Conditioned on all activities, independently on each link give a required set of $j$ edges moment $`1/(H)_j`$ if it is a matching of active ports and $`j\le n+1`$, zero otherwise. Here $H$ is the formal left total. These prescriptions give signed laws by finite inclusion-exclusion, normalized at the empty set. Invalid sets have only zero-moment supersets, so the realized edges are partial matchings on active ports. Put the descent at the mate or, for an unmatched active port, at the first slot. Inactive cuts are zero. There are no ascents.

For $`s\le8q\le n/4`$ observations refine to the queried activities and the state of each queried cut port. Its state specifies inactivity, a particular edge or active unmatched. There are at most $s$ records. For any consistent required edges and activity literals write $M$ for their indicator. Each edge requires at most one name per layer. For $r$ positive and $h$ negative distinct names on one layer the factor is

```math
\frac{(c_i)_r(2n-c_i)_h}{(2n)_{r+h}} .
```

This follows by differencing the positive moments once per negative. It is nonnegative in range. Summing a new activity over its layer acts like multiplication by $`c_i`$ on such products, by the ratio of consecutive inclusion moments after subtracting the $r$ already positive names. The same holds with repetitions counted by their actual multiplicities. There is room for the extra name even in the last summation.

Suppose $u$ is unused by the $j$ required edges in its link. Let $`X_u`$ be its activity and $`H'`$ the opposite formal total. Each additional edge to a free opposite port has denominator factor $H-j$. Summing opposite activities and removing the $j$ already used gives

```math
\mu\left(M\sum_v e_{uv}\right)
=\frac{H'-j}{H-j}\,\mu(M X_u).
```

Subtract **ports**, even if several share a name. If $u$ is already used, its edge is known. The fraction is one except at a fresh terminal left port, where $`H=n+\delta,\ H'=n,\ \delta=2^{-n}`$. Thus fixing some active names and branching on the remaining records using only inactivity and specified mates gives a nonnegative tree of total weight at most one. A required active unmatched port outside the terminal left side gives zero after expanding the other unmatched indicators and using this identity. A required incident edge at an unmatched port is impossible.

**Reverse exposure at the terminal link.** I checked the remaining factor by filling the $n$ constant right ports first. Choose a uniform injection into the $2n$ left ports, activate its image, and on the $n$ leftover positions use symmetric inclusion weights $`(\delta)_h/(n)_h`$. This is a signed construction. Only the needed moments have to agree with the original law.

For $j$ specified compatible terminal edges, the probability of their inclusion is $`1/(2n)_j`$, equal to the original $`(H)_j/(2n)_j`$ times $`1/(H)_j`$. Given these edges, consider $r$ further distinct names outside their endpoints. Averaging over how many fall outside the injection gives their joint activation factor

```math
\sum_{h=0}^r \binom rh
 \frac{(n-j)_{r-h}(n)_h}{(2n-j)_r}\frac{(\delta)_h}{(n)_h}
=\frac{(H-j)_r}{(2n-j)_r}.
```

The equality is the falling-product binomial identity, obtained by choosing ordered samples from two sets and extending polynomially in the second size. All cancellations are legal since $`r\le n`$. This is exactly the original inclusion ratio after requiring the $j$ endpoint activations. Negative literals follow by expansion. Conditioning on the other links' required edges just adds their endpoint activity requirements and scalar denominators. In particular this comparison respects duplicated names.

Now fix a set of $d$ terminal left records requiring activity but no mate, away from the $j$ edges. First force these $d$ names to be leftover and active. Their factor is $`(\delta)_d/(2n-j)_d`$, by the probability of being leftover and their signed activation factor. The remaining inclusion ratios use population $`H-j-d`$ on $`2n-j-d`$ names by the same sum, with $n-d$ leftover slots and formal count $`\delta-d`$. All needed additional names fit since $`s\le n/4`$. If these $d$ names merely had to be active the corresponding factor would be $`(H-j)_d/(2n-j)_d`$ and the remaining ratios would be identical. Thus the desired weight is the active-only weight times

```math
\frac{(\delta)_d}{(H-j)_d}.
```

This recovers the pinned factor, including its sign. For $`d\ge1`$ the numerator has magnitude at most $`\delta(d-1)!`$ and the denominator is at least $d!$ since $`j+d\le s\le n`$. For each fixed marked set the active-only weights sum to at most one by the branching calculation, discarding inconsistent edges. If a specified mismatch occurs, both cut ports are observed since all steps have at least one internal coordinate. Without an unmatched port the common edge gives equal descents. Summing over the possibilities before forgetting the records proves

```math
\|\mu_{A,T}\|_1\le1+(2^s-1)\delta\le2,\qquad
\sum_{\text{cells forcing the specified violation}}|\mu_{A,T}|\le2^{s-n}.
```

### Optional link

Inject the $n$ right ports uniformly into the $n+1$ constant left ports. Retain edges by the signed symmetric law with inclusion moments $`(n+1)/(n+1-j)`$. The resulting edge moments for a matching are $`1/(n)_j`$. Right activities are the retention bits. Place the descents as before. Conditional on the injection each observed raw bit is constant or reads one retention bit.

A cell on $k$ such distinct bits with $d$ negatives has weight

```math
(-1)^d(n+1)\int_0^1 t^{n-k}(1-t)^d\,dt
=\frac{(-1)^d(n+1)}{(n+1-k+d)\binom{n-k+d}{d}} .
```

Expand the negative literals using the moment integral and integrate by parts. Multiplying the magnitude by $`\binom kd`$ and bounding successive numerator factors by $k$ and denominator factors below by $`n-k+1`$ gives a geometric sum of ratio $`k/(n-k+1)`$. Its total is at most $`(n+1)/(n+1-2k)\le2`$ for $`k\le s\le n/4`$. This is valid before averaging injections.

A violation can only be a mismatch with an unmatched left port $u$. Multiply its cell indicator by $`1-\sum_v e_{uv}`$, which does not change it on the support. Every observed coordinate is constant or a sum of incident edges there. Thus after expanding a cell the other factors are edge monomials of degree at most $s$. An incompatible monomial vanishes, as does an incident one after multiplication. For $`j\le s\lt n`$ compatible edges avoiding $u$, all $n-j$ extensions have relative weight $`1/(n-j)`$. Hence the difference is zero on every such cell. This cancellation takes place after averaging injections. No zero conditional bound for a fixed injection is assumed.

### Sparse pyramid

On side $`m=\lceil n/(4K)\rceil`$ give a positive monomial value one exactly when its marked vertices leave an open root-to-leaf path. The empty monomial has value one. Inverting inclusion moments gives a signed law. A cell on $r$ bits with $d$ negatives has magnitude at most $`2^d`$, so the variation is at most $`3^r`$. A marked root kills every path. With both children marked, marking their parent makes no difference. The remaining violation is a false leaf. Its difference on a positive product can be nonzero only if exactly that leaf remains reachable.

For an independent count, let $S$ be the nonempty set of reachable indices on a level. The next candidates $`S\cup(S+1)`$ include $S$ and its maximum plus one, so they number at least $`|S|+1`$. Each mark on the next level can remove at most one candidate. Along a surviving path all levels are nonempty. Starting and ending with one reachable vertex requires at least $m-1$ marks. The negative leaf adds one more tested position. Expanding all other negatives proves vanishing on fewer than $m$ positions.

I also checked the pullback to the actual pyramid. Put $`L=4K`$. A vertex $`(d,i)`$ has junction at depth $dL$ and position $`dK+2Ki+U_{d,i}`$, with independent uniform offsets in $`\{0,\ldots,K-1\}`$ except zero at the root. These positions fit through depth $`(m-1)L\le n-1`$. From a parent at $a$ to destinations $`a\lt b\lt c\lt a+L`$ the routes at time $t$ are

```math
\ell(t)=\max(a,b+t-L),\qquad r(t)=\min(a+t,c).
```

Both use legal steps. For positive times the left and right routes separate immediately and stay strictly ordered for the same parent. For distinct ordered parents, two left routes and two right routes are strictly ordered because both their starts and corresponding ends are. An earlier left route lies left of the later right route. An earlier right route is below the starting position two parents farther right since its endpoint is at most its parent's unshifted base plus $4K-1$. This leaves only the adjacent right and left routes that share their destination. Their meeting labels agree.

Assign the destination variable on each route after its start and the vertex variable at each junction. Use one elsewhere. A route interior point has a child with the same label. A nonterminal junction reads exactly the two intended children, and a terminal junction can fail only with its small leaf false, including when both large children are fixed to one. The root is preserved. Each large violation thus becomes empty or forces a small violation using at most the observed labels.

For a point of position $j$ inside a band, a route requires an upper endpoint at $j$ or $j-t$, or a lower one at $j$ or $`j+L-t`$. On each level the possible junction ranges are disjoint. This specifies at most four vertex-offset requests before sampling. On a junction level only its own position matters and below the final junction level all entries are constant. If $`h_v`$ offsets are requested at vertex $v$, then $`\sum_v h_v\le4s`$. A successful request can explain at most three labels, the vertex and its two children. Thus if $Z$ vertices succeed, the conditional variation is at most $`3^{3Z}`$. Charge the root once regardless of requests. Independence of the other offsets gives

```math
\|\mu_{P,T}\|_1\le\mathbb E\,27^Z
\le 27\prod_{v\ne\mathrm{root}}(1+26h_v/K)
\le 27\exp(104s/K).
```

The placements are averaged in a single law. A placement selected separately for each column would not justify charging the entire identity.

## Split observations and the two charges

For the independent product of the three raw laws and $`s\le8q`$, the variation is at most $`108\exp(104s/K)`$. For $`s\le4q`$, include all positions of a specified raw violation in the observed set. The variation on cells forcing that violation is zero for the optional link and the pyramid since $`4q\lt m`$. For the shrinking chain it is at most

```math
2^{4q-n}\cdot2\cdot27\exp(416q/K).
```

The other blocks cost their full marginal variations even if no violation is required there.

### The split channel and low widths

The direct split uses fresh parity pairs $`(u,u\oplus x)`$ for raw bits $x$ with independent fair bits $u$. Each violation of width $r$ supplies all $`2^r`$ lifted words with those parities. The length-two words use both values of a private pad, sampled fairly. For each longer word, group the first and last pairs intact and use singleton positions in between. With $`a=2r-2`$ groups and fixed endpoints $`z_0=1,z_a=0`$, a split failure in group $j$ requires agreement there and $`z_{j-1}=1,z_j=0`$. Use a private fair direction per word, putting the only descent at the first disagreement in that direction, or at group one if there is no disagreement. Thus any failure forces **all** the word's prescribed parities. This statement holds for all the words on the same sample.

Conditional on every raw input, each endpoint pair disagrees with the word with probability at least one half. Scanning from that endpoint has probability one half. A left-end disagreement with a left scan sets every internal switch to zero, and the corresponding right event sets them all to one. So each value has probability at least one quarter for every split output, including the fair pads and parity bits. It would be wrong to assert independence for switches of the same word.

Give each parity bit its singleton raw set, and each switch or pad its entire word's raw set. Outputs with disjoint sets use disjoint coins. A raw activity appears in at most three first steps and a cut bit in at most two steps. Each step has at most one ascent pattern and six mismatch patterns. Simplifying constants cannot increase these counts. A pyramid bit has at most three occurrences. Thus the sets are nonempty, have size at most four and each raw name occurs in at most

```math
D=2+21\cdot16\cdot5=1682
```

sets. Here there are at most sixteen words per occurrence with at most five switches or one pad per word. This incidence count is taken before occurrence copying.

A split cube of width $`t\le q`$ uses at most $4t$ raw positions, including the complete source whenever it is legal, because every split clause uses a pad or switch. Its conditional probability is in $`[0,1]`$ and vanishes off the source violation. Integrate against the corresponding raw marginal. The preceding estimates bound its magnitude by

```math
54\exp(416q/K)2^{4q-n}\le54\,2^{-n/2}.
```

Indeed $`416/K=1/(32R)`$, $`\exp(1/(32R))\le2`$ and $`10q\le n`$. The full conditional probability is being integrated, so the chosen helper signs need no union bound.

### One completion and a different wide-width calculation

Keep the sign moments through degree $q$ on **all split outputs together** and assign zero to every higher sign moment. The sign products are a basis, so this defines one normalized signed law. It preserves every cube of width at most $q$ by expansion. For a wider mask let $`Y_i`$ equal one for agreement and minus one for disagreement. Before completion let $`A_j`$ be the signed mean of the product on a uniformly chosen $j$-subset of the $t$ tested coordinates. The completed weight is

```math
2^{-t}\sum_{j=0}^{\min(t,q)}\binom tj A_j .
```

The pin bounds the middle coefficient of a sign polynomial on a pool. I instead randomly pair the pool and use only the probability that **all pairs agree**.

Take $`r=\min(j,t-j)`$ and $`s=2r`$. Choose a uniform $s$-set, pair it uniformly and independently pick one of each pair with probability one half. For $`j\gt t/2`$ also take all positions outside the pool. This gives a uniform $j$-set by permutation symmetry. For a fixed pool, the union of needed output positions, including the compulsory ones, has size $`j+r\le\min(t,2q)`$. Their raw union has at most $`4\min(t,2q)`$ positions. All relevant coins can be sampled given only these raw values. No marginal for a larger set is needed.

Now hold those raw values and coins fixed. Each pair contributes the average of its two signs. Opposite signs give zero and the compulsory product has absolute value one. In a pool with $a$ plus and $d$ minus signs the absolute conditional average is therefore at most the probability of a monochromatic pairing. When $`a\le d`$ and $`a\ge2`$, expose the partner of one plus. The chance of another plus is

```math
\frac{a-1}{a+d-1}\le\frac12\le(3/4)^2.
```

Continue on the remaining pool. A single minority sign cannot pair successfully. An empty minority costs one. Exchanging signs when needed proves the bound $`(3/4)^{\min(a,d)}\le(3/4)^a+(3/4)^d`$, including an empty pool.

Take a maximal collection of $h$ pool outputs with disjoint raw sets. Every pool set hits their union, giving $`s\le4Dh=Rh`$. Only these $h$ positions need be independent given the raw values. For the plus count, discarding every other position increases $`(3/4)^a`$. Each retained factor has expectation at most $`1-(1/4)(1/4)=15/16`$. The same holds for minus. This accounts for arbitrary correlations with compulsory signs, which have already been removed by absolute value. Writing $`b=1-1/(16R)`$, Bernoulli's inequality gives

```math
2(15/16)^h\le2b^{Rh}\le2b^s .
```

The raw union has variation at most $`108\exp(416t/K)`$ since it is within the $8q$ budget. Integrate, then average over pools. For each retained layer,

```math
|A_j|\le216\exp(416t/K)b^{2\min(j,t-j)}.
```

The lesser exponent costs at most the sum of the two powers. Extending the resulting nonnegative binomial sums to all $j$ bounds the completed magnitude by

```math
432\left(\exp(1/(32R))\frac{1+b^2}{2}\right)^t
\le432\exp(-t/(64R)).
```

Indeed $`(1+b^2)/2=1-1/(16R)+1/(512R^2)\le1-3/(64R)\le\exp(-3/(64R))`$. For $`t\gt q`$ this suffices for the second entry in (16). The pairing proof avoids the polynomial prefactor from the middle-binomial estimate. I also checked the pinned estimate directly. Pairing opposite polynomial factors gives $`(1-z^2)^{\min(a,d)}`$ times the unpaired factors. Their coefficient absolute sum is bounded by $`2^{\max(a,d)}`$, and division by the central coefficient gives a bound of $`(s+1)2^{-\min(a,d)}`$ on the absolute average. Its conditional discount per selected coordinate is $7/8$. The stated absorption $`1+t\le64R\exp(t/(64R))`$ follows from $`1+x\le\exp(x)`$ and $`64R\ge1`$.

### Projection to the fixed regular input

After completion, identify all parity occurrence leaves and relays with their representative, and set every private enforcer and filler variable to one. Keep all original pads and switches. Triangle implications hold by equality, the six enforcer clauses are satisfied, and the added filling triples are true. Every other triple reduces to its original split triple. A mixed mask becomes zero on a conflict or a single split cube after deleting constants and merging duplicates. A surviving violation still has a split source. Charge **that reduced width**, even for a mask that originally used all variables.

This projection must follow the cutoff in this argument. For example a constant-one enforcer tested at zero together with $2q$ others at one has zero original value. Truncating after fixing them instead would give $`2^{-2q-1}\binom{2q}q`$ by taking the partial sum of successive binomial differences. The pinned enforcer clause can be violated this way by including its two other variables. Such a loss cannot be charged as an independent coin discount.

Let $B$ be the maximum in (16). Apply the resulting signed law $`\nu_*`$ on the regular input to the candidate identity. The conclusion is immediate from

```math
1=\left|\sum_W c_W\nu_*(W)\right|
 \le\sum_W|c_W|\,|\nu_*(W)|\le B\sum_W|c_W|.
```

All auxiliary observations, signs and source choices are covered simultaneously. The number of nonzero coefficients never enters this estimate.

## Independent finite tests

These are local checks of the construction and estimates. Toy parameters do not instantiate the large cutoff for the theorem.

* [ports.py](ports.py) compares the terminal law from edge inclusions, turning unspecified outcomes into unmatched records by subtraction, with reverse exposure. The two first left ports and first right port are recorded. The first left activity also feeds two distinct right ports of the preceding link. The conditional law of those ports has total variation one, including when their shared name is inactive. At $n=5$ there are 46,039 nonzero joint records and terminal variation $46111/46080$. In the table the raw event is activity one, first left internal cut zero, first right internal cut one. The two steps disagree on descent. The script also enumerates fully retained and partly retained injections on the optional link.
* [helpers.py](helpers.py) checks every lifted word through raw width four against every raw input, parity choice and scan or pad bit. The least conditional probability of a specified individual bit is $1/4$ for widths two through four and $1/2$ at width one. On twelve representative, copied and constant positions, 486,081 of 531,441 ternary masks are inconsistent. The others coincide with exactly one reduced mask on the five representatives.
* [routes.py](routes.py) finds minimum isolation cost eleven over all 4,095 nonempty reachable sets at the last level of side twelve. Its route check covers 36,169 adjacent offset choices. All interior contacts have a common child. It checks 1,512 whole placements including both terminal depths, comparing every label with its possible requests.

| Raw size $n$ | Terminal mismatch | Optional mismatch | Optional variation on the three positions |
| --- | --- | --- | --- |
| 3 | $1/48$ | $0$ | $5/3$ |
| 4 | $1/128$ | $0$ | $3/2$ |
| 5 | $1/320$ | $0$ | $7/5$ |

[mixed.py](mixed.py) uses the above $n=5$ marginals and the top of the pyramid with toy spacing $K=1$. Its two smaller leaves have weights $`-1,1,1,0`$ in binary order and the root is zero. It reads five, three and four split outputs respectively, including two words sharing the same parity coins and a private pad. The twelve-bit marginal has 1,764 nonzero cells and variation $7/4$. For each indicated cutoff it checks every ternary mask for preservation through that cutoff. For cutoff three it also compares the transform on every full word to direct summation by Hamming distance. Of the masks, 56,889 include at least one of the three designated first-group violations. Peaks below are absolute values over their respective refinements.

| Toy cutoff | Shrinking chain | Optional | Pyramid |
| --- | --- | --- | --- |
| 3 | $19851/409600$ | $17/640$ | $3/64$ |
| 6 | $277711/26214400$ | $32331/6553600$ | $50169/6553600$ |
| 12 | $1/2560$ | $0$ | $0$ |

Thus a previously vanishing violation can acquire nonzero wide refinements after truncation. Retaining low moments alone would leave a gap.

[pairs.py](pairs.py) compares direct sign averages to counts of equal-sign pairings for 132,349 triples of width, minus count and layer through width 72. It also certifies the cutoff boundaries with rational intervals for the logarithm, expanding twice the inverse hyperbolic tangent and bounding the remainder by a geometric tail after scaling by powers of two. Here $`32K=2{,}866{,}020{,}352`$ is the first size with $q=1$. The prefactor is $`432\cdot64R=186{,}015{,}744`$. Since the first term of the maximum is already below one at $n=512$, strict improvement requires

```math
q\gt64R\log(432\cdot64R).
```

The smallest such integer is $`8{,}199{,}050`$. The script checks both sides of this transition and the first positive cutoff.

## Formal coverage and replay

[Paths.lean](Paths.lean) proves successor growth and the isolation bound from the reachable-set recursion. [Pairs.lean](Pairs.lean) proves the minority recurrence bound given partner probabilities, the two-sign estimate, the independent factor bound and the incidence discount given a packing size. [Rates.lean](Rates.lean) proves the layer summation from the layer estimate, both rate calculations, floor and ceiling inequalities, and the final mass charge for a finite signed push satisfying the pointwise identity and column cases.

All fourteen printed declarations use only `propext`, `Classical.choice` and `Quot.sound` or a subset. The actual matching laws, placement geometry, split kernel, sampling symmetries, conditional independence, correspondence of regular terms and application to this family are hand proofs. The files below give the replay from the checkout root with the sibling `math` project, Lean 4.19.0 and the indicated Mathlib revision.

```sh
set -eo pipefail
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-sixteen
for script in pairs helpers ports routes mixed
do
  python3 -B "$d/$script.py"
done
node graph/github_math.cjs "$d/review.md"
root="$PWD"
work="$root/$d"
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for name in Pairs Paths Rates
do
  lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/$name.lean"
done
```

## Comparison and decision

[Potechin and Zhang, ICALP 2024, Definitions 5–9 and Remark 10](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=5) use the Boolean twin convention and the absolute coefficient cost. Their [Proposition 12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=6) is the weak duality step. The issue here is pricing every mixed refinement after both transformations on a particular input already admitting small binary proofs. [Göös et al., v3, §2.5 question 3](https://arxiv.org/pdf/2205.02168v3#page=10) ask the unary simulation question. [Braulov, Filmus and Smal, v1, introduction](https://arxiv.org/pdf/2612.37676v1#page=3) credit the qualitative signed versus weighted separation to Cavalar, Göös, Riazanov, Sofronova and Sokolov by [personal communication](https://arxiv.org/pdf/2612.37676v1#page=30). This review makes no priority claim.

I checked the shared semantic and lexical search and primary statements. Some local indexes reported stale vectors. The partial S2AG CS snapshot is dated 10 November 2026, with citing years from 2020, Crossref to arXiv links through July 2026 and arXiv metadata through 25 December 2026. Potechin–Zhang had one citing record and 27 references in S2AG under the preprint, no resolved S2AG seed under the proceedings DOI and two citing records in OpenAlex there. Both Göös et al. identifiers returned 42 citing records and 67 references in S2AG. The December preprint had no resolved S2AG trail. Overlap with unpublished work remains unknown.

For reassessment of the simulation obligation, (16) removes the earlier dependence on support for the exact same regular three-block formula. This verdict is confined to the pinned unrestricted real lower bound. Changing the split, admitting proof extensions or replacing exact equality would require a separate argument.
