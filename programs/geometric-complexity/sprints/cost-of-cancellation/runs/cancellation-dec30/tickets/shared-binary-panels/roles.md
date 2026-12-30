# Fixed prices before selecting the two roles to compare

[The first control](control.md) gives independent positions for arbitrary prescribed splits. Here each split has **one fixed family of prices**. No position or assignment is chosen when comparing two of them. We retain all orders and the simultaneous and separate child tests. There is a tradeoff in which pairs of splits can share an optimizer.

## 1. A guarantee for changing selector labels

Put $`l=\lceil\log_2(N+1)\rceil`$, $`r=\lceil N/l^2\rceil`$ and $`k=\lfloor N/l^3\rfloor`$. Here $r$ denotes the number of string positions. Use one reference group, the $N$ data groups, **one** set of counter groups and $2r$ spare groups. Thus $n=(2+o(1))N$ physical labels. On this display there is an instance of (55) with $O(rN)$ negative inequalities, $`O(rD\log D)`$ good slots and $O(D)$ exceptional slots with the following properties.

* Every pair of nontrivial splits differing at at most $k$ labels shares one actual maximizing translate across both splits' entire price families. This includes either interchanging a selector and a payload or changing the total number of selectors.
* For two independent uniform nontrivial splits the fraction failing to share a maximizing translate is $`O(2^{-r})`$. Restricted to balanced splits it is $`O(\sqrt N\,2^{-r})`$.
* All primary comparisons and all true columns are still present, including at prices that a given column loses. The same exceptional support can be used across **every** split, test type and profile.

The guarantee of shared translates is pairwise. The same point need not work for three splits. The [optimizer bound (57)](cost.md) precludes a global optimizer at polynomial width.

For the combinatorial choice give every split $A$ an $r$-bit string $`\gamma(A)`$ distinguishing the nearby pairs and using each string at most $`2^{N-r+1}`$ times. Indeed each split has fewer than $`2^{r-1}`$ neighbors for large $N$, since $`\sum_{i=1}^k\binom Ni\le k(\mathrm e N/k)^k`$ with base-two logarithm $o(r)$. In any sequential assignment fewer than half the strings are full before the last assignment, and fewer than half are forbidden by neighbors. This proves existence. Equal strings therefore account for at most the asserted fractions by counting, using $`\binom N{\lfloor N/2\rfloor}=\Theta(2^N/\sqrt N)`$. No algorithmic cost bound for assigning strings is intended.

## 2. Where the two optimizers meet

Use the spare groups $(j,b)$, $`1\le j\le r`$, $b=0,1$, for the switch directions and prices in [section 2 of the control](control.md#2-the-switches-and-the-marker). Replace the independent switch cube by

```math
      \alpha_j\ge0,\qquad\sum_j\alpha_j=1,\qquad 0\le \theta_{jbi}\le\alpha_j\qquad(1\le i\le N).
```

The output is still the sum of the switch directions times their entries. Retain the same guard hull. Each split now uses just

```math
                  W_A=\sum_{j=1}^r W_{(j,\gamma(A)_j),A}
```

in (42), with the same $`K_s`$ and all other conventions. At a switch point, its loss from the maximum $`|A|`$ is

```math
       \sum_{j=1}^r\sum_{i=1}^N |\theta_{j,\gamma(A)_j,i}-\alpha_j\mathbf1_A(i)| .          \qquad (59)
```

This is a linear reading in the simplex and interval variables. If $A,A'$ have different strings, put unit mass at any index where they differ. Use the two different indicated vectors there for $`\mathbf1_A,\mathbf1_{A'}`$ respectively. Add zero guard shift. This point wins for both splits and for all the designated primary comparisons. Conversely two **distinct** splits with the same string cannot share such a point. In any decomposition attaining both maxima, some $`\alpha_j\gt0`$, and (59) prescribes conflicting values on that index. This identifies the pairs omitted by the construction.

A common added point does not imply a common winning binary word. Here one counter is used. In (39) the two winning payload sizes must agree to share that counter. The bare tests (41) leave the counter free even when a word changes from one selector to two. For example take an active word $`\{1,2,3\}`$ with selector sets $`\{1,4\}`$ and $`\{1,2,4\}`$. Place the active payload first at each active selector in its corresponding split. The single and double tests on this **one** word admit the same optimizing sum. The price families were fixed before choosing these splits.

## 3. Keeping the ordinary domain small

Merely taking a disjoint hull over all distinguishing indices and copying all physical pairs into the ordinary domain would cost $O(rD)$ exceptional slots. We keep those copies **inside** the repeated blocks instead.

The ordinary domain in (45) keeps one set of physical inputs, the simplex and switch variables, and the six reports of (51)–(52) for each $(j,b,i)$, now bounded by $`4N^2\alpha_j`$. Use $r$ shares $`E_{0j}`$ of the affine counter expression from (53), with sum $`E_0`$ and $`0\le E_{0j}\le10N^2\alpha_j`$. For each $(j,b)$ impose the three nonnegativities (53) on its reports with $`E_0`$ replaced by $`E_{0j}`$ and every constant scaled by $`\alpha_j`$. This costs $O(D+rN)$ ordinary inequalities.

Use just **one repeated block per potential selector** $i$. It receives the row inputs from [section 1 of the block construction](blocks.md#1-the-identical-blocks), the whole array of switches and weights, and the $2r$ sets of reports for that row. Inside this block, give each raw logical input of the row $r$ private shares, one for each $j$, bounded between zero and $`\alpha_j`$, with sum the original input. For both $b=0,1$ use the **same** shares at $j$ and impose the lift of (51)–(52) at scale $`\alpha_j`$, with the corresponding switches and reports. Scaling means multiplying the constant sides by $`\alpha_j`$ and using scaled variables, including the constant one in a switch complement. Bounded lifts make the zero-weight copies zero. This is a single block with $`O(rN\log N)`$ inequalities. The projections to the row inputs and reports are identical up to the chosen local index order.

All true paired words lift at every switch point. Take each private share and $`E_{0j}`$ proportional to $`\alpha_j`$. At positive weight the corresponding switch vector divided by that weight belongs to the unit cube. For **both** choices of $b$, use convex combinations of the genuine reports and witnesses for integral switches with this same word, as allowed by (53). They keep the common shares fixed. At weight zero use zeros.

At split $A$, in row $i$ sum the payments (54) for the indicated copies $`(j,\gamma(A)_j)`$ over $j$, using their scaled inputs. Each is nonnegative and their sum is **affine on the projected block**. Indeed the unmasked terms $`O_i^\pi,D_i^A`$ are linear in the private shares with the same coefficients for every $j$, so their sum depends only on the original row inputs. All remaining terms depend only on the reports, weights and switches. The ordinary payment is the sum of the corresponding scaled (53) terms. Thus the full payment gives the same binary loss plus $`K_s`$ times (59). The sharing of terms linear in the inputs is important. The private shares of an edge in two different blocks need not agree separately at fractional points.

Apply [the transport lemma](guards.md) with these $N$ blocks. The proof of support equality in [section 4](control.md#4-supports-at-the-children) applies unchanged. The new switch readings identify the string, the split and the scale by their nonzero coordinates and signs. Every price choice is simultaneous. Each child uses the one aggregate block per selector, with no multiplication of slots by the number of strings.

## 4. One exceptional support even across test types

The following optional assignment applies to both this construction and the independent positions in (55). There are only $O(r)$ nonnegative ordinary forms of type (53) here, or $O(p)$ with independent positions. For each use one additional orbit indexed by the physical labels. At one designated label put that affine form as a column value on the core. At all other labels and outside the core put zero. At a prescribed child use its scaled coefficient at the designated label only. Set the ordinary exceptional payment on the core to zero there.

Propagate these coefficients across each selected orbit. At other selected prices retain the original decomposition and use zero on these extra slots. A transported extra payment on the core is either unchanged or zero. It is affine and bounded on $`K_0`$ by a constant times $`\delta`$, hence by a constant times the marker scale. This simply increases the bound on total transported payment in (48)–(50) before the guard scale is chosen. The extra good cost is $O(nr)$ or $O(np)$. The only exceptional support at the prescribed children is now the full set on the two strictly losing branches. The coefficient functions are fixed on all prices once this design has been made.

## 5. Full rank on the logical singles and products

On these systems choose a list of primary comparisons and all bare children for every split, with the same steps for the two tests of a split. At $`N\ge4`$ there are

```math
                         N+\binom N2                                  \qquad (60)
