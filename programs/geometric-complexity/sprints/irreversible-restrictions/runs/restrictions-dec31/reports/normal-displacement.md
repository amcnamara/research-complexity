# Which errors can a change of child prices remove?

**Supervisor · [signed](../../../../../OBLIGATIONS.md) · structural test.** Suppose different probes can read different representatives of the same child prices. There is a natural freedom to move each representative by a price that vanishes on that probe's winning words. This freedom cannot change the error at **any** comparison made linear by exactly one probe. The assertion concerns the error on the actual averaged gaps. It survives arbitrary sharing and holds at a minimum. The example below showing many errors uses a supplied representation.

## Moving the representatives

Use the [all-price model](../../../SPRINT.md) on binary singles and distinct pair products. Homogenize bounded uniform absolute error by dividing the graph at a large multiple of the price by that multiple and taking the limit. Write the resulting circuit with $P$ physical binary maxima in the form
```math
 g=B w+A x,\qquad x_i=H(g_i),\qquad h_m(w)=b w+c x,\qquad H(t)=\max(t,0).
```
Here $A$ is strictly lower triangular. These matrices include all raw bypasses, signs and paths. One hinge output serves every consumer.

Fix one ordinary sublist of weighted register probes exposing faces that project onto the full smaller hull, and use the [mixed comparison rule](../tickets/ir-minority/mixture.md) at `8be8fb880225435466488cd68ab1913381ec0090`. Use coefficient one for each selected probe and the compensating coefficient at the all-tied base. The [independent review](../tickets/ir-check-lists/review.md) at `c1a800900120086390a9e19579d1fa20d8e64c04` gives the simultaneous count with common raw input. The following change of representatives is an additional test outside that review.

Write $L u$ for extension of the child prices by zero. At probe $j$ let $N_j$ be the space of prices vanishing on every winning word. This is the span of the face's normal cone. Each maximizer set includes the empty word, and sufficiently small perturbations of an exposing price in either sign of any such direction keep every other word strictly behind. Thus a directional input $L u+v_j$ with $v_j\in N_j$ still gives $h_n(u)$ for **every** child price. Use $L u$ at the base throughout.

Choose a generic center within each relative interior after seeing the graph. For that center pick a compatible resolution of the comparisons into bits $d_i$ with one meaning the gap is passed and zero meaning zero is passed. The resolution at a tie is arbitrary. Put
```math
 G_j=(I-A\,\mathrm{diag}(d))^{-1}B,\qquad D_j=\mathrm{diag}(d)G_j .
```
Every row of $G_j$ tied at the center vanishes on $N_j$. Indeed exclude the finitely many kernels of resolved rows nonzero on that span. The resolved map at the center gives the actual gaps there by triangular substitution.

In the directional graph, replacing $L u$ by $L u+v_j$ changes the gaps by exactly $G_jv_j$ and the hinge outputs by $D_jv_j$. Induct in gate order. A strict slot reads its prescribed linear branch. At a tie the input change vanishes, so the two evaluations of its positive part agree even when the common direction is itself on a wall. In particular the output change is independent of the child price for fixed $v_j$. The identities hold pointwise for arbitrary choices $v_j(u)$. Nonlinear choices would have to be paid for if used in an implementation.

## An invariant on the comparisons proposed for removal

Set
```math
 a=\sum_j v_j,\qquad y=\sum_j D_j v_j,\qquad
 z=\sum_j G_j v_j=B a+A y,\qquad b a+c y=0 .
```
The last equality holds because all individual scalar answers are unchanged. Denote the actual averages of directional gaps and hinge outputs by $\bar g,\bar x$. They change by $z,y$ respectively. Let $t_i$ count probes strict at slot $i$ and $s_i$ those strict on its positive branch. The error to be supplied at the averaged input is
```math
 e_i=\bar x_i-s_i\bar g_i-(1-t_i)H(\bar g_i).
```

* If $t_i=0$, then $y_i=z_i=0$.
* If $t_i=1$, all changes come from its one strict probe. Thus $y_i=s_i z_i$ and the change of $e_i$ is **exactly zero**. No adjustment of the other input representatives can remove even the first nonzero such error.

There is also a joint bound. Form the linear space
```math
 \mathcal D=\sum_j\{(v,D_jv):v\in N_j\}.
```
The freedom with fixed aggregate raw input has dimension at most the number of multiply hit positions,
```math
 \dim\mathcal D-\dim\Big(\sum_j N_j\Big)
 \ \le\ \#\{i:t_i\ge 2\}.
```
Indeed on the kernel $a=0$ send $y$ to the entries $y_i-s_i(Ay)_i$ on those positions. If these entries vanish then the two previous cases give $y=\mathrm{diag}(s)A y$ on the entire graph, hence $y=0$ by strict triangularity. This is an injectivity calculation on one graph. It gives no charge per direction.

