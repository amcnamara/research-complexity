# Why arbitrary coded disclosures cannot replace the observation

**COINS · j20-coins · 20 December 2026.** For fair erasures there exists a feedback word of sublinear length for which the [replacement-observation guarantee (1)](j20-coins.md) at `4d79e9d11` fails with TV tending to **one**, even with an arbitrary coded sublinear message and unlimited independent seed. The [earlier mask test](../information-dec20/i20-coins-subfeedback-mask.md) at `9f1465225` restricted the coding strategy.

There is also an operational separation under a change to the target hypothesis. A single global parity condition on the output leaves every proper coordinate projection of every target row exactly product. For these rows one initial sublinear feedback word and one forward bit attain zero TV. At sublinear forward length every one-way implementation has asymptotic TV at least **one half**, and that value is attainable. This test scores only input and report, allowing any redesign. **The full target rows in that separation are not products.** For a fixed finite iid product target the general rate question remains open.

## A covering index

All input and observation letters are from fixed finite alphabets. Let $X$ be a word of $n$ independent fair bits. Bob has a fair independent reveal mask $A$ and $`X_A`$. Take

```math
k=\lceil(\log_2 n)/2\rceil,\qquad m=\lceil n^{4/3}\rceil,\qquad a=\lfloor n/2-n^{2/3}\rfloor .
```

For all sufficiently large lengths there is a list of $`N=\exp(O(n^{5/6}))`$ hypergraphs on the sites such that

1. Each graph has $m$ edges of size $k$. Every subset of size at least $`3n/4`$ contains a whole edge in each graph.
2. For every mask of size at least $a$, in some graph the mask meets every edge.

Draw $m$ independent uniform edges. For a fixed large subset in property 1, a uniform edge is contained with probability at least $`(0.7)^k`$ for large $n$, by sampling without replacement. Thus failure of property 1 for a graph has probability bounded by $`2^n\exp(-m(0.7)^k)`$, smaller than $`\exp(-n^{1.05})`$ for large $n$ since $`4/3+\tfrac12\log_2(0.7)\gt1.05`$. For each fixed mask of size $a$, an edge misses with probability at most $`(1-a/n)^k=O(n^{-1/2})`$. The chance of meeting all edges is at least $`\exp(-O(n^{5/6}))`$. Hence some graph with property 1 has at least this proportion of masks meeting all edges on the layer of size $a$, by subtracting the failure bound in the expectation. The proportion only increases on larger layers by inclusion coupling. Independent random permutations of that graph cover all the required masks. Indeed with at least $`2n`$ times the reciprocal layer proportion as many permutations, a union bound gives failure probability at most $`2^n e^{-2n}`$.

