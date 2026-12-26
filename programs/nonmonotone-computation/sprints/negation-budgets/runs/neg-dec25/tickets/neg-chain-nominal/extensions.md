# The reverse cost when queries may leave the weight interval

The [promise-preserving converse](reverse.md) requires span $`2h+D`$. Consider a weaker interface. Fix one substitution by constants and uncomplemented input bits, allowing repetitions and arbitrary target side. It must work with **every total monotone extension** of the same predicate on one target weight band. The image itself may fall outside the band. The lower bound below only needs two particular extensions.

Write $`n\ge6`$, $`m=\lfloor n/2\rfloor`$, $`h=n-m`$, $`A=(m-1)^2`$ and $`0\le D\le(n-1)^2-A`$. Define

```math
\begin{aligned}
L&=m^2+h,\qquad U=m^2+2h+D,\\[0pt]
R_{\rm EVEN}&=\min\{U-1,n(n-1)\},\\[0pt]
R_{\rm PM}&=\max\{R_{\rm EVEN},\min\{U,n(n-2)+2\}\}.
\end{aligned}
```

For $P$ equal to PM or EVEN, the exact minimum target span is

```math
R_P-L .
```

In particular, for $`U\le n(n-2)+2`$, this is $`h+D`$ for PM and $`h-1+D`$ for EVEN. Thus even this relaxation needs linear span at the first growing widths. The same-side identity attains the minimum for every legal $D$. The argument draws on the [earlier order test for visible PM weights](https://github.com/amcnamara/research-complexity/blob/5b820bbf2e156f2689154db2e18d78ebfe00d48b/branches/monotone-matching-between-two-edge-count-layers.md#exactly-which-weights-force-matching-on-an-embedded-cube). Here both the source extrema and the optimization over all repeated-wire substitutions matter.

## Extremal nominal inputs

A positive input for either predicate has no isolates. Some component contains the whole connected block, leaving at most $2h$ vertices outside that component. Hence $`c\le h+1`$ and $`w=d+2n-c\ge L`$. Equality holds for the complete block and a perfect matching on the remaining pairs.

The largest weight of a disconnected input is at most $`U-1`$ by the nullity bound. It is also at most $`n(n-1)`$. Indeed, take a smallest component with $r$ rows, $j$ columns and $`v=r+j\le n`$. The missing cut has size $`nv-2rj`$. For $`v=1`$ this is $n$. For $`v\ge2`$ it is at least $`nv-v^2/2\ge n`$. To attain the smaller upper bound, leave one exterior row isolated. Attach all other exterior vertices by individual bridges to a complete block and add edges arbitrarily in the connected rectangle until reaching $`R_{\rm EVEN}`$. That rectangle has capacity $`n(n-1)`$. This is a negative instance of both decisions. All connected graphs pass EVEN.

For a connected PM failure, [Hall's theorem](https://doi.org/10.1112/jlms/s1-10.37.26) gives a deficient set of $j$ rows missing at least $`n+1-j`$ columns. Connectedness excludes both $`j=1`$ and $`j=n`$. At least $`j(n+1-j)\ge2(n-1)`$ positions are missing. The upper bound is therefore $`\min\{U,n(n-2)+2\}`$. Attain it by attaching all exterior vertices to a complete block, using the same block column for two exterior rows. Keep both rows as leaves there and add any other edges up to the bound. This remains a connected PM failure. All the bridge attachments above start at nullity $A$, with each further edge adding exactly one. This proves that $`R_P`$ is the maximum negative weight.

## Identity works for every extension

Take the target interval $`[L,R_P]`$. A positive input of weight above $`R_P`$ contains a sparse positive subgraph. For PM take a matching, and for EVEN take a spanning forest of its components. These use at most $`2n-1\le L`$ edges. Add back edges up to $`R_P`$. This forces the positive answer by monotonicity.

It remains to force the negative answer when $`w\lt L`$.

* For PM take a Hall rectangle as above, now allowing any $`1\le j\le n`$, and add every edge outside this empty rectangle. The result still fails PM and has at least $`n^2-\lfloor(n+1)^2/4\rfloor\ge L`$ edges.
* For EVEN put one odd component on one side of a partition and all remaining components on the other. Both parts have odd order and the connected block is unsplit. Fill all bipartite edges within each part, keeping the cut empty. An odd part must still contain an odd component. If the part with the block has $`m+x`$ rows and $`m+y`$ columns, the new weight is
```math
(m+x)(m+y)+(h-x)(h-y)
=m^2+h^2-(h-m)(x+y)+2xy\ \ge\ m^2+h^2-2h\ \ge\ L .
```

In either case stop at weight $L$. This gives a negative supergraph in the weight promise. The comparison graphs need no nominal block or nullity promise.

## No other substitution saves span

Suppose the target band is $`[b,b+W]`$. Two allowed extensions are the target predicate AND the test for weight at least $b$, and the target predicate OR the test for weight above $`b+W`$. Thus every source positive has image weight at least $b$ and every source negative has image weight at most $`b+W`$.

Write the projected weight as $`C+\sum_e r_e x_e`$, where $`r_e`$ counts occurrences. Every $`r_e\ge1`$ by the [pivotal deletion at zero excess](reverse.md#one-projection-preserving-the-decision). Independently permute the rows and columns of a minimum positive and of a maximum negative uniformly. All relabelings remain promised because the block is unnamed. With $`\rho=\sum_e r_e/n^2\ge1`$, the expected image weights give

```math
b\le C+\rho L,\qquad C+\rho R_P\le b+W,
\qquad W\ge \rho(R_P-L)\ge R_P-L .
```

This argument would not force the same inequalities for one specially chosen extension that is known to be correct on extra weights. It does not exclude a composition with guards or several queries.