```

**independent exceptional changes modulo price-linear functions, even after removing all signed transfers on the class**. The jumps may all come from double chains.

First choose columns by taking singleton or double chains with their true common reference translations, held fixed on each chain. The logical data changes on the double chains alone span the full space in (60). For any $a,j$ distinct, take two selectors $i,k$ outside them, using $`A=\{i,k\}`$ and all remaining labels as payloads. Use identical orders on $i,k$. One jump adds $j$ first. Another adds $j$ immediately after $a$, using a different order. On singles and products the second change minus the first is precisely the unit of $`Z_{aj}`$. Thus all pairs are in the span. Subtracting the two incident pair units from a first jump leaves the single $`z_j`$. Select a basis of these actual jumps. The switch and guard terms do not affect these readings.

Now suppose a combination on that basis has price-linear exceptional change after the signed transfers of (22). At all primary comparisons the good rows are zero. At all children the allowed exceptional terms vanish by tightness somewhere on this common class and equal support at every child. The signed transfers preserve these statements. Hence the linear representative agrees with the full slack change on the span of the tested contrasts, and vanishes on differences of any two children.

Take the price difference of the **two counts** (41) with identical split and order. Up to sign, scale and a constant, this reads $`2Cu+s^2`$ by cancellation of the order terms. Its linear part lies in the tested contrast span. Write $`x_i`$ and $`v_{ij}`$ for the combined changes of the logical singles and products. We have

```math
        0=2C\sum_{i\in A}x_i+\sum_{j\in B}x_j+
                             2\sum_{\{j,k\}\subseteq B}v_{jk}.
```

Take each singleton payload set. Subtracting these identities makes all the $`x_i`$ equal since $`2C\ne1`$. Then $`(2C(N-1)+1)x_i=0`$, so all are zero. Taking each two-element payload set now gives $`2v_{jk}=0`$. This forces every coefficient of the basis combination to vanish. This proof uses actual crossing equations on the same column array. It adds no ranks from different panels.

The stronger shared support in section 4 is a choice of system. After arbitrary redesign, the counting argument (44) remains available within any fixed split under its stated hypotheses. The fixed-price pair guarantee in section 2 is a property of the specific added term.

[Exact checks](roles.py) compare every pair of splits of five labels using an illustrative three-bit assignment, test the scaled payments and compute the joint ranks from the two bare prices on double chains for four through seven labels. The small assignment distinguishes all pairs at distance at most two. The asymptotic existence argument in section 1 is separate. The finite kernel argument for arbitrary numbers of labels is formalized as `bareSingles` and `barePairs` in [Shared.lean](Shared.lean), starting at the equations for the two payload sizes.
