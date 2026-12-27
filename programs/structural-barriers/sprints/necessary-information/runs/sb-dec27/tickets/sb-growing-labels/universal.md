# One worst task for each incidence relation

Fix the finite nonempty supplier incidence $P$, the $K=2^b$ labels $L$ and any first map $A$ with $p$ bits. Write $`S_z=\{x:P(x,z)\}`$. Allow all finite observer alphabets, product promises $`P(x,z)\land Q(y,z)`$ and Boolean answers satisfying $`D_1(y,z)=D_2(\beta(x,y),z)`$ there. In taking the worst case allow repeated copies of a question with identical incidence. Such repetitions preserve triangular length. In a triangular list the same support cannot occur twice.

## The graph

Use one vertex $`(a,h)`$ per attained first message $a$ and labeling $`h:X\to L`$. Join $`(a,h)`$ to $`(a',g)`$ when some question satisfies

```math
a,a'\in A(S_z),\qquad h(S_z)\cap g(S_z)=\varnothing. \qquad (1)
```

Write $`G(P,A,K)`$ for this graph. Labels in (1) are taken on the **entire** support. The two messages can be different. The least report length working for every task with this fixed first map is

```math
\left\lceil\log_2\chi(G(P,A,K))\right\rceil .
```

There is a single task attaining equality for **every** first map. In particular, with $`\tau(P)`$ the triangular length in the [assigned model](https://github.com/amcnamara/research-complexity/blob/a176998921c055660b4904145cffffa205a3b12b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-labels/proof.md#model-and-general-comparison),

```math
W(R,b,p)=
\sup_{P:\ 1\le\tau(P)\le R}\space
\min_{A:X\to\{0,1\}^p}
\left\lceil\log_2\chi(G(P,A,2^b))\right\rceil . \qquad (2)
```

The supremum uses arbitrary finite alphabets. A coloring can depend on $P$, $A$ and $b$. Its colors name all reports for all first messages. Taking separate chromatic numbers for the first classes would implicitly give the first message to the reader.

## A common decoder from a coloring

At input $y$ let $`h_y(x)=\beta(x,y)`$ on all suppliers. The observer receiving $a$ sends the color of $`(a,h_y)`$. For a report and a question, list all output bits required on legal triples giving that report and question. Use zero if the list is empty.

If two triples at $z$ give the same report, the vertices are nonadjacent and both first messages occur on $`S_z`$. There are $`u,v\in S_z`$ with $`h_y(u)=h_{y'}(v)`$. Both $`Q(y,z)`$ and $`Q(y',z)`$ hold. Applying the separate identities at these two suppliers gives

```math
D_1(y,z)=D_2(h_y(u),z)=D_2(h_{y'}(v),z)=D_1(y',z).
```

So the decoder list contains at most one distinct bit. The construction permits arbitrary public precomputation. It charges no header and adds no observation. The same proof works with repeated questions by using the actual copy in the decoder.

## A task forcing all the edges

Let the observer input be any $`h:X\to L`$. The question is $`(z,t)`$ with $`t:L\to\{0,1\}`$. Keep incidence $`P(x,z)`$. The observer promise says that $t$ is constant on $`h(S_z)`$. Ask for that constant with any default off the legal domain. This is a nonempty product promise since constant predicates are allowed. The separate label is $`h(x)`$ and the reader applies $t$.

For an edge in (1), take the predicate indicating membership in $`h(S_z)`$. This copy of $z$ is allowed for both labelings with opposite answers. Each of their first messages can arise at this question, so equal reports would be impossible. Therefore every observer map colors the graph, even when both maps are redesigned. The task itself uses no reference to $A$. This justifies the order of optimization in (2).

[Universal.lean](Universal.lean) proves `necessary`, `sufficient` and `universal` for arbitrary message types. `Safe` is the no-edge condition for equal reports. Unattained codes can be assigned arbitrary reports. Choose the binary string types of the required lengths for the application. The finite chromatic number interpretation, length accounting and supremum are hand deductions.

## Why full supports matter

Take suppliers $`x_0,x_1,\ldots,x_n`$ and $`S_i=\{x_0,x_i\}`$ for $`1\le i\le n`$. Let one first message identify $`x_0`$, with all other suppliers in the second class. Sending $`h(x_0)`$ suffices for every vertex of the universal task. The constant labelings at any fixed message form a clique of size $K$, so the answer is exactly $b$ bits.

If instead one tested disjointness of the images of just the named classes within each support, all $`K^n`$ labelings of the other suppliers would need different reports at the second message. Any changed coordinate would separate the singleton restrictions. This would demand $bn$ bits at this very same first map. The shared supplier certifies agreement even on legal triples whose actual supplier is different.

## A sufficient property expressed solely on the incidences

A potential way to get the requested quadratic bound is to assign each question a public color, with at most $`c_\delta`$ colors. For every first message $a$, labeling $h$ and color, seek a list of $`O_\delta(b)`$ labels, repetitions allowed, for which **more than half** the entries belong to $`h(S_z)`$ for each question of the color with $`a\in A(S_z)`$. The lists may depend on $a,h$. Their fixed lengths are public. Sending the lists costs $`O_\delta(b^2)`$ bits. Equal reports imply common labels by intersection of strict majorities in the same list, proving safety across first messages.

The list condition is only sufficient. A legal report can serve an arbitrary pairwise intersecting family of label sets at a question. Requiring a majority distribution for that family can already fail on seven labels. Use the seven lines of the Fano plane, each of size three. Any two meet. Every label lies on three lines, so for any probability distribution on the labels the average line mass is $`3/7`$. Padding by one unused label can only decrease that average. This separates the certificates locally and gives no lower bound against all encoders.
