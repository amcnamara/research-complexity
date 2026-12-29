# An oracle with small differences and many accepted terms

**Claim.** There exists an ordinary membership oracle $O$ such that

```math
\mathsf{NP}^{O}\subseteq\mathsf{SPP}^{O},
\qquad
L^{O}\in\mathsf{NP}^{O}\setminus\mathsf{Few}^{O}
```

for one unary language $`L^{O}`$. In fact the negative conclusion holds even for deterministic polynomial time with direct oracle access and adaptive calls returning **complete** polynomially bounded lists of witnesses, as defined below. In the same oracle, any exact difference of two $`\#\mathsf P^{O}`$ counts for $`L^{O}`$ has sum greater than $`2^{\lfloor n/7\rfloor}`$ at infinitely many unary lengths $n$.

Thus [condition (1)](counts.md) does not follow from ordinary SPP containment by a proof that relativizes in this model. The unrelativized implication is left open. The construction is structural and uses no assumption about actual separation of classes.

## A recursive rule on lengths

Queries are written out, one bit per step. An unrelativized observer in this proof can choose a finite oracle prefix by arbitrary finite reasoning. A machine with access to $O$ can only ask individual membership questions.

* Raw addresses are $0z$. Set $`1^n\in L^O`$ exactly if some $`z\in\{0,1\}^n`$ has $O(0z)=1$. All nonunary inputs are outside the language.
* A coding block consists of addresses $1cj$ with $`\lvert c\rvert=\lvert j\rvert=d\ge 1`$ for one fixed $c$. Decode $c$ as a self-delimiting description of a nondeterministic oracle machine, input and unary clock of at most $d$ steps. For example, prefix each of three fields with its length in unary and a delimiter. Reject ill-formed codes. Write $`b_c`$ for the acceptance bit within that clock, zero for an invalid code.
* Require exactly $`m+b_c`$ ones in the block, where $`m=2^{d-1}`$. Fix all remaining kinds of addresses to zero.

The rule is acyclic. Every answer used to define $`b_c`$ has address length at most $d$, strictly below $2d+1$. Any prefix through whole lengths satisfying these rules extends by choosing new raw bits and filling blocks in increasing length. No budget for computing $`b_c`$ is imposed on the construction.

For a fixed NP oracle machine and polynomial clock, $c$ can be printed in deterministic polynomial time. Count all indices $j$ with $O(1cj)=1$ and subtract the count with first bit zero, namely $m$, **regardless of membership** for that second count. This proves SPP containment for every completed oracle obeying the rule. The raw unary language has its direct witness $z$. The coding argument explains why exact cancellation is available even though the number of terms is large.

## An adverse finite test

Enumerate clocked triples of a deterministic consumer, a deterministic list verifier and a polynomial cardinality bound. Both programs may read oracle bits adaptively. A list query $y$ returns all canonically encoded words accepted on $y$, in fixed order. The word length and verification time are bounded by specified polynomials in the query length. The cardinality bound must hold on **every** query string, including strings unseen on the actual run. A deterministic annotation can be included in a word by checking it for equality with the verifier's output. A single list query suffices for a polynomially bounded counting function followed by deterministic polynomial time postprocessing, hence for Few. It also suffices for (1), by counting both signs and taking parity. The adaptive version includes polynomial time with access to languages accepted with polynomially many accepting paths. One can request the list of accepting paths and test nonemptiness.

At an input $`1^n`$ take positive polynomial upper bounds

* $h$ for the number of list calls, and $p$ for the maximum permitted list size at any permitted query length,
* $T$ for the number of direct oracle reads by the consumer, and separately for the reads on **one** candidate word,
* $H$ for all direct oracle address lengths, including every verification at every permitted list query length, with $`H\ge n+1`$.

Take $H$ from syntactic clocks and bounds, independent of answers. Include the cost of writing list queries and processing replies in the consumer's polynomial clock. Finite clocks can be enforced on malformed candidates. An excessive list at any permitted length suffices as failure. Given a prior frozen prefix, take $n$ larger than it and complete legally through length $n$. For this stage only the raw row at length $n+1$ will vary. Fix all other fresh raw entries through $H$ to zero.

Suppose the candidate has its stated bound on all the lists at permitted lengths and answers correctly on $`1^n`$ for **every** legal choice under consideration. Otherwise freeze a failing extension through $H$. We show the supposition is impossible. Put

