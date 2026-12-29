# The cost of sharing ternary pair observations

**TENSOR · bit-shared-transcripts · sharing · candidate.** There is one family of explicit locality-two prints of vertex length $`m=\Theta(r)`$ on which a Boolean circuit of $`O(r)`$ physical gates separates the colours. Every exact tree representation with $t$ adaptive ternary pair sums and binary bond $D$ satisfies

```math
(r+E)(1+t+\log_2 D)=\Omega(r^2).
```

Here $E$ counts **distinct pairs of data records** used on just the all-zero parameter path. Repeated appearances throughout the path count once. One can even count just the union of positions of the nonzero mixed coefficients between data sites. Thus polynomial bond and $`t=o(r)`$ force $`E=\omega(r)`$. For $`E=O(r)`$ every completion has exponential rank on some cut at sublinear depth. This excludes a transfer with constant overhead in explicitly computed record pairs, including one that shares every such computation. The family is fixed independently of the overhead constant.

There is also a price for computations that avoid materializing many pairs by combining sums first. At the balanced cut below let $`B_1,\ldots,B_\ell`$ be the mixed data matrices of the trits on the chosen path. If

```math
B_j=S_j+U V_j,\qquad
\left|\bigcup_j\mathrm{supp}(S_j)\right|\le E,\qquad U\text{ has }\rho\text{ columns},
```

then $`(r+E)(1+t+\rho+\log_2 D)=\Omega(r^2)`$. The decomposition is over $`\mathbb F_3`$ and can be chosen **after** the cut. It may instead use shared column summaries by interchanging sides. The same labels can serve many trits. Even a dense probe is covered when it has a cheap decomposition.

The unrestricted implication is open. An arbitrary Boolean circuit implementing a dense sum need not evaluate its mixed terms separately. And a polynomial overhead could already buy all $`\binom r2`$ pairs. Neither physical linear size nor polynomial size for a completely redesigned circuit has been identified with $E$. Here $`N=2m(2\lceil\log_2 m\rceil+4)`$ is the full explicit bit length, so $`r=\Theta(N/\log N)`$. Depth is compared with $r$, the scale in [bit-reached-rank](../bit-reached-rank/proof.md) at `e34a0292db91d516237b1c41cb8b847b8d03a2b4`. At fixed wiring, reading all truth bits would already take only $`O(m)=o(N)`$ trits.

## The family and its ordinary circuit

