# The cost of answering on the tied masks

**GUARD · reuse · candidate.** Fix [the same one admissible matrix and conditional sign laws](boxes.md), with $`c=2^{-18}`$, $`d=g-1`$, $`N=2M`$. All choices below may use the matrix and the two laws. Write $s$ for the total binary AND/OR size of the tested bit on the raw mask, and $\delta$ for its acceptance probability on $\mu$ minus that on $\nu$. A successful bit has $`\delta\gt0`$. Count all shared producers just once.

The exclusions below apply to small retained exteriors, **including zero**. In this range the free tied answer alone cannot show failure. We treat response computations which can access all positions, can omit a different small set at different queries, and can combine all the restricted answers with all the untouched raw bits. The restrictions are on the joint use of that information.

## Exterior conditioning

Count $r$ arbitrary fixed positions. At cutoff $i$ accept above it, reject below it, and complete on equality. When $`r\le cM`$, fix **each full pattern** of these positions. Denote it by $z$. Suppose on that subcube we have a function $`F_z`$ giving the value of the actual increasing test. It suffices to agree on the two *ordinary* remaining slices including off-promise words. Substituting arbitrary answers off promise can invalidate the nesting argument. We may include any further fixed bits in the pattern up to total length $`cM`$. Different patterns may have completely different computations in the analysis.

Let $\sigma_+,\sigma_-$ denote the two uniform layers before sign and nullity conditioning. Put $`\tau_z^\pm`$ equal to the absolute change in expectation of $`F_z`$ from the corresponding conditional uniform law given $z$ to the true sign law given $z$. By nesting the two unconditioned uniform layers and using (7) to compare pattern probabilities,

```math
  \delta\le
  \sum_z \big(\sigma_+(z)\tau_z^+ +\sigma_-(z)\tau_z^-\big)
                          +2^{-M/70}.                           \qquad (9)
```

Both terms vanish at every exterior pattern forcing a constant output. This calculation charges all patterns even if the chosen cutoff has tiny mass. It applies also to any common choice of multiple clipped levels with any increasing processing, provided the resulting function on each pattern meets the test below. One may select the exposed positions by a deterministic tree of depth at most $`cM`$, since its transcript events are exactly the disjoint cylinders at its leaves. For each *single* tied pattern $z$, nesting also orders the two remaining uniform slices. Thus the conditional positive advantage there is at most $`\tau_z^++\tau_z^-`$. The two signs at the same pattern and count are both present by (7).

For one clipped count of length $`r\le cM`$ there is a further price restriction, even with perfect ties. The uniform atom at equality is $`O((1+r)^{-1/2})`$ on either layer. This follows by conditioning independent Bernoulli bits of density equal to the layer density on the full sum, then using the two binomial atom bounds and Stirling. The uniform exterior count is stochastically larger on the higher layer. Therefore (7) gives

```math
       \delta\le O((1+r)^{-1/2}),\qquad
       s/\delta^2\le M^3g^2\quad\Longrightarrow\quad
                  s=O(M^3g^2/(1+r)).                             \qquad (10)
```

For $`r\gt cM`$ the [displacement estimate (5)](../l3-counted-exteriors/counts.md) at `63b00d385075cd58aa711ce6c6d967675db74e4c` already bounds single-tie advantage by $`M^{-\Omega(g)}`$ with arbitrary behavior on equality. Here $`dr/N\to\infty`$. This includes negligible tail cutoffs. A zero-gate raw output cannot have positive advantage on our pair, since each bit's uniform means differ by $`d/N`$ in the opposite direction and (7) applies. Constants tie. Thus in testing the displayed price ratio we may assume $`s\ge1`$ and $`\delta\ge M^{-3/2}/g`$ on this pair.

## Restricted queries with complete raw access

For each pattern use (5)–(6), and put $`B_0=b/8^q`$. The following criterion bounds both $`\tau_z^\pm`$. A term is a product of bounded factors missing respective blocks as in (6), with arbitrary computation inside each factor. Partitions can differ from term to term. For any function represented by a complex linear combination of terms with sum $W$ of absolute coefficients,

```math
                    \tau_z^\pm\le W\,2^{-\kappa B_0}.              \qquad (11)
```

One can use the least $`B_0`$ across terms. If approximating $`F_z`$ add the sum of the two mean absolute errors under the respective measures. This follows by linearity from (6). No factor or approximant must be increasing. All raw accesses must be included in the representation.

