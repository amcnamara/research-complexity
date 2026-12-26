# Near-quadratic exact triples with an unrestricted coefficient gap

**Conditional yes for [simulation](../../../../../../OBLIGATIONS.md).** Assume the routed slice and low-degree estimates of [the switched chain](../ge-unary-sparse-cost/result.md) at `ab31d097a0f201e4a3538f630ba4c8fdc12df86e`. Their separate review remains necessary. The chain alone gives an explicit unsatisfiable CNF on $`N=\Theta(n^2\log n)`$ inputs with exactly $`4N/3`$ distinct clauses, three distinct variables per clause and four occurrences per variable. On that same input,

```math
 2^{\Omega(n)}\le L_{\mathbb R}\le L_{\mathbb Z}\le O(n\log n\,2^n).
 \qquad (1)
```

There is a binary integer proof of degree at most 15, with $`O(n^2\log n)`$ terms and $`O(n^3\log n)`$ bits. The formula uses $`O(n^2\log^2 n)`$ indexed bits. Thus the two log masses are $`\Theta(\sqrt{N/\log N})`$, improving on the cubic input count in [the previous regular result](../ge-unary-regular-mass/result.md) at `0ae1ab01ce111df557488fa171a840027eccaefa`. The [independent review](../ge-check-sixteen/review.md) at `9be732e5f333c13f0c58b59e65ed0907d9ecb39b` covers the earlier construction. This transfer uses its observation criterion and the same local encodings. It has no additional proof blocks or claim about short proofs in other systems.

The minima charge the sum of absolute coefficients of one exact Nullstellensatz list over the reals or integers. A column fixes a violated input clause and any further input literals of either polarity, including arbitrary tests on wires and all helpers. Remove conflicts, collapse repeated literals and collect identical columns with any valid source. The equality to one must hold pointwise on **every** Boolean assignment. The lower bound imposes no degree, precision or support limit. There are no proof extensions or error terms.

## The new implication

The routed law before parity needs a bound on the sum of absolute marginal weights over arbitrary small sets. Signed cells can cancel in every character test. The individual sign bounds in the switched result therefore cannot simply be substituted for the absolute sums of the reviewed regular proof.

* [The slice lemma](across.md) transports a vector of wire probabilities between nearby slice weights with very small multiplicative loss. It uses a lazy transposition walk and Chebyshev interpolation to charge the entire vector of low harmonic components.
* [The joint calculation](variation.md) applies this to the same signed law as the switched result. It discards a tail in the **sum** of truncation indices, then interpolates the remaining joint vector independently in each activity count. This accounts for observations in adjacent links, repeated target names, the first odd count and the terminal discrepancy. Its equation (1) gives variation at most $`2\exp(2^{-25}s)`$ on any $`s\le2^{-240}n`$ bits.

Only the conditional estimate from the second item and the routed low violation prices are needed below. In particular the old high-degree completion on lifted pairs is unused.

## Raw comparison and width reduction

Use $n$ activity layers of $2n$ bits with sums $`C_i`$, and $`C_0=n+1`$ ones. The [fixed networks](../ge-unary-sparse-cost/slice.md) use $M$ wires, the least power of two at least $8n$. Pad the two port lists to $M$ with zeros. Use 512 Beneš networks in series on the left list, each of $`2\log_2 M-1`$ rows, with fresh outputs for every row. Each switch forbids all complete local assignments changing the sum of its two bits. Each final wire must equal the corresponding right port. Simplify constants, including repeated constants. Compare the left and right lists in the order of the following identity, where $`2C_i`$ uses two copies of each bit,

```math
 1=\sum_{i=1}^n 2^{i-1}(C_{i-1}+n-2C_i)+2^n(C_n-n).
 \qquad (2)
```

Give each raw violation the local input sum minus output sum, or final wire minus target, times the weight of its link. This realizes (2) since every inner wire cancels. Coefficients have magnitude at most $`2^{n+1}`$. Each raw interior switch uses ten violations, with at most ten after simplifying constants. Each wire touches at most two switches or one switch and one equality, and each activity at most one switch and two equalities. Thus the raw occurrence bound is 20. Every raw violation has width one through four. There are $`\Theta(n^2\log n)`$ variables and violations and the weighted mass is $`O(n\log n\,2^n)`$.

