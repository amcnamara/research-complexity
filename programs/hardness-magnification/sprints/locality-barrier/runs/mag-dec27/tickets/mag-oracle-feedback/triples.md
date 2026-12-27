# Matching the stable-window price with free control on fixed triples

**New control for the [supervisor's window estimate (1)](../../reports/2026-12-27-095444-windows.md#model-and-result) at `428ca324f68f4d44e68199ddfced89a57c578af2`.** The [half-batch comparison](batches.md) does not give fixed groups. Here the groups are fixed triples. In each triple the reader chooses a site using only the answers and completed windows, then reads the other two. **It can read the chosen site too if either of the other two bits is one.** No choice in the same window uses a different triple's readings from that window. This single extra rule allows the case of several changes in a triple to be resolved locally.

Use the [same exact task](reset.md), with $`s=n^2`$, $`B=\Theta(n^4\log n)`$, $L=N/B$, $`t=\lfloor s/32\rfloor`$ and $T=Lt$. As in [the causal model](causal.md), computation of the controls, replay and formation of the compact lists are free. Charge every answer, including for membership, advice and exact decision. For any integer $`1\le R\le n^{1/4}`$, use $h=R+2$ windows and a fixed family of $`\Omega(N)`$ disjoint triples. The candidate upper bound is

```math
 Q=O\!\left(\frac{T\log n}{\log(2h)}\right).
 \qquad (31)
```

This matches the window lower bound conditional on that hand proof. In particular $`R=\lceil n^{1/8}\rceil`$ gives a bounded ratio even with fixed triples. The comparison is a relaxation of the gate charge.

## Why the marks survive

After fixing formal answers, at the all-zero background in the current window mark the chosen site of every triple. For a fixed earlier history, changing $d$ bits in the window can spoil at most $d$ marks since each triple loses its mark only if one of its two other sites becomes one. Surviving marks have both these sites zero and remain unread regardless of subsequent inputs. At any complete word, toggle any subset of all surviving marks. By induction the earlier readings and hence all future choices are unchanged. The two sites used to determine survival are untouched in each such triple. The full observation remains unchanged, including if the free processor used an erroneous prediction on an inconsistent answer string. Ensure any invalid header or empty candidate set uses a fixed choice and follows the same reading rule. This gives the hypotheses with $C=1$. The first and last windows will have no triples, which is allowed by the global group count.

## Arrangement and replay

For a block use a catalog of log size at most $`H=6n^2\log n`$, as in [the index count](../mag-oracle-incidence/incidence.md#a-probability-bound-for-any-fixed-difference). Read the first $B/4$ positions in full and reserve the final at least $B/4$ positions for full reading at the end. In between use $R$ windows of $`w=3\lfloor B/(6R)\rfloor`$ consecutive positions each, in triples. Thus there are $`(1/6-o(1))N`$ groups overall. These positions refer to a permutation chosen in advance. For bounded $R$ the answers can give the whole index, still following any fixed choice in each triple. Take $R$ above a sufficiently large absolute constant below and set $`\ell=\log R`$.

Use the counters from [CHARGE's round proof](../mag-charge-rounds/upper.md#replay-counters) at `d63c99bdb3e4552b416356b2bfd91a5a9acaab00`. Here one reference suffices and the important exceptional triples have **two protected sites**, regardless of actual disagreements. The argument for this schedule follows.

Uniformly permute the positions. With probability tending to one every cell of words agreeing on the first quarter has diameter at most $`D=\lceil16H\rceil`$. For a more distant pair the miss probability is at most $`\exp(-D/4)`$, so sum over at most $`2^{2H}`$ pairs. For each word $x$ expose the leading quarter, then the middle in order. Stop its analysis if its initial cell fails the diameter test, using zero indicators after stopping. Take $y$ to be the first word in that initial cell. There are at most $D$ active positions where $x$ and $y$ differ.

Immediately before each middle position is exposed, take the uniform catalog cell agreeing with the true prefix so far. A remaining position is high if its disagreement probability with $y$ is at least $1/R$. For each position count its high steps. At a window start **protect** positions with at least $w$ high steps in completed middle windows. Freeze these choices until the next window. This is computed from the leading readings and the decoded prefix of completed windows by replay. The analysis uses individual steps within the current window only to estimate the probability, never to make the current decisions.

There are at most $DR$ high positions at each step. There can therefore be at most $`BDR/w=O(DR^2)`$ protected positions at a window start. We need two estimates on one permutation for every live word.

* **Few active sites without protection.** Low active steps number at most $H/\ell$ by the product of the true successive conditional fractions. Given an exposed prefix, the chance of a high active unprotected site next is bounded by $4/B$ times the number of such remaining sites, using the reserved tail. Each active site is high while unprotected for at most $2w$ steps since it had fewer than $w$ high steps at its last unprotected window start. Thus the sum of these conditional probabilities along any history is at most $`V=8wD/B=O(H/R)`$. By the exponential moment in [the proof of (28)](batches.md#one-reference-and-the-counters), the probability of at least $`k=\lceil16H/\ell\rceil`$ such hits is at most $`(eV/k)^k\le R^{-k/2}\le 2^{-8H}`$. Take $`A=k+\lceil H/\ell\rceil`$ as the total budget.
* **Few triples with at least two protected sites.** Just before a triple, protection is known and the next three sites are a uniform draw without replacement. The conditional probability of this event is at most $`O((DR^2/B)^2)=O(n^{-3})`$ since $`H/B=O(n^{-2})`$ and $`R\le n^{1/4}`$. For $`K=\lceil16H/\log n\rceil`$ the probability of at least $K$ events is at most $`\binom BK O(n^{-3})^K\le n^{-K/2}\le2^{-8H}`$ eventually. Indeed the product bound holds for each fixed set of steps by conditioning, and $`B/K=O(n^2\log n)`$.

Neither calculation conditioned on future success of the permutation. Sum over the true words and include the diameter failure to fix one schedule.

## The local rule

In a triple with at least two protected sites, choose the first position to hide and give its bit by one advice digit, in encounter order, padding the total record to $K$ bits. This does not reveal the marked raw position under fixed answers. The advice is already in the string and is constant during the toggling test.

Otherwise let $U$ be the unprotected positions of the triple. There are at least two. Pick one $`j\in U`$ to hide according to a policy. If either of the two read bits is one, read $j$ as allowed and recover the whole triple. If both are zero, decode the hidden bit as follows.

```math
 \widehat x_j=
 \begin{cases}
 y_j & \text{if }\sum_{i\in U}y_i\le1,\\[0pt]
 0 & \text{otherwise}.
 \end{cases}
 \qquad (32)
```

If the input agrees with the reference on $U$, **every choice works**. In the second case of (32), at least two ones on $U$ would force the extra reading. For arbitrary data at most one choice fails. With at least two actual ones the third reading always occurs. With exactly one actual one, failure is possible only if that site is hidden. With no ones, at most one site in $U$ has a predicted one by (32). This is where a group of three and permission for the extra reading matter.

Let a random policy independently order the three sites at every triple and choose the first in $U$. For fixed $x$, test it on the true prefix histories, which determine all protections. At most $A$ triples have any unprotected disagreement. On each one the success probability is at least $1/2$, with independent policy entries. Thus $`\lceil (H+1)2^A\rceil`$ independent policies give some menu covering all catalog words, by the union bound $`2^H\exp(-H-1)\lt1`$. Its index length is $O(H/\ell)$. The reader knows the index and the exceptional record before any readings. Under the correct advice each completed window decodes fully by (32) and the record, so its replay uses exactly the true prefix. This proves the induction and the choice of one name per word.

## Prices and the scope of the transfer

Issue the name, $K$ bits and an absence flag in parallel on the block. All are arbitrary functions of that block, with zeros or fixed defaults on absence. The block code has width $`\lceil H\rceil+2`$ and the exact decision uses [the same projection tree](causal.md#a-matching-causal-relaxation-on-all-live-words). The result has $O(LH)=o(N)$ total list width, $`O(L(H/\ell+K))+O(LH/n)`$ answers for large $R$, arity $O(B)$, $O(QB)$ pins and $`O(n/\log n)`$ query nesting. These prove (31). A canonical successful permutation and menu can be selected inside one arbitrary language with the usual mode, block and digit headers. The input order is fixed before the data. The nonuniform ordinary cost of reference selection, counters, policies and decoding is unrestricted in this example.

For (31) the only raw access inside a triple beyond the first two bits is the conditional third reading. A circuit implementing each such conditional read by a literal mask on many distinct raw wires faces [the physical price (29)](private.md). This example imposes the supervisor's group and stability conditions but does not meet the $`2N+o(N)`$ ordinary budget by any argument here. In particular the polynomial-row version of [the scrambled graph](batches.md#a-polynomial-row-count-in-the-physical-graph) remains a test of wiring, not an implementation of this protocol.
