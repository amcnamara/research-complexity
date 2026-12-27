# Why a sparse image need not give sparse word supports

The [support inequality](supports.md) allows the worker computing each representative to choose **any** parity tree for the function, with a short common affine transcript. Here is a limitation that persists even with that freedom. In the [free-decoder model](upper.md), some valid encodings have a linear number of extra nonaffine outputs for which every simultaneous evaluation involves dense residual masks. The example has quadratic total width. Its role is to test a proposed inference from the image cap, and it does not beat the requested exponent.

## A direct sum with large word support

For large $w$ put $`m=2^w`$, $`b=2w`$, $`Q=m^2`$, $`N=bm`$, $`r=b-1`$, $`a=m/8`$. Choose $a$ blocks of $r$ linear forms each on the full binary input so that **every nonempty sum** of the $ar$ forms involves more than $`m/4`$ word positions. This follows by choosing the rows independently and uniformly. A specified nonempty sum is uniform on $N$ bits. There are at most $`2^m 2^{bm/4}`$ vectors with so few occupied positions, by choosing positions and filling the blocks. The union bound on any failure is at most

```math
2^{ar+m+bm/4-N}\le2^{m-5N/8}\lt1 .
```

The resulting rows are independent. Let $`T_i`$ be the linear map given by block $i$, and let $`V_i`$ be its row space. Adjoin to the two flags per pair in [the upper control](upper.md) the $a$ bits

```math
g_i(x)=\mathbf 1[T_i x=z_i],
```

for independent uniform $r$-bit biases $`z_i`$. These bits require just $r$ fixed parity tests each. Each has mean $`2^{-r}`$ on uniform inputs and is nonaffine. Their values are mutually independent since the row spaces sum directly. None agrees with a local pair flag or its complement, since a nonconstant function of a pair alone is invariant under all changes outside the pair and $`T_i`$ remains surjective outside any two positions.

Use a cutoff of $`5w`$ for the total number of set pair flags and separately a cutoff of $`5w`$ for the number of set additional bits. Reject if either count reaches the cutoff or if any pair has both flags set. There is no false acceptance. For every fixed distinct input, the original count and the added count each have mean less than one and the same factorial-moment bound applies separately. The rejection probability is at most $`2/(5w)!\le m^{-3}`$. The number of accepted images per seed is at most $`(2P+1)^{5w}(a+1)^{5w}\le 2^{15w^2}`$ for $`P=\binom m2`$, within the budget eventually.

## Every representation of these bits has long supports

Fix the seed and any input $x$. Supply a shared transcript obtained by at most $h$ affine queries. Let its row space be $M$, fixed by the answers at $x$. For each added function let $`B_i`$ be the span of the linear parts actually read by that function after taking out any common information. Write $`s_i(x)`$ for the number of positions in their combined support.

The affine cell fixed by the common answers and this bit's own path is monochromatic. Consequently $`(M+B_i)\cap V_i`$ contains a nonzero vector $`v_i`$. Otherwise $`T_i`$ would take all $`2^r`$ values on that cell, giving both possible outcomes there. This applies to both bit values, including a path that reports failure of the equality.

Write $`v_i=m_i+b_i`$ with $`m_i\in M`$, $`b_i\in B_i`$. If more than $h$ of the paths used at most $`m/(4(h+1))`$ positions, take $`h+1`$ such indices. Some nonempty sum of their $`m_i`$ is zero. The same sum of the $`v_i`$ is nonzero by directness, yet equals a sum of $`b_i`$ supported on at most $`m/4`$ positions, a contradiction. Thus at every input at least $`a-h`$ added outputs need larger support. For $`h=m^{o(1)}`$ those outputs alone contribute $`m^{3-o(1)}`$ to the sum in (11).

Dropping the added outputs and their rejection test preserves the two original guarantees. So one cannot deduce small mean square support for every listed function from the hypotheses alone. A method selecting a smaller sufficient set of outputs could still succeed. This example assigns no cost to a decision circuit which can discard the extra coordinates.
