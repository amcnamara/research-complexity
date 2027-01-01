# What one vector can hide from algebraic tests

SQUARE · [Boolean receiving test](../../../../SPRINT.md#two-independent-receiving-tests) · transfer · 1 January 2027

**Candidate obstruction to a method.** For a strictly positive source, no exact extraction of a hard tensor by the algebraic rules below can give a superpolynomial lower bound by moving the cut. This holds for a finite adaptive choice of rational readouts, even with arbitrarily many tests, provided each branch test uses polynomially many distinct words per monomial. The obstruction uses **one** vector of low joint ranks for all tests and all cuts. It satisfies ordinary complex square identities. It need not satisfy a real sum of squares. A proof using positivity beyond equality, or a singularity at a zero of the source, could escape.

## Model

Use [Loconte, Mengel and Vergari, Definitions 1–4 and Section 6, Question 1](https://arxiv.org/pdf/2408.11778v3#page=6) and the [edge convention](https://github.com/amcnamara/research-complexity/blob/53fe687748feab72029df70c98ab5ecc5ab58c3d/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-scope/scope.md#edges-and-sharing). A smooth structured-decomposable nonnegative source of $S$ edges gives $f$ on $n$ bits. Allow arbitrary unary tables, real scalars, DAG sharing and a freely chosen common target tree. Charge explicit compatible products at the same scope via the pair recursion, and all output links. There is no precision, randomness, training, or approximation allowance in equality.

Write $X$ for the words. A real vector $z(x)$ has $m$ coordinates with $`\sum_j z_j(x)^2=f(x)`$. A word in a monomial means a distinct $x$ indexing any variable $`z_j(x)`$ of positive exponent. A polynomial can involve the entire table and have arbitrary powers. Require at most $D$ words **per monomial**, where $`D\ge1`$. Coefficients may depend on the entire fixed source. Call a test active when its polynomial is nonzero somewhere on the set of real vectors satisfying these pointwise equations, without size limits. For $`f(x)=0`$ the allowed vector there is zero.

## Simultaneous test theorem

Suppose $`m\ge3`$. Assume the support indicator $h$ has a signed structured circuit of $H$ edges compatible with the source. This is automatic with $`H=O(n)`$ for positive sources. Given any finite list of these tests there is a single complex vector $Z$ on the source tree such that

1. $`Z(x)=0`$ where $`f(x)=0`$, and $`\sum_j Z_j(x)^2=f(x)`$ without conjugation.
2. Every active test is nonzero at $Z$. Every polynomial identity valid for all the real vectors holds at $Z$, without any degree or word bound on the identity.
3. Put $`B=m^2(D+1)^4`$. An amplitude DAG costs $`O(B(S+H+n+1))`$ edges. A conservative bound with explicit compiled squares and final sum is $`O(m B^2(S+H+n+1)^2)`$. With the word on one side as row, the exterior word and output coordinate as column, the joint matrix rank at **each** tree edge is $`O(B(S+H+n+1))`$.

These costs are independent of the list length. Over the reals this theorem gives a signed difference of two sums of squares. The negative component may be essential to the construction. Taking absolute squares instead would change the answer.

### A sparse change suffices for a single test

Fix a base assignment on any product of sets. On a second assignment $y$ for which the test is nonzero, replace only those words of the base selected by independent Boolean switches. Substitution into a monomial and using idempotence yields a multilinear polynomial in the switches of degree at most $D$. Thus the value on switch set $A$ has the form $`\sum_{U\subseteq A} c_U`$ with $`c_U=0`$ for $`|U|\gt D`$. If zero for all $`|A|\le D`$, induction by cardinality gives zero for every $`c_U`$, a contradiction. Some change of at most $D$ words suffices. This proof also works with a complex base and real second assignment.

### Two changes of coordinates

Use the complex linear coordinates $`a=Z_1+iZ_2,\ b=Z_1-iZ_2`$ and $c$ for the remaining $`m-2`$ coordinates. The form is $`ab+c\cdot c`$ with bilinear dot product. Start with $`(a,b,c)=(h,f,0)`$. Use the two transformations

```math
\begin{aligned}
 U_s(a,b,c)&=(a,b-2c\cdot s-a\,s\cdot s,c+as),\\[0pt]
 V_t(a,b,c)&=(a-2c\cdot t-b\,t\cdot t,b,c+bt).
\end{aligned}
```

Both preserve the form by expansion. At a positive word aim at $`(a',b',c')`$ with $`b'\ne0`$. Choose $s$ with $`s\cdot s=f-b'`$, using just one complex square root. After $`U_s`$ the second coordinate is $`b'`$. Use $`t=(c'-s)/b'`$ in $`V_t`$. The third coordinate is now right and the norm equation forces the first. Real vectors with $`b'\ne0`$ are dense on each positive sphere. Choose the second assignment in the sparse change argument from this set by continuity. At zero words all transformations fix zero.

For each of $s,t$ take a sum of $D$ vector constants times products of $n$ freely parametrized scalar two-entry tables. Setting the products to indicators of individual words realizes any specified changes above and identity elsewhere. The family is polynomial in the parameters. Each active test pulls back to a nonzero polynomial by the sparse change argument. Their finite product is nonzero, so one parameter point works for all of them.

For the identity assertion, the real sphere is Zariski dense in its complex affine quadric at every positive radius. For example, divide by the radius, use stereographic coordinates $u$ with entries $`(2u,1-u\cdot u)/(1+u\cdot u)`$ and clear denominators. Vanishing for all real parameters implies vanishing on the complex chart. The quadric is irreducible since the quadratic part has rank at least three and cannot split into two linear factors. The omitted hyperplane section is therefore in the closure of the chart. Extend one word at a time with zeros fixed. This also shows that a polynomial identity holding on a nonempty relatively open patch of the product of real spheres extends throughout. The stereographic poles can be chosen outside a small box in that patch.

### Actual costs

Intermediate coordinates are $`(h,f-h\,s\cdot s,hs)`$. After the second transformation no term contains more than four scalar mask products or more than one copy of $h$ or $f$. Even expanding the two dot products separately gives $`O(B)`$ scalar terms over all coordinates. Combining unary factors at each bit gives a single product. Multiply it into the input tables of a copy of $h$ or $f$. Induction on scopes gives the correct rescaling, including when a gate feeds multiple parents. Add the terms using same-scope sums, convert back to the original coordinates, and compile the self-products separately at quadratic cost per amplitude. Cutting at a subtree scope expresses each column of the entire vector through gates at that scope. Zero padding and consecutive sums do not increase the span beyond the gate count. These arguments give the displayed bounds. Real and imaginary parts can also be implemented with real gates by carrying both components at each gate, with constant overhead for binary products.

## Consequence for varying cuts

Consider the following proof strategy, allowing the procedure to know the proposed target tree. Use the source tree among the permitted choices.

* From **every** real vector of the prescribed lengths, choose a branch by a finite decision tree of polynomial zero tests on its entries. Require at most $D$ words per monomial on each test, after clearing earlier denominators. On a branch use rational functions of the entries, defined throughout that branch. Suppose these give an exact identity with a specified target tensor on the left and $L$ summands on the right. The target may depend on the branch. Different summands may use different cuts.
* To bound the cost of each summand use a construction valid over the field, for example a network of copies of the amplitudes, contractions and local maps charging the rank of every split or copied label. The cost proof must still work on complex bilinear vectors of the charged circuit size on that branch. No bound on the degrees of the rational functions forming the identity is needed. In particular this covers a fixed polynomial identity with no tests.

Include the tests at **all** nodes in one list. The vector from the simultaneous theorem follows precisely the branch which takes nonzero whenever active. This branch contains a relatively open patch of real solutions, since the complements of the active zero sets are open dense by the chart argument. If the support is empty the only solution is zero. The denominators used on the selected branch may be included as active tests if they also obey the word condition. Equivalently one may use denominators already tested for nonvanishing. For untested denominators impose the same word bound or give a separate guarantee that they stay nonzero at the constructed vector. Clear them and extend the identity from that patch to $Z$. Thus the **target itself** has the proposed decomposition at the complex cost bound in the theorem. For a real target taking real parts at the end at most doubles each cut rank, since a complex rank-one matrix has real part of real rank at most two.

For example take $d$ slots and $e$ edges with an equality wire of dimension $q$ per edge, and require each summand to have rank at most $R$ on its own slot cut crossing at least $b$ edges. Assume [G379, one cut per summand](../../../../SOURCES.md#euclidean-prices), EXTERNAL-PREPRINT in the 24 November 2026 edition, over the complex field. With $`w=\log_2 q`$ sufficiently large, $`2\le d\le w^{1/3}`$, $`1\le b\le e\le2d`$ and $`L\le2^d`$, the **upper bound evaluated on the cheap vector** must already permit

```math
 \log_2 R\ \ge\ \tfrac12\sqrt{b}\log_2 q .
```

In particular for $`d=2t`$ slots in matched pairs, the $`2^t`$ orientations used to symmetrize a multilinear composition formula across the $t$ pairs qualify with $`b=e=t`$. Indeed polarizing each local square takes the average over exchanging the two slots in each pair. A list of $M$ products of forms linear in each block contributes rank at most $M$ **per orientation**. The polarized product of sums of $q$ squares is the equality tensor. For $`q=2^k`$ and $`t=\lfloor k^{1/3}/2\rfloor`$ this requires $`M\ge 2^{k\sqrt t/2}`$. One cannot extract those products at polynomial cost in $q$ by the stated rules from polynomial-size positive sources in $q$ with polynomial $m,D$. The alphabet here counts a whole slot index. Treating a Boolean bit as a slot of this size without paying the grouping cost is invalid.

The algebraic simulation is independent of G379. The numerical comparison uses that premise only. It also applies when different placements are tried on the **same** resulting vector. It makes no assertion about a price argument that uses real inequalities to find a large subspace, obtains an identity only on a smaller rank locus, uses higher word counts to choose directions, or invokes conjugation specific to a positive inner product.

## Adverse cases and transfer boundary

The first charged operation was to take two copies of the actual vector, identify their word indices locally and contract the common output label at the root. A joint rank $r$ at a subtree gives a bound $`r^2`$ for the squared table there, by multiplying the two expansions and summing the output index on the exterior. Moving that label instead costs a wire of its full dimension. On the source tree $f$ already has ranks at most $`S+1`$. On disjoint blocks with two separable nonnegative alternatives each, take their unary product roots as a real and imaginary part and multiply the complex numbers on a tree grouping blocks. The real and imaginary output coordinates give an exact real pair at linear amplitude cost in the displayed block sizes and at most quadratic compiled cost. Thus literal growth of the path count is misleading even before the complex relaxation.

The [earlier projection test](https://github.com/amcnamara/research-complexity/blob/ac3ec6a93c4782a325561964ef29d2cc8df898f1/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-scope/projection.md) preserves supports under fixed linear maps by changing magnitudes. The [optimized cut tests](https://github.com/amcnamara/research-complexity/blob/04b0b387252f636e6a411056314732a2681aa4a7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-scope/cuts.md) use separately feasible witnesses. Here nonlinear tests can use the actual magnitudes in a single bilinear lift. The [earlier composition reduction](https://github.com/amcnamara/research-complexity/blob/4948551ca0b389828869b660a573cf6a57ca6baa/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-paired-chain/profile.md) needs extra cancellation for formal coefficients. No assumption of this kind is made on real Boolean solutions here.

**Why positive sources matter.** If every strictly positive Boolean source had polynomial real simulation independent of precision, add a constant $`\epsilon\gt0`$ to any source at $`O(n)`$ extra cost and take $`\epsilon\downarrow0`$. At fixed size there are finitely many trees and bounded output counts and joint ranks. Pass to one tree with common budgets and extract a convergent subsequence of the real vectors by the length bound. Rank minors are closed. To compile, choose a basis of each subtree column span. Each parent basis function lies in the tensor product of the two child spans by expanding its two flattenings in bases extending those spans. Thus width $r$ and output count $m$ give $`O(n(r+m+1)^3)`$ amplitude edges before explicit squaring. This closure argument is already in the [stronger tilt comparison](https://github.com/amcnamara/research-complexity/blob/0669c5d9937e94db635d4e95c3d74c44fa842342/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-build/tilt.md). It does not turn an extraction requiring zeros into one valid at positive entries.

**Where the argument fails.** For $`f(A,B)=|A\cap B|`$ on two subsets of $[k]$, the $k$ product terms are compatible on the cut $`A\mid B`$. The support matrix there has rank at least $`2^k-1`$, as its complement is the $k$-fold tensor power of the invertible two-bit disjointness matrix. This only defeats the support-indicator initialization on that tree. The $k$ terms themselves are indicator squares. In general, if a different cheap complex bilinear vector vanishing off support is available, the sparse perturbation argument works with that base as well. Change global coordinates first so its $a$ coordinate never vanishes on the support, use $`c+as`$ of the required square length at each change and undo the frame at the end. A generic real plane works since its null directions span complex space and avoiding each orthogonality condition excludes a proper algebraic subset. No such cheap base is presumed on arbitrary supports.

## Checks and attribution

The shear is the classical orthogonal transformation along a null direction, compare [Gritsenko, Hulek and Sankaran, Section 3](https://arxiv.org/pdf/0810.1614#page=7). The sparse test resembles the absence of low-degree equations on ordinary secants, compare [Landsberg and Manivel, Lemma 3.1](https://arxiv.org/pdf/math/0311388#page=2). The coordinate proof here uses distinct words, allows high powers and keeps the prescribed lengths on a tree. Priority for this use is open.

[Lean](Probes.lean) checks the finite patch implication given switch coefficients, preservation of the form, recovery of the last coordinate and simultaneous parameter choice for nonzero polynomial pullbacks. All four axiom reports use only a subset of `propext`, `Classical.choice` and `Quot.sound`. The changes of coordinates, density, circuit counts and extraction theorem are hand arguments. No independent review is claimed. With the repository's Lean 4.19.0 and sibling Mathlib build, from the repository root run

```sh
ticket=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Probes.lean")
node graph/github_math.cjs "$ticket/probes.md"
```