Let $`J(A)`$ be the first graph whose edges are all met, or zero if none. Then $`\Pr(J(A)=0)=o(1)`$ by count concentration. This uses a direct random hypergraph argument. The earlier example used [Bourgain, Kahn and Kalai, Theorem 1.2 and the stronger small-probability construction](https://theoryofcomputing.org/articles/v020a004/v020a004.pdf#page=3) for a different restriction on the simulator.

## A short list fixed before revealing the mask

Alice sends an arbitrary message $M$ of at most $`s=o(n)`$ bits using $X$, independent shared seed $U$, and any other private randomness or additional hidden input. The mask is independent of all these data. Bob may randomize after receiving the message and observing the mask and revealed bits. Before the mask is drawn let a list of at most $`n^2`$ nonzero indices be specified by $`X,U,M`$. The list is only for the test and can use the entire word $X$. Bob gets no additional access to the list.

**List bound.** If Bob outputs a proposed mask and bit labels on it, the probability that all its labels are correct and its covering index belongs to the list is $`o(1)`$, uniformly over the rules. Here correctness means equality with the respective input letters. No fit to the original mask is required.

**A denser set.** Draw $t$ uniformly on $`[4/5,9/10]`$. Include each site in a set $B$ independently at probability $t$, then retain each member independently at probability $`1/(2t)`$ to obtain $A$. For each $`i\in B`$ call the bit balanced if

```math
1/4\le\Pr(X_i=1\mid U,M,X_{B\setminus\{i\}},B)\le 3/4.\qquad (1)
```

With high probability at least $`0.78n`$ sites in $B$ are balanced. To see this, for a fixed set $S$ write $`h(S)=H(X_S\mid U,M)`$ in bits and let $`D(t)=nt-\mathbb E_t h(B)`$. Differentiating the independent inclusion polynomial along the diagonal gives

```math
D'(t)=\sum_i\mathbb E_t\left[1-H(X_i\mid U,M,X_{B\setminus\{i\}})\right],\qquad D(1)-D(0)=I(X;M\mid U)\le s+1 .\qquad (2)
```

In the expectation the set in the conditioning is fixed first. Each partial derivative compares including a site with excluding it, so the entropy chain rule gives the formula. This is the erasure area identity, compare [Méasson, Montanari, Richardson and Urbanke, v1, Section II](https://arxiv.org/pdf/cs/0410028v1#page=2). Here the posterior can be arbitrary. Since a violation of (1) costs at least $`1-h_2(1/4)`$ in expected entropy deficit, the expected number of violations in $B$ is at most $`10(s+1)/(1-h_2(1/4))`$, integrating the nonnegative derivative over the interval and bounding the extra inclusion factor by one. Markov's inequality and concentration of $`|B|`$ give the claim.

**Many missed edges.** Fix the full inputs, message, seed, $t$ and $B$. On the high-probability event just proved, each listed graph has at least $`\lfloor 0.02 n/k\rfloor`$ disjoint edges inside the balanced sites by repeated application of property 1. Each is missed by $A$ with probability at least $`(3/8)^k`$, independently within this packing. Thus the expected count is at least a constant times $`n^{1+\frac12\log_2(3/8)}/\log n`$, with power above $`1/4`$. A binomial lower-tail bound followed by a union bound over the list shows that with probability $`1-o(1)`$ every listed graph has at least $`d=\lfloor n^{1/5}\rfloor`$ missed disjoint edges wholly in balanced sites. No union over all possible messages or all the graphs is used. A successful output then guesses at least $d$ distinct balanced labels from $`B\setminus A`$.

**Flipping a bit.** It remains to bound success despite the guesses being chosen adaptively. Condition now only on $`t,B,A,U,M`$, Bob's private random tape and $`X_A`$. The guesses are fixed. For a realization of the remaining bits in $B$ where all guesses in $`B\setminus A`$ are correct and at least $d$ such guesses are balanced, flip any one of these balanced guessed bits. Under this conditioning its posterior odds are exactly the odds in (1) given all the other bits in $B$. The image therefore has probability at least one third that of the starting realization. Every image has exactly **one** wrong guess in $`B\setminus A`$, so it identifies the flipped site and its predecessor. There is no multiplicity penalty on the images. Summing over arrows gives probability at most $`3/d`$ for these successful realizations. This step no longer conditions on the list or requires it to remain unchanged by a flip. Combining with the missed-edge estimate proves the list bound.

## Consequence for simulating the feedback word

Take the feedback to be $`F=J(A)`$. In a one-way simulation where Alice gets a synthetic feedback word, include it in her message at additional cost $`o(n)`$ even if Bob originally would not know it. Take the list to be just this nonzero index, or empty on zero. Under the true law the labels are correct and the nonzero covering index agrees with the feedback with probability tending to one. Under the simulation this probability tends to zero by the list bound. This gives the claimed TV obstruction to the joint replacement interface with completely general coding.

For the iid product report consisting of the observed erasure word alone, Bob can copy his observation with no communication. Hence this obstruction alone gives no separation for the product report.

## A report-only separation with every proper marginal product

Add to Alice's input an independent word $D$ of $n$ fair bits, entirely hidden from Bob. For each nonzero graph index choose a fixed table $`g_j:\{0,1\}^n\to\{0,1\}`$ as specified below, and put $`g_0=0`$. The target report consists of

- a fresh fair reveal mask and the correct labels from $X$ on it, encoded as an erasure word,
- a word of random bits uniform conditional on their parity being $`g_j(D)`$, with $j$ the covering index of the **reported** mask.

The mask has the same distribution as Bob's observation mask. The test uses the joint law of the input and report, averaging out Bob's actual observation. Relative to a product target with independent fair extra bits, each row has density two on the prescribed parity and zero elsewhere. Projecting the report onto any strict subset of sites drops at least one extra bit, making all retained bits independent fair conditional on the whole erasure word and input. Every proper report projection is therefore precisely the corresponding product for each input.

Bob can use the actual observation, send $`J(A)`$ to Alice and receive the indicated bit in response. Conditional uniform sampling then gives zero error without external seed. A one-way scheme using no communication can copy the observation and append fresh fair bits, attaining TV one half.

**Tables.** Take $`n`$ distinct nonzero indices and a proposed bit for each. There are tables such that for each fixed $`\epsilon=1/l`$ with integer $`l\ge 5`$, for all sufficiently large $n$ and every such choice, the fraction of words $D$ on which more than $`1/2+\epsilon`$ of the proposals are right is at most $`\exp(-\epsilon^2 n)`$.

Indeed give every table entry an independent fair bit. By Hoeffding, for any one word the probability is at most $`\exp(-2\epsilon^2 n)`$. The count over $`2^n`$ words is binomial. With $`K=\lceil 2^n\exp(-\epsilon^2 n)\rceil`$, the chance of count at least $K$ is at most

```math
\binom{2^n}{K}\exp(-2\epsilon^2 nK)\le \big(e\exp(-\epsilon^2 n)\big)^K .
```

For $`5\le l\le n^{1/8}`$ this beats the union over all these $l$ and at most $`(2N)^n`$ ordered lists of indices and proposals. Fix such tables for each large length.

**Any one-way redesign.** Fix $`\epsilon`$ as above. Given $`X,U,M`$, take the list of indices for which the more probable value of $`g_j(D)`$ has posterior probability above $`1/2+2\epsilon`$. Except with probability tending to zero this list has fewer than $n$ elements. Indeed given $`X,U`$ the message probability at its observed value is at least $`\exp(-\epsilon^2 n/2)`$ except with probability at most $`2^{s+1}\exp(-\epsilon^2 n/2)`$. On the remaining records the posterior probability of any $D$ is at most $`2^{-n}\exp(\epsilon^2 n/2)`$. If there were $n$ indices in the list, their respective majority predictions would have expected correct fraction above $`1/2+2\epsilon`$. The table property bounds it by $`1/2+\epsilon+\exp(-\epsilon^2 n/2)`$, a contradiction. Use the empty list on exceptional records.

Under the simulated law bound the probability of all reported labels correct, nonzero index and correct parity. On the list, correct labels already cost $`o(1)`$ by the list bound. Outside the list on nonexceptional records the correct parity costs probability at most $`1/2+2\epsilon`$. Indeed conditioning further on the actual mask and Bob's private tape leaves the posterior of $D$ unchanged given $`X,U,M`$, while it fixes Bob's entire output. Thus the event has probability at most $`1/2+2\epsilon+o(1)`$. In the target it has probability tending to one. Letting $`\epsilon`$ decrease gives the promised lower bound of one half, matching the simple scheme.

This is an operational separation for a **sequence of block targets** on fixed finite alphabets with iid inputs and a fixed product observation. Its normalized relative entropy from the product control is just $`1/n`$ bits per site. Even for zero limiting forward rate it would be invalid to replace exact product targets by equality of all proper marginals or by vanishing normalized divergence in a general feedback-removal theorem. A positive theorem for the original iid question must use more than those conditions or the full observation replacement interface. For a negative theorem there, the global parity constraint would have to be eliminated while retaining the need to recover the selected bit.


## Reproduction and dependencies

[Python](j20-coins-thinning.py) checks two entropy integrals numerically with exact integration weights, then checks 15,552 fibers, 31,592 directed flips and 3,840 proper row projections by integer counts. [Lean](j20-coins-thinning.lean) checks `ThinnedObservation.flip`, the weighted directed counting bound, with standard axioms `propext`, `Classical.choice` and `Quot.sound`. The asymptotic, probability and coding arguments are handwritten. The random tables are finite existence witnesses, with no efficient construction asserted. Searches included erasure derivative, random hypergraph and the coalition result used previously. Independent verification and literature priority are open.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-thinning.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-thinning.lean)
```
