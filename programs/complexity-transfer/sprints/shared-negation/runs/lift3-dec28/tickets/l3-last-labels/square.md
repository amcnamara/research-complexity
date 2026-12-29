# A single square against all runs, even with changing local groups

**Candidate elimination for reuse.** In [the fixed experiment](charge.md) take any preliminary one-sided removals at joint polynomial price. The following class of last-label decisions fails on the remainder **at every polynomial list length**, with no assumption on the number of runs, error multiplicities or true score values. Labels may use a different set of raw counts, affine ranks and nonlocal comparisons on every test. There is a restriction on the nonlocal sides they can use together. For two new arbitrary partitions per test use [the separate load bound](charge.md#what-the-scale-excludes).

## The allowed dependence

Use the $`m=\Theta(P)`$ data owners and eight marked ports per owner in [the installation](comparisons.md#the-laws-and-the-analytic-test). Allow all unmarked data and the final deferrals. For the entire decision choose any two balanced partitions as there. A question compares to zero a sum of arbitrary real functions on single sides of either partition and arbitrary real terms on subsets of the marked ports. Every term can additionally use unmarked data. The functions can be signed. Reversing which inequality owns the ties is allowed.

The interaction graph of a collection of terms joins distinct owners occurring together in a term, with side functions excluded. Each graph allowed below has at most $DP$ edges, with $`D\ge1`$ possibly growing. A predeclared menu of $`N\ge1`$ such graphs must contain the edges used, meaning one graph from it suffices for each indicated collection. The choice can depend on unmarked data, prior replies and circuit design. The menu itself is fixed before the installation chooses the paths. Individual supports need no common refinement. One larger graph may cover many collections.

In each of $`S\ge1`$ stages the decision may do both of the following, based on all previous stage replies.

1. Make up to $q$ adaptive questions. Along **one path** the union of the interaction edges must fit in one menu graph. This stage can determine the score from the transcript and the unmarked data. Arbitrary further functions of the replies are allowed.
2. Read the complete last true index of an ordered list with a default. Across the list allow a total of $`T\ge1`$ alternatives plus the default. A label may be an OR of any of its alternatives. Each alternative may have arbitrary conjunctive tests on individual sides and local supports, and **one** final real comparison as above. The local supports of its conjunctive tests and final sum fit together in one menu graph. Different alternatives can use different graphs, even in one label. The next stage can use the full winning index and all earlier question replies to choose any next tests from the allowed class.

A signed output is an arbitrary function of this history and unmarked data. The requirements only concern the proposed dependence on the hard family. One can describe a computation even just on these words, including by a more economical ordering giving the same decision. No list or exposure is supplied to the physical circuit.

Then correctness implies, with a constant independent of $D,N,S,q,T$,

```math
       D S^2\big(1+q+\log_2(2N)+\log_2(2T)\big)=\Omega(P).            \qquad (6)
```

If all collections fit in a **single** graph, the stronger conclusion is

```math
                   D S(1+q+\log_2(2T))=\Omega(P).                    \qquad (7)
```

The two regimes differ because the common graph can be dealt with once. If a physical realization already breaks one of the description bounds, (6) charges that resource only. It gives no price deduction by counting hypothetical copies of shared gates.

### Examples at the requested scales

* In the one-score case use $S=1$. One score can use $o(P/D)$ real comparisons on each path. With $`\log_2(NT)=o(P/D)`$ there is **no** such list. This excludes the upper midpoint and endpoint and even lists permitting $`\ell+O(1)`$ NOTs through the proposed conversion. This conclusion is separate from a lower bound on arbitrary signed circuits.
* Each alternative may include an entire earlier record of ordinary two-sided bits on the fixed partitions. Guess its values and verify them by side tests in chronological order. At most $b$ bits cost at most $`2^b`$ alternatives per label. Likewise a local integer sum whose subsums on arbitrary subcollections have polynomial range, for instance raw counts or sums of bounded-group affine dimensions, can be read in $`O(\ell)`$ bits **on the square below** after fixing that alternative's cover. Thus $`o(P/\ell)`$ adaptive sum reads per label are allowed at constant $D$, provided their path unions fit the menu. Count possible answer paths and any cover disclosures as in the proof. A polynomial number of labels may use completely different groupings. Earlier label values selecting a veto must be included if consulted. An extra unlimited-precision comparison can end each alternative. Merely having a polynomial final range does not imply the stated subsum bound.
* With polynomial $N,T$, $`q=O(\ell)`$ and $D=O(1)$, even adaptive selection by previous **whole winning indices** requires $`S=\Omega(\sqrt{P/\ell})`$. With a common graph the bound rises to $`\Omega(P/\ell)`$. These estimates allow a polynomial number of earlier replies to define many histories, subject to the one predeclared menu bound. For groupings of size $B$ with $O(1)$ groupings per collection, fixed ports per vertex give $D=O(B)$ by summing squares of group sizes. The single-list exclusion for polynomial menus and $`q=O(\ell)`$ continues through $`B=o(P/\ell)`$. These conclusions hold on every sufficiently large order at every fixed polynomial gate degree. No restriction to a particular saving or subsequence is needed.

## Placing the common product

Use [the data identity](comparisons.md#the-laws-and-the-analytic-test) with both control filters deferred on the entire permission and padding cube. Fix the successful small pieces and one such choice of controls. Use two opposite cells of the **fixed** partitions. As in [the path proof](comparisons.md#a-common-experiment-before-any-grouping-is-chosen), find $`\Omega(P)`$ pairwise vertex-disjoint paths of bounded length joining disjoint sets of eligible owners, with two usable symbols on the indicated side at each endpoint. This time do not avoid any one interaction graph. Contract these paths and distinguish their contracted vertices. The contraction is connected, has bounded maximum degree and still has linearly many distinguished vertices.

For any integer $`K\ge1`$ with $K=o(P)$ there are $`d=\Theta(P/K)`$ disjoint connected clusters of $O(K)$ owners, each containing at least $K$ possible senders of one color and $K$ possible receivers of the opposite color from the distinguished pairs. Indeed root a spanning tree of the contraction. Remove a deepest subtree with at least $K$ distinguished vertices. Each child has fewer than $K$ and the degree is bounded, so the removed subtree contains $O(K)$ distinguished vertices. Repeat until fewer than $K$ remain. This gives $`\Theta(P/K)`$ disjoint subtrees. Since their total size is $O(P)$, at least half have $O(K)$ vertices. Expand the contracted paths, keeping just those smaller trees. This reasoning also works at $`K\le cP`$ for a sufficiently small constant $c$.

In each cluster independently choose one of its $K$ senders and one of its $K$ receivers uniformly and independently. Connect them by a simple path in the cluster. The endpoints need not have belonged to the same original pair. The paths are vertex-disjoint, so the same physical transmission rules apply. Fix a separating form at each chosen endpoint and vary its symbol between its two designated values, using the form output as the independent bit. Fix everything else. Thus on one product of two $d$-bit strings $x,y$ all unmarked inputs and compensation are fixed, and the required sign is

```math
                         (-1)^{e'+x\cdot y}.
```

On either partition a side sees only one string. The singleton charge, membership in the two full closures and regional disagreement are exactly as in the installation. This is a choice of actual required words after the menu was given. The random sampling selects the obstruction and grants no coins to the decision.

## One small cover per graph

For any one proposed graph the probability that the selected owners induce a matching of size $t$ or more is at most

```math
       \binom{\lfloor DP\rfloor}{t} K^{-2t}
                 \le \left(\frac{\mathrm e DP}{tK^2}\right)^t.      \qquad (8)
```

A specified matching has $2t$ distinct endpoints. Two in the same sender pool or receiver pool are impossible, and all other required choices are independent. At fewer than $t$ matching edges a maximal matching gives a vertex cover of fewer than $2t$ owners by taking its endpoints.

To prove (6), suppose along a subsequence its left side is $o(P)$. Choose $`K=\lceil A D S\rceil`$ and $`t=\lfloor\eta d/S\rfloor`$, with $`\eta`$ a small fixed positive constant and then $A$ sufficiently large. We have $K=o(P)$, $`d/S=\Theta(P/(DS^2))`$ tending to infinity and $`\log_2 N=o(d/S)`$. The base in (8) is at most $1/4$ for large $A$, since $`d\ge c_0P/K`$ with fixed $`c_0\gt 0`$. Hence there is **one** square with a cover of fewer than $2t$ selected owners for **each** menu graph at once. The cover may differ with the graph. Fixing the bits of that cover makes every local term in its collection a function of at most one remaining bit and constants. Multiple changing ports at one owner are determined by that one bit. It follows that every sum in the collection is now a sum of two arbitrary side functions. Every conjunctive local test becomes one-sided.

For (7) instead suppose its left side is $o(P)$, use $`K=\lceil AD\rceil`$, $`t=\lfloor\eta d\rfloor`$ and one common graph. Fix those cover bits once at the very beginning. They shrink either side by a factor at most $`2^{2t}`$ and require no later fixes.

## Controlling adaptive comparisons and lists

Start each stage on the current nonempty rectangle, with uniform independent sides. All earlier stage outputs are fixed.

**Questions.** Some path of at most $q$ binary replies has density at least $`2^{-q}`$ there. Take its menu graph and intersect that path with an assignment of the cover bits, retaining density at least $`2^{-q-2t}`$ relative to the original rectangle. In the common case set the per-stage $t$ to zero from here on. To verify the proposed path, check these bit assignments and the indicated comparisons. With that cover hardwired, comparison operands separate. Verifying the cover itself only takes two local tests. The [median argument](comparisons.md#a-common-experiment-before-any-grouping-is-chosen) on this product simulates the $q$ comparisons with four ordinary bits per trial and probability of timeout at most $`2^q(3/4)^n`$ after $n$ trials. Choose $n=O(1+q+t)$ to make this less than half the retained density. Consequently a successful ordinary transcript gives a rectangle of density at least $`2^{-O(1+q+t)}`$ in the original rectangle. In particular **each** side retains at least that fraction. The whole adaptive question path is now fixed. We did not assume in advance which aggregate supports it would choose.

**List.** Within this rectangle expand each alternative over all assignments of its own cover, imposing the assignment itself by local tests. With these substitutions each alternative accepts on a rectangle intersected with one comparison of arbitrary left and right functions. Such a restriction is one comparison on the full current rectangle, setting ineligible left values sufficiently low and ineligible right values sufficiently high in the convention left at least right. Domains are finite. This yields at most $`M=T2^{2t}`$ comparisons in the original priority order. Take the most important first, retaining its original index. A union of several alternatives for a label is represented by consecutive entries.

Here is also a precise extension for the integer sums in the examples. First guess the entire successive sum record, with at most $`2^b`$ possibilities if its total description has $b$ fixed bits. This fixes its menu graph. After guessing the cover, check each sum by guessing the two side contributions and testing each locally. If all these extra guesses together cost $b'$ bits, replace $T$ by $`T2^{b+b'}`$ in this argument. The cover is paid only once per complete record. This uses bounded partial sums for the actual side assignments, including contributions fixed by the cover. The method cannot read an arbitrary exact real sum with this accounting.

Apply the sorted-corner argument from [Chattopadhyay, Mahajan, Mande and Saurabh, v1, Lemmas 16 and 17](https://arxiv.org/pdf/1901.05911v1#page=5). For side sizes $a,b$ set $`u=\lceil a/(M+1)\rceil`$, $`v=\lceil b/(M+1)\rceil`$. In the current row and column sets take the $u$ largest left and $v$ smallest right values for the next comparison. If even the worst of these pairs passes, this whole box has that first winning index. Otherwise delete only the first $u-1$ rows and $v-1$ columns in those orders. On all remaining pairs this comparison fails, including ties in the prescribed convention. After $M$ failures there are still at least $u,v$ rows and columns, with the default winning there. This preserves **the winner itself** even through erroneous earlier votes. It applies to arbitrary real side functions because it uses only the order within each separate comparison.

The loss per side for one entire stage is thus a factor at most $`2^{O(1+q+t+\log_2(2T))}`$. Subsequent stages may be selected from their full histories. Under the contrary scaling for (6), after $S$ stages each side has size at least $`2^{d-O(\eta d)-o(d)}`$. For (7) the single initial cover costs at most $`2\eta d`$ bits and all stages together cost $o(d)$. The absolute constants in the simulation do not depend on $`\eta`$ or the cluster size. Choose $`\eta`$ sufficiently small. The final rectangle has area greater than $`2^d`$, with the answer fixed. Orthogonality of the inner-product matrix bounds each monochromatic area by $`2^d`$ since its area cannot exceed $`2^{d/2}`$ times the square root of that area. This contradiction proves both bounds.

The finite [rectangle tests](rectangle.py) exercise ties, changing priority, joint and separate covers. [Rectangle.lean](Rectangle.lean) checks the two corner consequences, remaining sizes and multiplication of stage losses. The installation, random choice, conversion of comparisons and asymptotic bounds are mathematical arguments.
