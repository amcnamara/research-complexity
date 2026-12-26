# Exponential real mass on the exact three-literal, four-occurrence formula

**Receiving decision.** Yes for the original three-block family. One normalized signed test bounds **every** legal refinement, including arbitrary mixtures of split bits, parity coordinates, relay copies, pads and enforcer variables. This is a candidate for the [simulation obligation](../../../../../../OBLIGATIONS.md) pending independent review.

Take exactly [the simultaneous regular construction](../ge-unary-three/simultaneous.md) at `d4337517778b933262517898188bfa71777b55a6`, with $`n\ge512`$. It has $`N=\Theta(n^3)`$ inputs, $4N/3$ distinct clauses, three distinct variables per clause and four uses of each variable. The following costs all pertain to **this one CNF**.

| Proof system | Degree or width | Cost |
| --- | --- | --- |
| Real Nullstellensatz | Unrestricted | Minimum absolute coefficient sum $`2^{\Theta(n)}`$ with unlimited support |
| Unary integer Nullstellensatz | Unrestricted | Minimum absolute multiplicity $`2^{\Theta(n)}`$ |
| Binary integer Nullstellensatz | At most 15 | $`O(n^3)`$ terms and $`O(n^4)`$ bits |
| Unary Sherali–Adams | At most 15 | $`O(n^2)`$ units including slack |
| Resolution | At most six | $`O(n^2)`$ steps |

The [independent review](../ge-check-twelve/review.md) at `b013d5cfb2037c12dfa4676bfb46210b08a179e0` established the last four rows and a disjunction for real lists. A large support could satisfy the disjunction even at small mass. The first row here rules that out. Equivalently the two minimum masses grow as $`2^{\Theta(N^{1/3})}`$. Even the real minimum number of terms has a polynomial upper bound, by the binary list.

Use [the certificate ledger](../../../../../../STRATEGY.md). One finite vector gives $`\sum_W c_W W=1`$ pointwise on every assignment. Each $W$ fixes a violated clause, with any further literals of either sign on any formula inputs. Collapse repeated literals, drop conflicts and collect equal cubes, retaining one valid source. Degree charges the source and all additional bits. The real and integer costs $`L_{\mathbb R},L_{\mathbb Z}`$ minimize $`\sum_W |c_W|`$ over all such lists. All new bits in the construction are actual input variables. There are no proof extensions, approximation or adaptive inferences.

## Order of operations

