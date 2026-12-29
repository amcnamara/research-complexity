# An explicit braid for two cap conditions

Use the geometric update $R(a,b)=(b,a^b)$, where $a^b=b^{-1}ab$, and read braid words left to right. Write $v\cdot W$ for the transported tuple. Call a tuple **paired** if consecutive entries in positions $1,2$ then $3,4$ and so on are inverses. Products of permutations act right to left.

**Lemma.** Take $k\ge5$ and $G=A_k$. Suppose $x,z$ have the same cycle type, either a nonidentity even involution with a fixed letter or a four-cycle with an odd number of transpositions and the other letters fixed. Let $r$ be the order of $xz$, with $r\le k$. Suppose $P$ is even and $R^P(x,z)=(x',z')\ne(x,z)$. There are $n=8k-10$ ports, a tuple $v$ and a braid $W$ of length at most $150000k^2$ satisfying

```math
u=v\cdot W\ \text{paired},\qquad
v\cdot\sigma_2^P W\beta\ \text{paired},\qquad
\beta=\sigma_1\cdots\sigma_{n-1}.
\qquad (1)
```

The tuple $v$ starts with $x^{-1},x,z,z^{-1}$. All entries of $v$ belong to the $G$-conjugacy class of $x$, and they generate $G$. The same class and generation properties hold for $u$. The construction only needs $P\bmod 2r$ and takes polynomial time in $k$ given that residue.

The point is to satisfy **different pairings** for two related tuples with the very same short word. We use labels in $G\times G$ to carry both tuples at once. In this group the leading two labels have a nonidentity product supported in the second coordinate. We will conjugate them in the first coordinate while restoring all auxiliary labels.

## Moving two adjacent strands

For a block $A$ let $\pi A$ be its ordered product. A positive exchange of blocks $A,B$ gives $B,A^{\pi B}$ at cost the product of the two block lengths. Pass the rightmost letter of $A$ under $B$ first and repeat leftwards. The negative exchange gives $B^{(\pi A)^{-1}},A$. Powers on blocks denote entrywise conjugation.

If $\pi A$ and $\pi B$ commute, the positive double exchange sends

```math
(A,B)\longmapsto (A^{\pi B}, B^{\pi A})
\qquad (2)
```

and preserves both products. The inverse uses inverse exponents. To reach a nonadjacent block, first move $A$ across the intervening letters keeping $A$ unchanged, then undo that route after the double exchange. This restores the intervening letters since the product of $A$ has not changed. Use negative exchanges for the approach from the left and positive exchanges for the approach from the right. When $A$ has length two and $B$ has length one or two the whole operation costs at most $4n$ crossings. Indeed for a gap of $g$ letters and a control of length $b$ it costs $4g+4b$.

Two uses of (2) will matter.

