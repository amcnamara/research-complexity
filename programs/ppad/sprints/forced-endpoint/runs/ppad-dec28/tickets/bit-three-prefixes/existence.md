# What the mixed replies leave undetermined

There are two different columns on the red slice. For the node $101$ the **existential** one is positive if any answer begins with that prefix. The **choice** version may return zero if some answer does not begin there. The [unrestricted transfer](unrestricted.md) covers joint choice, allowing a new common witness for each optimized group. The following tests delimit its use for true existence.

## A quantitative failure with direct access to every input bit

Use the [sensitive-name prints](three.md#why-the-name-cost-fits) with $a=0,b=1$, taking the union over all displayed $i,t$ and both choices of the name. Every row has exactly three red answers. The head $S(s)$ is the **same** word $10^{m-1}$ on every row. Thus selecting this whole word costs zero gates. This also gives zero choice cost for every group of physical prefixes, simultaneously. All corresponding choice deletion losses vanish.

Yet on those very rows true existence at $101$ costs $\Omega_K(N)$. Indeed it distinguishes the members of each pair differing at one printed bit, and these positions are distinct for the different $i,t$. This is a dependence bound in unrestricted fan-in-two DAGs on the **full** input, valid for every redesign and every completion. It can be made two-sided for colour by adjoining the [blue print](completion.md#a-blue-print-with-all-permutations-distinct). Reading the entry at zero of the first successor table gives colour on the enlarged domain. The red slice of this subfamily is unchanged.

In particular there is no general transfer on subfamilies pricing true existence by a multiple of word-selection cost plus $o(N)$, even if the multiplier is arbitrarily large and finite. A linear or larger additive term escapes this counterexample. It yields no superpolynomial bound.

There is a second, informational obstruction. If all labels are functions of the original vertex only, the rule returning their value at the shared head works on every such red row. Even all the mixed-legal label replies together can give **identical** observations when true existence differs. This blocks a reconstruction from those replies alone. It says nothing about arbitrary additional computation on the print or reductions constructing different graphs. In contrast the linear essential-input bound above already allows full access.

## The exact polynomial hypothesis for existence

For each fixed $K\ge2$, polynomial size for true $101$ on $R$ is equivalent to the following statement.

> For every family of polynomial-size Boolean circuits $V(x,y)$ and $L(x,y)$ with polynomially bounded witness length, on any promised rows $x$ with exactly one accepting $y$, the bit $L(x,y)$ on that witness has polynomial-size circuits in $x$.

Widths and description sizes are polynomial in the original input length. All circuits are nonuniform and total with arbitrary answers outside the relevant promise. There is no promise-recognition cost.

**From labels to existence.** The witness for a red exact-three print is the sorted triple of its distinct nonsource endpoints. Verify order, nonzero and incidence separately. Exactly one such triple exists on these rows. Its label says whether any of the words begins with $101$. Reading all names, computing the local tables and testing the two compositions cost polynomial size. Thus the stated hypothesis gives the column. The same argument works for any fixed node, or any polynomially specified polynomial-size family of nodes by a joint index input.

**From existence to labels.** Adapt the [detached pair template](../bit-prefix-loss/blocks.md#exact-layout) at `cd3362dfd8f3aa0e51d9c825aef004f4fd431cce`. Use old vertex coordinates $(c,t,r,Y)$ with $Y=(y,g,q)$ for witness, circuit cells and one guard. The circuit has a marker cell with constant update one, public-input cells updated from the marker by the table $(0,x_i)$, and the topological fan-in-two gates of $V,L$. Include two separate output cells for acceptance and for **marker AND label**. Let $G_x(y,g)$ be all their simultaneous updates, using old bits. Put

```math
\begin{aligned}
H_x(Y)&=(y,G_x(y,g),\neg g_{\rm acc}\land\neg q),\\[0pt]
S(c,t,r,Y)&=(1,t,1,H_x(Y)),\\[0pt]
P(c,t,r,Y)&=(t,t,0,tY).
\end{aligned}
```

The only tails at tag zero and one respectively are the source and the words $(1,1,0,Y)$ with $H_x(Y)=Y$. This follows directly by applying $P$ to $S$. At a fixed point the trace is forced in gate order and the guard equation has a solution only on acceptance, when $q=0$. Therefore there is one extra tail on the promise. The head of each edge has phase one. The tag-zero head is red with masked label zero because the old marker was zero. Both tag-one endpoints are red with the actual witness label. The source equations hold, and the two edges have four distinct ends.

Append a zero coordinate in both outputs, and use a fixed permutation putting it second and the masked label cell third, keeping colour first. This introduces no incident vertices with the appended bit one. The rule for every bit still uses at most two old positions. The width is the number of witness and gate cells plus a constant, and the full print including names is polynomial. Only an indicated entry per public-input cell depends on $x$ and it is a literal wire. Thus on these constant-red rows

```math
[\text{some answer begins with }101]=L(x,y),\qquad
[\text{a zero reply is legal for choice}]=1.
```

Substituting the print into any unrestricted optimum for the existential column proves the implication without multiplying the price of shared gates. The fixed head is a valid choice irrespective of the unknown label.

**Consequence.** The analogous polynomial condition for the [original existential deletion losses](three.md#a-consequence-for-shared-deletion-costs) in this subtree gives the same unique-witness hypothesis. One direction is the earlier descent. In the other direction take the prefix itself as an input to the sorted-triple label circuit, pad it with a length field, and use the resulting polynomial bound for every prefix. Appending a circuit for the deleted output bounds each loss even after complete redesign.

This identifies the precise remaining implication for a converse with genuine existence. Polynomial arbitrary separators would have to imply polynomial circuits for **all** such unique-witness labels. The coherent-selection theorem gives one true endpoint, which may always be the fixed head in the detached pair construction. No separation between these polynomial hypotheses is asserted.