```math
N=2^n,\quad k=hp+1,\quad s=(1+hp)T,\qquad
M=2^{\lceil n/2\rceil-1}.
```

Choose $n$ large enough that $`k\le N`$, $`M\le N-1`$ and $`(k+1)^2s\lt M`$. These inequalities hold eventually for polynomial bounds. Every new block has $`2d+1\gt n`$, so its half size $m$ is at least $M$.

## Coupled orders and a reversible count

A sample is a permutation of the $N$ raw indices and a separate permutation of the $`2^d`$ addresses of **every** new coding block through $H$. Use the first $k$ raw indices $`u_1,\ldots,u_k`$ as marks. For a single sample construct these legal prefixes, called worlds.

* In world $0$ the active raw row is empty.
* In world $i$, for $`1\le i\le k`$, the only positive raw entry in that row is $`u_i`$.
* In the full world the positive raw entries there are all $k$ marks.

For each world in turn, fill each new block with ones at its first $`m+b_c`$ positions in the shared order. Compute each $`b_c`$ anew from the shorter answers of **that world**. Thus only the address at rank $m+1$, called the pivot, can differ in a given block across worlds. Even if many higher blocks depend on shorter codes, each can differ only at its own pivot.

In each of worlds $`0,1,\ldots,k`$, record the direct reads of the consumer plus all verification reads on **accepted** words in every reply on its run, using a fixed ordering of the calls and words. Include the whole accepting computation on each word. The record has at most $s$ entries. It is a function of this world's membership bits alone. There is no charge for rejected words and no attempt to inspect their traces. Ignore unused record positions.

We need a sample with no hits of these two kinds.

1. A recorded address is a fresh block pivot.
2. A recorded address is raw mark $`u_j`$ in the active row, with $`j\ne i`$ for the recording world $i$. For world $0$ every mark is forbidden.

There are at most $`(k+1)^2s`$ event indices, given by a recording world, record position, and either the pivot test or one of $k$ mark tests. A record may be adaptive and may have been selected because a word passed. The following count handles both dependencies.

**For a fixed event that hits**, change the sample in any of $M$ ways while preserving the entire recording world.

* For a pivot hit in block $c$, exchange rank $m+1$ with any of the first $M$ ranks on its side of the boundary at $`m+b_c`$. When $`b_c=0`$ that side comprises the $m$ excluded ranks. When $`b_c=1`$ it comprises the $m+1$ included ranks. The pivot rank itself is allowed. The membership set does not change. Induction on greater lengths shows that every other membership set in this world stays fixed too.
* For a hit of mark $j$, exchange raw position $j$ with any of the first $M$ positions after excluding position $i$ if $`i\ne0`$. In the empty world exclude nothing. This keeps the active row and hence all coding blocks of the recording world fixed.

The changed sample and the event index determine the old sample **and** the chosen move. Recompute the unchanged world's record to read the original hit address at the indexed position. Locate that address in the changed permutation. Its current rank is exactly the exchange partner, including for the identity swap. The eligible ranks are unchanged, so the move number is known. Swap back with the prescribed pivot rank or position $j$. Only the one recording world must survive each change. Conditioning on answers in several worlds at once would not justify this argument.

If every sample had a hit, select its first hitting event and encode the sample and one of $M$ moves as the changed sample and that event index. This injects a nonempty finite set times $M$ choices into itself times fewer than $M$ choices, which is impossible. Fix a sample avoiding all hits. [Oracle.lean](Oracle.lean) proves the abstract count as `escape`.

## First changed reply and a common table

For each $`i=1,\ldots,k`$ the consumer gives different decisions in worlds $0$ and $i$. Before the first differing answer, both runs have the same state, so the differing question occurs on both runs. It cannot be a direct membership read. The empty record misses every pivot and every mark, the only possible discrepancies. Therefore it is a list query $y$ at some list call number $`a_i`$ on the **empty** run.

Every word accepted there in world $0$ still passes in world $i$, since its entire recorded verification replays with the same answers. Since the canonical replies differ, take a new word $`w_i`$ in that singleton reply. Its recorded verification in world $i$ must read $`u_i`$. Otherwise it could replay unchanged back in world $0$, where it fails. It reads no other mark and no pivot. Consequently the same verification replays in the full world, with exactly $`u_i`$ among the marks it reads. The conclusion follows by induction on the deterministic query path, including all negative answers.

