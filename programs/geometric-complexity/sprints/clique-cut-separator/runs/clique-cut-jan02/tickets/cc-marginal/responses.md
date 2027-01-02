# What repeated adaptive splits must retain

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · structural candidate. Use the [packed grid](packed.md) at `fc0e9184aa0d0990b1d03fd5d8f41b5d39492d6d`. That proof realizes independent zero choices on genuine arrays. Here they obstruct the **entire sequence** of splits even if different rules work on different inputs. No continuity, real neighborhood, global identity for the splitting formulas or fixed depth is required.

## A consequence for the proposed decomposition

Suppose a method on decoded pairs can choose from polynomially many **complete descriptions** after seeing the input. Each describes the outcome of any number of nonnegative additive splits. Assume it uses polynomially many distinct terminal responses, rational in the observed pairs with polynomial numerator and denominator degrees. The following terminal types suffice for the test.

* Pieces with strictly positive losses on every designated cut when present, including the [strict excess criterion](../../../../MODEL.md#conditioning-and-a-terminal-cut-test). These contribute zero on the whole designated table whenever the root has a zero, if they enter additively with nonnegative weight.
* Exposed pieces with polynomially many distinct loss values on the designated words at each given input, including a single actual mask or a bounded number of masks. The values and their assignment to words can change with the input.
* Quadratic residual pieces, each depending on at most $k_0$ of the $r$ data bits at a given input and anchor. Even which labels are used may vary with both.

Then with no further real parameters, some residual must retain

```math
                         k_0\ge r-O(\log r).                            \qquad (1)
```

More precisely this is a necessary bound on the worst case over required inputs, terminal pieces and anchors. There is no decomposition solely into the first two kinds at these costs. With quasipolynomial bounds in place of polynomial ones the loss in (1) is at most polylogarithmic. The argument counts a shared terminal once. Splitting repeatedly cannot justify a reduction to small final states by charging only the largest fan-out along one path.

The cost of a complete description matters. A small circuit can implicitly select from many descriptions. The proof gives the tradeoff with that choice and with additional unknown scalars below.

## What counts as a description

Use $m=r-2$ and the $`2^{mr}`$ arrays in [the construction](packed.md#the-family). Index their designated words by $`w=(j,U)`$ for an anchor and data subset. Each row has the **unique** zero $`w_j=(j,U_j)`$ at each anchor, and those $m$ zero positions identify the row. Let a description have the following resources.

1. Give it up to $u$ additional arbitrary real parameters per row, even if a method to choose them is unavailable. The decoded input is also given. After substituting the product of parabolas there are $p_0=m+u$ real variables. Take $d_0\ge1$ as a common bound on polynomial degrees after substitution, which at most doubles the original degree. There is no coefficient height restriction.
2. For each of $K$ distinct terminal responses give, for every $w$, a fixed rational function in these variables with numerator and denominator degrees at most $d_0$. Require denominators nonzero only at uses of the description. Require at most $R$ distinct **nonzero** values per response at each selected point, across the designated words. At different points even the partition into equal values can change.
3. Permit up to $P$ additional polynomial zero tests in the same variables of degrees at most $d_0$. Give each word any fixed Boolean rule reading the $P$ test results and the zero bits of the $K$ responses at that word to decide its root zero. This includes nonnegative sums and products with shared intermediate results, since their zero bits combine by conjunction and disjunction. Routing to a different subword is included by specifying the resulting response on $w$. Distinct resulting functions must be charged. Only actual selected inputs need be correct.

Choose any of $L$ descriptions at each encoding, even by a free oracle, with one common choice and parameter tuple for all the words. Count distinct complete choices of the functions and Boolean rules. In particular a fixed support of positive weights on a nonnegative sum can use arbitrary positive values without charging them as parameters, since only zeros matter. If the support varies, its effect on the zero rule has to be supplied by the description, tested quantities or choice among descriptions.

**Tradeoff.** With
```math
 D_0=d_0\left[P+K\left(R+2\binom R2+2mR+m\right)\right],
```
one must have
```math
                  2^{mr}\le L\binom{p_0+D_0}{p_0}.                    \qquad (2)
```

In particular with polynomial degrees, numbers of tests and responses and values per response, either the description choice carries order $r^2$ bits or the extra scalar budget is $`\Omega(r^2/\log r)`$. More precisely $`\log_2 L+O((m+u)\log(r+2))\ge mr`$. If $u=0$ and $`\log_2 L=o(r^2)`$, polynomial costs for everything except $R$ force $`R\ge 2^{r/2-o(r)}`$. Large terminal alphabets are possible. A single response equal to the original loss already has one. The assertion does not by itself force expensive evaluation of that response.

## Proof of (2)

Retain one witness for each required row under one description. Order these points by the sum, over the $K$ responses, of the numbers of distinct nonzero values, **plus** the number of additional tests with nonzero result.

For a target point construct one polynomial as follows. For each response, choose a representative word for each distinct nonzero value at the target. Multiply together these factors.

* Include the numerator of every representative.
* For every two representatives include the cross-multiplied difference of their rational readings.
* At each of the target's $m$ specified zero positions $`w_j`$, consider the response itself. If nonzero there at the target, include its numerator there. If zero, include the cross-multiplied differences between that position and each representative.

Also include every additional test polynomial that is nonzero at the target. Empty products are one. This polynomial has degree at most $D_0$ and is nonzero at its own point.

If it survives at an equal or earlier point, every representative list still gives that many distinct nonzero values and every included test stays nonzero. No count has decreased. By the total ordering none has increased, so the representatives exhaust every nonzero value there and the additional test bits are identical. Consequently all response zero bits agree at the $m$ specified positions. In particular each forced difference from **every** nonzero value implies a zero. The Boolean rules certify the same $m$ root zeros. Uniqueness on each anchor makes this the original row.

The evaluation matrix is triangular with nonzero diagonal. The polynomials are independent and their number is at most the dimension in (2). Sum over descriptions. This is an adaptation of the triangular argument of [Rónyai, Babai and Ganapathy, Section 3, proof of Theorem 1.1](https://people.cs.uchicago.edu/`laci/papers/zero.pdf#page=5). Their general count would charge the entire list of word-indexed polynomials. Here representatives and the $m$ distinguishing positions suffice despite a changing assignment of equal values.

## Quadratic residuals with adaptive support

Now permit $J$ further rational responses per description, with the same degree bounds. For each anchor and assigned point these are quadratic functions of the data bits after Boolean reduction, supported on at most $k_0$ of them. This condition is pointwise. Each response is another available zero bit at the word.

First fix all the supports. They are recoverable using zero tests on the linear and quadratic coefficients at each anchor. A linear coefficient is a singleton difference from the empty set. A pair coefficient is a second difference using the empty set, both singletons and the pair. After clearing denominators these give at most
```math
             B_0=Jm\left(r+\binom r2\right)
```
polynomial tests of degree at most $4d_0$. A variable is essential exactly when some nonzero coefficient involves it. The number of possible support lists within a single description is at most
```math
                   \binom{p_0+4d_0 B_0}{p_0}.
```
This follows by the same triangular proof using just the nonzero test factors, one witness per different pattern.

Within each list the whole zero table of these extra responses is determined by at most $`Jm2^{k_0}`$ more polynomial tests. Read each numerator on all assignments to its essential bits at that anchor, with the other bits off. So the combined bound is
```math
 2^{mr}\le L\binom{p_0+4d_0B_0}{p_0}
              \binom{p_0+D_0+d_0 Jm2^{k_0}}{p_0}.                   \qquad (3)
```

For $u=0$ the first binomial costs $`O(m\log r)`$ bits at polynomial budgets. The second costs at most $`m k_0+O(m\log r)`$ by bounding its top by $`2^{k_0}\mathrm{poly}(r)`$. This proves (1) and its quasipolynomial variant. If the extra responses are quadratic only after conditioning or changing variables, this argument needs quadraticity and support in the **pulled-back data bits**. Relabeling preserves the condition. A new dense readout need not.

## Two limits on what can be concluded

The complete-description count is nearly attainable on this family. Give a different description to each tuple. The [explicit law](packed.md#realization-for-every-combination-of-codes) has polynomially many nonfiller events after splitting at the initial-segment endpoints. For each event complete uniformly and use its expected loss. On the designated words no fillers are selected, so one event has at most $r+1$ values. Even on all cuts the nonfiller hit and the number of selected fillers suffice, giving at most $(r+1)(f+1)$ values with $f=r+1$. The hypergeometric probabilities have polynomial bit length and can be generated by binomial coefficients. These are genuine additive decompositions.

One can recover that tuple **on the product family** by reading the anchor–datum entries with the fixed scale and the formula $`Z_{A_j i}=1+2a_i(T-t_j)`$. Check each code by successive largest digits, since each weight exceeds the sum of earlier ones. Recompute the pair array and compare all entries. This requires polynomial bit work with the original signed fields. One can include zero separately and accept all encodings of these product points, rejecting the remaining inputs on this restricted test. Every accepted array is genuine. This control can miss required points off the family. The [reflection lift](packed.md#matching-controls-on-the-product-family) offers a shared implicit witness even for the convex hull.

The free-parameter order in (2) is also attainable for recovering exactly the **zero table** on these points. Encode each anchor's data choices in blocks of $`\lfloor\log_2 r\rfloor`$ bits, one integer parameter per block. For a word on that anchor, use one mismatch response per block. Interpolate its zero or one values on the allowed integers by a polynomial of degree below $r$. Set responses on irrelevant anchors to zero. Conjunction of zero bits recovers precisely the desired zero. This requires $`O(mr/\log r)`$ parameters and only polynomially many responses with one nonzero value each. The table construction proves no sign guarantee on inputs supplied with arbitrary parameters.

A bit circuit can generate exponentially many complete choices. A lift may use freely chosen continuous witnesses and move its optimizer. Neither is excluded by (2) or (3). All the lower tests are necessary conditions on the required grid points. They leave the free gap, the signed encoding with cancellation, and the exact losing values of any proposed full separator intact. No conversion of these counts to an unrestricted bound on $p$ is claimed.

## Verification and attribution

[Responses.lean](Responses.lean) proves preservation of a forced zero when distinct representatives exhaust the nonzero range, and the count comparison used to obtain exhaustion. Lean 4.19 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact controls](responses.py) vary the value counts in a two-piece rational split, checking 55,438 diagonal and forced zero entries at $r=3,4$. The independence proof, parameter counts and asymptotic conclusions are by hand.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal
python3 -B "$D/responses.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Responses.lean")
```

Compared the primary 2001 [paper](https://doi.org/10.1090/S0894-0347-01-00367-8) and its proof, the [program count review](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-count/review.md) at `73872aca1394ae00683fcb160400af9c2cb94c65`, semantic matches for zero patterns and offline title and citation searches in the [same snapshots](conditional.md#checks-and-attribution). The DOI had an OpenAlex title hit but no resolved S2AG citation endpoint locally. The triangular argument is prior work. The estimate using a changing finite range and the product application are author deductions. No external research premise, exhaustive priority claim or independent verdict.
