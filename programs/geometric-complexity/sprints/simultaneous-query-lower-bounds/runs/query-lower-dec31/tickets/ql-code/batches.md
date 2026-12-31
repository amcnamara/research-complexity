# How far can partial capture test actual decoder coefficients?

**CODE · threshold for a local test.** There are prescribed lists of exactly $5u$ labels per nonzero grid word and one fixed numerical decoder on each list such that **every** batch of up to $`\lfloor u/2\rfloor`$ requests admits a common real dictionary. The dictionary may vary between batches. No single dictionary can serve the entire grid on those lists, even if all the decoders are changed. More generally one can pass batches of nearly $`u^2`$ requests with list length $`o(u^{3/2})`$.

Below is a sharp asymptotic threshold for passing with independent scalar rescalings inside each batch. The examples pass even this stronger test. A global solution only needs the original unscaled equations for one dictionary on all requests. It need not pass the rescaling test.

## Statement and comparison

Take $`K=u^4`$, $`L=u^3`$, $`Q=\{0,\ldots,K-1\}^u\setminus\{0\}`$. Give zero the empty list. Write $`R=\ln u`$. For an integer $h$ with

```math
 u\le h\le (1-R^2/\sqrt u)u^2,\qquad A=\ln(u^2/h),
```

let $`s_h`$ be the least common cap on list lengths with this property. Fix **all** lists $`S_x`$ and numerical decoder maps $`C_x:\mathbb R^u\to\mathbb R^L`$ supported on them. For each $`J\subseteq Q`$ of size at most $h$, and each real scalar assignment $`(\lambda_x)_{x\in J}`$, require some real linear map $D$ on the label space satisfying

```math
            D C_x z=\lambda_x xz^\top\quad(x\in J,\ z\in\mathbb R^u).
```

Equivalently the space (5) in [the global test](sharing.md) on this batch is all of $`\mathbb R^J`$. Then, uniformly in this range,

```math
                    s_h=u+(1+o(1))\,\frac{4uR}{A}.                  \qquad (10)
```

At $h=u$ this gives $`(5+o(1))u`$. At the upper endpoint rounded down it gives $`(4+o(1))u^{3/2}/\ln u`$. The upper example even allows **arbitrary** prior values for any $`s-u`$ label images when its length is $s$. In each test we can either pin those images, or ask one common dictionary on that batch to attain the minimum partial savings and no extra early recovery as detailed below.

