# A common dictionary can fail on just one joint direction

**CODE · author result about simultaneous linear dependence.** Fix the lists and the coefficients of every decoder, using $L=u^3$ labels. If each subfamily of at most $`L-u^2+u+1`$ requests admits a common real dictionary, then one dictionary works for all requests. This test size is sharp to leading order. Even with common lists of size $`O(u^2/\log u)`$ throughout the integer grid, every subfamily of fewer than $`(1-o(1))L`$ requests can pass while the full family fails. The same lists in this example work globally with different coefficients.

The local quantifier lets the dictionary vary **between** tests. Inside a test one dictionary must work for every included request on all real data. The test does not change the [sprint model](../../../../SPRINT.md). Neither this obstruction nor the example below bounds the optimum $T(u)$ beyond the earlier linear estimate.

## Which dependencies count together?

Let $`V=\mathbb R^{u\times u}`$ be the space of linear readings on $W$ under the entrywise pairing. Write $`E_a=a\otimes\mathbb R^u`$. For any family $Q$ of requests let $`P=\bigoplus_{a\in Q}\mathbb R^u`$. The complete decoder at $a$ is a map $`C_a:\mathbb R^u\to\mathbb R^L`$ supported on its common list $`S_a`$. Use stacked maps on $P$,

```math
 C z=\sum_{a\in Q} C_a z_a,\qquad B z=\sum_{a\in Q} a z_a^\top .
```

A single dictionary $`D:\mathbb R^L\to V`$ works just when $`DC=B`$. Equivalently $`B(\ker C)=0`$. Indeed $`C z\mapsto B z`$ is then well-defined and extends from the image by completing a basis. The measurement code is the image of the transpose of $D$. The joint quantitative test is

```math
 \dim C(\ker B)+u\,\dim\mathrm{span}(Q)
 =\mathrm{rank}(C)+\dim B(\ker C).                         \qquad (1)
```

Both sides equal the rank of the paired map $`(C,B)`$ by projection onto one factor. The factor $u$ comes from testing independent requests separately in every output column. Thus the **span** of the lifted request relations has budget $`\mathrm{rank}(C)-u\,\dim\mathrm{span}(Q)`$. Equality is necessary and sufficient. Summing individual relation ranks could count the same dimension many times. The rightmost term measures exactly how far the given decoder misses the condition.

