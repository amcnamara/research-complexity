# Three common pairs force a quadratic cost on mixed inputs

An integral signed list that normalizes on **exactly three** genuine pairs can require many passing tags above a single pair, even when every net weight on free inputs is arbitrary. This note gives a sharp query tradeoff on a family where each pair has the same fixed local data when the other pairs are added. The lower bound does not constrain the number of passing tags on the three-pair inputs.

## Model and family

The input contains two circuit graphs with successor $S$, predecessor $P$, and Boolean answer labels. Both have $P(0)=0$, $`S(0)\ne0`$ and $P(S(0))=0$. An answer is a nonzero vertex satisfying exactly one of $P(S(v))=v$ and $S(P(v))=v$. Give a sink sign $+1$ and a source sign $-1$. The words are **all** ordered pairs of answers, one from each graph, of equal label. Their old sign is the product. A singleton intersection of the two answer-label sets forces its bit. Disjoint and doubly mixed inputs are free.

The verifier checks a word and tag deterministically, returning zero for rejection or a unit sign with that word's label. Only genuine words can pass. One distinguished tag retains the old sign above each word, even on free inputs. On required singleton inputs the total signed weight must be one. There is no other weight constraint. The charged multiplicity counts **all passing tags** above one word, including cancelling copies. Use fixed canonical encodings and polynomial tag length for the uniform version. The lower bound even permits an arbitrary finite set of candidate tags, any fixed description-dependent computation independent of the hidden bits, and arbitrary adaptive queries per candidate.

Start with $`N=2^n`$ addresses and a predicate $U$ on them. Let $A$ be its set of marked addresses. Fix the desired bit $b$ and port $`j_*\in\{0,1\}`$. Use blocks of two vertices with last bit $j$. In an active block $w$ set

```math
S(w,j)=(w,1),\qquad P(w,j)=(w,0).
```

In an inactive block both proposals flip $j$. A root block, indexed by all zeroes, is always active. All unused block names are inactive. Inactive blocks are two-cycles with no answers. Each active block gives a source at port zero and a sink at port one, with the root source excluded. The designated source conventions follow by substitution. Use a leading one for each of the following nonroot block names.

* On the left, activate block $1z$ exactly for $`z\in A`$. Label port $`j_*`$ of these blocks by $b$ and all other answers, including the root sink, by $1-b$.
* On the right, label the root sink by $b$. Activate block $`1z_1z_2z_3z_4`$ exactly for four strictly increasing marked addresses. Both ends of each such block bear $1-b$.

The root itself can be labelled zero. If equal graph widths are wanted, use canonical zero padding and inactivate all other names. The two graphs use a constant number of copies of $U$ plus $O(n+1)$ gates and references. For $R$ total inputs, gates and output references, charging two wire names, four truth bits per binary gate, output names and headers gives $`O(R\log(R+1))`$ printed bits. Charge each input wire to any explicitly permitted oracle gate as well.

| Marks $r$ | Common labels | Actual pairs of colour $b$ | Actual pairs of colour $1-b$ |
|---|---|---|---|
| $0$ | $`\varnothing`$ | $0$ | $0$ |
| $1,2,3$ | $`\{b\}`$ | $r$ | $0$ |
| $`r\ge4`$ | $`\{0,1\}`$ | $r$ | $`2(r+1)\binom{r}{4}`$ |

There is a fixed pair $`w_i`$ for each marked address $i$, consisting of its specified left port and the right root sink. Its sign is $`2j_*-1`$. Its endpoints, neighbours, edge directions and labels are identical whether it is alone, in a triple, or accompanied by any number of marks. Both signs and both singleton colours are available. There is no global flag for the fourth mark in this construction. Testing one proposed block uses at most four individual reads.

## Bound

In the query version the hidden data are the $N$ membership bits of $A$. Fix the sign and colour. Above $`w_i`$ give $`i\in A`$ for free and allow $`q\ge1`$ further bit reads, including all preprocessing that depends on the hidden row. If a shared preprocessing transcript costs $`q_0`$ and each tag costs $`q_1`$, one can replay it with $`q=q_0+q_1`$. Counting graph evaluations instead costs at most four raw reads per local test of a block. Reading a printed circuit is a different model.

Take $`N-1\ge8q`$. Put $`B=\lfloor(N-1)/(2q)\rfloor`$ and $D=(N-1)(N-2)$. Let $p$ be the **mean** number of passing tags above $`w_i`$, first taking a uniform row with $B+1$ marks, then a uniform mark $i$ of that row. These inputs are all doubly mixed. Equivalently take $i$ uniformly and choose $B$ other marks without replacement. Let $`\delta`$ be the fraction of triples on which the total is not one. Then

```math
\frac1{10}\ \le\ \delta+\frac{192 q^2 p}{D}.
\qquad (1)
```

In particular $`p q^2\ge D/1920`$ for an exact verifier, even if the only required totals are those on triples. Some genuinely mixed input incurs at least this mean cost. No cost hypothesis is made about the other colour. The proof below works for signed functions on the specified anchors alone, including ones that do not retain a distinguished tag.

## Why two additional addresses have to be read

For $`i\notin X`$, let $`f_i(X)`$ be the signed sum above $`w_i`$ on row $`X\cup\{i\}`$. Set $`F(A)=\sum_{i\in A} f_i(A\setminus\{i\})`$, so $`F(\varnothing)=0`$. This is just the chosen colour on mixed inputs. For a triple $T$ consider

