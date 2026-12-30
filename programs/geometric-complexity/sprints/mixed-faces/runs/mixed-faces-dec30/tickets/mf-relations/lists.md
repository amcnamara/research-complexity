# How many slots must contribute outside the original supports?

**INTERSECT · support repair theorem.** [Model](relations.md) at `c291f0ada24169b6576a95f2fcfc0abb88b35727` · [Fixed masks](addresses.md) at `63ea0322648af15797e4bb81e81ddce5a092ce99`. This result allows every value **inside** the masks to be chosen after the addresses have been assigned, including setting entries to zero. It counts how many slots must contribute **outside** them.

## Statement

Let $`p=m`$, $`D_0=m^2`$ (the mixed dimension), $`n=2^m`$ and $`b=\mathrm{poly}(m)`$. At each label $j$ prescribe a mask $`P_j(u,v)\subseteq[b]`$ on every pair of abstract addresses from two sets of size $n$. Suppose

```math
                        |P_j(u,v)|\le D_0/16.                          \qquad (12)
```

Independently per label and bank, assign the $m$-bit words by uniform random permutations. Write $`x=\pi_j(u),y=\sigma_j(v)`$. Count an **outside** entry when the final slot is positive at that word pair, belongs to the available set of the test, and is not in $`P_j(u,v)`$. We count only one-selector columns. A slot can contribute both inside and outside, even at the same test.

Except on a fraction $`2^{-\Omega(pm2^m)}`$ of assignments, the following hold simultaneously for every final table satisfying [the numerical relation test (2)](relations.md).

* At least $`\Omega(pm^{3/2})`$ distinct slots have an outside entry in some test.
* If $`b\le Cpm^{3/2}`$ with fixed $`C\ge1`$, there is a single test with $`\Omega_C(pm4^m)`$ outside entries. Even the sum of the pointwise ranks of the outside contributions, modulo all the nominal directions at the word, is this large for a decoder padded by zero on unavailable slots.

The final table may be chosen **after** the assignment. No independence of its values or positions is assumed. The masks are a benchmark for counting, not a promise that the entries there must remain positive. Permuting slot indices after the assignment is allowed by reindexing the final table. Only the assignment of words to addresses is sampled. The proof works even if each label gets its own decoder within a test.

## A short list of spaces misses most words

Call a label good if the following property holds for **every** selection of $b$ real vectors $`v_i\in\mathbb R^{D_0}`$, every fixed side and word in (3), and every list $`H_1,\ldots,H_s`$ of subspaces with

```math
                 s=\lfloor 2^{m/16}\rfloor,\qquad \dim H_l\le D_0/16.
```

Fewer than $`n^2/8`$ address pairs satisfy

```math
 A_j(\pi_j(u),\sigma_j(v))\in W_{uv}+H_l
 \quad\text{for some }l,\qquad
 W_{uv}=\mathrm{span}\{v_i:i\in P_j(u,v)\}.                           \qquad (13)
```

For fixed data at fixed addresses, a fresh independent uniform word pair satisfies (13) with probability at most

```math
       s\,2^{1-m/2+(D_0/8)/(2m)}\le 2^{1-3m/8}.                        \qquad (14)
```

Indeed apply [the small space estimate](../mf-intersect/sampling.md) in dimension at most $`D_0/8`$. Along any fixed matching of $`r=n/64`$ address pairs, reveal the assigned word pairs in order. Fresh words on each side are uniform among the unused ones, independently across sides. The conditional probability per edge is at most four times (14), hence at most $`2^{-m/4}`$ for large $m$.

We can union bound over data even when fitted to the assignment. Record the membership tests for **all** address pairs, all word pairs and all list indices by ranks before and after appending the required column. Use sums of squares of minors for each rank threshold as in [the address count](addresses.md). Generators of the list and the vectors use at most $`bD_0+s D_0^2`$ real parameters, with at most $`2n^4s(D_0+1)`$ polynomials per prescribed side and word, each of degree at most $`2D_0`$. The [zero-pattern count](relations.md) gives binary logarithm $`O((bD_0+sD_0^2)(m+\log(b+2)))=o(mr)`$ for the number of patterns, also including the $`2n`$ tests. Thus even the probability that **some** fitted data succeed on the entire fixed matching is at most $`2^{-mr/4+o(mr)}`$.

Now choose a uniform ordered matching of that length independently of the assignments. If the label fails goodness, fix witnessing data for that assignment. Even after deleting the endpoints of earlier choices, at most $`2rn`$ successful pairs were lost. Therefore each next matching edge has conditional success probability at least $`1/16`$. All succeed with probability at least $`16^{-r}`$. Comparing to the upper bound, averaged over the independently chosen matching, proves a label failure probability $`2^{-\Omega(mn)}`$. This argument avoids enumerating matchings. Independence across labels and a union bound over label subsets show that at least half the labels are good outside an exceptional fraction $`2^{-\Omega(pmn)}`$.

