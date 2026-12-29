# Accepted tags above a retained word

**Characterization.** For the [free-input policy](https://github.com/amcnamara/research-complexity/blob/111474074569d51c9e83045351e87a6282a00c4b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-disjoint/policy.md), a universal transformation with polynomially many **accepted** tags per word exists exactly under the following condition.

```math
\forall L\in\mathsf{NP}\quad
\exists f,g\in\#\mathsf P,\ \exists\,\text{polynomial }r\quad
\forall x\qquad
f(x)-g(x)=\chi_L(x),\qquad f(x)+g(x)\le r(\lvert x\rvert).
\qquad (1)
```

All bounds are worst case. Each side of the difference counts polynomial length strings passing a deterministic polynomial time test. Equivalently, use a disjoint union with a sign bit, with polynomially many passing strings **before cancellation**. Rejected strings have no weight. Use canonical padding so that numbers of strings equal numbers of intended witnesses. One fixed pair for Boolean circuit satisfiability suffices by polynomial time substitution. This also gives a uniform implementation from a clocked description of the old predicate, with polynomial costs for each fixed predicate and clock.

Dropping the last bound in (1) gives the ordinary $`\mathsf{NP}\subseteq\mathsf{SPP}`$ hypothesis. Indeed, [Fenner, Fortnow and Kurtz, Definitions 5.1–5.2 and Theorem 5.9](https://www.cse.sc.edu/~fenner/papers/gaps.pdf) allow the **difference** to be small in Gap-Few. Equation (1) implies $`\mathsf{NP}\subseteq\mathsf{Few}`$ by taking the parity of the single polynomially bounded count $f+g$. It follows from $`\mathsf{NP}=\mathsf{UP}`$ by using $g=0$. No equality between these conditions is assumed.

## Inputs and obligations

In the [matching model](https://github.com/amcnamara/research-complexity/blob/8e4761553620df2e007de65dbb42297246a7549f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-support-intersection/support.md) and its general circuit version, each of two explicit descriptions has maps $S,P$ and a Boolean label $L$. Require $P(0)=0$, $`S(0)\ne0`$ and $P(S(0))=0$. An answer is a nonzero vertex where exactly one of $P(S(v))=v$ and $S(P(v))=v$ holds. Intersect the two sets of labels attained by answers. A singleton forces its bit. The empty set and the full set are free.

A fixed polynomial time predicate on the description pair $x$ and a polynomially bounded word $w$ reports rejection or a sign $`s\in\{-1,1\}`$ and bit $b$. On a singleton there is at least one accepted word, and all report the forced bit. On free inputs the list may be empty or arbitrary. A transformed predicate on $`(x,w,\tau)`$ has polynomial tag length. It must

1. reject above every rejected word, retain one distinguished copy of each accepted word with its original sign and bit, and keep its bit on all copies,
2. have total weight one on singleton inputs,
3. have weight $s$ **above that individual word** on each free input, and
4. have polynomially many accepted tags above any one word, with a polynomial uniform in the input and word.

The description size includes the printed wiring. For example, with $R$ inputs, gates and output references in total, two names and four truth bits per binary gate and explicit output names cost $`O(R\log(R+1))`$ bits including headers. Verifying two endpoint records is polynomial in the full description. No representation of the entire list is given.

## Sufficiency with linear overhead in the accepted count

First check the old word. Above each accepted word form the predicates

```math
P=[b\text{ is common}],\qquad Q=[1-b\text{ is common}],\qquad
E=[\text{an earlier accepted word reports }b].
```

Here $P$ is a Boolean test, distinct from the predecessor map. Use a fixed length-lexicographic order and only the original predicate. Two endpoints or one earlier word suffice as certificates. Let $`A=P\land E`$ and $`B=P\land Q`$. All of $`P,A,B,A\land B,A\lor B`$ are NP tests by conjunction and disjoint choice of certificates. Apply (1) **to the compound predicates themselves**. If $M$ bounds each resulting signed list in accepted cardinality, add the following signed indicators to the distinguished copy.

```math
\begin{aligned}
s=+1 &\qquad -A+(A\land B),\\[0pt]
s=-1 &\qquad P+P-B-(A\lor B).
\end{aligned}
```

A tag gives the slot and one passing signed code for that test. Separate the two $P$ slots, reverse the code sign on negative slots, and forbid every unused encoding. This costs one extra code of polynomial length and a constant number of slot bits per copy. There are at most $1+2M$ or $1+4M$ accepted tags respectively, even when the codes cancel. Bounds on the tests at $(x,w,b)$ are polynomial in $`\lvert x\rvert`$ after composing with the old length bound.

In either row the correction equals $P(1-Q)(1-s-E)$ over the integers. On disjoint inputs $P=0$ and on doubly mixed inputs $Q=1$, leaving the old sign at every word. On a singleton the result is $1-E$. Exactly one accepted word is first, even for exponentially many old words. The procedure never has to find it. No global polynomial limit on accepted words is promised. For instance, append $n$ arbitrary bits to each endpoint-pair certificate on a singleton. All $`2^n`$ variants of a single certificate survive as distinguished copies. Conversely, exponentially many cancelling pairs above just one old word would satisfy the weight equations alone and violate the required bound.

There is a small optimality check for this **specific correction rule**. On the chain $(P,Q,E)=(0,0,0),(1,0,0),(1,1,0)$ the negative correction has values $(0,2,0)$. For any signed monotone Boolean test, twice the middle value minus the two extreme values is at most one. Summing gives a lower bound of four slots. With $E=1$ fixed the positive row has values $(0,-1,0)$, requiring two slots after reversing signs. This prices signed unit coefficients of monotone functions of the three flags on their full truth table. It gives no lower bound against a different rule or tests of the underlying instance.

[Counts.lean](Counts.lean) checks retention, the two length bounds, the weight and minimum-word identities, and the chain inequality. It takes the counts of the component predicates as hypotheses.

## Necessity from two printed words

Fix any NP language, and compile its clocked verifier at input $x$ to a Boolean circuit $U(z)$ by unrolling polynomially many steps, including all configuration bits. Write $`u=[\exists z:U(z)=1]`$. Use two identical matching graphs on $(z,t,j)$ with

```math
S(z,t,j)=(z,t,1),\qquad P(z,t,j)=(z,t,0).
```

The root is a valid source and every nonzero word is an answer. In particular every $z,t$ has a representative with $j=1$. Use the following two tests independently. The old words in a row both have positive sign.

| First label | Second label | Old bits | Intersection for $u=0$ | Intersection for $u=1$ | New total $T$ |
|---|---|---|---|---|---|
| $t$ | $`t\land U(z)`$ | $0,0$ | $`\{0\}`$ | $`\{0,1\}`$ | $1+u$ |
| $`t\land U(z)`$ | $1$ | $1,1$ | $`\varnothing`$ | $`\{1\}`$ | $2-u$ |

For either row one **fixed** old predicate recognizes the template syntactically. Specify exact matching circuits, input arities, a subcircuit with inputs only from $z$, and the displayed final mask. Allow any well-formed such subcircuit. A template has exactly two fixed accepted strings with canonical padding. Outside the template use all actual endpoint pairs with the same label, each positive. This fallback is polynomially checkable and meets both singleton requirements. The first row always has blue in common, and the second can only have red in common. No satisfiability test goes into recognition.

The table uses normalization on the singleton and preservation of just the **total** on the displayed free case. Either free case by itself suffices. With neither constraint the constant assignment of weight one to the first word and zero to the second would work on both templates, allowing a cancelling copy of the second. This identifies where the free rule enters these reductions. It does not characterize all transformations under a weaker policy.

Since there is no projection to a rejected word, all terms of $T$ are counted by guessing one of the two old words and one tag. With at most $p$ accepted copies per word, $T-1$ in the first row or $2-T$ in the second is $u$ with at most $2p+2$ signed codes. The printed instance has polynomial size in $`\lvert x\rvert`$, so this proves (1) on **all** inputs. This argument needs neither an enumeration of the accepted tags nor a graph for their signs.

### A single accepted word

On these templates a single positive word could just be left alone. Replace it with a single **negative** word, keeping the fallback. The total of the nondistinguished copies must now be $2(1-u)$ in the first test and $2u$ in the second. Thus the second test already suffices. For counts $f,g$ of the positive and negative nondistinguished copies with $`\gamma=f-g\in\{0,2\}`$,

```math
\binom f2+\binom{g+1}2-fg
=\frac{\gamma(\gamma-1)}2=\frac{\gamma}{2}.
```

Count strict increasing pairs of positives and weakly increasing pairs of negatives positively, and ordered pairs with first sign positive and second negative negatively. Testing a pair costs two verifications plus a comparison. At most $`(f+g)^2`$ accepted codes suffice. [Counts.lean](Counts.lean) checks the doubled integer identity. This proves the lower implication even with a single projected word on the test inputs. It makes no global uniqueness assumption about the fallback. A unique positive word on every singleton would make normalization trivial by retaining the whole old list unchanged.

## Enumeration changes the answer

Suppose one can generate a polynomial size covering set of candidate tags in polynomial time given the input and old word, or list all passing tags in polynomial total time. Deduplicate and check them over the two known words. Either row decides the arbitrary NP predicate deterministically in polynomial time. Hence this version is equivalent to $`\mathsf P=\mathsf{NP}`$. For the converse, evaluate $P,Q,E$ deterministically above each accepted word, keep the distinguished copy, and implement the required correction directly using at most two additional unit signs. Three slots including the old one suffice. A unique negative old word on a singleton needs both extras. Even a constant bound on passing tags **alone** gives no such enumeration argument.

Everything here concerns exact polynomially verifiable certificates. There is no graph routing, separator lower bound or assertion about finding an endpoint.