For **linear** changes of representatives one can keep every desired hinge of [internal (3)](../tickets/ir-internal/internal.md#2-sum-the-errors-before-requesting-any-signals) at `89754e41e1547341321780aa8361183a4a5e91d9`. Replace its proposed input shift by that shift minus $z_i$. The ideal input is then unchanged. All differences in the raw terms and in the ideal averages are available linear functions. More explicitly, writing $S=\mathrm{diag}(s)$, the change in $\bar x-S\bar g$ is $y-Sz$. With $T=(I-AS)^{-1}$ the net change in a target input is
```math
 TB a+TA(y-Sz)-z=0.
```
The output change is $b a+c y=0$. The substitution works in reverse by negating the changes. A new choice of desired functions or a graph that only supplies the scalar still has to be considered separately.

## An example with independent errors and a cheap escape

Let $k=\lceil 2\log_2(m+1)\rceil$, $n=m-k$. Take the zero weight and the first unit weight from the usual spanning list. Separate one retained bit $x$, the other bits $y$, and the unsigned register $U$. For each word $y$, consider the three vertices
```math
 C_y=(0,y,0),\qquad A_y=(1,y,1),\qquad B_y=(1,y,0)
```
in the order $(x,y,U)$. Here vertex notation refers to the associated singles and pair products. In a binary maximum tree for the full support, group these disjoint triples first. Include every other vertex once. This is a test of a supplied signed circuit, with no claim of minimality. Each leaf can win uniquely by setting appropriate singleton prices.

Within each triple subtract the score of $C_y$ from the other two scores to get $\alpha,\beta$. Use $p=H(\alpha)$ followed by $q=H(\beta-p)$. Adding $p+q$ to the first score gives the triple maximum. Both child score differences on the raw lift equal
```math
 t_y=u_x+\sum_{i:y_i=1}u_{x i},
```
where $i$ runs over the other retained labels. In the zero-weight face only $C_y,B_y$ of the triple win. At the first unit weight only $C_y,A_y$ win. This holds throughout their relative interiors. The two hinge responses are therefore

| Execution | First | Second |
|---|---|---|
| Base | $H(t_y)$ | $0$ |
| Zero weight | $0$ | $H(t_y)$ |
| Unit weight | $H(t_y)$ | $0$ |
| Sum of probes minus base | $0$ | $H(t_y)$ |

Each of the two gates is strict negative exactly once. Both mixed operations are identically zero on **any** current inputs. Yet the second error is $H(t_y)$ for every choice of representatives. These $r=2^{n-1}$ errors are independent modulo linear functions. The forms $t_y$ have distinct hyperplanes because the coefficient of $u_x$ is always one. On a generic point of each hyperplane the slope jump isolates its coefficient in any proposed dependence.

Thus supplying all these prescribed corrections from raw prices and linear readings requires exactly $r$ physical maxima, even with signed linear operations and arbitrary fan-out. Each comparison adds at most one dimension and the $r$ indicated hinges suffice. This is a cost to generate those readings. A later computation may already contain some of them.

There is an explicit all-price escape on this very example. The individual triple maxima cover every retained word when the register is forgotten. For the child discard the other leaves and keep just one hinge per triple plus $r-1$ comparisons above the triples. The cost $2r-1$ includes the entire repair. With $M=G(m)$ the supplied parent costs $P=2^m-1$, so after charging $P-M$ the net saving against a minimum is only $M-(2r-1)$. Its sign at the records in the brief has no guarantee. There is no summation over alternative children.

The example rules out obtaining cheap simultaneous recovery of all forced readings solely by changing directions invisible on each winning face. It leaves favorable proposals, scalar cancellations, a different sublist or complete redesign at a minimum open. To get the near-cubic bound one still needs to retain at least the [record margin](../../../SPRINT.md#the-test-at-a-hard-length) after all charges. Neither the degree-by-degree test for unbounded fixed degree nor fixed fractional deletion follows. There is no implication for simultaneous row deletion in a pair of arbitrary real lifts. The unrestricted growth questions for $G$ and $V$ remain **Open**.

## Coverage

The starting genericity argument and mixed comparison rule come from the linked register work. The displacement test and disjoint triples here are supervisory arguments. The [prior comparison](2026-12-31-171230-hour-two.md#review-attribution-and-coverage) with disjoint stable Boolean blocks does not give a decomposition of real price inputs. Even the distinct triples above share the same singleton price. Priority and independent verification are open.

[NormalDisplacement.lean](NormalDisplacement.lean) checks the unique-hit scalar identity, the triangular induction for injectivity and the triple responses. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound`. Genericity, the circuit induction, the example's independence and the comparison with the record are by hand.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/reports
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/NormalDisplacement.lean")
node graph/github_math.cjs "$d/normal-displacement.md"
```