Form a table of the **full** world's accepted words for the list questions at all call numbers on the **empty** run, even if the full consumer never asks them. It has at most $hp$ entries by the bound at all query strings. The $k$ pairs $`(a_i,w_i)`$ belong to it and are distinct. At a fixed call number the same word has just one deterministic full verification, which can read exactly one specified mark in only one way. Thus $`k\le hp`$, contradicting its choice. For a single fixed list the bound on that query suffices.

This proves a bad extension exists. Freeze through $H$ including the failure, whether an oversized reply or an incorrect decision. Future stages cannot change any relevant verification, even on a rejected word, because their address lengths were bounded syntactically. Iterate with unboundedly increasing $n$ through all clocked triples. Every genuine polynomial time candidate and every valid polynomial cardinality claim has such a presentation. The union is a legal oracle.

## Quantitative consequence for the tags

Interleave stages for each polynomial time signed predicate infinitely often. Make a **single fixed** list query at $`1^n`$ for its accepted signed codes. Use parity of the reply size as the decision. This uses no direct consumer reads from $O$, so $T$ need only bound one verification. Here permit arbitrary deterministic processing of the one finite reply, even if reading it takes exponential time. The direct address bound $H$ is unchanged. For this test only, require the count bound only at this input and take

```math
h=1,\quad p=2^{\lfloor n/7\rfloor},\qquad
(k+1)^2s=(p+2)^2(p+1)T=O(2^{3n/7}T)\lt M
```

eventually. The last inequality uses $`3/7\lt1/2`$ and the fixed polynomial verification clock. The same finite test forces either an incorrect parity at this input or a larger number of accepted codes. An exact difference equal to the indicator has correct parity everywhere, so the latter must happen infinitely often. This argument does not charge a polynomial time consumer for scanning an exponential list.

For the relativized [two-word test](counts.md), allow oracle gates in the label circuit and the same oracle in all verifiers. Charge every input name of every oracle gate. The raw predicate for $U(z)$ is just the query $0z$, with $n+1$ explicitly wired input bits. The first matching template has size $`O(n\log(n+1))`$ for $`n\ge2`$. Its two old words still have fixed encodings. The equation $`T_{\rm tags}-1=\chi_{L^O}(1^n)`$ needs only one extra negative code beyond the accepted tags. If the weight rules hold, infinitely often **some one of the two words** has more than $`(2^{\lfloor n/7\rfloor}-1)/2`$ accepted tags. Here $n$ denotes the raw arity. The signed code predicate is fixed across lengths and can print the template in polynomial time.

The oracle is shared throughout. This last implication would need a different reduction if ordinary finite label circuits were required to simulate the oracle without access to it. There is no conclusion here about an unrelativized counterexample or graph construction. [Oracle.lean](Oracle.lean) checks the reversible counting implication, deterministic tree path facts and final cardinality argument. The block construction, choice of events and reversible moves, reductions, clocks and infinite diagonalization are mathematical arguments above.

## One actual pair suffices for the same lower bound

The [unique-pair family](pairs.md) gives a sharper application. Fix the baseline colour, use the same raw query for $U$, and inspect **only** accepted tags above the explicitly known pair $(d,a)$ in that construction. For each proposed fixed transformed predicate interleave the same quantitative stages infinitely often with this one fixed query. Have the consumer answer yes precisely for signed sum $-1$ on its reply. Correctness follows from the required net $`1-2\chi_{L^O}(1^n)`$ above this pair. Again the consumer needs no direct membership reads. The deterministic verification of a tag includes computing its sign and may see the entire input.

Thus in one oracle satisfying SPP containment, **every** polynomial time tagged predicate of polynomial tag length obeying the weight and projection rules on this family has more than $`2^{\lfloor n/7\rfloor}`$ accepted tags over that **one** pair infinitely often. No loss from pairing codes is needed for this oracle estimate. The bound does not specify which of the singleton or mixed inputs bears the cost. Requiring a polynomial bound on both is what fails. Each expanded description still costs $`O(n\log(n+1))`$ bits for $`n\ge2`$.
