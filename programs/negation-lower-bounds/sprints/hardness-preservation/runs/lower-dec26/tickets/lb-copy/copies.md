# Which coordinates survive a single comparison?

The [benchmark](../../../../../../../negation-bounds.md) has one increasing output $F$ on $n$ bits. Count binary AND and OR, and every unary NOT including at inputs, once each in a DAG with unrestricted fan-out and depth. Constants and wires are free. All computations are exact on the full cube. Logs are binary.

Two questions have different answers. How large can the blocks in an incidence table be? Can a proof recover the intact K3 seed as one comparison, for **every** possible ordered transcript? The second question has a negative answer even with unbounded overlap and arbitrary repetitions of a surviving variable.

## Capacity before testing the signals

Let $`K=2^q`$. Consider methods requiring $K$ possible residuals each with at least $b$ distinct independent coordinates. For each residual choose a set of $b$ representatives in the ambient input positions that are still free there. Count a tied variable once, discard constants, and count neither a gate nor its fan-out as an independent variable. A projection assigns one value or wire to each ambient position throughout a given test. Different tests may use different projections. Charge multiplicity in this table of **surviving** positions. If there are fewer than $K$ required blocks, or the method only needs one favorable member of an arbitrary list, the bound below on the minimum need not bound what it uses.

Let $P$ count positions used once, $S$ positions used at least twice, and $D$ the maximum multiplicity, taken at least one. Write $p$ for a lower bound on private representatives per block. Then

```math
Kp\le P,\qquad
Kb\le P+DS\le Dn-(D-1)P,\qquad
b\le p+\left\lfloor D(n-Kp)/K\right\rfloor .
\qquad (1)
```

Indeed $`P+S\le n`$ and summing multiplicities counts all entries. Equivalently a block width $b$ needs at least $`Kp+\lceil K(b-p)/D\rceil`$ positions. For $`1\le D\le K`$ this last condition is sufficient for the incidence table alone. Allocate $p$ fresh bits per row and cycle through a pool of $`s=\lceil K(b-p)/D\rceil`$ positions filling the remaining entries in row order. For $`b\gt p`$ we have $`s\ge b-p`$, so no row repeats and the maximum usage is at most $D$. Omit the pool for $`b=p`$. Some pool entries may also be private. The same inequalities apply with actual mean multiplicity on the shared positions in place of $D$ when $`S\gt0`$.

For a monotone bit on $b$ inputs take the OR of the conjunctions corresponding to its true sets. Monotonicity makes this exact. Including empty conjunctions and disjunctions via constants, at most $`(b+1)2^b`$ binary gates suffice. Hence an eventual lower bound exceeding every power of $n$ requires $`b/\log n\to\infty`$ on the lengths in question. A fixed exponent cap, or an infinite subsequence of hard lengths, needs its own quantifiers.

* For $`q\ge\log n-\log\log n-C`$ with fixed $C$, the private part alone is at most $`2^C\log n`$ per row in the minimum. Bounded $D$ makes the whole minimum logarithmic.
* For $`q=\lceil\log n\rceil-c`$ with fixed integer $`c\ge0`$, even $`D=O(\log n)`$ fails. The private minimum is at most $`2^c`$.
* In general the first escape for prescribed feasible $p$ in these ranges is $`D(n-Kp)/(K\log n)\to\infty`$ for the incidence table. This includes arbitrarily slowly divergent $`D\le K`$ at $`q=\lceil\log n-\log\log n-C\rceil`$ when $`p=0`$. A growing maximum on a few positions is insufficient if the total incidence stays $`O(K\log n)`$. A shared pool of $`O(\log n)`$ bits also fails even at complete reuse.

## The compatible diagonal

