# A lower bound on errors one step below exact encoding

**Density · candidate hand proof.** The [moment bound](fiber.md) is useful at relatively small depth and constant error. The next argument still gives an obstruction up to depth $`2w-1`$, for much smaller errors. It counts how often a single mistaken input can spoil the cubes in [LOCAL's exact proof](../mag-local/image.md), revision `d97dc44be4ede54f82eeac1534dcf4bd26ad01d6`.

Use the same uniform law and errors $`\alpha,\beta`$ as in (1). Put $`w\ge16`$, $`m=2^w`$, $`Q=m^2`$, $`b=2w`$, $`p=\Pr[D]`$. Here $b$ denotes word width. Each output has affine parity depth $`1\le r\lt b`$, with arbitrary final decoding. Let $`K\ge1`$ be an upper bound for the number of **correctly accepted** images for each fixed seed. Define

```math
t=r\lfloor\log_2 K\rfloor,\qquad h=2^{b-r}-1.
```

Then

```math
\boxed{\qquad t\le\sqrt m/8
\quad\Longrightarrow\quad
4(1-p)\beta+\frac{Q}{h}p\alpha\ge 2^{-9-5t} .\qquad} \qquad (5)
```

In particular the conclusion holds for the exact $`n^2`$ decision slice at polynomial output length for all sufficiently large $w$, with $`t=O(w^3\log(w+2))`$ by description counting. Even allowing shared randomness, some conditional error must then be at least $`2^{-O(w^3\log(w+2))}`$. This small floor does not rule out [constant error at the same depth](controls.md). It also does not give a sharp dependence on $K$.

## Restrict only the correct yes images

Fix the seed. If there are no correctly accepted distinct lists, the conditional false rejection rate is one and the desired inequality holds since $`p\ge1/2`$ by the union bound. Otherwise start with the full cube. While two or more correctly accepted images remain, choose a bit splitting these images. Follow the path of a correctly accepted witness on the side with fewer distinct images, intersecting the current affine space with its path equations. This keeps a witness and at most half the images, at cost at most $r$ dimensions. As in LOCAL, this gives an affine space $A$ of codimension $`c\le t`$ with one common image $y$ on its correctly accepted distinct lists. It need not be constant on the other lists.

## Many choices of pivot labels

Write the affine system for $A$ as $`Hz=z_0`$ with $c$ independent rows. Group columns into words. Set $`k=\lfloor w/2\rfloor`$. For word sets $U$ write $`\delta(U)=c-\mathop{\mathrm{rank}}H_{\bar U}`$, retaining columns outside $U$. Take $S$ maximizing $`\delta(S)-k|S|`$. Then $`\delta(S)\ge k|S|`$. Freeze the words in $S$ at a single retained witness. The remaining $`l=m-|S|`$ words have residual rank $`q=c-\delta(S)`$, and deleting any $j$ of them decreases this rank by at most $kj$ by maximality.

We can choose $q$ independent pivot columns with at most $k$ per remaining word. Indeed use $k$ copies of each block of columns, adjoining to each copy the same $`kl-q`$ dummy basis vectors in a new direct summand. For any nonempty family of copies from $j$ blocks, the union has rank at least

```math
q-k(l-j)+(kl-q)=kj,
```

at least the number of copies in that family. The [independent representatives theorem](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.8/LIPIcs.CCC.2025.8.pdf#page=11) (the vector case of Rado’s theorem, see Efremenko and Itsykson, Theorem 17, CCC 2025, citing Welsh) gives $kl$ independent choices, necessarily $q$ real and $`kl-q`$ dummy. For completeness, the vector theorem follows by induction. For a tight proper nonempty subfamily, choose its representatives and work modulo their span for the rest. The rank condition survives by applying it to unions with the tight family. With no such family, choose any nonzero representative for the first member and quotient by it. Every remaining nonempty subfamily had at least one unit of slack. The empty case starts the induction.

Let $g$ be the number of pivot words, $`s=m-|S|-g\ge m-c`$ the number of completely free words. Choose the nonpivot bits of the $g$ pivot words independently and uniformly. This has $`Q^g2^{-q}`$ possible outcomes. At a pivot word, the entire set of labels compatible with these bits has size at most $`2^k\le\sqrt m`$. Each fixed label belongs to that set with probability its size divided by $Q$. By independence across words the chance that two such sets overlap, or that one hits a frozen label, is at most

```math
\binom g2\frac{m}{Q}+g|S|\frac{\sqrt m}{Q}\le\frac{c^2}{m}\le1/64.
```

Keep at least half the outcomes. For each kept choice, all possible pivot labels and the frozen labels form a forbidden set $B$ of size at most $`c\sqrt m\le m/8`$. For **every** assignment to the $s$ free words, solve for the pivot bits. The residual system is consistent after freezing and its pivot columns span its column space. This defines an affine embedding into $A$. The choices above are recoverable from the nonpivot bits of the embedded point.

## Count cubes and their incidences

Identify the alphabet with an $m$ by $m$ array. For each kept choice and each pair $`i\lt j`$ of free positions, vary word $i$ on a row and word $j$ on a column, both avoiding $B$. There are at least $`(7m/8)^2\ge Q/2`$ choices of the two lines. Park the other free words at distinct labels outside $B$ and the lines. At least

```math
(Q-4m)^{s-2}\ge 2^{-7}Q^{s-2}
```

parkings are available, since $`(1-4/m)^m\ge\exp(-4/(1-4/m))\gt2^{-7}`$ for $`w\ge16`$. Each choice embeds a $b$-dimensional affine cube. All points are distinct lists except the intersection point, which has exactly one repeated pair. Put $`P=\binom{s}{2}\ge Q/4`$. The number $L$ of these cubes satisfies

```math
L\ge \tfrac12 Q^g 2^{-q} P\cdot (Q/2)\cdot 2^{-7}Q^{s-2}
=2^{-9-b|S|-q}P Q^{m-1}
\ge2^{-9-5c}P Q^{m-1}.
```

The last step uses $`b\le5k`$ and $`k|S|+q\le c`$. Each collision point belongs to at most one cube because its unique repeated pair identifies $`i,j`$, and its labels identify the lines, parking and pivot choice. Each distinct list belongs to at most $P$ cubes, since specifying the pair again determines all choices.

If the collision point is accepted it is a false acceptance. Otherwise its output differs from $y$. Follow a disagreeing bit's path there. On this cube the path fixes at most $r$ affine equations, so at least $`2^{b-r}`$ points have that same disagreement. At least $h$ are distinct lists, necessarily false rejections since $y$ was the only correctly accepted image in $A$.

Let $`E_+`$ and $`E_-`$ count false acceptances and false rejections respectively on the **whole** input cube at this seed. Charging the incidences gives

```math
E_++P E_-/h\ge L .
```

Divide by $`P Q^{m-1}`$, use $`P\ge Q/4`$ and $`c\le t`$, and average over seeds. This gives (5), allowing arbitrary concentration of errors. A weaker uniform image guarantee suffices if it holds on only a fraction of the seeds, multiplying the right side by that fraction.
