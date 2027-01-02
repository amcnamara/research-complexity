# A split obstruction even when the groups move

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [experiments](splits.py) · [finite sums](Pool.lean)

There are genuine positive arrays on which any balanced elimination by **representative selections inside a group** needs exponentially many distinct records. The bound permits a new partition for every cut. It also permits arbitrary weights, including zeros on unused alternatives, and any proof of the lower comparison. Its hypothesis is that tight downstream tests still have an actual tight completion on the eliminated side. This differs from [requiring a particular mean](pools.md).

## Model of a charged comparison

On a fixed input let a cut be written $`U\cup T`$, with $T$ inside a group and $U$ outside it. One operation is to prove on the surviving domain

```math
          F(U\cup T)\ \ge\ \sum_j w_j(U,T) F(U\cup D_j),            \qquad (1)
```

where $`D_j`$ are fixed inside selections, the coefficients are nonnegative, and the sum of the coefficients is positive on each used cut. On a genuine tie at least one charged replacement is also tight. Arbitrary extra nonnegative slack is allowed. A record can use a fixed convex combination of inside selections, because a zero of that average is a zero of every positive constituent. The subset of records used and the weights can depend on the actual test cut, even if such selection were free.

For the general statement a record specifies a partition of the **option labels** into two sides and a set of outside readings admitted at zero. It suffices that there exists one fixed inside choice completing each admitted outside reading to a tie. Marker and filler readings are fixed at every tie. Equivalently the admitted outside readings have a common neighbor in the bipartite relation of tight projections. We even allow them to lie in one connected component of that relation. Cost here is the number of such distinct records over the whole comparison, counting each shared record only once. These conditions apply to exact rectangular decompositions of the tight relation, and also to many-to-one replacements such as (1) where the **original** inside reading need not be constant on a record.

The theorem concerns any collection of records covering a specified fraction of tied tests. It applies to a sequence of comparisons if each covered tie can follow tight replacements to some balanced state, preserving the unprocessed labels, and that state has the stated completion property on the eliminated labels. For example, start by removing no options and remove at most a third of the total per step by fixed replacements. On reaching the first third removed, between one third and two thirds have been removed. An exact residual function on the remaining labels shared between several prefixes can use any one of the fixed prefixes representing it. Every transferred outside zero is still completable by that same prefix. This counts shared states at a balanced stage without multiplying path counts. A later comparison that changes unprocessed labels, or a lower estimate with spurious zeros unrelated to any completion, needs a separate argument.

## One input with many independent tests

