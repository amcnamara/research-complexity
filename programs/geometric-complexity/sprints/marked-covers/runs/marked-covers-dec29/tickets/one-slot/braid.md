# A common braid for different moving pairs

Use the [signed braid convention](../framed-period/period.md). Thus $R(a,b)=(b,a^b)$ with $a^b=b^{-1}ab$, words run from top to bottom and permutations multiply right to left. Write $v\cdot W$ for the transported tuple. A pair beginning with $a$ means $a,a^{-1}$. A tuple is paired if positions $1,2$ then $3,4$ and so on are pairs.

**Lemma.** Let $G=A_k$ with $k\ge6$. Take $m\ge1$ rows of data $(x_i,z_i,j_i)$ in a fixed order. In row $i$ let $x_i,z_i$ have the same type, either a nonidentity even involution with a fixed letter or one four-cycle with an odd number of swaps and all other letters fixed. Put $h_i=x_i z_i$ of order $r_i\le k$. Suppose

```math
1\le j_i\lt r_i,\qquad
x'_i=x_i^{h_i^{j_i}}\ne x_i,\qquad
z'_i=z_i^{h_i^{j_i}}.
```

There is **one** braid $W$ on $n=8+8m(k-2)$ strands with at most $160000 k^2m^2$ signed crossings. In every row there is a paired tuple $v_i$ starting with $x_i^{-1},x_i,z_i,z_i^{-1}$, consisting of conjugates of $x_i$ and generating $G$, such that

```math
u_i=v_i\cdot W\ \text{is paired},\qquad
v_i\cdot \sigma_2^{2j_i} W\beta\ \text{is paired},
\qquad \beta=\sigma_1\cdots\sigma_{n-1}.
\qquad (1)
```

Moreover the paths of this particular construction give **trivial preferred longitude** on the corresponding closed braid with plat caps, as proved in [the framing calculation](paths.md). The simultaneous conditions allow the moving pair at the very same two ports to have different orders and even different meridian types.

## Available operations

