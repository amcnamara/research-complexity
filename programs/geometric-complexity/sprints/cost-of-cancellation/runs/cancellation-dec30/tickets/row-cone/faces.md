# What the minimal faces force on a whole class

Use the exact [positive system (6)](../exceptional-width/count.md) and [paired prices and panels (12)–(19)](../exceptional-width/width.md) at `3c0690c317b1a7e9ba566b23ec31df4f82ff5cf1`. The good coefficient functions are permuted by relabeling. The other functions are unrestricted. **Fix both lists and their designations on all real prices.** A column may use any nonnegative representation of its full slack function, once per visible point for all prices and all chains. One may work on vertices and extend by convex combinations. Allowing separate choices also for every nonvertex only enlarges the freedom.

## The exact local freedom

Write $A,B$ for the two linear maps from the good and exceptional coefficient spaces of columns to functions of price. Thus a column for $x$ satisfies

```math
                  Az_x+Bt_x=s_x,\qquad s_x(w)=h_X(w)-w\cdot x,\qquad z_x,t_x\ge0 .
```

The joint cone is finitely generated in a finite dimensional function space, even though we test every price. Discard identically zero slots. Let $`I_x,J_x`$ be the two sets of generators in the **smallest face** of the cone containing $`s_x`$. They are exactly the slots that can occur positively in some solution. Indeed any summand of a point of a face belongs to the face. Conversely, the vectors $v$ of the cone with $`s_x-\epsilon v`$ in the cone for some $`\epsilon\gt0`$ form a face containing $`s_x`$. Closure under addition follows by halving the smaller admissible step. The face property follows by adding back one of the summands. So each listed generator can occur. Average finitely many solutions to realize them all positively at once.

Write $`A_I,B_J`$ for the maps restricted to the indicated slots. Choose a finite test list $`\mathcal R`$. Let $P$ restrict functions to this list and quotient by all functions $`w\mapsto w\cdot v`$. The possible $`PBt_x`$ form a compact convex polytope $`E_x`$. Indeed, each slot is bounded by evaluating the nonnegative identity at one price positive on its generator. The affine hull of $`E_x`$ has direction space

```math
       Q_x=P\big(\mathrm{im}\,A_{I_x}\cap\mathrm{im}\,B_{J_x}\big).             \qquad (22)
```

Every difference is in this space. Conversely, add to one side and subtract from the other the same signed combination in the intersection. A sufficiently small multiple is feasible at the simultaneous positive solution. Take the intersection **before** restriction and quotient. Both full systems have to agree on every price.

Joint moves can exceed all proportional mergers. On a square take the ordinary coefficient $`[w_1]_+`$ and partition its positive domain into four nonempty sectors indexed by two bits. Replace this coefficient by its two restrictions according to the first bit on the good side, and its two restrictions according to the second bit on the exceptional side. Keep the remaining ordinary rows exceptional. The good pair and the exceptional pair both sum to the original function. No exceptional sector belongs to the good cone. One can transfer the entire common factor between the two pairs by changing all four entries together.

For a family of panels with specified point columns, a simultaneous rank bound $k$ is equivalent to the following condition. Choose for each panel $`\tau`$ a direction subspace $`W_\tau`$ of dimension at most $k$ and for each of its chains $i$ a translate $`b_{\tau i}+W_\tau`$. For each distinct point $x$, the polytope $`E_x`$ must meet the **intersection** of all translates for chains containing $x$. This follows by telescoping the consecutive differences in either direction, then taking one preimage per point. It describes the freedom for independently chosen point columns. Additional convex extension requirements can only constrain this choice. Direction spaces alone need not certify a feasible positive move.

## A rank lower bound immune even to signed moves

