# Even the full collection of small tables can forget the choice word

Use the [synchronized duplicate control](choices.md#stronger-test-for-synchronized-passes), with its stated equal-duration and reset hypotheses. Fix any integer $`C\ge1`$ and put $`K=C(j+1)`$. At sufficiently long suffixes there are **two rational mixtures of true squares**, at one inventory, with the following properties.

* They have disjoint sets of chronological duplicate words.
* Their complete named tables **with ties** agree through $K$ queries, including the probabilities of all overlaps and tie patterns.
* Adding [only opposite-colour comparisons](opposite.md) distinguishes the induced tables at a level at most $`3H`$.

This rules out recovering the original choice law from the entire collection of tie tables, even allowing a constant-factor change of the levels. It does not rule out existence of some consistent lift. Each example has at least two lifts.

## A polynomial on the choice bits

As before there are $`h=H-1`$ independently selectable duplicate passes, with binary choices $`z_1,\ldots,z_h`$. In fixed cell coordinates all differences are confined to intervals $`I_i`$ of rows separated in cyclic distance by more than $`10(2R+1)(K+1)`$. Fields in $`I_i`$ depend only on $`z_i`$. Use the true ties and uniform allowed renaming for each word. All roles in the graph can be indexed by the cell and a fixed slot, with the isolate separate. Letter changes move side leaves on their arms without changing the roster of slots. The shortened tail is at the same corner. Winner classes are fixed.

Consider one named answer at a fixed set of at most $K$ queried names. We describe its probability as a function of the word. For each **distinct displayed name** take a variable ranging over actual slots of its class, including the isolate convention. Use one local constraint per ball requiring it to equal exactly the rooted induced ball at its assigned centre. Require the indicated ties and nonties on the queried checked roots. Require global injectivity on distinct displayed names. Divide the number of maps satisfying these tests by

```math
 \prod_\gamma (n_\gamma)_{d_\gamma},
 \qquad (a)_b=a(a-1)\cdots(a-b+1).
```

Here $`n_\gamma`$ and $`d_\gamma`$ count available slots and distinct displayed names of class $`\gamma`$. Infeasible populations just give zero. Each allowed injective map has the same probability of being the inverse renaming on that set of names. There is no further automorphism divisor because these are maps on the actual observed labels.

Apply inclusion-exclusion to the disequalities of slots and to the nonties of queried checked roots. Thus each term just counts maps satisfying the local ball constraints and some positive slot equalities and row equalities. This is the elementary injectivity expansion used, for example, in [Curticapean, Dell and Marx, pp. 6–7](https://arxiv.org/pdf/1705.01595#page=6), here with extra relation tests. Group the ball constraints into connected components, joining two when they share a variable, an imposed slot equality, or a positive tie. Counts multiply over components, since other variables of these maps may coincide. Tests involving only the isolate are constant or impossible. In a nonzero component one cannot join it to a nonisolated ball by equality or by a tested tie.

For a connected factor involving $l$ ball constraints, each fixed assignment of slots has either zero contribution or all centres within cyclic span $`(2R+1)l`$ on a suitable unrolling. Indeed a tie costs zero row difference, and a shared slot or equality costs at most $`2R`$. Follow a spanning tree. These bounds on assigned coordinates are independent of the bits. Deciding the ball conditions, including all edges at the boundary, uses only the centre intervals of radius $R$ in row distance. Thus for this assignment at most one variable interval can matter, uniformly in the word. Summing over assignments makes each connected factor an affine function of the bits, even though different assignments can use different bits. No support on a selected set of true tapes is being inferred here. This is just counting renamings of each true square separately.

## Fix small factors and cancel the rest

Choose a constant $r$ such that $`K/(r+1)\le h/16`$ for all large suffixes. Connected factors involving at most $r$ balls have only finitely many forms up to renaming since $R$ and the alphabets are fixed. Each count is an integer at most $`n^{O_R(r)}`$. Keep the vector of these counts and the actual unannotated histogram, also of constant dimension. Some fibre has at least $`2^h/\mathrm{poly}(H)`$ words because $n$ is polynomial in $H$. On this fibre every probability described above is a polynomial of degree at most $`\lfloor h/16\rfloor`$ in the bits. Indeed the factors of size at most $r$ are fixed, and every other affine factor consumes at least $`r+1`$ of the $K$ balls. This argument covers arbitrary repeated names in different balls, all tie equivalence classes, and restrictions to all smaller numbers of queries.

The number of squarefree monomials through this degree is at most

```math
 \sum_{i\le h/16}\binom hi
 \le 16^{h/16}(17/16)^h\lt 2^{h/2}.
```

Evaluate them on the fibre, including the constant one. Since there are more words than monomials, the columns indexed by words have a nonzero rational dependence. Separate its positive and negative parts and normalize by the common positive mass. We get probability laws on disjoint sets of words agreeing on every displayed probability. Both mixtures keep the same conditional inventory since each whole graph has it. In particular there is no signed local law in the conclusion.

## A distinguishing observation

The number of marked first-column roots is fixed by the common histogram, as the mark is read from the unannotated ball. Call it $M$. There are at most three per pass, so $`M\le3H\le K`$. Request any $M$ distinct losing names. The event that they are all marked has positive probability and on it the list is exhaustive. With the opposite-colour directions its colour sequence is fixed, even if equal-colour names are permuted within a layer. Each selection pass gives a select, a skip then a select, or two skips followed by its concluding selection when the last table site offers both alternatives. Only the first $h$ passes matter. In them selecting the first or the second duplicate gives respectively select or skip followed by select. Thus the first $h$ passes are decoded successively from the colour sequence. The last pass can be ignored. The conditional distributions on decoded strings are disjoint.

The square family is accepted by the simple fixed table on every such suffix. Even the complete probability obstruction concerns information about which branch occurred. It gives no failure of tie-only feasibility as a **decision** test.