Fix $r$ a sufficiently large multiple of twelve. Choose 48 orders $`\pi_a`$ of $`[r]`$ as specified below. The independent variables are data $`x_j`$ and masks $`z_{a,i}`$, each at one literal truth-table position in its own successor record. Use the [program's mutual edge convention](../../../../../../CONTROL.md). The desired bit is

```math
F(x,z)=\bigwedge_{a,i}\neg\left(z_{a,i}\land
                    \bigoplus_{j\le i}x_{\pi_a(j)}\right).
```

Compute each running parity once, fan it out to the next parity and the masked test, and OR the violations before one negation. At most $`48r`$ XOR gates, $`48r`$ mask gates, $`48r-1`$ OR gates and one NOT gate suffice. Replacing XOR by a fixed bounded fan-in basis costs only a constant. This is one separator for the synthetic family, with every input wire accessible and unnecessary fields ignored. The orders are fixed nonuniformly. A fixed naming convention costs $`O(r\log r)`$ bits to list the circuit, including fan-in addresses. Each of the $r$ data inputs is essential, by activating just one test. The ordinary bounded fan-in gate size is therefore also $`\Omega(r)`$.

### Encoding the bit in one endpoint

Use two sorted distinct input names per coordinate and four truth bits. Pad unary and constant tables with ignored inputs. Use the guarded clock and backward mask of [bit-free-completion](../bit-free-completion/wiring.md#all-edges-including-those-at-malformed-states) at `f9c7593b67faacd18dd9c38bc887abf8d06cfa9c`. Here the registers evaluate a family of masked prefixes, with one physical occurrence of each parameter and a separate schedule to release the shared data.

Set $`L=r+11`$. Use clock coordinates $`c_1,\ldots,c_L`$. The successor sets $`c'_1=1`$, $`c'_2=c_1`$ and $`c'_{i+1}=c_i\land c_{i-1}`$ for $`2\le i\lt L`$. The predecessor shifts the clock left, appending zero. A register $u$ of stage $s$ has predecessor output $`u\land c_{s+1}`$ for $`s\lt L`$ and zero for $`s=L`$. Two padding coordinates output zero in both maps.

Use the following successor registers. Primes are next values. Every right side reads only current vertex coordinates. Initial subscripts zero denote the constant zero.

| Register | Stage | Successor value |
|---|---:|---|
| Data and mask banks $`X_j,Z_{a,i}`$ | $1$ | $`x_j,z_{a,i}`$ at padding address 00, zero at other addresses |
| Release $`A_{a,i}`$ | $`i+1`$ | $`X_{\pi_a(i)}\land c_i`$ |
| Prefix $`P_{a,i}`$ | $`i+2`$ | $`P_{a,i-1}\oplus A_{a,i}`$ |
| Violation $`V_{a,i}`$ | $`i+3`$ | $`P_{a,i}\land Z_{a,i}`$ |
| Running OR $`W_{a,i}`$ | $`i+4`$ | $`W_{a,i-1}\lor V_{a,i}`$ |
| Six levels of binary OR | $`r+5,\ldots,r+10`$ | Children in the previous level starting with the 48 final $`W_{a,r}`$ and 16 constant zeros |
| First vertex bit | $L$ | $`c_{L-1}\land\neg B`$ for the final OR register $B$ |

This uses $`242r+O(1)`$ vertex bits. Both the wiring and all entries besides the bank parameters are fixed. Writing the entire print takes $`O(N)`$ bit writes with indexed storage. No gate evaluation of the target is needed to construct a print.

For $`0\le k\le L`$ let $`v_k`$ have exactly the first $k$ clock bits set, correct register values through stage $k$ and zeros elsewhere. The schedule gives $`S(v_k)=v_{k+1}`$ for $`k\lt L`$. In particular the earlier data banks cannot turn on an unreleased XOR input. Both operands for a running XOR or OR become available together, and a masked test stays zero until its prefix is ready. The backward mask gives $`P(v_{k+1})=v_k`$.

Conversely a mutual tail satisfies $`P(S(v))=v`$. Its padding and last clock bit must vanish. For $`2\le i\lt L`$ one has $`c_i=c_i\land c_{i-1}`$, so the clock is a prefix of length $`k\lt L`$. All later registers must vanish, and each active register equals its recomputation on that tail. Induct on stage to get $`v=v_k`$. The entire graph consists of the stated path and isolated vertices. The all-zero vertex is a valid blue source with predecessor itself. There is exactly one other endpoint, and its first bit is $`F(x,z)`$. Correctness on these promised inputs imposes no constraint on any mixed answer.

### Orders that work for every tree

Pair consecutive positions $`(1,2),(3,4),\ldots`$ in a uniform random order. The resulting matching misses a specified pair of disjoint quarters with probability at most $`(3/4)^{r/8}`$. Expose partners of still-unmatched elements in the first quarter. At least $`r/8`$ exposures are needed, and until a hit the other quarter remains untouched. With 48 independent orders the union bound is $`3^r(3/4)^{6r}\lt1`$. Fix a choice with no missed pair.

Any partition with at least $`r/3`$ data sites per side has a crossing matching in the union of size at least $`r/12`$. A smaller maximal matching leaves two unmatched quarters. One order therefore has at least $`h\ge r/576`$ crossing consecutive pairs. This expansion step is related to the crossing matchings in [Bova, Capelli, Mengel and Slivovsky, Lemma 3](https://arxiv.org/pdf/1411.1995v3#page=8) for DNNFs and to [the earlier fixed wiring](../bit-common-trees/fixed.md#a-matching-after-choosing-the-topology) at `f90992fdf5beb8fc6144fab6c1637ee5170cade1`. The prefix tests below allow the two endpoints to come from **different** consecutive pairs.

## Observation and representation costs

Use [the ternary model](../bit-ternary-tests/proof.md#model-and-information-costs) at `a34a57f52c2a23aeea7aa1a7c23c9fe5da57fadd`. A step returns one complete trit, the sum modulo three of arbitrary functions of pairs of printed records. All repetitions, overlaps and adaptive choices are permitted. Only previous complete answers can affect the next probe, stopping, tree and tensors. There is no randomness or error. The wiring is free. Each leaf can use all raw bits once in any binary tree with tensors over $`\mathbb F_2`$. Sums of networks on the same tree at that leaf are allowed. $D$ is the worst bond dimension or sum of dimensions across such an edge. The scalar need only be correct on the reached promised entries. Contracting either side of an edge writes the scalar as a sum of at most $D$ products of a row function and a column function, including all cancellations.

At fixed wiring a literal pair table has 256 trits and two addresses. A list of $p$ occurrences costs $`O(1+p(512+\log m))`$ bits with delimiters, $p$ evaluations and at most $p$ ternary additions without reuse. One can coalesce repeated uses of the same pair in a sum, store a basis for the pair's functions and reuse both those functions and arbitrary partial sums. The lower bound counts each distinct cross pair **only once** across all the observed trits on the chosen path, charging nothing for the additions, other functions or other paths. It applies also to a DAG controller that merges histories, since we only use a single history. A literal dictionary supplying one or more pair functions per used pair must contain at least that many distinct entries. For a hardwired binary implementation with a distinct two-record computation per effective pair, each such mixed output needs a distinct gate depending on both records. Lookup in shared memory, an implicit table generator and factored sums require their own accounting.

The path carries at most $`\lceil t\log_2 3\rceil`$ bits of response information in a fixed-length index. Fully unrolling the controller would allow $`(3^t-1)/2`$ probe nodes and $`3^t`$ leaves. One dense tree costs $`O(ND^3+N\log(ND))`$ bits to list and $`O(ND^3)`$ field operations to contract. None of these unrolled counts is used as a lower bound on physical gates.

## Choosing the comparisons after seeing the probes

Follow $`x=z=0`$ through its $`\ell\le t`$ observations. On that leaf's tree, descend toward the child with the most data until first at most $`2r/3`$ data bits remain. Each side at that edge has at least $`r/3`$ data bits. Fix an order as above with $h$ crossing pairs.

Subtract the recorded answer of each probe from its sum. The resulting forms $`Q_j`$ have degree at most two over $`\mathbb F_3`$ in the parameters, since each record carries at most one Boolean variable. The joint condition $`Q=0`$ is equivalent to reaching this exact transcript by induction on the history. Partition just the data into row and column sites at the cut. Their mixed coefficient matrices $`B_j`$ are independent of all mask values. This uses the pair limit. A term involving a mask and a data site cannot also involve a second data site.

For any integer $`b\ge1`$, group the crossing pairs in order into $`g=\lfloor h/b\rfloor`$ consecutive groups of $b$, discarding a final remainder. In each group number the left choices $1$ through $b$ and the right choices $1$ through $b$. For the sparse part of the mixed matrices, choose **one common pair of offsets** $`(u,v)\in[b]^2`$ used in every group. Each sparse pair between available row and column sites is exposed by exactly one offset pair. Some offset pair exposes at most $`\lfloor E/b^2\rfloor`$ of them, including those joining different groups. Delete the row group of each exposed pair. There remain at least

```math
k\ \ge\ \lfloor h/b\rfloor-\lfloor E/b^2\rfloor
```

groups with no sparse interaction anywhere between their selected sides. The choice requires no assumption of independence between probes.

In each surviving group keep only its chosen two data bits and the mask testing the prefix through the end of that group. Pin every other free position to zero. Index the selected data by $`x,y\in\{0,1\}^k`$ and masks by $z$. The forced bit is now

```math
\left[\,\forall i\text{ with }z_i=1,\quad
                    \bigoplus_{j\le i}(x_j\oplus y_j)=0\,\right].
```

If the inactive pairs agree, this is equality of the two words. The first disagreement would violate an active prefix. Each mask will be pinned before taking a matrix minor, regardless of which side it lies on.

## Every completion pays

The [maximum-mask argument](../bit-ternary-tests/proof.md#the-heavy-mask-survives) applies with these new prefix conditions. The transcript indicator $`\prod_{j=1}^{\ell}(1-Q_j^2)`$ has ternary degree at most $`4\ell`$ and is one at zero. Take a mask of largest weight with a reached diagonal $`(w,w)`$. Vary both copies at each active position together. At inactive positions vary the mask only. These are affine substitutions of $k$ Boolean variables. A nonzero multilinear polynomial of degree $d$ on $k$ bits has at least $`2^{k-d}`$ nonzero evaluations, since a top-degree nonzero monomial keeps its coefficient under arbitrary assignments outside it. Multilinearizing does not raise degree. Every surviving variation preserves the mask by maximality. Thus one pinned mask gives at least $`2^{k-4\ell}`$ distinct reached diagonals with all inactive pairs fixed and equal.

After pinning, the residual trits have the form

```math
Q(x,y)=f(x)+g(U^\top x,y)
```

using $U$ restricted to the selected row positions. Indeed the only mixed terms are now $`x^\top U V_j y`$. Label each reached diagonal by $`(f(x),U^\top x)`$. Equal labels imply $`Q(x,y)=Q(y,y)=0`$. The largest class gives a genuine identity matrix on at least $`2^{k-4\ell}/3^{\ell+\rho}`$ indices, regardless of the completion. Therefore with $`a=\log_2 3`$,

```math
\log_2 D+(4+a)t+a\rho \ge \lfloor h/b\rfloor-\lfloor E/b^2\rfloor\qquad\text{for every } b\ge1.
```

Take $`b=\max(1,\lceil 2E/h\rceil)`$. The right side is at least $`h/(2b)-1\ge h^2/(2h+4E)-1`$. This proves both stated inequalities. For literal pair use take $`\rho=0`$. For polynomial $D$, either $`t+\rho=\Omega(r)`$ along a subsequence or $`E=\Omega(r^2/(t+\rho+\log r))`$ whenever $`t+\rho=o(r)`$.

## Formal coverage

[Selection.lean](Selection.lean) proves `chooseGroups` for the union of all sparse pairs, `prefixTest` for the prefix-to-equality restriction and `bond` for the exact power inequality with an arbitrary finite residual label type. The last theorem takes a reached starting diagonal, degree-two presentations of the varied trits, a row-label decomposition of the trits, and a binary factorization valid at every reached entry. It proves mask survival and the rank price together, using [the pinned ternary support lemma](../bit-ternary-tests/Support.lean). The order construction, embedding in raw positions, clock schedule, interpretation of physical operations, derivation of those hypotheses and logarithmic estimates are hand proofs. The guarded clock is also covered abstractly by [the earlier clock verification](../bit-free-completion/Clock.lean).

Use Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math project. Run from the checkout.

```sh
ticket="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-transcripts"
parent="$ticket/../bit-ternary-tests"
out=$(mktemp -d "$ticket/lean-build.XXXXXX")
export LEAN_PATH="$out:$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true --root="$parent" -o "$out/Support.olean" "$parent/Support.lean" &&
 ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$ticket/Selection.lean")
rm "$out/Support.olean"
rmdir "$out"
```

The three axiom reports and the parent's two reports use only `propext`, `Classical.choice` and `Quot.sound`. These are producer checks. Priority and independent review are open.
