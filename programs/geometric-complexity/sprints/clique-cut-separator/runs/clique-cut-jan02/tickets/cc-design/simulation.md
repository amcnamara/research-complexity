# Removing the recursion from a small symmetric library

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author simulation · [Lean steps](Padding.lean) · [finite replay](padding.py)

**A standalone terminal must already do the work.** Suppose a random-member proof using a common symmetric triple covers every genuine grid input. Permit arbitrary choices of the triple, unlimited computation to find it and a different library for each input. If even after free permutations the library lists subexponentially many distinct singleton multisets, one can drop *all* transitions and separate the full grid using just polynomially many applications of its terminal test on padded arrays. The simulation is nonuniform in general. There are also explicit versions.

This gives a necessary condition on any proposed improvement that uses such a library. It permits inexpensive tests at ties. It does not rule out cheap standalone terminals or a short rule generating exponentially many different conditional values.

## Precise hypotheses

Use the [registered grid](../../../../MODEL.md#the-registered-test) with $k=3r$ and bit length $N$. Work at a larger root with $2r$ slots, $6r$ labels and the registered width there. Keep deleted labels at zero.

* A normalized state of size $s$ is safe if it has nonnegative means and pairs, the mass and degree equations and all cut losses nonnegative. At an internal state each $i$ with $`h_i\gt0`$ has one child of size $s-1$. Its row at $i$ is zero, $`h_j^{(i)}=z_{ij}/h_i`$ for $`j\ne i`$, and $`h_i z_{jl}^{(i)}`$ is symmetric in the three distinct indices, with zero contribution from an absent index. This covers any symmetric triple law with the prescribed pairs. It implies average recovery since $`\sum_i h_i z_{jl}^{(i)}=h_j\sum_{i\ne j,l}z_{il}^{(j)}=(s-2)z_{jl}`$. Thus safe leaves imply safety everywhere. No joint law across histories is assumed.
* The terminal accepts only safe states. Its input is the current labelled state, size and ambient size in a fixed encoding. The test is sound even away from the chosen history. Use for instance the primitive nonnegative integer pair array proportional to $z$, obtained by clearing denominators and removing the common divisor. Equivalently one may supply reduced rationals. Require the terminal on the short encodings below. It can use its own auxiliary variables. It cannot depend on unprovided witnesses from prior steps.
* Every genuine larger grid input in the construction has some complete proof with at most $M$ distinct **multisets** of singleton values among internal nodes. Count across all histories in that proof, with $M$ a bound at that size. Branches may choose different pair matrices with the same multiset at no cost in this count. Literal libraries of at most $M$ states up to arbitrary relabeling qualify. Convex combinations that generate additional multisets need separate accounting.

Put $`t=\lfloor r/2\rfloor`$ and $`R=\binom rt`$. If $`M\le R/2`$ and one terminal test on the indicated inputs has a real lift of size at most $L$, then

```math
                         p(n)\ \le\ \mathrm{poly}(n)(1+L).               \qquad (1)
```

The same implication holds for Boolean circuits with nonuniform choice of paths. For an explicit construction use $M+1$ prescribed paths when $M\lt R$ and a bound on $M$ is supplied, or just **one** prescribed path if terminal acceptance is invariant under arbitrary label permutations **and the tests are on the plain padding described below**, with a bound on labelled supports there. Another one-path case for the main construction is given at the end. All bounds on the larger size are evaluated, for example, at dimension $24r$. Since $`R\ge2^r/(r+1)`$, the hypothesis of (1) holds eventually for any subexponential $M$.

## How to make the remaining labels observable

Start with a nonzero nonnegative data array on $3r$ labels, normalized to $h,z$ as in the model. Add $r$ markers numbered $0$ through $r-1$, a disjoint set of $r+1$ fillers and $r-1$ unused labels. For a remaining marker set $A$ put

```math
 w_j=2^j,\quad C=2^{r+1},\quad H_A=C+\sum_{j\in A}w_j,\quad
 \alpha=C/H_A,\quad \beta_j=w_j/H_A,\quad \beta=1-\alpha .
```

The state $`P_A`$ has $`s=r+|A|`$ slots. On genuine inputs it has the following description.

* With weight $`\alpha`$ take a data mask and all remaining markers.
* With weight $`\beta_j`$ take all fillers and every remaining marker except $j$.

For every input use the formulas from this description. Data entries are multiplied by $`\alpha`$. A data label and a remaining marker have pair entry equal to the new data singleton, and data-filler pairs vanish. Filler means and distinct filler pairs are $`\beta`$. A remaining marker has mean $`1-\beta_j`$, pair value $`\beta-\beta_j`$ with a filler and $`1-\beta_j-\beta_l`$ with another marker $l$. Deleted and unused rows vanish. Thus for any data cut $S$ and one fixed filler $f$,

```math
                   F_{P_A}(S\cup\{f\})=\alpha F_{\rm data}(S).          \qquad (2)
```

No hidden masks are needed to form these states. In particular a forbidden cut stays strictly forbidden at every prefix.

## Why every marker-only history is forced

In a safe state a label $i$ with mean one has pair row $`z_{ij}=h_j`$ for every other $j$. Indeed the pair cuts give lower bounds and summing exhausts the degree. Two consequences are useful.

1. If $`z_{ij}=h_i`$, then revealing $j$ copies every pair involving $i$ away from $j$, scaled by $`1/h_j`$. For $`h_i\gt0`$, revealing $i$ forces $j$. Thus $`h_j z_{il}^{(j)}=h_i z_{jl}^{(i)}=h_i h_l^{(i)}=z_{il}`$. At zero mass the row is zero.
2. If a pair cut is tight, it remains tight after every positive reveal outside the pair, by nonnegativity and the [miss identity](library.md#what-the-recursion-may-do).

At $`P_A`$, reveal a marker $`j\in A`$. The singleton identities give exactly the means of $`P_{A\setminus\{j\}}`$, including $`1-w_l/(H_A-w_j)`$ at every remaining marker. Every data label forces $j$, so item 1 gives all pairs involving data. A filler $f$ forces every other filler $g$. Consequently

```math
 h_j z^{(j)}_{fg}=h_f z^{(f)}_{jg}=h_f h_j^{(f)}=z_{fj}=\beta-\beta_j
```

where all means and pairs in this calculation refer to the current padded state. All remaining marker-marker and filler-marker cuts were tight and stay tight by item 2. This covers every pair, proving that the child is exactly $`P_{A\setminus\{j\}}`$. Iterate without assuming uniqueness of the whole triple.

At depth $t$ the largest $r-t$ singleton means are exactly the marker means. Indeed $`|A|\ge2`$, every data mean on a genuine input is at most $`\alpha`$, every marker mean exceeds $`\alpha`$, and $`\beta\lt\alpha`$. Their sum is $`|A|-\beta`$. This recovers $`H_A`$ and hence $A$ by binary uniqueness. Even unlabelled states at distinct remaining sets must be distinct.

**Weaker statement without symmetry.** Assume the conditional singleton identities at each reveal and safe states with normalized one-sided comparison. Even if pairs can change, each marker-marker tie persists, forcing the same marker means by induction. Distinct remaining sets have disjoint collections of these means. Indeed $`C\le H_A\lt 2C`$, so equality of two ratios $`2^j/H_A`$ first forces the same $j$, then the same $A$. One multiset of $6r$ means can therefore serve at most $`6r/(r-t)\le12`$ remaining sets at depth $t$. This gives an exponential multiset requirement if every such prefix continues. It does **not** by itself give (2) for changed data pairs.

## The terminal-only lift

For each set of $t$ deleted markers choose its increasing order as one path. Test the terminal on the explicitly computed $`P_A`$ at **every** prefix from depth zero through $t$. Call a path unsuccessful if none of these tests accepts.

On a genuine input fix any promised proof. Every unsuccessful path reaches an internal node at depth $t$ because all prescribed reveals are positive and the terminal depends only on its explicit arguments. Distinct paths give distinct singleton multisets there. At most $M$ paths can be unsuccessful. On a forbidden nonnegative input all tests fail by (2). This uses soundness on the explicit states even when they are outside any proof.

If $`M\le R/2`$, choose $N+1$ paths independently and uniformly with replacement. For each required nonzero encoding the chance they all fail is at most $`2^{-(N+1)}`$. A union bound over at most $`2^N`$ encodings fixes one list that works for every input. This is an existence argument with no error on the grid. If an explicit bound $`M\lt R`$ is available, the first $M+1$ sets in lexicographic order suffice deterministically. Generation takes polynomial work per path.

Use the following cost accounting for $B$ paths.

* Decode the $d$ signed differences. Reject any negative entry and handle the all-zero array by a separate accepting branch. For positive mass set $`D=2\sum_{i\lt j}Y_{ij}`$. Multiply the normalized $`P_A`$ by $`DH_A`$. The data entries are $`Cr(r-1)Y_{ij}`$, data-marker entries $`Cr\sum_{j\ne i}Y_{ij}`$, and remaining entries are multiples of $D$ by nonnegative integers at most $`H_A`$. Each requires at most the old field width plus $`O(r+\log r)`$ bits. These fit the new grid at the root. Indeed doubling the slots more than doubles $d$ and increases $J$, and the old width itself dominates the additive cost. For the primitive encoding divide by the common divisor. Fixed-length binary arithmetic, including Euclidean division with at most twice the bit length in remainder steps per gcd since the larger operand halves every two steps, has polynomial gate and generation cost.
* Each branch uses the cube, gate constraints for the deterministic preprocessing, the nonnegative and nonzero guards and one copy of the terminal lift. This costs $`L+\mathrm{poly}(n)`$ inequalities. Binary inputs force the test bits. A Boolean terminal can itself be compiled this way. Include all input bits in the cube, including those that cancel.
* Form a convex hull of the branches by homogenizing every branch inequality and equation with a nonnegative scalar, summing the scalars to one and the input copies to the common input. The scaled cube forces each input copy at scalar zero to be zero even for unbounded fibers. At a binary input every positive branch must represent that same input. Thus no excluded corner can enter, and any successful branch suffices. This costs at most $`O((1+B(t+1))(1+L+\mathrm{poly}(n)))`$ inequalities. No branching on fractional selectors is assumed.

For explicit paths and uniformly generated rational terminals, the added coefficients have bounded bit cost, and generation time is polynomial overhead per copy in addition to the terminal generator. A nonuniform real lift has no implied bit bound. A fixed list of $N+1$ paths uses $`O(Nr)`$ advice bits as subset indicators. This proves (1) and its explicit variant.

## Plain padding and limitations

If labelled supports are charged, one can omit the background entirely. Append $r$ compulsory labels and $2r$ zero rows. A compulsory reveal copies every other pair by item 1. A cut on the original labels retains its exact loss. After deleting a subset of the compulsory labels the remaining ones are seen in the support. Even in any convex representation by states of singleton means in $`[0,1]`$, every positive atom inherits the exact ones and zeros. With fewer than $R$ such supports somewhere a prescribed path must hit a terminal. For a permutation-invariant terminal, every path has the same test at each fixed depth in this plain construction, so one explicit path suffices. **Permutation invariance alone does not remove the path choice for the weighted construction**, where even the means vary. One path also suffices there if the terminal gives identical answers for all marker sets of each fixed size on each data input.

Averaged recovery with the individual singleton identities still allows asymmetric pair choices. For instance use two compulsory labels and pick a uniform pair from $`\{23,45\}`$ or from $`\{24,35\}`$, mixing the two laws equally. After revealing the first compulsory label use just the first law, and after the second use just the second law. For every other reveal use true conditioning. The singles agree and the two changed contributions cancel in the average. The first reveal changes the pair on $2,3$ from $1/4$ to $1/2$. This violates triple symmetry. Likewise a split into many children preserving only their average can lose the copy conclusion on individual branches.

The simulation requires explicit multisets or the stated plain support budget. Even a single pure state, freely permuted and mixed, can represent all genuine states if the cost of specifying the mixture is ignored. A rule that generates changing supports, or a terminal that needs a record of earlier tests, requires a separate argument. No unrestricted bound on $p$ follows without the hypotheses. In particular the construction does not imply a price for other objectives.

**Checks and attribution.** [Padding.lean](Padding.lean) proves forced rows, copying under an implication, the marker update and separation, endpoint inheritance and the abstract counting injection. It uses an augmented diagonal equal to the singleton. [padding.py](padding.py) checks both encodings, multiset separation, asymmetric recovery and strict losses. The full induction, bit cost and lift construction are manual. The finite simultaneous selection argument uses the standard idea of [Adleman, Theorem I (1978)](https://mikael-monet.net/share/papers/adleman1978.pdf). The convex hull construction is [Balas's disjunctive formulation](https://www.sciencedirect.com/science/article/pii/S0166218X9800136X). The proof above includes both arguments in this setting. The proposed contribution is the forced conditioning reduction with adjustable marker weights and a single common list across the grid. Priority and independent verification are open.
