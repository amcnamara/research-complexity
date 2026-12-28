# Combining a common table with supplier samples

Use the [exact one-bit model](integer.md). Partition the incident questions into blocks such that any two questions in a block have intersecting supplier supports in $X$. The common supplier can depend on the pair. The same observer input can never force opposite bits within a block, even when the suppliers in the current first class have no such common witness.

Take two kinds of complete rectangles in $P$.

* There are $m$ ordinary rectangles, allowed to cross the blocks.
* The other rectangles carry positive weights of total $L$. Each of these has its right side inside a single block.

Require each incidence to belong to some ordinary rectangle or to have weighted coverage at least one. Write $`M=m+L`$, $`J_M=1+\ln(1+\ln M)`$. For $`32\log_2(M+1)\le p\le M`$ there is a common deterministic chain with

```math
|A|\le p,\qquad
|B|=O\left(\frac{L+mJ_M}{p}+\log(M+1)\right).
```

If the questions can be divided in advance into those covered at **every** incidence by the ordinary rectangles and those covered at **every** incidence by the weighted rectangles, the report bound improves to $`O(M/p+\log(M+1))`$. This includes the case $m=0$. It permits the ordinary part to have arbitrarily many conflicts across the blocks. All constants are absolute.

## A criterion at the requested scale

In particular suppose one can order the suppliers so that at every incidence $`(x,z)`$ the weight of rectangles of an optimal cover containing **both** $`(x,z)`$ and $`(x_z,z)`$ is at least a constant $`\delta\gt0`$, where $`x_z`$ is the first supplier admitting $z$. Then $`O_\delta(w^{1/4})`$ report bits suffice at the stated budget.

Indeed group the questions by $`x_z`$. In each rectangle restrict its right side to questions assigned to the earliest supplier on its left side. Every term counted for the condition survives, since no earlier supplier of that rectangle could miss $z$. Divide the weights by $`\delta`$ and discard empty terms. This gives $`m=0`$, $`L\le w/\delta`$. For bounded weights the ordinary first-hit representatives suffice. More generally, any decomposition with $`L+m J_M=O(w)`$ suffices, or simply $`M=O(w)`$ for the divided questions.

For example, in [the balanced cut product](examples.md) the original rectangles already respect the row and group blocks. The common-weight condition holds too. Given a cut covering one permitted symbol against a fixed exclusion, any different permitted symbol belongs to the cut with probability $`(n/2-1)/(n-2)=1/2`$. Even the [long exclusions](obstacle.md) have the required blocks when $`n\gt2d`$, because any two exclusion sets in one group miss some common symbol. Their displayed rectangles respect the blocks exactly. This criterion does not require an integral cover of size comparable to $w$.

## Constructing the classes