## Recoveries require many new directions

Fix any good label and a test with a recovery. Pad the decoder by zeros outside the available list. At each word choose a basis of the contributing outside vectors modulo $`W_{uv}`$ from among these vectors. For uniform address pairs let $`c_i`$ be the selection frequency of slot $i$, and write

```math
             T=\sum_i\sqrt{c_i},\qquad R=\sum_i c_i .
```

Here $R$ is the average rank outside the nominal space. We claim for all sufficiently large $m$,

```math
       T\gt m^{3/2}/256,\qquad       T\le C m^{3/2}\ \Longrightarrow                  R\gt m/(2\cdot256^3 C^2).                            \qquad (15)
```

Otherwise sample each slot of positive frequency independently at rate $`\exp(-u_i)`$ with $`u_i=t/\sqrt{mc_i}`$. Use $`t=1`$ if the first bound fails and $`t=1/(256C)`$ if the second fails. In either case the expected sum of $`u_i`$ over the chosen basis of a uniform word is $`t T/\sqrt m\le m/256`$. The expected sample size is at most $`D_0/256`$. For the first case use $`e^{-u}\le1/u`$ and for the second use $`e^{-u}\le2/u^2`$.

For at least three quarters of words the chance of sampling their entire basis is at least $`e^{-m/64}`$ by Markov's inequality on its sum of $`u_i`$. A sample of size $L$ exceeds $`D_0/16`$ with probability at most

```math
              2^{-D_0/16}\mathbb E 2^L
                   \le \exp(D_0/256-(\ln2)D_0/16)
                   \le e^{-D_0/32}.
```

Take the span of each sample, substituting the zero space for any oversized sample. Thus for these words, the chance of covering the reading modulo the nominal space is at least $`e^{-m/64}/2`$ for large $m$. With $s$ independent samples the expected fraction covered is at least

```math
            \frac34\left(1-\exp(-s e^{-m/64}/2)\right)\gt 1/8
```

for large $m$. Some list violates goodness. This proves (15) even though the specific basis used in each word can vary.

## Charging once across all labels

In the final table let $`h_{ij}`$ be the average of the two support projection densities of the **outside** positive positions on label $j$ before testing. Then $`\sqrt{c_i}\le h_{ij}`$ for available slots by the rectangle of projections, and other frequencies vanish. If $`s_i=\sum_j h_{ij}`$, the probability of availability in a fresh test is at most $`e^{-s_i}`$. Indeed one must avoid all outside hits and possibly additional inside hits. For a slot with no outside entry in any test its contribution to the available sum is identically zero. Therefore if $k$ slots ever contribute outside, the expected available sum of $`h_{ij}`$ over labels and slots is at most $`k/e`$. Every test requires more than $`pm^{3/2}/512`$ by the first half of (15). This proves the first assertion.

At the indicated width some test has available sum at most $`Cpm^{3/2}/e`$. At least $`(1/2-1/e)p`$ good labels have $`T\le C m^{3/2}`$ there. The second half of (15) proves the rank sum assertion and hence the entry count. The test can depend on the final table. The initial goodness event did not.

## In the parent construction

Take the grouped [rank example](../mf-intersect/rank.md) without exceptional labels and use its doubled boxes at `4e552f9a5d5b21cef1b8d9a4a370cd471b6cae7a`. For each one-selector address pair make the nominal mask the auxiliary lower slots positive at that pair. Include space for all active literal and weight slots of its label regardless of their bit values. Only $`O(m)`$ such slots are needed there. The private codes occupy $`O(m\lfloor\sqrt m\rfloor)`$ positive slots per word, and the shared tables occupy $`O(m)`$. Thus (12) holds for sufficiently large $m$. Include empty nominal supports for other rows, in particular for upper box slacks and mixed box slacks which in the given construction are never available. A change that makes one of those useful counts as an outside contribution. The theorem does not prohibit such a change.

Permuting both arguments independently per label in the auxiliary code and table construction preserves its rank proof for the same reason as in [the one-bank permutation](addresses.md). Retain the actual bit literals in the price base. Choosing generic auxiliary values restores the stronger parent rank tests as well. Thus at these supports one may spend arbitrarily many changes **within the nominal positions** and still need order $`pm^{3/2}`$ slots contributing outside. This strengthens the failure under fixed positive supports. It is a lower bound relative to such masks. A designer choosing its own structurally aligned masks after learning the word names is not excluded.
