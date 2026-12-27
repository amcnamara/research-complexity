# When the supplied circuit settles the middle case

The ordinary input circuit is useful even though its variables are different from the sparse labels. Here is a sufficient condition depending only on a **single restriction of the left tests**. It yields unconditional polynomial bounds for overlapping and mixed families. This argument never evaluates an existential witness predicate as a gate.

Use [the extraction statement](statement.md) with $`1\le j\lt d`$ and write $`N=n+s+m+c+1`$. Recall $`B_x=P(x,0)\setminus R`$ and $`t=d-j`$. Suppose an ordinary DAG with $u$ gates, supplied the indicator of an outside word $B$, outputs $q$ candidate raw words $`z_1(B),\ldots,z_q(B)`$. Require just

```math
f(x)=1,\quad |B_x|\le t
\quad\Longrightarrow\quad
B_{z_i(B_x)}\subseteq B_x,\quad f(z_i(B_x))=1\quad\text{for some }i.
\qquad (10)
```

It suffices to give an exact preimage of the pattern, as shown below. Candidates can be wrong on arbitrary other inputs. One may require (10) just for true points of the sensitive set when using [(6)](extraction.md#using-the-supplied-one-not-source). The lists are nonuniform and may be designed after reading the whole system.

**Bound.** In (1) take

```math
g\le u+q(s+c+6m+3).
\qquad (11)
```

On input $B$ the ordinary circuit ORs over candidates the tests $`[B_{z_i}\subseteq B]\land f(z_i)`$. Use the given circuit on each candidate, the positive feature bank with the second argument fixed to zero and binary containment tests. The bound includes the required input complements. For a true $x$ in (10), every candidate realizing $`B_x`$ is itself true. Indeed [(3)](extraction.md#what-the-two-axes-force) gives

```math
f(x)=1,\ f(w)=0\quad\Longrightarrow\quad B_x\not\subseteq B_w .
\qquad (12)
```

For exactly the same reason the circuit must reject **every** subset of $`B_w`$ whenever $w$ is false. It therefore meets the weak tests in (1). Negative wires at this stage of the argument are ordinary inputs to the two-polarity simulation (4). The final circuit is entirely positive. The bound would work with any paid ordinary circuit for $f$. The one-NOT hypothesis supplies such a circuit and also the optional clipping in (6).

A distribution over ordinary candidate circuits of cost at most $u$ each suffices if for every required pattern in (10) the probability of a successful candidate is at least $`\eta\gt0`$. Take $`q=\lceil(1+t\ln(m+1))/\eta\rceil`$ independent samples. At most $`(m+1)^t`$ patterns matter. The expected number missed is less than one, so hardwire one successful list, with $qu$ in place of $u$ in (11). There is no factor for the number of raw assignments or a probabilistic output.

## Small lists with arbitrary overlaps

All the following properties concern the functions $`x\mapsto [i\in B_x]`$ outside $R$. Describe them after setting the other input to zero. Tests inside the anchor need no description, and behavior at pairs with both inputs nonzero can mix them arbitrarily subject to the original hypotheses.

**Few terms per selected label.** Suppose each of these tests is an OR of at most $h$ conjunctions of arbitrary raw sets, $`h\ge1`$. Overlap of different terms or tests is unrestricted. Then $`q=h^t`$ suffices. Sort the at most $t$ present indices by their order, using prefix counts. For each of the $`h^t`$ vectors of term choices, output the union of the raw sets in the selected terms. Empty slots contribute nothing. Invalid choices can contribute nothing as well. For an actual true $x$, one can take a satisfied term from each selected label. Their union $z$ lies below $x$ and keeps every selected label, so $`B_z=B_x`$ by positivity. One implementation uses $`O(m^2+qmnt+1)`$ binary gates. For each raw bit OR the rank-and-presence indicators for terms containing it at the specified rank, with term membership hardwired. Thus constant $h$ at logarithmic deficit suffices, even if both budgets are large.

**Arbitrary private computations.** For each outside test fix a support of raw coordinates on which it depends. At a pattern $B$ call a coordinate shared across the cut if it occurs in some selected support and in some unselected support. Suppose this happens for at most $`b_0`$ coordinates on the true words in (10). Each test may use arbitrarily many private coordinates in its own way. Then $`q=2^{b_0}`$ suffices.

Given $B$, mark the coordinates shared across this cut. Enumerate all assignments to the first $`b_0`$ marked coordinates in their fixed order and set any other marked coordinates to zero. Set an unmarked coordinate to one exactly when some selected label uses it. Take the assignment agreeing with the original $x$ on all marked coordinates. On a selected label the new input can only increase on its support. For an unselected label the new input can only decrease on its support, because any unmarked coordinate in it was cleared and every marked bit stayed fixed. Thus the pattern is realized exactly. Marking costs $`O(mn+n)`$, ranking by prefix counts costs $`O(n^2)`$ and forming the outputs costs $`O(qn(b_0+1))`$. This proves polynomial extraction if $`b_0=O(\log N)`$. Examples include disjoint groups with unrestricted internal gates, a common logarithmic set of shared raw coordinates, or a bounded number of shared coordinates per label with no bound on how many labels read each shared coordinate.

**Unbounded ORs.** When every outside test is an OR of any raw set, even with arbitrary overlaps, give one candidate. Set to zero all bits occurring in any unselected test, and set all remaining bits to one. This extends every realization and keeps unselected tests false. The ordinary map uses only $`O(nm+n)`$ gates. Combined with the preceding cases this covers, for example, both a bank of unbounded individual ANDs and a bank of unbounded individual ORs even when each test reads both copies before restriction.

## Why choosing one representative per label can fail

Take tests on three raw bits $`x_1,x_2,x_3`$ with outputs

```math
x_1\lor x_2,\qquad x_1\land x_3,\qquad x_3.
```

The desired pattern $101$ is realized at $011$. Taking the first term of each present test gives $101$ in raw coordinates, which activates the forbidden second label. The full list succeeds. This illustrates a failure of the single choice. The [next test](pairs.md) measures what demanding the weak separator for every supplied presentation would entail, even when the target itself is easy.

[Candidates.lean](Candidates.lean) verifies the union, cut and containment arguments and the selector and outside-count arithmetic of the next test. [The finite checks](preimages.py) cover 39,304 words for triples of two-term tests on three raw bits, 96,022 assignments on the resulting cuts and 4,096 cases for three ORs. In 3,810 of the two-term cases, choosing the first term of each present test missed the pattern.