Set $`h=128 M/p`$, $`r=128(1+m/p)`$. If $m$ is positive use the [logarithmic maximizer and random sets](integer.md#assign-costs-and-cover-the-suppliers) on just the ordinary rectangles, with $`a_i=1/(r\mu(U_i))`$. The derivative gives total incident cost at most $`m/r\le p/128`$ per supplier. An independent set retaining each index with probability $`e^{-a_i}`$ contains all of a given supplier's indices with probability at least $`e^{-p/128}`$. Conditioned on this event the expected cost is at most $`p/128+m`$. Thus some list of $`2^{\lfloor p/2\rfloor}`$ sets covers all supplier patterns using sets of cost at most $`4(m+p)`$. Indeed for independent sets the failure bound is

```math
2^m\exp\left(-2^{\lfloor p/2\rfloor}e^{-p/128}/2\right)\lt 1
```

by the lower bound on $p$. Assign each supplier the first suitable set. If $m=0$ omit this field and use a single initial class.

At any current class $F$ call a rectangle live when its left side meets $F$. Measure the class by $R$, the sum of live ordinary costs divided by $r$ plus live fractional weight divided by $h$. Initially $`R\le4(m+p)/r+L/h\le5p/128`$ within each chosen set.

For any test observer input let $`s_j`$ sum the costs of live ordinary rectangles whose right sides contain a permitted question forcing $j$. Let $`d_j`$ count blocks containing a permitted question forcing $j$ with an incidence in $F$ **uncovered by the ordinary rectangles**. In the case of divided questions first restrict each type of rectangle to its own part. Put $`u_j=s_j/r+d_j/h`$. In the child of suppliers with label $`1-j`$, the measure drops by at least $`u_j`$. Every counted ordinary rectangle disappears. For each counted block choose one such uncovered incidence. It has at least one unit of live fractional weight disappearing by completeness. Different blocks charge disjoint terms.

Split by the test label whenever

```math
2^{-u_0}+2^{-u_1}\le1.
```

The sum of $`2^R`$ over children is at most the parent value and both children lose positive measure. Thus each set produces at most $`2^{5p/128}`$ leaves. The set and leaf fields together fit $p$ bits. All tests are fixed in the tree before the actual inputs arrive.

## The two reporting tools

At a terminal class with the actual observer value choose $j$ with $`u_j\le u_{1-j}`$. Failure of the split test gives $`u_j\le1`$. For $`u_j\gt0`$ it also gives $`u_{1-j}\lt\log_2(2/u_j)`$, since $`1-2^{-u_j}\ge u_j/2`$.

1. For any fixed $`A\ge r`$, a public library can hit all ordinary rectangles in an arbitrary set of cost at most $A$, sending a list index and actual supplier labels in $`O(A+\log(M+1))`$ bits. The [sample argument](integer.md#one-library-across-all-first-messages) with intensity $A$ gives success probability at least $`e^{-A}`$ by positive association, since each hit probability is at least $`e^{-a_i}`$. Truncation at $`4A`$ and the union bound over $`2^m`$ profiles apply unchanged. When a listed supplier admits the question, use its actual label, which is always correct under the separate decoder on legal triples.
2. A table of $`O(h+\log(M+1))`$ bits can specify the labels on **all counted blocks**. In fact $`2^{-d_0/h}+2^{-d_1/h}\gt1`$. There are at most $L$ blocks ever needed, since each has an incidence with unit weighted coverage and the blocks use disjoint weights. For completeness take $`a\le b`$ to be the counts in increasing order. When $a=0$ use one label. Otherwise $`a\le h`$ and $`b\lt h\log_2(2h/a)`$. Given the minority bit and $a$, independently assign that bit on each block with probability $`a/(2h)`$. The negative binary logarithm of success is at most $`3a\log_2(2h/a)\le6h`$, by $`-\log_2(1-v)\le4v`$ for $`v\le1/2`$. There are at most $`3^{\lfloor L\rfloor}`$ partial block assignments. A union bound fixes a sufficient list of $`\lceil 2^{6h}(1+L\ln 3)\rceil`$ trials for each count and orientation. Include the count, orientation and table index. This is the [earlier block estimate](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/peeling.md#one-separate-bit) with a fixed public partition.

For divided questions use tool 1 with $`A=r`$ on just the ordinary rectangles counted on side $j$. Use the listed answers on the ordinary part, defaulting to $`1-j`$ if unhit. Use tool 2 on the weighted part. The question selects the part.

## Mixed incidences within a question

In general the block table may give the wrong bit on a block that has **only** ordinary incidences in the present class. If one samples only side $j$, an unhit ordinary question on the other side could receive this wrong bit. To avoid that ambiguity let $`D=\log_2(M+1)`$.

* If $`u_j\le1/D`$, hit the ordinary rectangles on side $j$ by tool 1 with $`A=r`$. Separately list the at most $`h/D`$ counted blocks on side $j$ explicitly by number. Use any listed supplier admitting the question. If none does, use $j$ on the listed blocks and $`1-j`$ elsewhere. Every question forcing $j$ is accounted for. A question forcing the other bit cannot share a listed block. The block numbers with padding cost $`O(h+D)`$.
* Otherwise $`s_0+s_1\le r(1+\log_2(2D))`$. Apply tool 1 with this last upper bound as $A$ on both sets together. Use the block table from tool 2 only for questions missed by the list. A forced question missed by the list must have a counted block, so the answer is exact.

Include the mode, label, all control fields and padding. In both modes the reader applies $`D_2`$ to the selected label and its own question. This proves the claims.

The mixed estimate would give a general improvement if every optimal fractional representation admitted such a decomposition at a controlled cost. This has not been established. The fixed-partition counterexample in [the pair construction](pairs.md) concerns a different constraint on the first classes.