We use [the earlier braid lemma](../short-witness/routing.md#moving-two-adjacent-strands) including its short permutation expressions. Here are the operations and the raw downward path information we need.

* Pass block $A$ under block $B$ by positive crossings. Every strand of $A$ has path the ordered product $\pi B$ and every strand of $B$ has path one. When their products commute, a double exchange returns both blocks in place, with paths $\pi B$ on $A$ and $\pi A$ on $B$. Both products are unchanged. An inverse loop gives the inverses of the paths.
* To do this at a distance, move $A$ **over** all intervening strands, loop, then undo that route. The intervening paths cancel since $\pi A$ did not change. With $A$ of length two and $B$ of length one or two this takes at most $4n$ crossings. We call one such signed operation an access.
* If $\pi A=1$, read any word of other letters by accesses, appending its value to both paths of $A$. All other paths are trivial. If instead $\pi A$ commutes with the products of disjoint blocks $B_l$, read a commutator word in those products. Each $B_l$ receives powers of $\pi A$ with zero total exponent, even when the words share indices. All auxiliary paths are again trivial. This uses actual block paths, since unchanged labels alone would allow an extra centralizer element. See also the [word and restoration identities](../short-witness/Lift.lean).

Write $`g_\nu=(1\,2\,\nu)`$ for $3\le\nu\le k$. We use these bounds from [the short expressions](../short-witness/routing.md#short-permutation-expressions).

1. Any even permutation on $s$ moving letters uses at most $s$ triples (three-cycles). A triple uses at most four signed stars $g_\nu$. It is also a commutator of words of total expanded length at most sixteen in signed stars, using $`[(a\,b\,c),(c\,d\,e)]=(c\,a\,d)`$ on five distinct letters and $[p,q]=pqp^{-1}q^{-1}$.
2. For each star and each permitted $x$ there are $a=x^f,b=x^g$ with $ab^{-1}=g_\nu$, where $f,g$ are even and each moves at most twelve letters. The construction uses two conjugates differing along one triple, then a change of names. The type contains a swap, so any two labels of that type, including inverses, are conjugate by an even permutation.

## Separating the rows

Work with tuples over $(G\times G)^m$. The two projections for row $i$ will start at $v_i$ and $v_i\cdot\sigma_2^{2j_i}$. Calling a letter diagonal means only that within each row its two entries agree. Below we suppress the index of the row being displayed.

* Start with the four letters $(x^{-1},x^{-1}),(x,x'),(z,z'),(z^{-1},z^{-1})$. Add a diagonal pair beginning with $x^{-1}$ at ports $5,6$. We will insert this pair between ports two and three.
* For each $(i,\nu)$ in order add two diagonal pairs. Their starts in row $i$ are $a,b$ of item 2 for $x_i$ and star $g_\nu$. In every other row $l$ both starts are $x_l$. This completes the prefix.
* Start the suffix with one diagonal pair beginning with $x^{-1}$ at port $s=7+4m(k-2)$. Then add two fresh diagonal pairs per $(i,\nu)$, all beginning with $x^{-1}$.

This has the claimed size. The diagonal pairs for row $i$ supply the stars there in both projections and prove generation. The first projection is paired. The second is the stated twist since $R^2$ conjugates by the pair product.

Prepare the fresh pairs for $(i,\nu)$ so that **only** in the second projection of row $i$ their starts change to $a,b$ of item 2 for $x_i^{-1}$ and $g_\nu$. To justify this operation, read the first two letters. Their product $\delta$ is one in all first projections and $x_l^{-1}x'_l\ne1$ in second projection $l$. In two accesses we can also read a star supported in both projections of row $i$ alone, using the two corresponding diagonal starts with signs $+,-$. Thus any such diagonal triple costs at most eight accesses.

Take a commutator of $\delta$ with such a diagonal triple. All other rows and all first projections disappear. In the chosen second projection write $d=x_i^{-1}x'_i$, choose $b=d(a)\ne a$ and $c$ outside $a,b,d(b)$. Then $`[d,(a\,b\,c)]`$ is nontrivial on at most five letters. The two triple supports share $b$ and if identical the conjugation reverses the triple. As in [the earlier construction](../short-witness/routing.md#preparing-the-auxiliary-blocks), one further commutator with a diagonal triple suffices if the result is a double swap or five-cycle. For a double swap use one swapped edge and a fixed point. For a five-cycle in cyclic order use its first three letters. This costs at most $2(2(2+8)+8)=56$ accesses. Change the names by an even permutation moving at most eight letters. Consequently any triple in just the chosen second projection costs at most $56+2\cdot8\cdot8=184$ accesses. Use these words on the fresh inverse pairs to implement their conjugators.

The prepared pairs give two ways to use the isolated stars.

* Read the two starts separately with signs $+,-$. This costs two accesses per star on an inverse pair.
* Within four consecutive ports use the three crossings on local indices $3,2,3$ to change $A,A^{-1},B,B^{-1}$ to $A,B^{-1},B,A^{-1}$. The first two ports now form a block with product supported only in the desired second projection, and equal to $g_\nu$ there. Use these blocks for commutators when the target pair may have nontrivial product. Undo the three crossings after all these blocks are restored.

## Correcting one row at a time

Move the pair at $5,6$ left over ports $3,4$ by four positive crossings. Nothing acquires a path since the moving pair has product one. In any projection write the new ports $2,3,4,5$ as

```math
B,\ D,\ D^{-1},\ C.
```

In every first projection $(B,C)=(x,z)$. In every second projection $(B,C)=(x',z')$. Conjugate the inserted inverse pair in each second projection by $h^j$ using its isolated stars. Now $D=B^{-1}$ everywhere.

Process each row $i$ once. In its second projection the pair $(B,C)$ is still $(x',z')$. The following operations are instructions for one fixed braid on the entire tuple.

1. Change $D$ to $C$ just in this projection, by conjugating the inverse pair with isolated stars. All the labels involved have the required common cycle type.
2. Apply $\sigma_2^{-2j_i}$. Here $BD=h_i$ in the chosen projection, while $BD=1$ everywhere else. The chosen $B,D$ become $x,z$. No other projection changes.
3. The two ports $4,5$ still have product one in the chosen projection, though their product elsewhere can be nontrivial. Thus their joint product commutes with every isolated block product for this row. Form those blocks by the three-crossing moves above. Conjugate ports $4,5$ by $h_i^{-j_i}$ just in this projection, using at most $k$ triples each read as a commutator. Undo the three-crossing moves. The pair at $4,5$ is now $z^{-1},z$ here. In every projection the two middle ports $3,4$ are inverse again.
4. Change $D$ from $z$ to $x^{-1}$ just in this projection. Everywhere $D=B^{-1}$ again.

This invariant allows every other row, whether previously corrected or still waiting, to pass through the even power unchanged. After the last row undo the move from ports $5,6$. The original four letters are now $x^{-1},x,z,z^{-1}$ in **both** projections, and the inserted pair begins with $x^{-1}$ again.

## Two cap pairings

The whole tuple is paired. In each second projection change every prefix pair to start with $x$. Use the prepared stars on individual inverse pairs. For the first three pairs any even conjugators suffice. Of the remaining diagonal pairs only the $2(k-2)$ assigned to this row need changing, using the inverses of their original small conjugators.

Write $W_0$ for the word so far. It is pure. Its only non-pure substeps are the move of the inserted pair and the three-crossing moves, all undone. Set

```math
\rho=\sigma_s\cdots\sigma_{n-1},\qquad W=W_0\rho .
```

A left rotation of a product-one block passes its first letter underneath all the others and leaves its color unchanged. Apply this to the suffix. In each first projection the suffix becomes a repetition of $x,x^{-1}$, and the prefix stays paired. In each second projection the prefix is a repetition of $x,x^{-1}$. The rotated suffix starts with $x$, continues in inverse pairs and ends with $x^{-1}$. Hence the whole second projection is paired with a shift by one, including wraparound. Its product is one, so $\beta$ makes those pairs consecutive. This proves (1).

## Cost of the common word

Preparing the fresh pairs uses at most $2m(k-2)\cdot12\cdot184$ accesses. In each row the initial placement of $D$ and its two later changes use at most $3\cdot8k$ accesses. Correcting ports $4,5$ takes at most $16k$ more. The prefix reset costs at most $8(3k+24(k-2))$ per row. Pay separately for the local three-crossing changes and their inverses, the even powers, the move of the inserted pair both ways and the rotation. Thus

```math
\begin{aligned}
n&\le 8km,\\[0pt]
\lvert W\rvert
&\le 4n(4416+24+16+216)km+6m(k-2)+2km+8+n\\[0pt]
&\le 160000k^2m^2.
\end{aligned}
```

All choices can be made by cycle decompositions, matching finite lists and writing the specified crossings. [shared.py](shared.py) gives the construction and reduces adjacent inverse letters only after charging for them.
