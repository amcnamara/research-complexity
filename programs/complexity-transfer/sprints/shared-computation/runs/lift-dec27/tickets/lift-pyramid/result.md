# Two addresses suffice on the unchanged regular pyramid

**Candidate for the signed obligation.** Use the [original isolated formulas](https://github.com/amcnamara/research-complexity/blob/988086fc9d6a487dba20df829b85a6fce635d4ea/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/result.md) and give every input variable its own full Index table, including every helper. Alice has $N$ independent addresses, Bob $`Nm`$ bits, and the result is one clause falsified by the selected bits. There are no promises on either input, no randomness and no error. A field partition is a pointwise sum of rank-one matrices equal to one, with one answer on the entire support of each nonzero summand. Write $`\chi_K`$ for its minimum number of terms over $K$. Entries can be arbitrary.

| Side $n$ and fixed alphabet | Two addresses | Three addresses |
|---|---|---|
| Original isolated regular pyramid $`P_n^*`$ | $`2^{\Theta(n)}`$ over every field | $`2^{\Theta(n)}`$ over every field |
| Bare pyramid $`P_n`$ | Open here, with the limitations below | $`2^{\Theta(n)}`$ over every field |

[The reduction](rails.md) proves all three positive entries. It uses fixed functions on the two parties separately, and every surviving answer maps to a fixed source clause. The previous [elementary contour estimate](https://github.com/amcnamara/research-complexity/blob/988086fc9d6a487dba20df829b85a6fce635d4ea/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/paths.md) at 256 addresses on a smaller source supplies the only asymptotic lower bound needed. The site percolation input at four addresses can be avoided entirely. The regular binary result is uniform in the characteristic, even when two is zero in the field.

The number of variables is $`\Theta(n^2)`$ on either formula. The [previous full-product simulations](https://github.com/amcnamara/research-complexity/blob/988086fc9d6a487dba20df829b85a6fce635d4ea/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/result.md#one-narrow-proof-on-both-formulas) give $`O(n^2m^7)`$ nodes including sinks on the regular formula and [the direct simulation](https://github.com/amcnamara/research-complexity/blob/988086fc9d6a487dba20df829b85a6fce635d4ea/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/paths.md#the-relation-and-an-upper-bound) gives $`O(n^2m^3)`$ on the bare one. Thus the obstruction to polynomial conversion from reusable states to field partition count already holds at the first nonsingleton alphabet on this very regular input. Nothing is inferred from an absolute-mass estimate. Adding the other two components of the simultaneous formula changes the labels and still allows polynomial field count for fixed $m$.

## Why just keeping both positions fails

For the unsplit pair representation one might try the false bit

```math
w_v=1-u_v-v'_v+2u_vv'_v.
```

In odd characteristic, substitution in the raw path polynomial keeps a nonzero top coefficient on both bits of each site. On a bottom violation, the surviving monomials are contained in expansions of whole groups from the raw restricted support. This gives the same downward-closure **upper** bound on restricted rank as the [OR-group comparison](https://github.com/amcnamara/research-complexity/blob/988086fc9d6a487dba20df829b85a6fce635d4ea/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/groups.md), using hit probability $`1-m^{-2}`$. In characteristic two the quadratic coefficient vanishes. Already for one site the lift of $`1+u_v+v'_v`$ has rank $`1+2(m-1)`$ by the full-table rank formula, below $`m^2`$.

There is an additional obstacle even over the reals. Preserve all six independently addressed positions in a long word and require the split never to fail when that underlying raw triple is satisfied. Give each switch an arbitrary local map on each party, realized by one Index table, with no locality requirement on which inputs the maps can consult. The **exact minimum row alphabets** for the three switches in order, attainable simultaneously, are

```math
m^2,\qquad m^3,\qquad m^2. \qquad (1)
```

After $`k=2,3,4`$ positions, take $`\min(m^k,m^{6-k})`$ rows with all prefixes distinct and all suffixes distinct. For two of them choose a differing address in each half. Bob can make the first row match the word except at that suffix position and the second row match except at the prefix position. Keep everything else matching, using the independence of the tables. Exactly one flipped position changes a required parity in each row, so the triple is satisfied. The switch at this cut must be one on the first row and zero on the second. Indeed a fall anywhere except the unique mismatching block fails. Therefore no two such rows can use the same switch address. For the upper bound set the first two switches to the match indicators of the first two and first three positions respectively. Set the third to one minus the match indicator of the final two. A failure now requires a match of the entire word. These tests use the address tuples in (1). This calculation concerns a direct extension of **independent** parity positions. The center construction in [the reduction](rails.md#binary-lift-of-the-original-regular-pyramid) instead forces its two triggers to be mutually exclusive.

## A second obstruction for both original formulas

For the bare input at $`m=2,3`$ [the block rank bound](barrier.md) rules out any superpolynomial ratio of global rank to maximum legal rectangle rank when each block depends only on the decoded bits. Block dimensions, field and polynomial are arbitrary. Even a completely different polynomial cannot escape this bound on the **full** table matrix.

The regular formula itself has the same limitation at least for $`2\le m\le12`$. This illustrates why the actual exponential counts in the table do not conflict with the method limitation. Here are the details for any field.

Mark each formula variable independently with probability $`1/m`$ to obtain $A$. Suppose that, with probability at least one half on an increasing event, there is a pointwise cube identity in which each term uses positions inside $`A\cup P`$ for some $P$ from a fixed family $`\mathcal B`$ of polynomial size with $`|P|=O(\log n)`$. The identity may depend on $A$. As usual it must work on all assignments and each term must refine an actual clause violation. There is no restriction on how many terms are used.

In [the notation of (2)–(3)](barrier.md#exact-block-rank), multiply an arbitrary matrix polynomial $Q$ by this identity in the Boolean quotient and take the coefficient whose monomial omits $`T\subseteq A`$. On a term witnessing clause $e$, use the restricted $`Q_e`$ in place of $Q$. Any contributing monomial in $`Q_e`$ must contain every position outside $`A\cup P`$, since the cube does not use those positions. Its coefficient columns therefore belong to $`U_{Q_e}(A\cup P)`$. This proves the inclusion (3) there with the new family. The same positive association and conditioning argument gives the polynomial ratio, even for coefficients missing the top monomial.

For $`P_n^*`$ each parity position belongs to a class of interchangeable variables consisting of its representative, occurrence leaves and relays. These are physically distinct variables. Each site meets at least one raw internal rule for $`n\ge2`$, and this already gives eight leaves and eight relays per position. Call a logical site stored when both classes have a marked member. These events are independent across sites. The probability of an unstored site is at most

```math
p=1-\big(1-(1-1/m)^{17}\big)^2\ \le\ 1-\big(1-(11/12)^{17}\big)^2\lt 0.404 .
```

There are at most $`n^2 2^{h-1}`$ directed paths of $h$ sites, so for $`h=O(\log n)`$ chosen large enough the increasing event that none is entirely unstored has probability at least one half.

On that event query the marked positions. At each stored site take one predetermined marked member of each class, at other sites take the two original representatives, and use their parities as a provisional raw assignment. Start at a deepest false stored site if there is one. Otherwise start at the root, reporting a raw apex violation if true. From a false site read its children and follow a false child when available. A stored child below the starting site cannot be false. Thus the unmarked reads occur on one short downward path and its immediate children. This finds a provisional raw violation. As in [the tree upper bound](https://github.com/amcnamara/research-complexity/blob/988086fc9d6a487dba20df829b85a6fce635d4ea/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/result.md#upper-bounds-on-arbitrary-helpers), inspect the corresponding padded word or switch chain. If its apparent failure is masked by differing copies, read the entire involved implication chains and their private clauses. A disagreement anywhere within a class forces an actual edge or enforcer failure. This costs a constant number of additional positions since each class has bounded size. The argument allows inconsistent **marked** values as well as arbitrary other helpers.

The tree leaves give the required disjoint identity. A common family of extra positions consists of paths of at most $`h+2`$ sites with their children, including both representatives, together with the bounded neighborhoods of the possible final rules. There are polynomially many choices. The bare formula admits the same tree argument using single marked sites and the short-path estimate of [the block proof](barrier.md#averaging-and-the-quantitative-bound). The reductions proving (2) in [the routing note](rails.md) use a different smaller source and private input maps. Their successful rank tests need not be functions solely of the target's decoded bits.

## What still blocks two addresses on the bare input

Here is a barrier to replacing each three-choice exchange by an arbitrary exact **local** binary patch. Take a layered strip of the bare triangle with two designated top and two bottom positions in left-to-right order. Require ones to have successors throughout the patch, with no permitted internal failures or other exits. At the three Alice settings the required top signals are $`(d,0),(0,e),(0,0)`$, where Bob can supply either $`(d,e)=(1,0)`$ or $`(0,1)`$. Require the bottom signals in the reverse order. All other exits are zero. Each site may be an arbitrary binary Index choice by Alice from two Bob functions, with different functions at every site.

On the first row at Bob input $`(1,0)`$ there is a path of ones from left to right. On the second row at $`(0,1)`$ there is a path of ones from right to left. Since both take steps of size zero or one in the original horizontal coordinate, the paths have a common site. At that site, on the first row the other Bob input gives zero because all exits are then zero. The same holds with rows reversed. The idle row gives zero on both inputs. Thus this single site requires the three distinct Bob functions $`(1,0),(0,1),(0,0)`$, impossible with two choices. This rules out even a long exact replacement under these boundary conditions. The center of the three-address construction attains the required three choices. The regular construction uses an additional coordinate at that site.

There is also a cost for relaxing a designated center simulation to allow signed weights. Take $k$ independent triples of choices $`0,d,e`$ with **all four** data pairs available per triple. Allow extra private row and column indices and a weight matrix $H$ over any field, summing to one over those extra indices for each original input pair. Demand that on every nonzero entry of $H$, each chosen value is realized by one designated binary Index site, with arbitrary separate maps of the enlarged inputs. Then

```math
\mathrm{rank}\,H\ \ge\ (3/2)^k. \qquad (2)
```

The product of the complements of the realized site values has rank at most $`2^k`$ by expanding by the tuple of chosen binary addresses. Multiply it entrywise by $H$ and sum out the additional indices. The resulting matrix is the tensor power of the matrix with rows $`1,1-d,1-e`$, of rank three over every field. Summing rows and columns cannot raise rank, and an entrywise product costs at most the product of the ranks. This proves (2). This estimate requires independent copies and exact agreement at the designated centers. It makes no claim about encodings with correlated choices, global rearrangements, or unrestricted lower bounds against other reductions.

### A restricted-table experiment

On the bare binary lift, keep only tables with complementary entries. This is a legal subset. In false-bit coordinates the inputs give $`w=x\oplus y`$. For the old [path polynomial](https://github.com/amcnamara/research-complexity/blob/988086fc9d6a487dba20df829b85a6fce635d4ea/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/paths.md) the full row and column matrix on this subset is convolution by $P$. Away from characteristic two the character basis diagonalizes it, so count the nonzero unnormalized Walsh sums over that field. In characteristic two, translations span all functions for the global matrix. The sum of the values of $P$ equals its full multilinear coefficient, one modulo two. Squaring the convolution operator yields the identity since distinct ordered pairs cancel and each group element is its own inverse. For a leaf restriction we instead compute the translation span by direct elimination. As before, fixing an address and the required value realizes its rank, since the restricted polynomial ignores that position.

The entries below give global rank divided by largest leaf restriction rank **as a fraction of two counts**. Root and internal terms vanish. Reflection exchanges the two ends of the row.

| Side | Characteristic two | Characteristic three | Characteristic zero |
|---|---|---|---|
| $2$ | $`8/2`$ | $`6/2`$ | $`8/2`$ |
| $3$ | $`64/12`$ | $`54/12`$ | $`64/12`$ |
| $4$ | $`1024/136`$ | $`800/146`$ | $`1024/146`$ |
| $5$ | $`32768/3624`$ | $`26070/4080`$ | $`32768/4224`$ |

These finite numbers do not settle growth. Nor does the full-table rank ceiling automatically pass to these restricted columns. The remaining decision is whether the original bare binary relation admits a subexponential exact partition, or a lower test that survives the two limitations above. A test on restricted inputs or a different reduction must still handle every permitted output.

## Comparison and verification

The [previous comparison](https://github.com/amcnamara/research-complexity/blob/988086fc9d6a487dba20df829b85a6fce635d4ea/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/comparison.md) gives the field and terminal conventions of [Göös et al., ITCS 2019, Theorem 6](https://doi.org/10.4230/LIPIcs.ITCS.2019.38) and [Pitassi and Robere, STOC 2018, Definition 2.11 and Appendix](https://www.cs.toronto.edu/~toni/Papers/pr-stoc18.pdf). The former uses a growing Index alphabet for its field count statement. The latter's canonical outputs include certificate addresses. Here labels need only the clause, every legal clause is accepted and one term must carry its fixed label everywhere. The comparison with [de Rezende et al., v1, Lemma 4.2 and Appendix A](https://arxiv.org/pdf/2001.02144v1) concerns reversible moves and degree-based rank estimates. Our construction leaves the small-alphabet target intact and uses a larger alphabet only in the **source**, with an explicit linear side increase. The previous OR grouping and explicit address encoding changed the formula. The quantitative block ceiling explains why just applying another decoded polynomial to the target can fail.

I checked the program and history index for pyramid partitions, pebbling rank, downward closure and reversible pebbling, and searched the literature on small gadgets, pyramid lifting, span programs and XOR. These checks build on the [preceding comparison and citation searches](https://github.com/amcnamara/research-complexity/blob/988086fc9d6a487dba20df829b85a6fce635d4ea/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/comparison.md#attribution-and-priority). Local historical vectors were stale, so the indexing check used lexical matches. This is a candidate, with priority unresolved. The earlier result is my own work. None of this is an independent review.

[The switch tests](prices.py) check all local match patterns and the forced row classes at two and three addresses, and evaluate the copy estimate with exact fractions. [The restricted-table check](xor.py) gives the ranks above. [Lean](Patch.lean) proves the forced intersection and two-choice contradiction assuming the transmitted paths and off-input zeros. The conversion from boundary conditions to paths and the signed weight argument remain written proofs. [The routing note](rails.md#verification-scope) and [the rank note](barrier.md#scope-and-verification) give the coverage of their own tests.

From the repository root run

```sh
set -eu
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-pyramid"
for check in stacks rails prices xor
do
    python3 -B "$work/$check.py"
done
node graph/github_math.cjs "$work"/*.md
node --test graph/test_markdown_math.cjs
```

From the root with the pinned sibling Lean 4.19.0 checkout run

```sh
set -eu
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-pyramid"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for file in Stacks Rails Patch
do
    lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/$file.lean"
done
```

The nine printed declarations use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The complete embedding, column-space identity, probability estimates and conclusions about term count are hand arguments.