* If $A$ is an inverse pair, a single letter anywhere outside that pair can conjugate it at cost at most $4n$, with everything else restored. Call this one access, also allowing the inverse letter. This is the disk instance of [Kanev's Main Lemma 2.1](https://arxiv.org/pdf/math/0509154v1#page=16).
* Suppose $A$ has product $(1,y)$ and disjoint auxiliary blocks $B_i$ have products $(g_i,1)$. Lift a signed word in the $g_i$ by using (2) on the indicated blocks. The block $A$ is conjugated in its first coordinate by the word value. Each $B_i$ is itself conjugated by $(1,y)$ raised to the signed occurrence count for that index. Hence a commutator word restores every auxiliary block, even for overlapping lists of indices. The products stay fixed at every step. [Lift.lean](Lift.lean) proves this for arbitrary mutually unrestricted auxiliary products commuting with the head product.

We use $[a,b]=aba^{-1}b^{-1}$, and the same convention on spelled words.

## Short permutation expressions

A permutation in $G$ moving at most $s$ letters is a product of at most $s$ triples (three-cycles). Expand each cycle into transpositions and pair them. Equal swaps cancel, overlapping swaps form a triple, and disjoint swaps satisfy

```math
(a\,b)(c\,d)=(a\,c\,b)(a\,c\,d).
```

For $3\le i\le k$ let $`g_i=(1\,2\,i)`$. Any triple uses at most four signed $g_i$. Indeed $`(1\,i\,j)=g_jg_i^{-1}`$ for distinct $i,j\ge3$, and $`(i\,j\,l)=(1\,i\,j)(1\,j\,l)`$ for distinct $i,j,l$ other than one. Triples using both one and two are single generators or inverses. Also

```math
[(a\,b\,c),(c\,d\,e)]=(c\,a\,d)
\qquad (3)
```

on five distinct letters. Thus every triple is a commutator of words costing at most $16$ signed generators in total.

Two triples are conjugate by an even permutation moving at most eight letters. Extend the indicated bijection to a permutation on the union of their supports, correcting parity if needed with a swap outside the appropriate triple. Every permutation of the type of $x$ is $G$-conjugate to $x$ by matching cycles, since a transposition in $x$ centralizes it and can correct parity. This includes $x^{-1}$.

For each $i$ choose

```math
a_i=x^{f_i},\qquad b_i=x^{h_i},\qquad g_i=a_i b_i^{-1}
\qquad (4)
```

with $f_i,h_i$ even and moving at most twelve letters each. To do this, take a swap $s$ between successive letters of the four-cycle if present. Otherwise swap one endpoint of a transposition with a fixed letter. Then $x s x^{-1}s$ is a triple since the two swaps meet in one letter. With $e$ a transposition in $x$ put $d=e s$. Now $x(x^d)^{-1}=x s x^{-1}s$. Conjugate this triple to $g_i$ by $f_i$ moving at most eight letters, and set $h_i=d f_i$. This proves (4).

## Preparing the auxiliary blocks

For $c\in G$ put $\Delta c=(c,c)$. Use the following tuple in $G\times G$. Its two projections are exactly $v$ and $v\cdot\sigma_2^P$. Here a pair beginning with $C$ means the two entries $C,C^{-1}$.

1. The head consists of $\Delta(x^{-1}),(x,x'),(z,z'),\Delta(z^{-1})$.
2. Append a pair beginning with $\Delta x'$ and, in increasing order of $i$, pairs beginning with $\Delta a_i,\Delta b_i$.
3. Append $2(k-2)$ fresh pairs, each beginning with $\Delta x$.

This gives $4+2+4(k-2)+4(k-2)=8k-10$ ports. The diagonal letters in step 2 supply any diagonal triple in at most eight accesses by (4). They also prove that the first projection generates $G$. The Hurwitz move and its inverse preserve the generated subgroup.

The first two steps give $(\delta,1)$ in two accesses by reading $(x,x')$ followed by $\Delta((x')^{-1})$. Here $\delta=x(x')^{-1}\ne1$ since the product $xz$ is fixed by $R$ and the pair changed.

**Producing a triple in just the first coordinate.** Pick $a$ moved by $\delta$, put $b=\delta(a)$ and choose $c$ different from $a,b,\delta(b)$. With $`t=(a\,b\,c)`$, the permutation $\eta=[\delta,t]$ is nontrivial with support at most five. Indeed $\delta t\delta^{-1}$ and $t$ share $b$. If $\delta(b)\ne a$, the point $\delta(b)$ belongs to the former support alone. If $\delta(b)=a$, the two triples either have different supports or are inverses. This constructs $(\eta,1)$ at cost at most $2(2+8)=20$ accesses.

The only nonidentity even types on up to five letters are a triple, a double transposition and a five-cycle. For a double transposition take the commutator with a triple on one swapped pair and a fixed letter. The involution inverts the triple, so the result is that triple. For a five-cycle $`(a\,b\,c\,d\,e)`$ take the commutator with $`(a\,b\,c)`$, giving $`(a\,d\,b)`$. Thus we have some triple in the first coordinate alone in at most $2(20+8)=56$ accesses. Conjugate by a diagonal even permutation supported on at most eight letters. Any prescribed triple in the first coordinate now costs at most

```math
56+2\cdot8\cdot8=184
```

accesses. Each expression is read using (2) on the fresh inverse pair being changed. All letters being read stay in place.

Apply these words for $(f_i,1)$ and $(h_i,1)$ to the corresponding fresh pairs. The last part of the tuple now consists of the pairs beginning with $A_i=(a_i,x)$ and $B_i=(b_i,x)$ at cost at most $12\cdot184$ accesses per pair. For each $i$ make the change

```math
(A_i,A_i^{-1},B_i,B_i^{-1})
\longrightarrow
(A_i,B_i^{-1},B_i,A_i^{-1}).
```

First exchange the last two entries, then move the second under both. These three crossings give an adjacent block of length two starting at $A_i$ with product $(g_i,1)$.

## Making both pairings work

The leading block of length two has product $(1,x^{-1}x')$. Choose $g\in G$ with $x^g=z^{-1}$. Write $g$ as at most $k$ triples and each triple as the commutator (3). Use the second operation in (2) with the auxiliary blocks just prepared. At most $16k$ double exchanges with their routes give the required conjugation on the first two entries. Every auxiliary block is restored. Undo the three local crossings per index. The first four entries now project to

```math
(z,z^{-1},z,z^{-1}),\qquad
(x^{-1},x',z',z^{-1}).
```

Let $p$ be the least nonnegative residue of $P$ modulo $2r$. Apply $\sigma_2^{-p}$. It fixes the first projection since the middle entries are inverses and $p$ is even. It restores the original second projection of the head to $x^{-1},x,z,z^{-1}$ since $R^2$ conjugates by the pair product. The entire tuple now consists of **joint inverse pairs**.

In the prefix before the fresh pairs, make every first-coordinate pair begin with $x$, leaving its second coordinate alone. The fresh pairs supply $(g_i,1)$ in two accesses each by reading $A_i B_i^{-1}$ at their separate positions. For the three pairs beginning in the first coordinate with $z,z,x'$ use conjugators of at most $k$ triples each. For the remaining $2(k-2)$ pairs use the inverses of the conjugators in (4).

A left rotation of any product-one block is realized by passing its first strand under all others, since the conjugating product is the inverse of the first label. Rotate that prefix one position to the left. Its first coordinate is now a repetition of $x^{-1},x$, followed in the suffix by ordinary inverse pairs. Thus the whole first projection is paired. In the second projection the prefix began before rotation with $x^{-1},x$, followed by inverse pairs. After rotation it starts with $x$, continues in inverse pairs, and ends with $x^{-1}$. The suffix is a repetition of $x,x^{-1}$. Hence the whole second projection has inverse pairs shifted by one place, including the wraparound. Its product is one, so $\beta$ makes those pairs consecutive. This proves (1).

## Length

Let $W$ include everything from preparing the fresh pairs through the prefix rotation, excluding $\beta$ and the edited power. Charge at most $4n$ crossings per routed operation. The three rows below pay respectively for preparation, the conjugation of the head, and resetting the prefix.

```math
\begin{aligned}
\lvert W\rvert
&\le 4n\big(2(k-2)\cdot12\cdot184\\[0pt]
&\qquad +16k\\[0pt]
&\qquad +8(3k+24(k-2))\big)+6(k-2)+2k+n\\[0pt]
&\le 150000 k^2.
\end{aligned}
```

The last three terms pay for forming and undoing the auxiliary blocks, undoing the local power, and the rotation. All choices are explicit cycle matching, short decompositions and lists of adjacent crossings. There is no parameter for a braid orbit diameter. [blocks.py](blocks.py) implements these operations and checks the bound before cancellation of consecutive inverse letters.