The [published ceiling](https://github.com/amcnamara/research-complexity/blob/8f125d4e2d92100ef1482b8d1a8a285f7bd304d7/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-sample.md) bounds the **expected** hit count at $5u$ by less than one in the nontrivial regime. The present comparison concerns all samples, all their joint dependencies inside a batch, actual numerical coefficients fixed across tests and the failure to find one global map. The explicit $5u$ assertion above uses the smaller batch size without the pin guarantee. Equation (10) does not specify the exact integer threshold at $h=u$.

## Independence is the exact local criterion

In the [stack notation](joint.md), independent scalar assignments are possible on $J$ if and only if its stack $`C_J`$ is injective. Indeed apply one scalar assignment at a time, with value one at one request and zero elsewhere, to a relation of the coefficient vectors. Since $`z\mapsto xz^\top`$ is injective for nonzero $x$, the entire relation is zero. Conversely, independence allows any prescribed images by linear extension.

Write $`N(B)=\bigcup_{x\in B} S_x`$. Allowing arbitrary images for $e$ specified labels, for **every** choice of those labels, is thus possible with suitable common coefficients precisely under

```math
           |N(B)|\ge u|B|+e\qquad(1\le |B|\le h).                  \qquad (11)
```

For necessity, pin the labels to zero. The remaining coefficient rows must still give full column rank, even after deleting $e$ labels of the union, or all of it if smaller. For sufficiency give each position on each list for each output an independent indeterminate. After any deletion the supports of the remaining columns obey Hall's condition. Take $u$ copies of each request. Any subset of copies uses at most $u$ per represented request. A system of distinct representatives gives a nonzero minor polynomial by assigning ones to the matching and zeros elsewhere. The finite product of one such polynomial for every test and deletion, and of the individual allowed entries, is nonzero. Choose real entries avoiding its zeros once for all. For nonzero pinned images, subtract their contributions from the prescribed target and extend using independence on the remaining rows. No hypothesis on the dictionary entries is used.

## Lower estimate by partial capture

Fix $`1\le j\le u`$, take $`w=hj-1`$, and use a uniform $w$-set $X$ of labels. If $`|S_x\setminus X|\le u-j`$, there are at least $j$ independent test vectors for that request with coefficients zero outside the sample. Any $h$ such requests would put at least $hj$ independent vectors in $w$ dimensions by the batch property. This is where the assumption is stronger than ordinary exact recovery. The latter permits dependent requests.

With length cap $s$, designate $`b=s-u+j`$ slots of each padded list. We have $`s\ge u`$. When $`w\ge b`$, inclusion of the designated slots suffices. Double counting gives

```math
       |Q|\left(\frac{w-b+1}{L}\right)^b
       \le |Q|\frac{\binom wb}{\binom Lb}\le h-1.                  \qquad (12)
```

Assume $`s\le u+\lceil(4R+20)u/A\rceil`$, otherwise the lower estimate follows at once. This gives $`s=O(u^{3/2}/R)`$. If $`A\le\sqrt R`$, take $j=u$. Then $`s/(hu)=O(1/(\sqrt u R))=o(A)`$ and tends to zero. The logarithm of the reciprocal base in (12) is $`A+o(A)`$. Here the extra $u$ in (10) is negligible. If $`A\gt\sqrt R`$, take $`j=\lceil u/\sqrt A\rceil`$. Now $`j=o(u)`$, $`s/(hj)=o(1)`$ and the same logarithm is $`A+\ln(u/j)+o(1)=(1+o(1))A`$. These estimates ensure $`w\ge b`$. In both cases the logarithm of $`|Q|/(h-1)`$ is $`4uR-O(R)`$. Substitution proves the lower direction of (10).

## Upper estimate with pinned labels

Draw independent uniform $s$-sets, one per request, with

```math
 s=u+\lceil(4R+20)u/A\rceil,\qquad t=s/u,\qquad e=s-u .
```

For a failure of (11) on $`b+1`$ requests, $`1\le b\lt h`$, expose the first list. At most $ub$ more labels together with it can contain all the others. There is room for that many since $`h\le(1-R^2/\sqrt u)u^2`$ and $`s=O(u^{3/2}/R)`$. A union bound over ordered requests and choices of extra labels costs at most

```math
     |Q|^{b+1}\binom L{ub}
          \left(\frac{s+ub}{L}\right)^{sb}.
```

Its log divided by $ub$ is at most

```math
 4(1+1/b)R+1-(t-1)\ln(u^2/b)+t\ln(1+t/b).                       \qquad (13)
```

For $`b\ge u`$, the last term is at most $`t^2/u=O(1/R^2)`$ and $`(t-1)\ln(u^2/b)\ge4R+20`$. For $`b\le u`$, (13) decreases in $t$ between $`t_0=5+20/R`$ and the chosen value. Its derivative is $`-\ln(u^2/(b+t))+t/(b+t)\lt0`$ for large $u$. Substitute $`t_0\le6`$. On this interval of $b$, $`\ln b+R/b\le R+R/u`$ by maximizing at the endpoints. Thus (13) is at most $`1+4R/u-20+6\ln7`$. Both bounds are below $-1$ eventually. The singleton condition is automatic, and summing $`e^{-ub}`$ over positive $b$ gives a vanishing failure probability. This proves (10).

For the **exact** $5u$ comparison drop the pins. The union bound on $b$ requests with union contained in $ub$ labels is at most $`|Q|^b\binom L{ub}(ub/L)^{5ub}`$. Its log divided by $ub$ is at most $`4R+1-4\ln(u^2/b)\le 1-4\ln2\lt-1`$ for $`b\le u/2`$. This proves the stated existence with the global failure below.

## Can the sample save more by changing the decoder?

Yes in general, as [the joint sample identity](joint.md) explains. For the stronger lists with $`e=s-u`$ in (11), each batch has an unscaled witness with both of the following properties simultaneously.

* Every sample of at most $`s-u`$ labels reveals zero directions of each individual nonzero grid request, including those outside the batch.
* Every whole list in the batch is independent as readings. On each subset $X$ of that list, exactly $`\max(0,u-|S_x\setminus X|)`$ dimensions of its target can be recovered, even allowing arbitrary redecoding from that subset.

For the first claim we can prescribe any one sample's images arbitrarily. In particular choose them independent and disjoint in span from a specified target, since $`s\le u^2`$. For the second, prescribe an injective dictionary on one list satisfying its own decoder, possible by extending the $u$ independent images. For any nonempty group $B$ of other requests in the batch, (11) applied with $x$ adjoined gives $`|N(B)\setminus S_x|\ge u|B|`$. Include in the original finite product the corresponding matching minors after deleting this whole list from the others. Thus the prescription extends to the whole batch. Each condition just obtained individually is the nonvanishing of some minor on the affine space of dictionaries realizing the batch. Take their finite product to meet them all. On an independent list the coefficient representation is unique on that list. Every $u$ of its coefficient rows are independent by the deletion property, giving the stated dimensions. No assertion is made about the best larger sample elsewhere in the store.

## Global impossibility even with arbitrary redecoding

Use [INFORMATION's zero-pattern argument](https://github.com/amcnamara/research-complexity/blob/ec1ef7703daa3edfcc6fb5792f3f0da248835b54/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-information/local.md) in both parameter regimes above. For a fixed dictionary each particular $s$-list can span full targets for at most $`M=K^{\lfloor s/u\rfloor}`$ words. Their row directions span at most $`\lfloor s/u\rfloor`$ dimensions by the independent outputs. Projection to pivot coordinates counts the words. Since all lists are identically distributed, the expected number of successes is at most $M$. By independence over words, the probability of at least $8M$ successes is at most $`(\exp(1)/8)^{8M}`$ by summing products over subsets of successes and using the factorial bound.

For completeness, all such success patterns are determined by zeros of minors of the dictionary with each target basis appended, using the dictionary minors too. There are $`p\le\exp(O(u^2\ln u))`$ polynomials of degree at most $`u^2`$ in $`u^5`$ real coordinates. For each realized nonzero support take the product on that support. Evaluating on realizing points ordered by support size gives a triangular matrix with nonzero diagonal. Thus the products are independent, at most $`(1+u^2p)^{u^5}`$ by individual degrees. This is the [Rónyai–Babai–Ganapathy argument, §3](https://people.cs.uchicago.edu/`laci/papers/zero.pdf#page=5). Union over one fixed representative per pattern. Even at $5u$, $`M\ge u^{20}`$ dominates the log of that count and $`8M=o(|Q|)`$. Hence with high probability no dictionary works on even $8M$ of the specified lists. Intersect with the expansion events above. This step permits arbitrary choices of real decoding coefficients on those lists.

The near-$`u^2`$ batch examples therefore obstruct a local proof of either lower rate, even when all its local tests have the same numerical lifts and real witnesses. The joint implication still needed is to force a violation of (1) on some family **for every** low-cost choice of lists and coefficients. Random lists are independent of the desired geometry of their targets. Actual policies can choose addresses after fixing the readings.

## Comparisons, controls and checks

Without pins, (11) is the multiset Hall condition in [Zhang, Yaakobi and Silberstein, v1, Theorem 6, p. 7](https://arxiv.org/pdf/1701.02708v1#page=7) with maximum multiplicity $u$ and total demand $uh$. Larger subfamilies follow by taking any $h$ of their members. Compare [Jung et al., v2, Theorem 5](https://arxiv.org/pdf/1511.04580v2#page=5) for erasures with unit multiplicities. [Guo and Zhang, 2026](https://doi.org/10.1016/j.dam.2026.04.038) combine the two in generalized combinatorial batch codes, with $`t=1`$ here and erasure count $e$. I checked the publisher's abstract and available excerpts, not all parameter cases. These are comparisons for the incidence condition. The repeated copies are a rank test, with no requirement for separate copies in the actual real measurement model.

[Earlier local witnesses](https://github.com/amcnamara/research-complexity/blob/ec1ef7703daa3edfcc6fb5792f3f0da248835b54/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-information/local.md) already give expansion and rank tables on large regions. [RIGIDITY](https://github.com/amcnamara/research-complexity/blob/9f3669ce76f3295c44b743025d90d49d561f3682/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-rigidity/boundary.md) adds an obstruction to controlling pair frequencies. Here we quantify the size of arbitrary request batches, with the same fixed coefficients, independent scalar changes and a sharp asymptotic comparison for the specified cap. The sampling estimate (12) uses the same sufficient event as [the published control](https://github.com/amcnamara/research-complexity/blob/8f125d4e2d92100ef1482b8d1a8a285f7bd304d7/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-sample.md). No independent or priority claim is made.

On [sign blocks](https://github.com/amcnamara/research-complexity/blob/08fb2772a08f448efcea1af6ab6fe8ecd769cd3e/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/TRANSFER.md), four words varying the patterns of two different blocks satisfy an alternating relation of whole lifts. This defeats the independent scaling hypothesis on that batch. On the [checked grid design](https://github.com/amcnamara/research-complexity/blob/abd149c26812e2b05651285c69e6307c2260ebcd/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) even the rank of all coefficients is $`O(u^3/\log u)`$, so independence fails on batches of nearly $`u^2`$ requests. Neither failure contradicts exact recovery. Dense mixing preserves independence, dependence and the numerical consistency test when transported. Deleting labels and choosing new lists are coordinate-dependent operations. The lower count applies afresh in any basis, and the global failure for prescribed lists already quantifies over every dictionary.

[Batches.lean](Batches.lean) proves the equivalence with injectivity and the dimension payment for captured subspaces, given those subspaces. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound`. Hall matching, growth estimates and the failure under free redecoding are hand arguments. [check_batches.py](check_batches.py) uses seven rational decoder blocks on pairs of outputs. Every pair retains rank four after any two label deletions (588 checks). The complete stack has rank seven, the target rank four and the joint rank eleven. This finite check concerns fixed decoders. It also tests 64 samples, 3,076 sampling parameter choices and 1,023 finite probability bounds at $`u=1024`$ with $`s=8u`$. The last finite test is outside the asymptotic parameter choice for (13).

```sh
t=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-code
.research-cache/venv/bin/python -B "$t/check_batches.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Batches.lean"
)
```
