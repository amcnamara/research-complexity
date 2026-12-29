# Two reads force short source paths

**Boundary for the [subdivision theorem](proof.md).** Let $F,G$ be proposals on $M$ bits, with arbitrary output arities. Suppose each input coordinate occurs in at most **two** dependency lists across both maps together. Every component that starts at a genuine source has at most $3M$ mutual edges. This assertion needs neither the colour promise nor a distinguished source. Long cycles are allowed.

It follows that three is optimal for polynomial-width re-encodings which preserve a source path by subdivision, even if subdivision lengths can vary. This lower bound does **not** exclude a re-encoding that merely preserves endpoints, their colours or the promised bit and may shorten paths.

## From two reads to an affine restriction

Write $d$ for Hamming distance. For every pair of words $u,v$,

```math
d(F(u),F(v))+d(G(u),G(v))\le 2d(u,v).
```

Indeed every changed output needs a changed input in its row. Sum the available occurrences of changed inputs. The inequality is strict if a single row names two distinct changed inputs, even if the row ignores one.

Let $`v_0,\ldots,v_L`$ be a mutual path from a source. It has distinct vertices by the unique predecessor property. Suppose $`L\ge 3M+1`$ and take the interior list $`I=(v_M,\ldots,v_{L-M})`$. For any distinct positions $p,q$ in it set

```math
D_t=d(v_{p+t},v_{q+t}),\qquad -M\le t\le M.
```

These integers lie in $`[1,M]`$. Mutuality in both directions gives $`D_{t-1}+D_{t+1}\le 2D_t`$ at every interior time. Thus slopes are nonincreasing. If $`D_0-D_{-1}\ge 1`$, all $M$ steps to zero rise by at least one. If $`D_1-D_0\le -1`$, all $M$ following steps fall by at least one. Both violate the range. Hence $`D_{-1}=D_0=D_1`$.

In particular the two-read inequality is tight for **every** pair in $I$. Any two coordinates which each vary on $I$ differ simultaneously on some pair. To see this, project the list on these two bits. A subset of the square meeting both values of each bit contains a diagonal. Consequently no row of either map can read two varying coordinates.

Fix the common coordinates of $I$ to their constant values, leaving the varying coordinates free. On this entire face, each output is constant, a bit, or a complemented bit. Thus $F,G$ on the face extend to affine functions $f,g$ of all $M$ bits over $`\mathbb F_2`$.

## Why the path cannot leave

Write $`u_j=v_{M+j}`$. At least $`M+2`$ consecutive words are in $I$. Take the first $`r\ge1`$ with $`u_r`$ in the affine span $W$ of $`u_0,\ldots,u_{r-1}`$. Such an $`r\le M+1`$ exists by dimension. The face is affine, so it contains $W$. On these generators

```math
f(u_j)=u_{j+1}\in W,\qquad g(f(u_j))=u_j\qquad(0\le j\lt r).
```

By affinity $`f(W)\subseteq W`$ and $`gf`$ is the identity on $W$. The actual maps coincide with these affine extensions on $W$. Finiteness makes the restriction of $F$ a permutation of $W$ with inverse $G$. Therefore $`u_0`$ lies on a mutual cycle. A path from a source cannot enter that cycle since each vertex already has its unique predecessor on it. This contradiction proves the bound.

The use of both maps is essential in this argument. A row collision would be invisible to a count of actual output changes if the budget allowed a spare third occurrence. The affine extension also uses whole rows on the face. Distance preservation on the interior list alone would not justify extending the **actual** dynamics.

## A fixed-arity obstruction

For $`n\ge1`$ use $`3n+1`$ bits. A colour bit $b$ is unchanged. At $b=1$ set all other outputs of both maps to zero. There is one red loop and all other red vertices are isolated. At $b=0$ use little-endian data $`x_0,\ldots,x_{n-1}`$ and two arrays $c,r$ of token bits of the same length. The path uses exactly one token, with $`C_j`$ denoting a carry at $j$ and $`R_j`$ a return at $j$. The formulas are total on all token patterns. Read missing indices $`c_n,r_n`$ as zero.

```math
\begin{aligned} F(x_j)&=x_j\oplus c_j,& F(r_j)&=(c_j\land\neg x_j)\lor r_{j+1},\\[0pt]
F(c_0)&=r_0,& F(c_j)&=c_{j-1}\land x_{j-1}\quad (j\ge 1). \end{aligned}
```

For the backward map write $`t_j=c_{j+1}\lor(r_j\land x_j)`$, and put $`s_0=c_0`$, $`s_j=r_{j-1}\land\neg x_{j-1}`$ for $`j\ge1`$.

```math
G(c_j)=t_j,\quad G(x_j)=x_j\oplus t_j,\quad G(r_j)=s_j\lor([j=n-1]\land r_j\land\neg x_j).
```

Here the left sides name output positions. Expand each abbreviation within its table. The widest row reads at most four coordinates plus colour.

Start at $`R_{n-1}`$ with data zero. The backward rule fixes this word. The return travels down to $`R_0`$ and then $`C_0`$. A carry flips its bit and moves up on an old one, or returns at the same index on an old zero. A return with current bit one came from the carry there. A lower return with current bit zero came from the next higher return, since all lower positions cleared during the carry. A positive-index carry came from the preceding carry. These are precisely the backward rows, so every indicated step is mutual. For $n=1$ the step out of the initial return goes directly to $`C_0`$.

The successive $`C_0`$ words visit the integers zero through $`2^n-1`$ in order. The last carry at the top on an old one would produce no token, and the backward map on that output also has no token. This last proposal fails mutuality. The path has at least $`2^n`$ edges, counting the initial return. XOR conjugation by the start word gives the required all-zero source, with no change to colour or arity. Even arbitrary additional endpoints off the path are blue. Writing these tables and all names costs $`O(n\log(n+1))`$ bits.

Any image retaining this source path without shortening it needs $`M\ge 2^n/3`$ at joint occurrence two. The [three-read construction](proof.md) also gives binary-arity source examples by subdividing this family once. In either case the entire description before the proposed two-read conversion has polynomial length in $n$. This control has a fixed promised answer. No decision hardness follows.