Let a simple graph on $`n\ge3`$ vertices have maximum degree $`\Delta`$ and outside vertex boundary at least $`\beta |A|`$ on every set $A$ of at most $n/2$ vertices. Use the [sparse construction](fixtures.md#many-ties-involving-very-few-labels-per-group). There is a cell of $`q\ge2`$ choices per vertex and a cell of $`q^2`$ ordered outcomes per edge, with one fixed order of its endpoints. For each edge outcome forbid every inconsistent choice at either endpoint, by a marker and those two options. These are at most $`s^3`$ conflicts at

```math
              m=n+|E|,\qquad s=nq+|E|q^2.
```

By the proof there, the ties are exactly the $`q^n`$ independent vertex colorings with their prescribed edge outcomes. They are split cuts in every cell. Use the uniform measure on colorings as a counting device, without requiring any random choices in the test.

**Claim.** Suppose each charged record has at least $b$ option labels on each side. Let

```math
       t_0=\frac{b}{2(1+1/\beta)(q+\Delta q^2)} .
```

Then covering fraction $`\lambda`$ requires at least

```math
                     \lambda(1-1/q^2)^{-t_0}                       \qquad (2)
```

records. The only large fraction needed is the fraction of ties still charged this way. In particular any surviving inverse-polynomial fraction at balanced splits gives $`\exp(\Omega(s))`$ records at fixed $`q,\Delta,\beta`$.

### Common observations at one partition

Call a Boolean function of the coloring common if either projected option selection determines it. Its value is constant throughout a connected component of the tie relation, since moving along an edge changes no common value. Two observations produce common functions.

* If a cell is split, membership of its chosen option on the first side is the complement of membership on the second. This is nonconstant and uses only the one or two vertices of the cell.
* If two unsplit cells assigned different sides share a vertex, both sides determine that vertex's color. Testing equality to one particular color gives a common nonconstant function there.

Take a maximal collection of these observations with disjoint vertex supports, of size $t$, and remove their at most $2t$ vertices $D$. Every remaining vertex cell and each edge cell internal to the remaining graph must be unsplit. All such cells in a connected component are on the same side. Otherwise one of the two rules adds a disjoint observation, contradicting maximality.

Choose the side with fewer remaining vertex cells, breaking ties freely. Write $A$ for its remaining vertices. No edge joins them to an opposite remaining vertex. By expansion $`|A|\le |D|/\beta`$. All option labels on this side belong to cells touching $`A\cup D`$. Their number is at most $`(q+\Delta q^2)(1+1/\beta)2t`$. Thus $`t\ge t_0`$.

Under the fair coloring the chosen observations are independent and each value has probability at most $`1-1/q^2`$. Therefore a component has measure at most $`(1-1/q^2)^{t_0}`$. This proves (2) by summing over the records, with **no common partition assumption**. The same proof gives at least $`2^t`$ components for a single partition by realizing all the binary patterns. The finite summation used for arbitrary overlaps is in `covering` in [Pool.lean](Pool.lean).

### Graph sizes and uniformity

For each $n$ take the union of the undirected edges of sixteen independent uniform permutations, deleting loops and repetitions. Degree is at most 32. If a set of size $`a\le n/2`$ has fewer than $a/2$ outside neighbors, the images in every permutation lie within it and some $`\lfloor a/2\rfloor`$ extra vertices. The union bound for that $a$ is at most

```math
     \binom na\binom n{\lfloor a/2\rfloor}
       \left(\frac{3a}{2n}\right)^{16a}
       \le
       \left[\mathrm e\sqrt{2\mathrm e}\,(n/a)^{3/2}
                         (3a/(2n))^{16}\right]^a .
```

Here the sampling is without replacement, and $`(\mathrm e n/x)^x`$ increases up to $n$, with limiting value one at zero. The bracket is maximized at $a/n=1/2$ and is below $1/4$. Summation gives less than one. This proves existence with $`\beta=1/2`$. The exponential statement is along the resulting unbounded sequence of slot counts, without a uniform generation claim for this choice.

For an explicitly generated alternative use all binary strings of length $`d\ge2`$ as vertices. Join a string to each one-symbol left shift with an appended bit. Remove loops and duplicates, giving degree at most four. Start at a uniform string and append $d$ independent fair bits. The end is independent uniform and every intermediate string is uniform. A path starting in $A$ and ending outside must visit its outside boundary at one of the $d$ subsequent times. Thus $`d|\partial A|/n\ge |A|/(2n)`$, giving $`\beta=1/(2d)`$. Generate the edges directly by the shifts. Even this gives $`\exp(\Omega(s/\log s))`$ records for fixed $q$ at balanced splits. The [field construction](fixtures.md) costs polynomial bit work given the graph. For growing $q$, (2) retains the explicit dependence on the sparsity of each selection.

## Scope, perturbations and evidence

At the cleared integer array of mass $M$, every nontie has normalized loss at least $1/M$ since the realizing mask weights are integers. For the direct replacement (1) one may also mix in a fraction $`\rho`$ of the uniform size $s$ law. Every original tie then has loss at most $`\rho s^2`$ and every original nontie has loss at least $`(1-\rho)/M`$. If the total replacement weight is at least $`\gamma`$ and $`\rho s^2\lt\gamma(1-\rho)/M`$, at least one positive replacement must still be an **original** tie. Thus (2) applies to records naming fixed selections for these near ties, too, even though every observed cut loss is now positive. For example $`\rho=2^{-s^4}`$ works for $`\gamma\ge2^{-s}`$ at large sizes, and clearing by a further $`2^{s^4}\binom{3s}s`$ fits the signed fields. This argument does not extend a zero-completion premise for arbitrary abstract records to positive readings.

[The replay](splits.py) counts components by joining colorings with equal projections on either side, then checks the common-observation sizes, component masses and counts. It checks all 254 nontrivial option splits on a two-vertex binary diagnostic (the graph with one edge has three cells), plus 273, 287 and 321 selected partitions on the complete graphs with $(n,q)=(3,2),(4,2),(4,3)$ respectively. These tiny checks use the specified ties alone, without searching for other cuts.

The use of expansion and a balanced stage is related to [Bova, Capelli, Mengel and Slivovsky, Theorems 4 and 5](https://arxiv.org/pdf/1411.1995#page=10) and their [multi-partition rectangle comparison](https://www.ijcai.org/Proceedings/16/Papers/147.pdf). The construction here concerns common components of projections of actual loss zeros. A record may merge different inside assignments and a conditional state need not be a representative at all. The bound says nothing about arbitrary implicit encodings of records or arbitrary linear lifts. In fact the displayed input can be recognized and its signs certified by the very patterns used to build it. The relevant obstacle is to pricing its surviving split cuts by the specified replacements.