For a reference panel $`\tau`$, quotient the range of $P$ once more by $`Q_\tau=\sum_{x\text{ on panel }\tau} Q_x`$. Let $`r_\tau`$ be the rank of the $tm$ consecutive changes of $PBt$ in this further quotient. It is independent of every choice. In particular $`r_\tau\le k_\tau`$ for any assignment in [the parent test](../exceptional-width/width.md#4-charge-the-exceptional-products-once).

**Claim.** For $`X=C_n+H`$, arbitrary polytopal $H$ and $`|J|=o(n^3)`$ good slots, the parent panels can be fixed using only the rows and the addition, before the columns. If $`\mathcal C`$ is any class of profiles with equal exceptional row support, then for **each** $`\tau\in\mathcal C`$,

```math
 \dim\mathop{\mathrm{aff}}\nolimits\{(\pi_i(j))_{ij}:\pi\in\mathcal C\} \ \le\ r_\tau,\qquad |\mathcal C|\le m^{r_\tau},\qquad (m!)^t\le 2^e m^{\max_\tau r_\tau}.                                  \qquad (23)
```

Here $`t,m=\Theta(n)`$, $D=n(n+1)/2$ and $e$ counts exceptional slots. The affine dimension is of the rank vectors in the orders, with coordinates $`j\in B_i`$. The last inequality uses the full family of profiles. The first two work for any subfamily.

**Proof.** Use $`M=\lfloor n/2\rfloor`$ two-label groups on a circle. Write $q(p)$ for the primary price with active singles one, internal pairs $-2$ and pairs between groups at distance $`\ell`$ priced at $`p_\ell`$. Unused entries are zero. Choose $`p^0`$ and positive single-axis steps $`p^\ell`$ as in [step 1](../exceptional-width/width.md#1-localize-on-one-face-with-paired-labels), with $`|p_\ell|\lt1/(4D)`$ and the same maximizing face of $H$ throughout. Take all label translates. The tied target words select one bit in each group.

Here is a uniform choice of the deleted distances in [step 2](../exceptional-width/width.md#2-four-rows-leave-a-dense-graph). Each good slot is supported on at most two labels by the [support argument](../broken-symmetry/descent.md#3-spend-the-original-pair-multiplicity) at `99aafda93981300a3951a9304f5c920f38526d2a`, using [Kaibel, Pashkovich and Theis, Lemma 20](https://arxiv.org/pdf/0911.3712v3#page=15). Write $`a_o(p)`$ for the within-group coefficient for each two-label orbit. There are at most $T=o(n)$ such orbits. Delete distance $`\ell`$ whenever its coordinate vector lies in the span of the at most $T$ vectors $`(a_o(p^h)-a_o(p^0))_h`$. This deletes at most $T$ distances and uses no column information.

In detail, let $g$ be a signed combination of good rows using only indices that can occur on the primary face. Suppose $`g(w)=-w\cdot v`$ throughout the primary translates. For two groups $(a,b),(c,d)$ set $`V=e_{ac}+e_{bd}-e_{ad}-e_{bc}`$. Exchange $b,c$ in the price and use the four choices of further swapping in each original group with signs $+,-,-,+$. The mixed price is $`-2(2+p_\ell)V`$. The two toggles kill all terms away from the four displayed supports, using a parity correction in a spare group as in the parent. Cross coefficients times the allowed entries are zero by primary tightness on **each** possible slot. The surviving equality after division by two is

```math
                   (2+p_\ell)V\cdot v=\sum_o a_o(p)Z_o ,               \qquad (24)
```

with $`Z_o`$ the same signed contrast of summed entries of orbit $o$ for every parameter. Subtracting the base equation gives $`V\cdot v=0`$ on every retained edge. This argument needs only the forced zeros, so it applies also to signed corrections inside the minimal faces.

Use the parent [dense graph construction](../exceptional-width/width.md#3-keep-independent-orders-on-this-graph) on the remaining edges. For reference group $r$ and signs $`s_i`$ of the chosen bits the graph coordinates are $`(1+s_i s_r)/2`$, with $`s_i s_j`$ read by $`V_{ij}`$. The child prices $`u_\pi`$ differ from $`q(p^0)`$ by retained contrasts alone. Include all children in $`\mathcal R`$. For each $`\tau`$ add a **single actual maximizer** of $H$ at $`u_\tau`$ to each of its prefix words with the correct address and threshold. The small common steps preserve the earlier maximizing faces, including persistent ties. Every point of the panel is optimal at $`u_\tau`$ and every primary price. Keep the same columns even on other translates.

Take a formal combination of the successive changes in the kernel defining $`r_\tau`$. By (22) one can subtract an aggregate signed function $h$ from the exceptional change and add it to the good change so that the exceptional change becomes price-linear on $`\mathcal R`$. The corrected good change is then price-linear too because the full slack change is linear. This uses only a signed equality, even if no finite positive move realizes the correction. The good side still uses only allowed slots, so (24) makes it zero on every retained contrast and primary tightness makes its value zero at $`q(p^0)`$. Thus it vanishes at each child. On the exceptional side all permitted generators vanish at $`u_\tau`$, hence at every $`u_\pi`$ in its class by equality of supports. This applies also to the exceptional expression for $h$. So the **full** changes on the class vanish.

The resulting kernel inclusion bounds the rank of the full changes on the class by $`r_\tau`$. At the step adding $j$ to selector $i$ these changes have entry $`2\delta(\pi_i(j)-\tau_i(j))`$ by [equation (19)](../exceptional-width/width.md#4-charge-the-exceptional-products-once), where $`\delta\gt0`$ is the common final price step. The optimizing translate cancels. This gives the affine dimension in (23). In fact one may quotient by the sum of (22) over **all panels of the class** at once. All these indices still obey the same primary zeros and exceptional zeros. Independent coordinates determine the rows and each has at most $m$ possibilities. Counting at most $`2^e`$ support classes finishes the proof.

In particular if $`e=o(D\log D)`$, some class has forced rank at least $(1-o(1))tm$ at **every** representative. The same holds outside a vanishing fraction of all profiles by counting those with rank below any fixed fractional threshold. Thus the low-rank selection step for such classes would have to exclude the classes themselves. The quotient removes even more freedom than optimization over feasible column assignments.
