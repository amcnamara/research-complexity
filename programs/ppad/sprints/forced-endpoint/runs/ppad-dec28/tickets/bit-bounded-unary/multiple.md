# What changes if several answers are guaranteed?

This is a scope test for [the unique-answer result](costs.md). Keep **one joint use**. Take the same exact deterministic observations and the promise that **at least two** endpoints besides zero exist and all agree in colour.

* The bit costs **one** query with hidden tables in each model and **zero** with public tables.
* Full search still has the [entire cost table for a unique answer](costs.md#exactly-one-answer-other-than-the-source). Its lower bounds use **five or three** answers with the same colour. Here one must output one vertex on each input and may choose any valid one. The number of answers is not supplied.

Allowing unique as well as multiple inputs gives the same costs as uniqueness alone for either task. The unique lower bound applies and the first or second sink exists at one joint use without any agreement assumption. Thus the search upper bounds also hold when mixed inputs must be solved for search. A bit separator has no requirement on those inputs.

## The colour of the first successor suffices

Apply the [support argument](costs.md#why-the-first-colour-matters-at-one-use). The sink reached from the source is $`U=S(0)`$ or $`V=S(U)`$. Its colour gives the common bit. A red $U$ forces that bit to be red.

Suppose $U$ is blue and the common bit is red. Then $U$ must be internal and $V$ red. The gain at the colour coordinate comes from $`FU`$, so $G$ reads that coordinate. Thus $F$ does not read it and every tail is blue. A nonzero tail other than $U$ would be a blue source, since $U$ is the only possible internal vertex. This leaves just the tails zero and $U$, hence just one answer. That contradicts multiplicity.

Consequently it suffices to see the first bit of $`S(0)`$. This is a single printed table bit in the fixed format. It is free when tables are public. To see that both colours occur even with the same arities, write the vertices as $`(c,t,a,d,j)`$. Use these two choices, padding as needed.

| Other endpoints | $S$ | $P$ |
|---|---|---|
| Three red | $`(1,c,0,0,1)`$ | $`(t,0,d,0,0)`$ |
| Three blue | $`(0,a,0,0,1)`$ | $`(d,0,t,0,0)`$ |

The two tail spaces are generated respectively by the units at $c$ and $a$. The heads all have last bit one and are disjoint from the tails. Each pair of maps has valid source and joint use one.

## Why three completions matter for search

In [the same layout](wires.md) prepend one colour coordinate with constant zero outputs and no readers. All endpoints are blue. Let $n$ be even, split $C$ into fixed halves and let $h$ make one dependency cycle in each half. Write $x$ and $y$ for the indicators of their respective live $r$ bits, with all other coordinates zero. Thus $`U=x\oplus y`$. Keep $S$ fixed. Besides the intact input consider two alternative changes to spare addresses, breaking one arrow in the first or in the second cycle respectively.

| Input | All tails | All permitted answers |
|---|---|---|
| Intact | $`0,x,y,U`$ | $`x,y,S(x),S(y),S(U)`$ |
| Break first | $`0,y`$ | $`y,U,S(y)`$ |
| Break second | $`0,x`$ | $`x,U,S(x)`$ |

Indeed each surviving cycle contributes one free common bit in the tail equations and the broken half is forced to zero. Every head has live $r$ block equal to that of $U$. The three successors of nonzero intact tails have nonempty and distinct $w$ supports by the cycle condition. These facts distinguish every listed vertex. The answer sets have pairwise intersections of sizes two, two and one, but **empty triple intersection**. The colour is identical across the three inputs. A common transcript would have to return the very same vertex for all three inputs, even with arbitrary choice among the answers.

### Two hidden lists

Use $L$, $H$, $Q$, signs and both laws from [the counting proof](batches.md). A cap on all histories again suffices, now preserving promised multiple-answer histories. The constant colour coordinate adds no dependence. The same estimates bound $`\mathbb P_1(A)\lt e^{-3n}`$ for confinement of at least half the rows.

In the eligible event keep even the optional fixed address requirement, but prescribe two single cycles, one on each given half. Its middle probability factor becomes

```math
\frac{((n/2-1)!)^2}{n^n}\ge \frac{4}{n^2}(2e)^{-n}.
```

All used labels are still distinct and exhaust the live labels. The first and last factors are unchanged. The exponential loss in the lower estimate is now $`(1+2\ln 2+1/32)n`$, plus $`O(\log n)`$, still strictly below $`3n`$ for large $n$. Some eligible input therefore lies outside $A$. Each half has a row whose final cell contains a spare, since a fully confined half would witness $A$. Use a separate change for each alternative, preserving both lists of replies and all public data in each case. This yields the displayed three completions and excludes a correct search tree. Rounding down to an even $n$ with $`1+(L+2H)n\le m`$ and padding preserves the order of the bound.

### Other observations

One public list again costs the hidden lower bound minus at most $`Hn`$ probes. With unrestricted adaptation, a transcript on an intact input that misses a live predecessor row in each half admits both changes. It must test every live predecessor row of at least one half, at least $`n/2`$ probes. Expanding whole observations and using the same upper bounds gives the whole costs.

For printed bits take $`H=2`$, $`|B|=2n`$, $n$ a power of two and $`m\ge6n+1`$. With the colour now separate, give **all** $`w_b`$ the one-based names $`2n+b`$, including offset zero. Use the even offsets for the core, with the two cycles on their images, and the odd offsets for distinct dead labels as in [the unique layout](costs.md#printed-names). Every low-bit change to a used name breaks its own half. If a transcript misses any such bit in each half, it admits all three inputs. At least $`(n/2)\log_2(2n)`$ positions must therefore be read. Choosing the largest admissible power gives $`\Omega(N)`$.

## If the exact number is known

The variable number of answers is essential to this comparison. For joint use one the tail set $W$ is the binary vector space fixed by $`GF`$. Write $`k=\dim W`$. The head set has the same size by mutuality, and its intersection with $W$ is empty or consists of $U$. Thus the number $q$ of other endpoints is

```math
q=2^{k+1}-1-2[U\in W].
```

For $`q\gt1`$ we have $`k\ge1`$. If $`q\equiv3\pmod4`$ then $U$ is a sink. If $`q\equiv1\pmod4`$ then $U$ continues to the sink $V$. Knowing this residue already removes the last predecessor test for full search. In particular at **exactly three** answers $U$ itself works, even without colour agreement. No five-versus-three lower bound here is a lower bound with the exact count revealed.

At $`q=1`$ both cases are possible, with $`k=0`$ or $`k=1`$. This is exactly the ambiguity used for the hard colour bit. With mixed answers there need be no common bit at all. For example leave the first $w$ position as colour in the two-cycle layout and ensure its address is used. Then the nonzero source $x$ is blue and $`S(U)`$ is red.