Use [the direct split](../ge-unary-three/split.md) and [the four-occurrence reduction](../ge-unary-three/four.md) at `d4337517778b933262517898188bfa71777b55a6`, also checked in [the construction review](../ge-check-twelve/review.md) at `b013d5cfb2037c12dfa4676bfb46210b08a179e0`. Here are the choices on this input. Order gate bits as inputs then outputs, and equality bits as final wire then target, omitting constants. Replace every raw bit by parity of a private pair, replacing each raw violation of width $r$ by all $`2^r`$ words of length $l=2r$ giving those parities. Keep each pair together. If $l=2$, append one fresh pad in both ways. Otherwise make the first and last pairs blocks and all intervening positions singleton blocks. With $a=l-2$ blocks, use fresh internal bits $`z_1,\ldots,z_{a-1}`$ per word, $`z_0=1,z_a=0`$. Forbid

```math
 z_{j-1}=1,\quad z_j=0,\quad
 \text{agreement with block }j.
 \qquad (3)
```

After removing constants these are triples. On any values of the helpers, partition the full word by the first zero among $`z_1,\ldots,z_a`$. Each resulting cube extends (3) with width at most $`2l-3\le13`$. For pads the two assignments partition the event. This proves the split upper identity even if there are many descents. Every parity coordinate has at most $`20\cdot16=320`$ occurrences and every split bit or pad has two.

## One test covering the new inputs

For sufficiently large $n$ take

```math
 D=\lfloor n/(64\cdot4097)\rfloor,\qquad q=\lfloor n/2^{243}\rfloor,
 \quad R=4(2+80\cdot21)=6728,\quad \eta=2^{-25}.
```

Work at $`q\ge1`$. These deliberately small cutoffs concern only the test. Given the entire raw assignment drawn with its signed weight, fill each parity pair by a uniform word of the right parity, independently. Select the first or last block disagreeing with each lifted word by a fresh fair direction per word. Select block one on full agreement. At selection $j$ set $`z_i=[i\lt j]`$. Fill pads independently and fairly. The unique descent is at the selection. Hence **any realized split violation forces the entire corresponding raw violation**.

Associate each parity bit with its raw name and each pad or split bit with every raw name of its word. The sets have size at most four. Each raw name belongs to at most $`2+80\cdot21`$ sets since a raw occurrence has at most 16 words with at most five helpers each. Disjoint sets give independent outputs conditional on the raw assignment. Every split bit has probability at least $`1/4`$ of either value. On a forward scan the first pair disagrees with probability at least one half, forcing all zeros. A backward scan at the last pair gives the same bound for all ones. This includes bits belonging to different words of the same switch.

A legal mask of width $`t\le q`$ uses at most $s=4t$ raw names, including its entire raw source because the split violation contains a helper. Conditional probability is at most one and is zero off that source. Each cell forcing the source costs at most $`2^{-249D+s/2}`$ by [the routed transfer, (9)](../ge-unary-sparse-cost/transfer.md), since $`4q\le\lfloor D/8\rfloor`$. Even counting all $`2^s`$ cells gives absolute price at most

```math
 \delta=2^{-249D+6q}\le2^{-248D}.
 \qquad (4)
```

Complete the signed law on the **split inputs** by retaining every Walsh sign moment through $q$ and zeroing higher ones. This is one law on all assignments by the character basis. It keeps (4). All the hypotheses of [the sign-layer calculation, (5)–(9)](../ge-unary-regular-mass/window.md) now hold. Indeed it uses variation through $`8q\le2^{-240}n`$, with $C=2$ and $`\eta`$ above. It averages a uniform half of a pool of signs before taking absolute values, and uses a disjoint subcollection of size at least the pool size divided by $R$. This allows **all** additional helper tests. For any assignment of $`t\gt q`$ tested positions its price in absolute value is at most

```math
 8(t+1)\rho^t,\qquad
 \rho=e^{4\eta}\frac{1+(1-1/(8R))^2}{2}\le e^{-1/(32R)} .
```