For a concrete class, allow a decision procedure making up to $t$ binary queries along each path. A query may return the answer of **any** function of the raw mask missing one of the blocks, even an arbitrarily expensive decision on all but those bits. The omitted block can change between queries. Raw queries and their opposite signs also qualify, since there are at least two blocks. Require each path to admit one block family working for its queried functions after the previous answers have been fixed. In a decision tree a path is exactly the conjunction of its requested replies. Each such product groups into $q$ factors. A family specific to a path works if the conjunction still describes the path on both ordinary slices. In particular, no unaccounted branch choice is allowed. All such trees have $`W\le2^t`$. Likewise, each leaf of a deterministic multiparty protocol in which each sender omits its assigned block is such a product, with the communicated bits as the transcript. The final answer must also be encoded. Any local processing on the queried group is free for this exclusion.

As another special case take $`t\le q`$ queries each omitting at least $`qb`$ positions among the unrevealed bits. Greedily give each its own disjoint $b$-set within its omissions, completing with unused blocks if needed. This works even for disjoint omissions and with no common ignored input. When many queries omit one of a few specified blocks the number of queries can be much larger.

## One global vote on all the local answers

A single query can also be a **linear threshold** of any polynomial number of such functions and raw inputs. Allow arbitrary signs and real coefficients for the exclusion. At a given transcript all its summands must individually omit one of the common $q$ blocks. No block has to be omitted by the vote itself. Here is why a query of this kind costs only $`O(\log M)`$ in $`\log_2 W`$.

For $v$ Boolean signals any such threshold can use integer coefficients of absolute value at most $`(v+1)!`$ up to an absolute factor. For clarity, shift the threshold to separate the two finite sets strictly and scale to unit margin. Split coefficient variables and the constant into positive and negative parts. Minimize their sum over these inequalities and nonnegativity. A bounded sublevel contains an optimal vertex. At a vertex at most one part per variable is positive. Cramer's rule on the remaining variables with tight constraints gives one common denominator and numerators of size at most $`(v+1)!`$. Clear the denominator. Constant functions are immediate.

Represent the integer sum including constant modulo $Q$ larger than twice its absolute range, using representatives centered at zero. Take $Q$ no larger than $`4(v+1)(v+1)!+4`$. The threshold, or its complement, is the indicator of an interval of representatives. In its discrete Fourier expansion the constant coefficient has modulus at most one. Frequency $`j\ne0`$ has coefficient of modulus at most

```math
         \frac{2}{Q|1-e^{2\pi i j/Q}|}
                 \le \frac{1}{2\min(j,Q-j)} .
```

Thus the total absolute coefficient sum is $`O(1+\log Q)=O((v+1)\log(v+2))`$. Each character of the sum is a product of characters of the individual terms. Group them according to their omitted blocks. In particular **all untouched raw positions may be fed straight into every vote**. They are charged in this same expansion. For $`v\le M^A`$ with $A$ fixed, either reply has a representation with $`W\le M^{C_A}`$ for a fixed $`C_A`$.

With $t$ such global questions, allow adaptive choices including upper gates on replies to earlier questions. On a path fix the earlier replies as constants. Expanding that path's indicator and summing gives

```math
                 W\le 2^t M^{C_A t}.                             \qquad (12)
```

In a circuit this applies by exposing the genuinely global gates once each in topological order, leaving arbitrary groups of gates that, when specialized to the transcript, depend on fields missing one block per output. Fan-out of a reply is free. If the specialized description is valid only after the path prefix, extend each query by the stated representation and verify the first deviating answer. It cannot change whether the entire path holds. Arbitrary bypasses that would require another global gate must count it.

Taking $`t(1+C_A\log_2 M)\le\kappa B_0/2`$ gives exponentially small conditional errors by (11). Even expected or partial exposure can be priced. If at most this many global questions are required except on paths of total mass $\alpha$ over the two true laws and two uniform layers, truncate and add $\alpha$ to (9). An arbitrary positive advantage requires at least that advantage minus $`2^{-\Omega(B_0)}`$ on the long or otherwise unrepresented paths. Thus it cannot be justified by selectively discounting the inputs on which further probes matter.

## Many global votes sharing work