```math
d(T)=F(T)-\sum_{J\subset T,\,\lvert J\rvert=2}F(J)
       +\sum_{i\in T} F(\{i\}).
```

On any five addresses, it is impossible for all ten triples to have both $F(T)=1$ and $d(T)=0$. Otherwise summing the ten equations gives ten as three times a sum of pair values minus six times a sum of singleton values. All these values are integers. Since a uniformly sampled triple of a uniform five-set is a uniform triple, at least a tenth of triples either err or have $`d(T)\ne0`$. This use of integrality is essential. Arbitrary rational weights would allow $1/3$ per marked address on exact triples.

Expand $d(T)$ as the sum over its three anchors $i$ of

```math
f_i(\{j,k\})-f_i(\{j\})-f_i(\{k\})+f_i(\varnothing),
\qquad \{j,k\}=T\setminus\{i\}.
```

This isolates a second difference at a **single** anchor. Express each deterministic tag computation as a sum over its accepting leaves of their individual unit signs times the indicators of their paths. Repeated probes can be suppressed. A leaf indicator is a conjunction of the observed bit values on at most $q$ other addresses. The input row is the only changing information.

A nonzero second difference requires an accepting leaf reached on one of those four inputs that queries **both** $j,k$. A leaf missing either address has zero difference, as does one reached on none of them. Call its positive and negative query sets $Z,Y$. It must satisfy $`Z\subseteq\{j,k\}\subseteq Z\cup Y`$. Thus $`a=\lvert Z\rvert\le2`$, and at most $`q^{2-a}`$ unordered pairs can be charged to that leaf. This argument includes all four possible answer patterns, in particular loss of copies that used to pass.

## Pay for those leaves on a mixed row

Choose a uniform $B$-subset of the $N-1$ other addresses. Any such leaf has probability at least

```math
\frac{1}{2(4q)^a}
```

of being reached. Indeed, for each of at most two specified positives the conditional inclusion probability is at least $`(B-1)/(N-1)\ge1/(4q)`$. This uses $`B\ge(N-1)/(2q)-1`$ and $`N-1\ge8q`$. Conditional on including them, each forbidden address has inclusion probability $`(B-a)/(N-1-a)\le B/(N-1)`$. A union bound over at most $q$ forbidden addresses loses at most one half. Even for adaptive verifications these fixed answers suffice to replay the leaf.

Consequently each leaf's charge is at most $`32q^2`$ times its probability. Sum over accepting leaves with tag identities retained, including both signs. Their probabilities sum to the expected **passing count**, since each tag reaches at most one accepting leaf. Write $`p_i`$ for that expectation at $i$. At most $`32q^2 p_i`$ pairs can have a nonzero second difference there. There is also a useful pointwise implication. For any fixed two other addresses, **all** leaves passing on the anchored triple together number at most $`32q^2p_i`$, by the same probability bound even if they miss one or both addresses.

Sum the pair bound over $i$ and divide by $`\binom N3`$. This bounds the fraction with $`d(T)\ne0`$ by $`192 q^2 p/D`$, proving (1). More generally, (1) holds after averaging over any distribution of fixed trees by linearity. No free-input signed values, uniform circuit assumptions or sampling by the verifier enter the argument.

[Five.lean](Five.lean) checks the five-address contradiction, the decomposition, the existence of a nonzero leaf difference and the need for both coordinates. [Weight.lean](Weight.lean) checks the arithmetic converting the three leaf cases and summing their costs. The slicing, probability bounds and double counting above are written proofs.

## Matching upper bound

Use blocks of at most $`\lfloor q/2\rfloor`$ consecutive addresses for $`q\ge2`$. For a marked $i$ consider just the portions of the blocks strictly before $i$, including any partial block. Let $e$ count those containing at least one mark. Above $`w_i`$ retain the original and add two positive copies if its sign is negative. Add one negative per nonempty earlier block and one positive per unordered pair of distinct nonempty earlier blocks. The tag names a slot and at most two block indices, with the latter tested in increasing order. Each nonempty-block test scans its prescribed part once. Rejection of an invalid projection is checked first, using an additional membership read if validity is not supplied. Above the other colour simply retain the original, checking the proposed endpoints. That colour is absent on all singleton inputs of this family.

If $`1\le r\le3`$ then $`e\le2`$. The net $`1-e+\binom e2`$ is one for the least mark and zero for all others. With $`K=\lceil N/\lfloor q/2\rfloor\rceil`$ the passing count is bounded everywhere by $`3+K+\binom K2`$. Thus for $`2\le q\le (N-1)/8`$ the optimal order is $`\Theta((N/q)^2)`$ for both the mixed mean defined above and the worst case over all inputs. This upper bound uses $`O(\log N)`$ tag bits and polynomial checking time in $q$ and $`\log N`$. Choosing $q$ exponential in the address length costs that much checking time. For $q=1$ no leaf can read both other coordinates, so even exact triples alone are impossible for $`N\ge5`$.

For comparison, one can price **only** singleton inputs with one through three genuine words. In any description order the actual words and use the same correction with one earlier **word** per negative tag and one ordered increasing pair of earlier words per positive tag. This has at most six passing tags per word on those inputs. The earlier words are guessed and checked separately, without scanning the word universe. Off promise its accepted cardinality can be exponential. The mixed slice in (1) explains why removing only the weight policy leaves an obstruction.