The average factor is at most $`1-1/(16R)`$, and $`4\eta\le1/(32R)`$. Since $`t+1\le64R\,e^{t/(64R)}`$, every such price is at most $`512R e^{-q/(64R)}`$. Thus for any exact real list, applying the law to the identity and using triangle inequality gives

```math
 L_{\mathbb R}\ge
 \frac{1}{\max\{2^{-248D},\ 512R e^{-q/(64R)}\}} .
 \qquad (5)
```

The exponential constant is very small. At sizes where (5) gives less than one, direct evaluation gives one.

## Adverse mask with the backward scan removed

The first row of the first link has many switches with two padding zeros as inputs. Use adjacent input pairs. Both raw outputs are always zero under the routing. In such a switch take the forbidden word with first pair $10$ and last pair $00$, decoding to $1,0$. It has two blocks and one split bit. Under a forward-only scan the first pair always disagrees, so the helper is zero. The last pair is uniformly $00$ or $11$.

Fix this helper to one and the last pair to $00$, an actual violation of (3). Also fix $2q$ corresponding helpers of other such switches to zero, available since the padding has length at least $6n-1$. The uncompleted price is zero. In the sign expansion by degree, the required wrong helper contributes $1-z$, the others $`(1+z)^{2q}`$, and the last pair after averaging contributes $`1+z^2`$. After truncation at $q$ the sum of retained coefficients telescopes, giving

```math
 2^{-2q-3}\left(\binom{2q}q+\binom{2q}{q-2}\right)
 \ge \frac{1}{8(2q+1)}.
 \qquad (6)
```

Use zero for a negative lower index. The law is still normalized, but this completion cannot give an exponentially small price. This tests the directional randomness on actual switched inputs, separately from the enforcer control in the reviewed proof. It does not give a short replacement proof.

## Exact occurrence and the same binary proof

Apply [the reviewed relay construction, (4)–(6)](../ge-unary-three/four.md) **after** the split. For each parity coordinate $x$ with $d$ occurrences make a leaf $`p_j`$ for each and relays $`r_0=x,r_1,\ldots,r_d`$. Use a directed triangle $`r_{j-1}\to p_j\to r_j\to r_{j-1}`$ per occurrence. Replace that occurrence with its leaf. Each implication $`u\to v`$ becomes $`\neg u\lor v\lor\neg t`$ with its own [Berman–Karpinski–Scott enforcer, §2.1](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3). Its other clauses are

```math
 \begin{array}{lll}
 t\lor a\lor\neg b & a\lor b\lor\neg c & b\lor c\lor\neg d'\\[0pt]
 b\lor c\lor d' & t\lor\neg a\lor d' & t\lor\neg a\lor\neg d'.
 \end{array}
```

At $t=0$ the last two force $a=0$, then $b=c=0$ and contradiction. The all-ones private setting works for every valid implication. Enforcer variables have at most four uses, each leaf has three, relays at most four, and split bits and pads two. For every missing occurrence of any current variable $x$, add $`x\lor a\lor b`$ with five private bits $a,b,c,d,e$ and six positive triples omitting one of $a,b$ and one of $c,d,e$ from the five. Each new name has degree four, and setting all five to one always works.

All clauses are distinct. Each copied split clause uses at least one occurrence leaf specific to it, and the other new clauses use private names distinguishing their gadgets. Every clause has three distinct variables, each variable appears four times, and costs are linear in the split input size since $`d\le320`$. The parity representatives alone give the matching variable lower count. Counting incidences gives $`4N/3`$ clauses.

Set all relay copies and leaves equal to their respective representatives and all enforcer and filler variables to one. Preserve split bits and original pads. Every final refined violation, with arbitrary additional literals anywhere, becomes zero or one split refinement. Thus (5) holds without loss on the final CNF. There is no second sign cutoff after this substitution. The adverse mask (6) can likewise be read on this consistent filling via the corresponding occurrence leaves.

For the upper list, equality must hold even when the copies disagree. Express $u(1-v)$ as the sum of at most 17 violation refinements of degree at most seven. Take the padded implication violation and each of the 16 assignments with $u=1,v=t=0$ fixing the remaining enforcer bits, each of which extends an enforcer violation. Around a triangle $`u\to v\to w\to u`$ use

```math
 u-v=u(1-v)-v(1-w)(1-u)-w(1-u)v.
```