For an OR of $l$ global thresholds over the same kind of summands, one can handle many more than (12) by approximation, with arbitrary overlap of their accepting sets. The blocks can depend on the exterior pattern and are common to the votes. The conclusion also holds for an AND. Repeated use of a physical bottom vote counts just once.

Let $l\ge2$ and $`y_1,\ldots,y_l`$ be the vote results. Write $`C_j`$ for the Chebyshev polynomial with $`C_j(\cos x)=\cos(jx)`$. Use

```math
         1-\frac{C_j(1+2(1-\sum_i y_i)/(l-1))}
                     {C_j(1+2/(l-1))} .
```

At zero sum this is zero. At every other possible sum the numerator inside the quotient has modulus at most one. The denominator is at least $`e^{j/\sqrt l}/2`$ because $`\cosh(1/\sqrt l)\le1+2/(l-1)`$ and $`C_j(\cosh v)=\cosh(jv)`$. Choose $`j=\lceil (H+3)\sqrt l\log M\rceil`$ using natural log, for any fixed $`H\gt2`$. The uniform error is below $`M^{-H-1}`$. The absolute coefficient sum in the $y$ variables is at most $`1+16^j`$ by the recurrence, since the affine argument has absolute coefficient sum at most seven. Thus (11) applies with $`W\le(1+16^j)M^{C_A j}`$. Complement the query replies and the approximant for AND. Consequently (9) is below $`M^{-H}`$ if

```math
         \sqrt l\,(\log M)^2=o(B_0),\qquad
                B_0/\log M\longrightarrow\infty .                 \qquad (13)
```

One may replace the second condition by an appropriately large fixed factor depending on $H$ for (11)–(12). The first condition of (13) already implies the second when $`l\ge1`$.

## What the price excludes

The following are simultaneous consequences on the same pair before choosing the exterior, cutoff, partition or gates.

* For each fixed $`0\lt\epsilon\lt1`$, take $`q=\lfloor\epsilon\log_2 M/12\rfloor`$ and $`b=\lfloor cM/(2q\log_2(2q))\rfloor`$. Then $`B_0=M^{1-\epsilon/4-o(1)}`$. No adaptive procedure with at most $`M^{1-\epsilon}`$ global votes per path or OR or AND of at most $`M^{2-\epsilon}`$ such votes attains even a prescribed inverse polynomial advantage. There can be any polynomial number of local answers inside each vote. The local answer sets can cover the full input many times over. For fixed $q$ one may even take $`b=\lceil C_H(g^2+\log M)\rceil`$ for one global vote, with sufficiently large $`C_H`$ depending also on $q$ and $A$. Each local answer could thus be a query on **all but a polylogarithmic number** of positions.
* For a price comparison let $l$ be the maximum number of distinct top votes in this OR or AND form needed after an exterior fixing. Suppose their average physical cost **after sharing**, measured as $`s/l`$ for $`l\ge1`$, is at least $`M^{1+\epsilon}/(1+r)`$. For example, disjoint private work of that order per vote suffices. At $`s/\delta^2\le M^3g^2`$, (10) forces $`l=O(M^{2-\epsilon}g^2)\le M^{2-\epsilon/2}`$. Apply the preceding item with $`\epsilon/2`$. This contradicts $`\delta\ge M^{-3/2}/g`$. With $`r=\Theta(M/g)`$ even an average charge $`M^\epsilon`$ suffices, by taking a smaller fixed exponent. The same argument for adaptive votes uses price per global question at least $`M^{2+\epsilon}/(1+r)`$. These are restrictions on an actual implementation or on its specialized representation. They never charge repeated uses of an internal calculation as separate copies.
* In particular the result excludes a single global threshold over a polynomial bank of positive submask answers, each allowed the entire complementary raw input to its own omitted block. The omitted groups can be selected after the laws. At least two disjoint blocks suffice to see every raw bit, yet all these votes fail. This differs from fixing one common unseen set for an entire test or assuming that all raw bypasses together form a short decision tree.

Here polynomial and inverse-polynomial comparisons take the exponent fixed before the asymptotic limit. Both the scalar and the many-level exclusions require the stated representations on the remaining tied assignments, including their raw dependence. No claim is made for an arbitrary high-depth receiver with many unrestricted interactions. The [previous paid construction](../l3-counted-exteriors/paid.md) gives actual positive clipped tests outside these conditions at higher price, including inputs with identical small exterior counts. Thus an unconditional lower bound on the unrestricted supplier does not follow.
