# When a term has to certify a colour

Use [the original difference rows](family.md) and the same [cost convention](costs.md#model). Take $`q=2k`$ prefix bits $z$ in the order given by their pairs, and two suffix words $`a,c`$ of length $`r=n-k`$. The forced bit is

```math
 b(z,a,c)=\mathop{\mathrm{par}}\nolimits(z)\,[c=\bar a],
 \qquad \mathop{\mathrm{par}}\nolimits(z)=\bigoplus_{j=1}^q z_j.
```

Here every variable is still visible only through fixed wiring and literal table entries. The next calculation separates the effect of changing fields from the additional requirement that an individual term know the answer.

## Unrestricted cubes

The exact parity support and signed mass are

```math
 T_{\mathbb F_2}=q\,2^r,\qquad
 M_{\mathbb R}=M_{\mathbb Z}=2^{q-1}2^r .
```

For support over any field $F$ of characteristic different from two,

```math
 2^r\max\left\{q,(3/2)^q-\tfrac12\right\}
 \le T_F\le 2^{q-1}2^r.
```

The two lower bounds on support use rank on the **same** suffix matching for each test on the prefix. Write a term as $`C(z)A(a)B(c)`$ by the literal projection. Each nonzero contribution to a tested matrix has rank at most one.

**Edge differences work in every field.** Subtract the two answers across any undirected edge of the prefix cube. The result is the suffix permutation matrix up to sign, of rank $`2^r`$. Thus at least that many terms must change across the edge. A prefix cube fixing $w$ positions cuts $`w2^{q-w}`$ edges. This is at most $`2^{q-1}`$, since $`w\le 2^{w-1}`$ for $`w\ge1`$ and a constant cuts none. Sum over $`q2^{q-1}`$ edges. Conversely multiply each prefix variable by each of the $`2^r`$ matching minterms and add modulo two. This proves optimality in characteristic two.

**Alternating sums see the field.** On the full cube of $`q+2r`$ bits put weight $`(-1)^{|z|+|a|+|c|}`$. Every term pairs to zero if any bit is free, and otherwise has absolute pairing at most one. All $`2^{q-1+r}`$ ones of $b$ have the same sign. This proves the mass lower bound. Their point indicators attain it over the integers, giving the support upper bound as well.

For a support bound independent of coefficient magnitude, take the alternating sum on **each** prefix face, with values left as suffix matrices. On a face with $`d\ge1`$ free coordinates the result is $`-2^{d-1}`$ times the permutation matrix, using total prefix Hamming weight in the sign. At a point the result has full rank just on odd points. Thus $`3^q-2^{q-1}`$ faces require rank $`2^r`$ when the characteristic differs from two. For each specified literal of $C$, the face may leave it free or pin it to that value. Every variable missing from $C$ must be pinned, with either value allowed. Otherwise the intersection is empty or a free bit cancels. Hence a term contributes to at most $`2^q`$ tests. Counting contributions proves the displayed bound. In characteristic two every test with $`d\ge2`$ vanishes.

## A separate price for certifying the answer

Now require each nonzero term to meet at most one of the two promised colours. This is the promise-side monochromaticity condition. In any coefficient field, the support minimum for representing **the bit** on this family becomes exactly $`2^{q-1+r}`$. Each red input becomes blue on flipping any one data bit. A projected cube containing such a point and any other point contains a blue neighbour. A monochromatic term can therefore cover at most one red point. The red point indicators again attain the count. They can even fix all printed bits to certify colour against the full promise, while the upper-bound sum is required to represent the bit only on the family.

At $`k=n`$, every data point is isolated in its own colour. Representing the **constant one** by a sum of such colour-labelled terms on the family costs exactly $`2^{2n}`$ terms over every field. By contrast the unlabelled parity sum for the bit uses only $`2n`$. Thus changing fields alone cannot rescue a requirement that every term know a colour. The saving uses terms that can contribute on both sides.

This comparison was made after the independent prediction. The [switched-chain comparison](https://github.com/amcnamara/research-complexity/blob/28ee6294d9d490b7db969c7013bbf7fe0fbf6658/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-merged-terms/compare.md) studies legal terms contained in one violation union and distinguishes the constant identity from the decision. Here the cube is in the explicit map description and all weights in the lower bounds are supported on promised instances. No reduction between the two families is assumed. Replacing the prefix by [pair products](costs.md#an-extremal-family-on-the-promise) additionally makes the worst-case conversion prices exact, including real support.