The raw blocks are the shrinking chain $A$, the optional link $B$ and the interval pyramid $`P_n`$ of [the original input](../ge-synth-simultaneous/product.md#one-formula) at `0678f4e969e162e882d25e0ae2932376702c2740`. Use the matching laws behind [the two-bit result](../ge-unary-real/result.md) at `fbc855ab75ebca642c8c15cd997e08b90a68e724` **before** its high-moment completion. Replace the raw path law by a mixture of its restrictions to smaller pyramids. Sample the parity pairs and all split bits on that raw product. Complete the low sign moments on this **split** formula. Only then push this completed law to the regular formula by making copies consistent and fixing the private constants.

The prediction before testing was that copying would be lossless and that conditional randomness in the splits would pay for wide observations. The receiving test needs two additional arguments. First a bounded growth rate for the absolute sum of low marginal cells replaces a bound on individual cells. Second, averaging an entire sign layer before taking absolute values gives a bound even when the term list is too long for a simultaneous restriction. The following proof supplies both.

Fix the constants and the cutoff

```math
w=4,\quad D=2+80\cdot21=1682,\quad R=wD,\quad
K=13312R,\quad q=\left\lfloor\frac{n}{32K}\right\rfloor .
\qquad (11)
```

These are conservative constants. We give the nontrivial argument for $`q\ge1`$ and hence for all sufficiently large $n$. The inequality $`L_{\mathbb R}\ge1`$ always holds by evaluating anywhere. The dilation $K$ and the cutoff affect the test only. The formula, the order of its positions and the three short proofs are unchanged.

## Raw observations

For a raw law write $`\mu_T`$ for the marginal on a set $T$ and $`\|\mu_T\|_1`$ for the sum of absolute weights of all its cells. We need this sum on at most $8q$ coordinates, and the sum **restricted to cells forcing a specified violation** on at most $4q$. We take $T$ to include all the bits of that violation. In particular $`8q\le n/4`$.

### Shrinking chain

Use [the inclusion law and port calculation (5)–(7)](../ge-unary-real/count.md#controlling-the-characters-without-paying-for-every-complement) at `fbc855ab75ebca642c8c15cd997e08b90a68e724`. The activity mean in layer $i$ is $`c_i=n+2^{-i}`$. Inclusion of $j$ distinct bits costs $`(c_i)_{\underline j}/(2n)_{\underline j}`$ independently by layer, with falling products. Conditional on the activities, a matching of $`j\le n+1`$ active edges in a link has inclusion moment $`1/(H)_{\underline j}`$ for its formal left total $H$. All other nonempty edge sets have zero moment. Links are conditionally independent. Invert inclusion moments to get signed weights, supported on partial matchings. Put an active port's descent at its mate, defaulting to slot one if unmatched. Inactive ports have zero cuts.

For clarity, on $`s\le8q`$ tests the finer observation records tested activities and the outcome of each observed cut port, namely inactive, matched to a specified edge or active unmatched. There are at most $s$ records. The sum of absolute weights with no unmatched port is at most one. For a nonempty fixed set of $d$ active unmatched ports all weights vanish unless these ports are terminal left ports. In the latter case the active moment with these ports required active, together with the other activity and edge observations, is multiplied by

```math
\frac{(2^{-n})_{\underline d}}{(n+2^{-n}-j)_{\underline d}},
\qquad j+d\le s ,
```

where $j$ counts required terminal edges. The multiplier has magnitude at most $`2^{-n}`$. The nonnegative active moments sum to at most one for this fixed set. Indeed after requiring the marked activations, each split on another activity preserves mass, and summing the inactive and matched children costs at most the parent. At a fresh port the matched sum relative to its active parent has factor $(H'-j')/(H-j')$ for the opposite formal total $H'$ and the current link's edge count $j'$. This is at most one, and for used ports only the chosen edge is possible. The marked multiplier follows by subtracting these edge sums one port at a time, as in the cited induction. Repeated activity names still represent separate ports.

There are no ascents. A mismatch forces at least one recorded unmatched port since the common edge gives the same descent on both sides. Every incident step uses an internal cut position at the stated sizes. Summing the absolute values before forgetting the finer records gives

```math
\|\mu_{A,T}\|_1\le 1+(2^s-1)2^{-n}\le 2,
\qquad
\sum_{\text{cells forcing the violation}}|\mu_{A,T}|\le 2^{s-n}.
\qquad (12)
```

This uses the analytical estimate. See [the corrected finite sign check](panels.md) for an error in the description of one earlier example.

### Optional link

Use [the full injection law (9)–(10)](../ge-unary-real/joint.md#the-optional-link) at the same revision. Choose a uniform injection of $n$ right ports into $n+1$ left ports. Its retention bits have symmetric inclusion moments $(n+1)/(n+1-j)$ at size $j$. Every tested cut or activity is constant or reads one of these bits for a fixed injection. On $`k\le s\le8q`$ distinct such bits the absolute sum over all outcomes with $d$ negatives is

```math
\frac{n+1}{n+1-k+d}
\frac{\binom{k}{d}}{\binom{n-k+d}{d}}
\le
\frac{n+1}{n+1-k}\left(\frac{k}{n-k+1}\right)^d .
```

The inequality bounds each numerator factor by $k$ and each denominator factor below by $n-k+1$. Sum the geometric series to bound the total by $`(n+1)/(n+1-2k)\le2`$. Averaging over injections and forgetting unused coordinates preserves this upper bound.

Every cell forcing a violation in range has value zero. Ascents cannot occur. A mismatch requires an unmatched left port. With this requirement inserted, (10) gives an alternating difference over all subsets of a uniform perfect matching avoiding that port. Each observed bit uses at most one edge for that matching. Since $`s\lt n`$, one free edge cancels the sum. In particular the vanishing is cellwise after averaging the matching, which is sufficient even for conditional functions of the observed bits.

### Pyramid and product

Use [the sparse restriction (1)–(4)](pyramid.md) at `18253667396f2648d4c55da34d9e6e5059194aa4`. The raw pyramid law has marginal absolute sum at most $`27\exp(104s/K)`$ and kills every violation cell on fewer than $`m=\lceil n/(4K)\rceil`$ positions. We have $`4q\lt m`$. The restriction is averaged **before** observing any test. For comparison, a full level of the undiluted open-path test has variation $`2^s-1`$.

Take the independent product of the three raw laws. Absolute cell sums multiply. Thus for $`s=|T|\le8q`$ the product satisfies

```math
\|\mu_T\|_1\le 108\exp(104s/K).
\qquad (13)
```

For $`s\le4q`$ the corresponding sum on cells forcing a violation of $B$ or $`P_n`$ is zero. For an $A$ violation it is at most $`54\exp(416q/K)2^{4q-n}`$ by (12). This handles simultaneous observations on the other blocks even though the source lies in only one block.

## Every split bit and every sign

Follow the direct [width reduction](../ge-unary-three/split.md#a-split-and-its-upper-bound-on-arbitrary-assignments) at `d4337517778b933262517898188bfa71777b55a6`. Given each raw bit $x$, output $`(u,u\oplus x)`$ for an independent fair bit $u$. A raw violation on $r$ bits gives $`2^r`$ words on these pairs. Order pairs consecutively. A word of length two is extended by a private pad in both ways. Choose the pad fairly and independently.

For length $`2r\ge4`$, keep the first and last pairs whole and the intervening positions as singletons. The word has $a=2r-2$ blocks. With endpoints $`z_0=1,z_a=0`$, a split violation in block $j$ fixes $`z_{j-1}=1,z_j=0`$ and agreement with that block of the word. For each word use a private fair coin to select the first or the last block with a disagreement. If no disagreement exists use the first block. Given this choice $j$, set $`z_i=[i\lt j]`$. The only descent is at $j$, so any realized violation forces the entire word and its raw violation. This holds simultaneously for all words.

Each parity coordinate and pad is fair on every fixed raw assignment. Each internal $`z_i`$ equals zero with probability at least $1/4$ because a mismatch at the first pair has probability at least $1/2$ and the forward scan has probability $1/2$. The backward scan and the last pair give the same lower bound on one. This uses the full endpoint pairs even when an internal block contains just one position.

Associate each parity coordinate to its raw variable and each pad or switch to the entire set of raw variables of its word. Disjoint sets use independent coins conditional on the raw assignment. Sets have size at most four. Each variable belongs to at most $D$ sets from (11), since there are at most 21 raw occurrences and each contributes at most 16 words with at most five switches or a pad. The raw occurrence count follows from at most three uses as a port activation or two as an internal cut position, at most seven patterns per step, and the separate pyramid count of at most three.

A split cube of width $t$ is therefore a randomized observation of at most $4t$ raw positions. A legal cube contains a pad or switch from its designated source. Hence the union includes the complete raw source. Conditional on those raw values its probability is in $[0,1]$ and vanishes off the corresponding violation. For $`t\le q`$, the absolute cell bounds following (13) show that its signed value has magnitude at most

```math
\delta=54\exp(416q/K)\,2^{4q-n}\le54\,2^{-n/2}.
\qquad (14)
```

Indeed $`\exp(416/K)\le 2`$ and $`5q\le n/2`$. The absolute cell estimate charges the whole test at once.

## Complete once, then enforce the occurrences

Apply [the sign-layer estimate (5)–(9)](window.md) at `763378805aed2cb040caff37d6d7b5bb844f2852` to the split law with $C=108$, $`\eta=104/K`$ and (11). Use one completion, setting sign moments above $q$ to zero over **all** the split outputs of the three blocks together. Equation (14) covers low legal cubes. At larger widths the estimate gives

```math
\begin{aligned}
b&=1-\frac1{8R},
\qquad \rho=\exp(416/K)\frac{1+b^2}{2}
\le \exp(-1/(32R)),\\[0pt]
|\nu_*(W)|&\le 432(t+1)\rho^t
\le 432\cdot64R\exp(-q/(64R)).
\end{aligned}
\qquad (15)
```

Here $`(1+b^2)/2\le 1-1/(16R)`$ and $416/K=1/(32R)$. The second line uses $`1+t\le64R\exp(t/(64R))`$. Thus discounting the sampled sign layer pays for all raw marginal variation in (13), even for an arbitrary number of simultaneous switch readings.

Finally use [the exact occurrence reduction](../ge-unary-three/four.md#projection-of-arbitrary-replacement-proofs) at the target revision. Every relay and occurrence leaf equals its parity representative in the test. Every enforcer and regularity filler bit is one. Keep all split bits and original pads. The implication triangles, their enforcers and the extra positive clauses are satisfied. Every remaining violation projects to a split source. A term examining any mix of auxiliary variables thus becomes zero or **one** legal refinement after removing constants and duplicate literals. Charge its resulting width, however much smaller it is. Equivalently push the completed split law along this assignment map. Normalization remains one. The [late-cutoff example (10)](window.md#where-a-late-cutoff-fails-on-the-actual-formula) shows why applying the sign cutoff to these fixed enforcers instead would give a polynomially large peak on an actual violation.

Combining (14) and (15), for $`q\ge1`$ we obtain

```math
\boxed{\displaystyle
L_{\mathbb Z}\ge L_{\mathbb R}\ge
\frac{1}{\max\{54\,2^{-n/2},\ 432\cdot64R\exp(-q/(64R))\}}
=2^{\Omega(n)}.}
\qquad (16)
```

To see the inequality directly, apply the pushed test to the identity. The absolute value of the result is one and at most the displayed peak bound times the sum of absolute coefficients. This uses every term, without selecting a common favorable restriction for a short list. The constant in the exponent of (16) is small. No tight rate is claimed.

## Comparator and controls

The cheapest listed exact static comparator with integer coefficients uses the original shrinking arm. For $`C_i`$ the sum of layer $i$ and $`C_0=n+1`$, telescope

```math
1=\sum_{i=1}^n 2^{i-1}(C_{i-1}+n-2C_i)+2^n(C_n-n).
\qquad (17)
```

Each link difference is a sum of $`O(n^2)`$ signed bare ascent and mismatch units. The original two-bit lift, split partition and bounded copy corrections cost constant factors in the unmerged count at each magnitude. In particular geometric summation sharpens the crude unit expansion to $`O(n^2 2^n)`$. Before collecting, coefficients have magnitude at most $`2^n`$ and source and literal names need $`O(\log n)`$ bits. This proves the stated binary bit and term bounds and the upper mass order in the exponent.

The [checked transport](../ge-check-twelve/review.md) repairs the binary equality on **all** assignments, including inconsistent copies. It replaces positions one at a time using signed differences along the bounded relay paths. Each difference costs at most eight variables, plus at most seven other positions. The first-zero partition on a long word uses at most thirteen variables. Expanding formal twins at this bounded upper degree and recording the complement equations costs a constant factor. Side terms in a competing proof vanish by evaluation at every degree. No exponential-in-degree expansion is charged to that competitor.

The optional link gives the Sherali–Adams right side $`1+\sum_v(1-z_v)`$ for the optional activities $`z_v`$, with the nonnegative slack lifted on representatives. The pyramid gives the bounded-width Resolution proof. Both use the same regular input. The listed costs exclude writing the input, which takes $`O(n^3\log n)`$ indexed bits. All three short proofs are polynomial-time constructible.

There is also a control on **actual proof cost**. Replace the optional activities by constants one in the raw link, then lift, split and regularize as above. Its difference is $(n+1)-n=1$, so the same transport now gives an exact $`O(n^2)`$ signed unit list. This removes an essential premise. The late-cutoff obstruction on the unchanged formula only limits a particular signed test.

## Prior work, scope and remaining test

* [Potechin and Zhang, ICALP 2024, Definitions 5–9, Remark 10 and Proposition 12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=4) give the total coefficient norm and dual method. Expanding a multiplier against its violation gives these refinements with no increase in mass. Conversely factor each refinement at its source and use their free Boolean and twin corrections. Theorems 1 and 2 give exponential mass for pigeonhole. The regular family supplies the larger-mass direction in [§4 question 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13) for an explicit constructed example with a polynomial monomial upper bound on the same input.
* [Göös et al., v3, §2.5(3)](https://arxiv.org/pdf/2205.02168v3#page=10) ask about unary simulation. [Braulov, Filmus and Smal, v1, Theorems 3.4 and 4.1](https://arxiv.org/pdf/2612.37676v1#page=12) give the weighted dictionary and report qualitative strictness by Cavalar, Göös, Riazanov, Sofronova and Sokolov via personal communication. Retain that attribution. See [the scope comparison](../ge-synth-attribution/decision.md) at `033477b19e7c06245d2250c02f0a6a6414aa0d91`. The present claim is specific to the three-block regular family. The additional selector and expanding arm in the four-block comparison change the available terms. Neither small rational bit cost nor a support-versus-mass disjunction prices every real list.
* [Atserias, Lauria and Nordström, v1, §3](https://arxiv.org/pdf/1409.2731v1#page=8) use splitting and restrictions for three-literal clauses. [De Rezende et al., v1, Theorem 1.1](https://arxiv.org/pdf/2001.02481v1#page=4) give a three-literal size lower bound under a degree cap. [The reversible pebbling characterization, v1, Lemma 4.2](https://arxiv.org/pdf/2001.02144v1#page=13) prices degree. The exponent here concerns absolute real mass with unbounded degree on a family already admitting fixed-degree proofs. For the occurrence construction see [Tovey](https://doi.org/10.1016/0166-218X(84)90081-7) and [Berman, Karpinski and Scott, §2.1](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3). At most three occurrences on exact triples would give a satisfying assignment by matching each clause to a distinct variable using Hall's condition.

I worked on both pinned parent arguments before this test. The independent review at the start of this note applies to the earlier integer result. No independent verdict on (16) is claimed. I checked shared program and public searches including semantic leads, the local academic graph, primary versions and current web results for the relevant proof systems, coefficient size, pebbling and restrictions. Program and paper vectors were available. Some local and DOI indexes fell back to lexical search. The S2AG CS slice was dated 2026-11-10, Crossref links 2026-07 and arXiv updates through 2026-12-25. Citation and reference checks used the preprint and publication records where available. The preprints for narrow proofs and pebbling size-degree tradeoffs gave 14 and 12 citing records respectively but no S2AG references. Their journal identifiers returned those same counts. The Potechin–Zhang preprint gave one citing record and 27 references, the proceedings DOI no seed. Both the Göös et al. preprint and JACM DOI returned 42 citing records and 67 references. The December hitting preprint had no resolved citation trail. Priority for the all-support quantitative result and any overlap with the cited communication are unresolved.

## Verification boundary

See [pyramid.md](pyramid.md), [window.md](window.md) and [panels.md](panels.md) for local proofs and replay. The finite checks include the corrected sign of an earlier cut example, overlapping lifted words, all signs on four twelve-bit panels and a failure on actual enforcer masks. [Cost.lean](Cost.lean) checks the packing discount, exponential rate, wide bound and the final inequality given the peak and evaluated identity. The printed dependencies of seventeen declarations across the three Lean files use only `propext`, `Classical.choice` and `Quot.sound` at trust zero with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The placement and averaging arguments, joint marginal estimates, witness construction and asymptotic application remain hand proofs.

```sh
file="$PWD/Cost.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

The next decision is independent review of (16). Check especially whether a crossing of two routes can identify different variables, whether conditioning on the half-sample uses only the stated raw coordinates, and whether extra switch readings escape (12)–(14). A separate successor would test whether an arbitrary bounded-occurrence width reduction with the same conditional randomness can preserve an unrestricted mass bound **without** a local variation hypothesis. The undiluted pyramid row is a control against inferring that hypothesis from low-degree vanishing alone. No assertion about the complexity of unrestricted search algorithms follows.
