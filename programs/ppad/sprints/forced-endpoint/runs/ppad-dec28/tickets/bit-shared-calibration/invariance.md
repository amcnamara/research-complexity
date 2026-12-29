# When changing a predicate's printing preserves both replies

The [unary realization](length.md#realizing-both-sides-without-accidental-extra-failures) uses exact recognition. It admits arbitrary rewrites as inputs but the two tests can change their replies under such a rewrite. Here are boundaries for stronger hypotheses. They concern refuting a coordinate somewhere at a length, with permission to choose the query.

## Reprinting a forced function

At a fixed printed graph $I$ and length $M$, call a test extensional if equivalent printed predicates at that length have the same reply. Equivalence means identical truth values on **every raw word**, including invalid names. Keep the coordinate-menu premise. For a raw width $n$ let

```math
Z_I=\{w\in\{0,1\}^n:\neg R(I,w)\}.
```

For a bit $b$ and a list $`U\subseteq Z_I`$ consider the predicate

```math
K_{b,U}(w)=b\oplus[w\in U].
```

There is a short direct proof that its colour is forced. Check that the supplied circuit is the list printer's exact output, run the ordinary verifier once for each listed word and check that all fail. Evaluate the proposed test and check it returned $`1-b`$. Equivalently the list printer builds a predicate for which every potential disagreement with $b$ has an explicitly checked reason. This is a sound polynomial-time proof of a **particular wrong prediction**. The checker need not trust extensionality, know all of $`Z_I`$, find a valid witness or test equality of arbitrary circuits. Check typing, the target length and the test's clock as usual.

For completeness, suppose $`|Z_I|\le d(M)`$ for a polynomial $d$ on the domain in question and that these list representatives all fit at the same length. Specifically, for each eligible $I,b,U$ assume a uniform printer into that domain preserving $I$ and length $M$. A disjunction of word comparisons with the optional final complement uses $`O(1+n|U|)`$ gates and $`O((1+n)(1+|U|)\log(2+n+n|U|))`$ bits including addresses. The graph, framing and any padding are additional. One can reserve this capacity as part of the domain. No assertion that every tight layout already has spare gates is needed.

If a test fails on $C$, that predicate is constant $b$ on the valid witnesses. Choose $`U=\{w:C(w)\ne b\}`$. Then $`U\subseteq Z_I`$ and $`K_{b,U}=C`$ on all raw words. Extensionality preserves the bad prediction. The proof format is therefore complete for a failure **somewhere**, with a marked query. In particular the failure languages are tally $`\mathrm{NP}`$ on such a polynomial-time typed domain. Existence of the short list does not supply a deterministic procedure to find it.

If the graph descriptions at length $M$ and their invalid-name lists are enumerable in total polynomial time and $`d(M)=O(\log(M+2))`$, enumerate both bits and all subsets of each list. There are only polynomially many calls. This gives a single polynomial-time finder, checker and orientation chooser over all lengths for the given menu. On the [low-bit graph](local.md#a-fixed-pair-of-tests-and-an-ordinary-varying-predicate), only four truth tables per width need testing. Thus a complexity bound for the supplied query can coexist with easy global verification. For [the earlier one-slot examples](https://github.com/amcnamara/research-complexity/blob/58993f26b86f6bc2466f4e1cef4517f77de63f77/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-orientations/affine.md), the exceptional set is polynomial and the sampling rule is extensional. The short-proof statement applies with the requisite capacity. Its size hypothesis on the complement need not survive arbitrary products.

## Adaptive evaluations

A second version has no bound on the total number of invalid names. Suppose the test sees the length and graph and can evaluate the predicate adaptively on words. Assume no other access to the predicate, including its layout or timing. On every forced input let at most $q(M)$ distinct **invalid** words be queried, with a fixed polynomial overall clock. Assume the same printing capacity only for lists of at most $q(M)$ exceptions.

On a failing run of colour $b$, keep in $U$ just the queried words giving $`1-b`$. They are all invalid. Replacing $C$ by $`K_{b,U}`$ reproduces every answer along the run, by induction on the history. So the same polynomial proof works for any polynomial $q$ under the stated capacity. If $`q(M)=O(\log(M+2))`$ and the graphs can be enumerated as above, there is again a deterministic polynomial-time finder even without an enumeration of invalid words. Simulate both possible $b$ values, using $R$ to answer on valid words by $b$ and branching only on fresh invalid words. Reuse old replies, stop branches over budget and run the real checker on the resulting candidates. At most $`2^{q(M)}`$ full reply patterns are needed per graph and bit, and the real failed run is represented. A polynomial running time alone would not ensure the same-length capacity if the observation count were too large.

## Sharpness for polynomially many invalid names

Up to common increasing polynomial padding the failure pairs in the first model include **every disjoint tally NP pair**, even with just one graph at each supported length and explicit evaluator tests. Write the pair as $`1^m\in L_i\ \Leftrightarrow\ \exists y\ A_i(1^m,y)=1`$ with common polynomial width $p(m)$ and fixed polynomial-time matrices. Use $`n=p(m)+m+4`$ bits, $`m\ge1`$, and set $d=2n+1$. Since $`d\lt 2^n`$ and $d$ is odd we can take the following edges.

* Put an edge from zero to $d$.
* Starting at $d+1$ pair off the remaining vertices in increasing order, with edges from even to odd.
* Give the missing sides self proposals. Put loops on $1$ through $d-1$.

Exactly $`0,\ldots,d-1`$ are invalid and $d$ is a known valid witness. Comparisons, one low-bit operation and exception cases give uniform polynomial-size ordinary successor and predecessor circuits. Choose a common length $h(m)$ as in [the padding proof](length.md#realizing-both-sides-without-accidental-extra-failures), now also covering every list of up to $d$ words. On this graph at this length admit every fitting predicate. Use the bit $i=C(1)$ and row $`y=(C(2),\ldots,C(p(m)+1))`$. Both use invalid names. Both tests return $C(d)$ except that test $i$ returns $C(0)$ if $`A_i(1^m,y)=1`$. They are extensional and agree on constants. Elsewhere on this graph family let both use the known valid witness whenever additional lengths are allowed.

No failure of test $i$ is possible in the absence of an accepting row. Conversely, given such a row, set the indicated bits, put one at zero and zero at every valid witness, defaulting all unused bits to zero. This is a fitting list representative with a forced zero and a wrong prediction by test $i$. Consequently $`B_i=\{1^{h(m)}:1^m\in L_i\}`$. Disjointness gives the menu promise. Thus universal orientation under the polynomial bound and capacity here is equivalent to polynomial separability of all disjoint tally $`\mathrm{NP}`$ pairs. We have changed the representation assumptions and the quantifier level. No strict separation between the two tally levels is used.

## Keeping the replies across lengths

If every failed prediction can be reprinted with the same wrong coordinate at **all sufficiently large lengths**, a single coordinate works at all lengths. Otherwise take one failure of each coordinate, pad to a common sufficiently large length and contradict the menu promise. Ordinary preservation of forced colour alone is insufficient. This is an existence argument for each fixed menu. It need not compute which coordinate works from program descriptions.