This costs at most 51 units of degree at most eight. Telescope through the triangles to express a representative minus its occurrence leaf, reversing sign for complemented literals. Replace the factors of each lifted word one by one, recording at each step the difference times the remaining factors. For words of length at least four do this **before** the first-zero expansion on the leaf word. The correction degree is at most $7+8=15$. For padded pairs expand the pad first and correct the parity positions in each triple, at degree at most ten. The path length is bounded, so every original weighted term costs constantly many terms of the same coefficient magnitude. This proves the upper bounds in (1) on arbitrary assignments.

Each source or literal name takes $`O(\log n)`$ bits. Each coefficient needs $O(n)$ bits even after collection. The unmerged list has $`O(n^2\log n)`$ terms, can be written in polynomial time by the same local enumerations and uses $`O(n^3\log n)`$ bits. For formal twin literals, replace each barred variable successively by its complement and record its complement-equation multiple. There are fewer than $`2^{15}`$ such side terms per upper term, degree at most 15. Distinct variables in each consistent cube give multilinearity, so the remaining identity is formal by multilinear uniqueness. Boolean and complement side-equation multiples in any competing proof vanish pointwise. No such expansion at an unrestricted competing degree is charged.

## Evidence, attribution and remaining checks

[triples.py](triples.py) tests (6) through cutoff 80 and both direction rules. It passes a four-port, one-row test chain through the earlier regular constructor. The raw identity expands to one. All 90,704 clauses on 68,028 variables pass the projection check, and the weighted repair telescope is evaluated on four seeded assignments. The full 512-block wiring at $n=1,2$ gives 40,962 and 172,040 raw bits respectively, each instance with maximum raw occurrence 20. These finite checks do not instantiate the large cutoff. [Triples.lean](Triples.lean) checks the low-cell charge, exponential contraction and absorption of the linear factor. Together with the [slice](across.md) and [variation](variation.md) files the eleven printed results use only `propext`, `Classical.choice` and `Quot.sound`. General interpolation, the encoding and its composition remain hand proofs.

Run from this directory in the checkout at the publication. The scripts import the fixed wiring and regular constructor from the sibling ticket directories at the revisions above.

```sh
set -e
dir="$PWD"
for name in across variation triples
do
  python3 -B "$name.py"
done
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for name in Across Variation Triples
do
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$`dir/`$name.lean"
done
```

[Göös et al. v3, §2.5 question 3](https://arxiv.org/pdf/2205.02168v3#page=10) is the simulation benchmark. [Braulov, Filmus and Smal v1, Theorem 4.1](https://arxiv.org/pdf/2612.37676v1#page=13) already credit strictness of Signed versus Weighted Hitting to Cavalar, Göös, Riazanov, Sofronova and Sokolov. [Potechin and Zhang, ICALP 2024, Proposition 12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=6) give the total coefficient dual principle. Compare [Atserias, Lauria and Nordström v1, §3](https://arxiv.org/pdf/1409.2731v1#page=8) for three-clause splitting under a different size criterion. The proposed gain here combines near-quadratic inputs, exact regularity and a uniform real mass lower bound on one chain. No qualitative priority, claim of ordinary computational hardness or independent verification is asserted.

Shared program and paper searches, historical lexical search with stale vectors, academic reference and citing links, and public primary texts covered harmonic extension, random transpositions, bounded occurrence, signed hitting and coefficient size. S2AG CS dated 10 November 2026 with citing year from 2020 gave 29 citing records for Filmus and 12 for Filmus–Mossel, 42 for Göös et al., one for the Potechin–Zhang preprint and 134 for [Tovey](https://doi.org/10.1016/0166-218X(84)90081-7). Matching preprint and publication identifiers overlap. Some reference lists are empty. The ICALP DOI had separate OpenAlex links. Crossref links end in July 2026 and local arXiv metadata runs through 25 December, with no S2AG linkage for the December Hitting paper. Priority for the quantitative and harmonic comparisons remains open.

**Next decision.** Verify the switched inputs separately. For this transfer the critical checks are (1) of [across.md](across.md) and the global cutoff and independently shifted endpoint weights in [variation.md](variation.md). The earlier regular review supplies neither of those steps.
