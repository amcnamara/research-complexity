# Scope, print clock and adverse tests

## The full pair

Write $`C_0`$ for a supplied Boolean circuit and $`N`$ for the explicit bit length of the entire pair $`(x,C_0)`$, including its wiring. Use the [canonical pair](https://arxiv.org/pdf/1601.01487v2#page=26) for the fixed padded ordinary End-of-Line relation $`\mathcal R`$,

```math
A_i=\{(x,C_0):\ \forall y,\ \mathcal R(x,y)\Rightarrow C_0(y)=i\},\qquad i\in\{0,1\}.
```

Use [the prior normalization](../bit-canonical-padding/canonical.md#interface-and-clocks) at `30a50e324c906eee8ae9973c49c3a146d8511704` including its conventions for invalid inputs. Its premises are the [agreement comparison](../bit-source-scope/agreement.md#removing-the-supplied-circuit) and [local width bound](../bit-source-scope/width.md) at `db5f2cc389279104ec5205f2c1bf7623072461b6`. In particular the weak source and both failure types of the ordinary relation are normalized before localizing. The supplied readout is included in the reduction. Every legal label is represented and every genuine endpoint label is legal, including in the mixed case. This is an inherited candidate comparison.

Fix $`0\lt\epsilon\lt1`$ and an integer $`d\gt1/\epsilon`$. Let $n$ be the smallest power of two at least $`\max\{c(N+1),n_0\}`$, for the fixed normalization constant $c$ and one sufficiently large fixed cutoff $`n_0`$. Pad with zero functions as in that comparison and charge the whole core. Rounding retains the linear dimension and the $`O((N+1)^4)`$ construction clock. Use $`m=n^d,\ k=m-n,\ s=n`$. This takes a subsequence of the earlier schedule. An eventual guarantee on the entire earlier schedule suffices.

The locality-three source satisfies $`P(0)=P(S(0))=0`$ and $`S(0)\ne0`$. An edge from $u$ to $v$ requires $S(u)=v$ and $P(v)=u$. Isolated vertices and loops are excluded from genuine endpoints. Use independent blocks with the core first. Every background here has only its zero loop. Thus a product edge is exactly a core edge extended with zero suffix on both ends. This preserves the distinguished source and every component's genuine endpoint labels. The explicit input names and tables can be recovered separately by block and by map.

## One clock and every wire

Suppose one deterministic bit computation with an all-input time bound $`T(l)\le K_0(l+2)^{b_0}`$, for fixed $`K_0,b_0\ge1`$, has error fraction at most $`2^{-\gamma m-m^\epsilon}`$ on [all distinct promised prints](count.md#domain-and-positive-implication) eventually. Require the positive certificate condition there at every normalized side core for fixed integers $`w\ge1,\ a\ge0`$. Choose these constants **before** the list. At a given dimension the error set and all its terms can depend on the list. The list depends on none of their descriptions. A certificate at a core must hold throughout its agreeing part of the full slice.

Take $`B,L,t,Q,D,J`$ from [the inner list](sample.md#parameters-and-enumeration) and [the outer choices](whole.md#outer-choices), using $`h=\lfloor b/3\rfloor`$, $`b=\log_2 n`$, $`\ell=bd`$, $`e=\ell+3`$, and $C$ as the outer independence order. The full list length and print length are

```math
J_{\star} = 2^{eC}J,\qquad
N_m=m+1+2m(2+3(\ell+1)+8).
```

The header is $`1^m0`$. Both maps have $m$ rows, two arity bits, three ordered one-based fields including zero padding, and eight lexicographic truth slots including padding. Widen core names and print background names in absolute coordinates. Even semantically irrelevant fields are charged. All $`J_{\star} N_m`$ bits are included.

Use polynomial bases chosen by trying monic polynomials in coefficient order, with trial divisors as in [the inner cost](sample.md#uniform-generation-cost). The two auxiliary fields for the outer coefficients and names cost $`O(2^{3e/2}e^2)`$ together. For each outer polynomial evaluate at the successive slot labels by Horner's rule, at cost $`O(mCe^2)`$ per product even if recomputed. To test whether an output coordinate lies in $H$, check $m$ and the three zero-index names separately. Otherwise recover the first two blocks $v,xv$. For $`v\ne0`$ divide to obtain $x$ by ordinary field arithmetic, then recompute the candidate labels and compare. Binary powering for inversion takes $`O(h^3)`$ bit operations. The number of blocks per name is bounded at fixed $d$. The cost of forming names, anchor tests, the translated truth vector, counters and sequential copying fits the following all-input bound.

```math
O_d\left((N+1)^4+2^{3e/2}e^2+Q^{3/2}t^2+J_{\star}\big(Dt^2+m(Ce^2+e^3)+N_m+T(N_m)\big)\right).
```

The enumeration of degree-$`t`$ polynomials for inner seeds can be the outermost loop, so its trial divisions are paid just once. The cutoffs, logarithms rounded on integer powers and field choices require no length-dependent advice. Here $`C=O_{a,w,d}(1)`$, $`t=O_{a,w}(\log m)`$, $`2^e=8m`$, $`J\le Q^2/t`$ and $`Q=O_w(m^{1+a(1+2^w\log_2 w)}\log m)`$. All costs are polynomial in $N+1$ with potentially very large fixed exponents. A single threshold is an existence parameter when the onset of the hypotheses is unspecified.

At each side core at most $`J_{\star}/4`$ products are bad by [the term bound](whole.md#hits-for-the-term) summed over $M$ terms. The same backgrounds work for every explicit core at that split, although the good indices may depend on the core. The strict majority therefore gives the promised bit on both sides and the same clock bounds mixed inputs. Conversely an exact canonical separator gives an exact local separator by [the reverse comparison](../bit-canonical-padding/canonical.md#quantifiers-and-converse), so that all error fibres are empty. This is a conditional equivalence under those comparisons. It does not supply a typical-case computation.

## Which name incidences are covered

For a single test allow any Boolean function of up to $w$ affine forms over the binary field. These may combine name bits across all rows with arbitrary truth slots. A term can use arbitrarily many such tests in conjunction. For instance equality of whole names is a conjunction of width-one bit parity tests. A disjunction of $c$ equalities is a conjunction of width-$`c`$ predicates on disagreement parities by [distributing over the bit tests](pools.md#incidence-examples-and-a-boundary). Thus every row having the same unordered triple as the first row is expressible at width three, with no growing envelope. The [parent list](../bit-canonical-padding/list.md#generating-distinct-products) has only such rows. The [period argument](sample.md#distinctness-and-the-old-incidence-test) excludes that test on **every** new seed.

There is a shorter variant for bounded raw incidence. Use the [fixed pools](pools.md#freezing-touched-records-instead) and only the inner list. In a predicate allow $w$ forms whose combined name support touches at most $q$ fields with at most $r$ low positions per field, with $q$ fixed. Truth parts remain unrestricted. Split directly on the inner cube using the first disagreement with a failed tuple as in [step 6](whole.md#which-tests-to-expose), without outer choices. On early acceptance pin all at most $qL$ touched rows, plus the anchors and certificate records. Retain the path truth equations after substitution. Each further predicate can be imitated separately by the projection lemma, keeping touched names fixed and using the completion's truth vector. The completion therefore satisfies every predicate. The [same count](count.md#counting-with-a-unique-loop) works with only truth pivots and $qL$ extra pins. It excludes targeted early acceptance, and the depth bound gives at most $`1/(8M)`$ per term. For fixed raw width even the smaller polylogarithmic pools there suffice. A whole-name parity can be constant in a fixed pool, which motivates the outer choices.

## Adverse conditions

Take one normalized side core at each of arbitrarily large selected dimensions, for example using a constant readout on an increasing sequence of explicitly described inputs. Include as errors only products at that core with a background on the stated slice satisfying the specified adverse condition. Other fibres are empty at this split, since the core is recovered from the print. Each example below uses a single term, no record pins and the implication throughout the slice for the enlarged syntax.

* For the fixed pools require in every row a zero leading bit and the constant parity of the first name exhibited in [the projection construction](pools.md#incidence-examples-and-a-boundary). This catches the entire shorter list. It is an allowed width-one conjunction for the new field construction.
* For the field pools require that the first name in **every** row belong to the union of the first-position pools. Equivalently impose the inequality to every omitted name as a separate conjunct in each row. This would be allowed if an arbitrary negated whole-name equality were an atomic test, or if membership in an arbitrary set of names were a single test. It catches the entire new list. One whole-name inequality uses a disjunction of potentially growing width. There is no such primitive in the hypothesis.

In either example the first field has at most $m/2$ choices for large $m$, by a nonzero low-bit parity in the first case and $`1+2^h(2^h-1)`$ choices in the second. Disregarding all other constraints except legitimate ternary rows with initial bit zero gives at most $`128(m/2)(k-1)(k-2)`$ choices per row. Relative to $`F_k`$ this is at most $`m/(2k)`$. The [two-sided promised count](count.md#domain-and-positive-implication) bounds the error fraction by

```math
2^{-\gamma m-H_m(n,0)-2k+O(n+\log m)}\ \le\ 2^{-\gamma m-m^\epsilon}
```

eventually. These are examples of sets of discarded prints. They only disprove robustness of the indicated lists to the respective enlargement. They give no general obstruction to another printer and no lower bound on a uniform computation.