Use [Kardeş v1, §3, (6)](https://arxiv.org/pdf/2612.00464v1#page=7) with $`\varepsilon=1`$, the fixed seed choices, root and padding of the benchmark. For all sufficiently large lengths $`j\ge1`$. Feed the **same** $m$ distinct free bits to every seed copy in its original order. Set the root graph and padding to zero. Both recursive branches equal $`h_m`$ by $`\mathrm{Maj}(a,a,z)=a`$, so this is a genuine projection of K3 to $`h_m`$. It spends no gates. Repeating a row in a proposed extraction list leaves this same projection available. Equation (6) itself contains only $`2(2^j-1)`$ seed occurrences. Relabeling a test does not add occurrences.

The two independent branches in [Lemma 2.1](https://arxiv.org/pdf/2612.00464v1#page=4) can be set high and low at the same pivot. The diagonal cannot take these two opposite settings. Even the first signal reading one diagonal position varies there. Replacing the seed by the first coordinate gives the same diagonal identity for an easy control. Keeping the intact diagonal as a projection is weaker than recovering it after eliminating NOTs.

## A wider test than constant transcripts

A transcript records the bits **entering** the NOTs in topological order. At the first differing bit on comparable inputs, earlier NOT outputs agree and this bit is increasing. Thus the index $R$ in lexicographic order is increasing, with fewer than $`2^q`$ as its maximum. For an actual size-$`s`$ circuit, each comparison

```math
[2R+F\ge 2a+1]
```

costs at most $s$ positive gates. Freeze the NOT outputs according to word $a$ in the attained order. From the frozen output sweep backwards, taking OR with the frozen NOT input at a zero of the word and AND at a one. An earlier disagreement overrides all later values. Agreement throughout gives the output. Even cuts start at one. This is [Fathi, Lemma 7, pp. 8–9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). A disjoint OR of $K$ endpoint-preserving ballots illustrates the extra freedom. Starting at the all-zero input, try the odd cut at the current rank on the next free ballot with future ballots zero. All its yes inputs pass. Either it computes the ballot or a no input passes and advances the rank, leaving the output zero. There cannot be $K$ advances. This argument allows the rank to vary within the successful ballot.

Test a proposed extraction that uses only rank order and range to guarantee recovery by a single cut and a projection. Use the **same** adverse rank for every proposal, even proposals chosen after reading it,

```math
d=\lfloor n/K\rfloor,\qquad R(x)=\left\lfloor |x|/(d+1)\right\rfloor .
\qquad (2)
```

This is the [prior freezing obstruction](https://github.com/amcnamara/research-complexity/blob/c69c06a9db4e8258a1def6a9ee43707f16d80193/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual/faces.md#several-gates-including-adaptive-choices-of-faces). Since $`K(d+1)\gt n`$, the code fits. For $`K\le 2(n+1)`$ a prefix threshold table and binary search suffice in $`O(n^2+K+q)`$ gates. At each depth OR the active node flags conjoined with their split tests. Negate that signal once and route both signs to all child flags. This realizes the code at the NOT inputs, including later dependence. For larger budgets singleton layers already suffice. On a monotone image with constant code, at most $d$ positions can change between the images of the two corners. With arbitrary positive preprocessing of size $`P'`$ this gives the prior bound $`P'+(d+1)2^d`$ on the restricted increasing output.

For a **nonconstant** code, the odd cut is zero below weight $`a(d+1)`$ and one above weight $`a(d+1)+d`$. Its behavior on the intervening layers can be arbitrary for the next argument. Suppose it computes $g$ under a projection from $b$ essential inputs. Write $`u_i\ge1`$ for the number of wires assigned to variable $i$ and $`u_0`$ for fixed ones. Every yes input $y$ and no input $z$ of $g$ satisfy

```math
\sum_i u_i(z_i-y_i)\le d .
\qquad (3)
```

Indeed $`u_0`$ cancels between the two weights. No separate agreement of $F$ with $g$ is needed. In particular for a transitive $g$ with a yes point of weight $l$ and a no point of weight $`h\gt l`$, average (3) over their automorphism orbits. Each coordinate has respective means $`l/b,h/b`$, so

```math
d\ \ge\ (h-l)\sum_i u_i/b\ \ge\ h-l .
\qquad (4)
```

The same proof works with any two laws on yes and no inputs having the corresponding marginals. A sequence of positive wire projections is still a projection. The bound also applies to a comparison clipped on any single interval of span $d$, irrespective of how it is implemented.

## Cost on the actual seed

For $`h_m`$ the seed coordinates are indexed by the prime field. Translating all values of a witnessing polynomial by a constant preserves its degree bound and image cardinality, giving transitivity. The identity polynomial yields a yes input of size $`k=\Theta(\sqrt m)`$ for large $m$, when the degree cutoff $`c_0`$ is at least two. Zero is rejected, so transitivity and nonconstancy give essentiality everywhere. Choose a fixed $`0\lt\rho\lt1`$ so small that $`m^{c_0}\rho^{k/2}=o(1)`$, possible since $`c_0\log m=O(k)`$. A uniform subset of $`\lfloor\rho m\rfloor`$ points contains any specified witness with probability at most $`\rho^{k/2}`$. Union over at most $`m^{c_0}`$ polynomials gives a no input of that size. Consequently

```math
d\ge\lfloor\rho m\rfloor-k=\Omega(m),\qquad
q\le\log(n/m)+O(1)=j+O(1).
```

Here $`Q=\binom{\lfloor\sqrt{n/8}\rfloor}{2}=\Theta(n)`$ and $`j=\lfloor\log(Q/m)\rfloor`$. This excludes even a divergent additive improvement to $j$ by universally recovering this seed via one projected comparison, with **no limit** on input multiplicity, candidate count or adaptive choice. Recovery of a full recursive child also fails by composing with its diagonal. In contrast a single-layer majority bit on many variables meets the profile in (3) at span zero. The argument needs a genuine gap in the two weights.

This is an obstruction to a proof rule. The adverse prefix can be completed with a large monotone circuit for $F$, with no assertion of a small completion. The comparison may itself be expensive. A proof using joint small size, a different residual, or a combination of comparisons needs separate analysis. K3's lower budget is unchanged.

## Scope of the comparison with earlier work

At starting revision `2d76217fa92bb7381bb31c04595dfe1c016e2f4c` see [the disjoint baseline](https://github.com/amcnamara/research-complexity/blob/2d76217fa92bb7381bb31c04595dfe1c016e2f4c/programs/negation-lower-bounds/STRATEGY.md) and the unchanged prior freezing proof linked above. [Cruz, TR26-361, draft 5 December 2026, Lemma 1 and Theorem 2](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2) works on independent copies of an OR with each ballot zero at zero, adding at most $`\max(q-1,0)`$ binary gates to the binary count. His repair can change an unfrozen signal. [Nunley v1, §14, p. 24](https://hexagonmath.org/pdf/2612.04373v1#page=24) charges expected increments in a tree of literal tests with a prescribed distributional price. Here (3) constrains one successful comparison, without a prescribed update tree or a hard distribution. The projection obstruction and capacity examples are hand deductions. The recent manuscripts are external preprints. Priority and independent review are open.
