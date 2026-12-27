# How much probability is lost by keeping just the two counts?

**A ceiling for a specific inference.** Keep the real donor, YES catalogue and numerical budgets in [the mass bound](mass.md). Suppose the rest of the argument sees only the following properties of each accepted set $A$, plus a common law on such sets. Write $`\delta=2^{-128n}`$ and $`D=H+k+C`$.

* If $`\Pr_X[X\in A]\gt\delta`$, then $`|A|\ge2^{N-B}`$.
* Except on original donor mass at most $`\delta`$, each accepted donor $x$ has some mask $J$ changing membership at most $t$ times with $`|J|\le D`$ and $`|Z(x,J)\cap(A\setminus Y)|\ge2^{|J|-C-1}`$.

These necessary conditions follow from the global count and the [deletion argument](local.md#why-a-partial-splice-suffices). In particular the latter ends with $`j\le H+k+c\le D`$. The selected charge $c$ can be below $C$. Our lower example will have the stronger $`j\ge H+C+1`$ too. We allow arbitrary subsets satisfying these two summaries. Their realization by tape machines or matching path records is **outside the claim**.

Take $n$ running through powers of two, $`S=2^{21}n^3`$ and $`L=N`$. For each mixture of such subsets put $`\alpha=\mathbb E_A\Pr_X[X\in A]`$ and $`\rho=\max_{y\notin Y}\Pr_A[y\in A]`$. Let $F$ be the least factor for which $`\alpha\le\delta+F\rho`$ always follows. Then

```math
\log_2 F=(31/30+o(1))C .
\qquad (9)
```

This concerns the loss for the specified summaries and their fixed prices. It rules out a constant-error conclusion from those inequalities alone, even with a genuine success gap on the donors. In fact the lower example accepts every YES word in every component.

## Upper bound

Here $`P=n`$, $`k=\Theta(n^2\log n)`$ and $`H=\Theta(n^3\log n)`$. With $`e=\lfloor\sqrt{2nk}\rfloor+1`$, the bound $`Bk\le54eN`$ and the term $`2b\lfloor N/k\rfloor`$ in $B$ give $`B/N=\Theta(\sqrt{n/k})`$. Thus $`C=\Theta(n\sqrt H)`$ and $D$ is polynomial in $n$. Put $`R=\lfloor t/2\rfloor=\lfloor C/(30n)\rfloor`$. Then $`R\to\infty`$ and $`R\le k`$ eventually.

Every eligible mask is a union of at most $`R+1`$ intervals, each of length at most $D$. A start and length specify an interval, with one extra option for no interval. Thus in [(6)](mass.md#the-quantifier-on-the-false-positive) use at most $`(1+ND)^{R+1}`$ masks. This gives

```math
\log_2 F\le C+1+(R+1)\log_2(1+ND)
=(31/30+o(1))C.
```

## Matching example

1. **Separate centers.** With $`P=n`$ all coordinates of each field value are emitted. Two distinct donor polynomials can agree on at most $`K-1`$ row addresses by the root bound. Distinct image words therefore have Hamming distance at least $`N/n-K+1\gt 2D`$ eventually. The image $I$ has at most $`2^{nK}`$ centers. Both $`nK`$ and $D$ are polynomial in $n$.
2. **Separate masks.** Take $R$ groups of $`q=\lfloor N/j\rfloor`$ disjoint consecutive blocks each, with width $`w=\lceil(H+C+1)/R\rceil`$ and $`j=Rw`$. Thus $`H+C+1\le j\le H+C+R\le D`$. Select one block per group. The $`M=q^R`$ masks have at most $`2R\le t`$ changes. Their log count is $`R(n-O(\log n))=(1/30+o(1))C`$.
3. **Separate replacements.** Split $C$ into $R$ fixed integer lengths $`h_i`$ differing by at most one. Each lies between $`30n`$ and $w$. Prescribe a nonzero binary string of length $`h_i`$ at the beginning of the difference from $x$ on selected block $i$. The number $G$ of joint prescriptions satisfies

```math
G=\prod_{i=1}^R(2^{h_i}-1)\ \ge
2^C(1-R2^{-30n})\ \ge\ 2^{C-1}.
```

4. **One component per mask and prescription.** Include all of $Y$, which contains every center. For each center $x$, also include all words differing from $x$ only in the mask with the prescribed difference strings. This gives $`2^{j-C}`$ words there. Removing the entire YES catalogue discards at most half. Every donor satisfies the local density condition in every component. Each replacement word determines its center by distance. It determines the selected blocks by the nonzero differences and thus the prescription too. The NO portions are disjoint across components.
5. **Meet the global count.** There are at most $`|I|M2^j`$ words in the union of the full selected subcubes, including their centers. Even counting a forbidden length-$B$ prefix per such word leaves at least $`MG`$ unused prefixes. Indeed $`\log_2(|I|M2^j+MG)`$ is polynomial in $n$, while $B$ grows exponentially. Assign distinct fresh prefixes to the components and include every continuation of each assigned prefix. This gives at least $`2^{N-B}`$ words per component and preserves disjointness of their NO portions.

Choose a component uniformly, independently of the input. Now $`\alpha=1`$ and $`\rho=1/(MG)`$ exactly, since each component contains a NO word. Hence $`F\ge(1-\delta)MG`$, proving (9). In particular, eliminating the mask factor entirely would lose an exponential factor in $C$ even on this fixed source. Exploiting additional compatibility between the local choices could change this comparison.

## Test boundary

This proof is by hand. Run `python3 -B guards.py`. On a scaled 24-position system with two separated centers the script checks 81 components, disjoint NO portions, the global volume and the local count after subtracting a four-word catalogue. It also tests the actual integer parameter inequalities for the seven powers of two from 64 through 4096 as values of $n$. The asymptotic statement follows from the proof above. The script checks neither a path family nor a machine construction.