This also tests the [sign formulation](https://github.com/amcnamara/research-complexity/blob/08fb2772a08f448efcea1af6ab6fe8ecd769cd3e/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/TRANSFER.md). For the full sign cube take $`C=A^\top`$ in the brief's notation. Then $`\ker B`$ is the orthogonal complement of the singleton output functions, so $`\dim C(\ker B)=\mathrm{rank}(R)`$. Thus $`\dim B(\ker C)=u^2-\Delta`$. For the block example, on blocks of lengths $`h_i`$, the scalar function space is the constants plus one independent mean-zero space per block. Independence follows by averaging over all other blocks. Hence

```math
 \mathrm{rank}(C)=u\left(1+\sum_i(2^{h_i}-1)\right),\qquad
 \dim C(\ker B)=\mathrm{rank}(C)-u^2 .
```

Indeed the space contains every singleton in every output. On the [checked full-grid construction](https://github.com/amcnamara/research-complexity/blob/abd149c26812e2b05651285c69e6307c2260ebcd/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) the terminal address decoders satisfy $`DC_a z=az^\top`$ even with repeated or zero forms. Subtracting the two bit decoders for a sign keeps (1) exact and uses at most twice the access. No independence of different path labels is assumed. Replacing $`(C,D)`$ by $`(MC,DM^{-1})`$ for any invertible real label map preserves (1) and every fixed-decoder consistency test. The list cost must be measured again in the new coordinates. An invertible change in the ambient reading space applied to both $B$ and $D$ preserves all span tests.

## A sample sees three different quantities

For labels $X$ let $`P_X`$ be their coordinate space and $`F_X=D(P_X)`$. Suppose the dictionary is exact. With the given decoder the directions a sample obtains by **joint** cancellation of outside coefficients are

```math
 J_X=B(C^{-1}P_X)=D(\mathrm{im}\,C\cap P_X),\qquad
 \dim J_X=\dim(\mathrm{im}\,C\cap P_X)-\dim(C(\ker B)\cap P_X).       \qquad (2)
```

The equality follows since $`\ker D\cap\mathrm{im}\,C=C(\ker B)`$. For any number of batches on the same sample, their joint savings lie in $`J_X`$ for the union of the batches. The dimension of the sum is charged once. In particular it cannot exceed $`|X|-\dim(C(\ker B)\cap P_X)`$.

* A nonzero request alone gets $`\dim\ker(\pi_{\bar X} C_a)\ge u-|S_a\setminus X|`$ dimensions with these coefficients, where the projection keeps the outside entries. Thus the [partial-capture control](https://github.com/amcnamara/research-complexity/blob/8f125d4e2d92100ef1482b8d1a8a285f7bd304d7/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-sample.md) gives its bound $`j\,\dim\mathrm{span}(Q_{\rm hit})\le |X|`$ by selecting independent hits. At list size $5u$ its mean hit count is already below one for $`|X|\lt uj`$ at large sizes.
* Jointly, two requests can yield all $u$ directions of their difference while individually getting zero. Use two disjoint banks of $u$ signal labels and one common bank of $u$ outside labels. Add the same outside vector of coefficients to both lifts. Subtract each outside reading from the corresponding two stored signal readings so that both decoders are exact. The two signal banks alone give the difference. The outside block of each lift is injective.
* Allowing arbitrary new coefficients on $X$ gives $`F_X\cap\mathrm{im}\,B`$ on this family, which contains $`J_X`$. Store two independent rows and their sum in three banks. On the family consisting only of the sum request let its fixed decoder read the third bank. The first two banks alone recover the sum even though (2) on that family gives zero. On the full grid with $C$ surjective, (2) gives all of $`F_X`$. One may achieve surjectivity by first retaining a basis of the rows of $C$ and absorbing the other rows into the dictionary. This can shrink lists and changes the sample comparison for the original dictionary.

A partial-capture calculation using just the first sufficient event does not enforce (1). Even enforcing (1) on many overlapping batches has the following limit.

## How many whole requests suffice with the coefficients fixed?

Choose any initial family $A_0$ and write $`r_0=\dim\sum_{a\in A_0}\mathrm{im}\,C_a`$. Add requests whose coefficients enlarge that sum until it spans all coefficients. At most $`L-r_0`$ additions suffice. Call the resulting family $S$. If every family of size at most

```math
                    |A_0|+L-r_0+1                                  \qquad (3)
```

is compatible, choose a dictionary for $S$. For any further $a$, a dictionary for $`S\cup\{a\}`$ agrees with it on the entire coefficient span, so the original dictionary also handles $a$. This proves (3). On the full grid take $u$ unit requests. If they pass, then $`r_0=u^2`$ by their independent targets. If they fail, the smaller witness is already available. The same argument takes a basis of sign words.

## A path needing almost all the labels as a test size

Use four standard row directions $a,b,c,d$ and output unit vectors $`f_1,\ldots,f_u`$. Write $`p_i=a`$ for odd $i$ and $`p_i=b`$ for even $i$. A bank for row $p$ stores the $u$ forms $`p f_j^\top`$. Its short version stores the first $`u-1`$. Use a full bank for $d$, short banks for $a,b,c$, and distinct single labels $`v_1,\ldots,v_N`$, where $`3\le N\le u^3`$. We also write $`v_i`$ for the unknown matrix on that label. Specify the following requests and coefficients.

1. Read $d$ by its full bank. This fixes those matrices.
2. At $a$, use its short bank and $`v_1`$ for the last output. At $`p_N+c`$ use the two short banks, adding corresponding entries, and $`v_N`$ for the last output.
3. At $`a+b+i d`$ for $`1\le i\lt N`$, add the short banks for $a,b$ for the first $`u-1`$ outputs. For the last output add $`v_i,v_{i+1}`$. Add $i$ times the full $d$ answer throughout.

These are distinct grid requests and cost at most $3u$ each. The prescribed last outputs force

```math
 v_1=a f_u^\top,\qquad v_i+v_{i+1}=(a+b) f_u^\top,\qquad
 v_N=(p_N+c) f_u^\top .
```

The recurrence gives $`v_i=p_i f_u^\top`$, contradicting the last equality. This failure has dimension exactly one in (1). Dropping the last scalar constraint suffices, so $`B(\ker C)`$ has dimension at most one by restricting to the resulting hyperplane of tests. If any edge $k$ is omitted, put

```math
 v_i=(p_i+t_i c)f_u^\top,\qquad
 t_i=0\ (i\le k),\qquad t_i=(-1)^{N-i}\ (i\gt k).
```

The displayed banks with these choices meet every other request. Thus every incompatible subfamily includes all $`N-1`$ edges. Yet the **same lists** pass globally with different coefficients. Use the assignment for $`k=2`$, replace $`v_2`$ by $`(a+b)f_u^\top`$ and read just that label for the untagged last output on both incident edges. Set unused coefficients to zero.

To complete the test to the whole grid, reserve disjoint labels for the checked construction above. Its storage $`L_0\le u s_0`$ at $`s_0=O(u^2/\log u)`$ leaves $`N=u^3-L_0-4u+3=(1-o(1))L`$. Keep its fixed coefficients on every remaining request. Every proper cut assignment extends, and the prescribed full family still fails. This use of a separate dictionary fills out a **test instance**. It gives no improvement in access. A different policy can discard the path.

## Scope and replay

The stack identity is rank-nullity. The [earlier additive quotient](https://github.com/amcnamara/research-complexity/blob/e77b3df41e19edac6404eaef412664d3ebc3fd6f/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-additive/amplification.md) already relates lifts and the kernel for exact schemes. [INFORMATION's local witnesses](https://github.com/amcnamara/research-complexity/blob/ec1ef7703daa3edfcc6fb5792f3f0da248835b54/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-information/local.md) use regions of **labels** and prescribed ranks. Here tests are arbitrary families of **requests**, with the same numerical coefficients in all of them. Neither consistency across tests as actual dictionaries nor freedom to reselect lists is imposed by those local hypotheses. The finite-field cell model of [Clifford, Grønlund and Larsen, Theorem 3, p. 8](https://arxiv.org/pdf/1504.01836v1#page=8) charges bits per cell. No such accounting enters here. Priority and independent review are open.

[Joint.lean](Joint.lean) proves (1) for arbitrary stacked maps with the rank of $B$ as input notation, the exact factorization criterion, and (3) for arbitrary linear blocks. The outer-product rank computation, (2), completions and path proof are by hand. [check_joint.py](check_joint.py) checks the sign blocks through size four, both strict sample distinctions, dense invertible changes and every cut on paths with 3, 4, 7 and 10 labels, including the change to a feasible policy. It uses SymPy 1.14 for exact rational ranks. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for all four printed declarations.

```sh
t=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-code
.research-cache/venv/bin/python -B "$t/check_joint.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Joint.lean"
)
```
