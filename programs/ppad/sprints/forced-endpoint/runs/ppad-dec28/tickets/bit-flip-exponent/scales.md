# Isolated pairs and intermediate loads

There are inputs on which the new construction needs $`\Theta(S^2/p^{4/3})`$ corrections. This is a limitation of **this construction**. On a denser family the same rule removes every contribution from the isolated pairs that cost the old rule $`\Theta(S^2/p)`$ flips.

## Physical inputs

Choose integers $`m\ge7`$, $`n=2^m`$, $`p=n^3`$, $`b=p`$, $`h=n^2`$. Let $S$ be the largest multiple of $`36n^4`$ at most $`2^p`$. Since $`36n^4\lt 2^{p-1}`$ we have $`p=\lceil\log_2 S\rceil`$. Box sides contain an even number of complete groups of side $`n^4`$.

Use [the earlier tile alphabet](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/geometry.md#a-finite-tile-alphabet) with $t=2$. Let $`X,Y`$ be the bottom seam boxes on the left and right and $`A,B`$ their neighbors immediately above. All other space is blank. A side-$`108`$ terminal tile contributes one full face with sign of its port and southwest colour zero. Put the special inlet tile in the southeast corner of $X$, the guard just to its east in $Y$, and a positive terminal tile immediately above the inlet. All changes in $X$ here fit in its corner block.

At the bottoms of group rows one and two, counting from zero, put one pair of terminal tiles pointing east across the seam per row. Their new box ports are two exits in $X$ and two entrances in $Y$. Use the [separate upper supply](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/geometry.md#with-and-without-a-supply) with one eastward slot across the upper seam and a detached diagonal pair in $A$. The lower charges are $`-1,+2`$ and the upper charges $`-1,+1`$, so the decision is red. Only $X$ has a mixed triple and its inlet comes first in counterclockwise order from the southwest corner. The supplied box is pure. Every full triangle has southwest colour zero.

Inside $X$ use all groups **except** its easternmost column. Call their number $`G=\Theta(S^2/n^8)`$. Within each such group, pair the adjacent height-one regions horizontally in order starting from the west. Thus each pair consists of two sibling squares of side $`2b`$ in the [quadtree](routing.md#local-data). There are $`n^2/8`$ pairs of regions per group. Use the following placement on their common wall.

* Split the wall into $`h/4`$ intervals of length $`8n`$, which are exactly the perimeter buckets on this side at height one. Put $`\lambda`$ disjoint eastward terminal pairs across each interval, using heights starting at its bottom, in steps of $`108`$. Assume $`1\le\lambda\le\lfloor 8n/108\rfloor`$. Reversing the order of reading the wall reverses the bucket order and signs.
* No tile meets the exterior of its region pair in a nonblank port. The terminal tiles on either side of the wall are blank along their other three sides. The block cut at height $b$ is a bucket boundary. Every active leaf sees only one sign, and its charge has magnitude $`\lambda h/8`$. Each pair of regions has one net-positive and one net-negative region, with opposite total contributions to the same box. There are no new box ports.

## Exact counts

There are $`K=G(n^2/8)(\lambda h/4)`$ isolated tile pairs. The earlier [perimeter pairing](https://github.com/amcnamara/research-complexity/blob/f18a852f990c31afe9810170d1ee4c42db4d22d8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-perimeter-savings/access.md#exact-count-for-perimeter-pairing) on the same blocks of side $b$ leaves all their $`2K`$ terminals in each copy of $X$, plus the inlet and two seam terminals in separate groups. Exactly four subsets of its three ports name the inlet first. The old count is $`8K+12`$ corrections, with just one on the source component.

For the new rule we have $T_1=2$. A side of a height-one region occupies $`h/4`$ consecutive buckets starting at a multiple of $`h/4`$, hence a whole number of rows of two in the sampling table. Every channel reads exactly one of each row's two buckets. Its unrounded estimate in an active region has magnitude $`\lambda/4`$ with the correct sign. The signed capacity toward the parent therefore has magnitude $`\lfloor\lambda/4\rfloor`$. At height two and above no marked wall reaches a perimeter, so all higher samples are zero.

For a given side of a region pair, two children have the same nonzero charge and the other two are empty. Write $`\lambda=8a+r`$ with $`0\le r\lt8`$. In channel $c$ the actual child supply or demand of that region is

```math
2a+2[c\lt rh/8],
```

while the predicted capacity is $`2a+\lfloor r/4\rfloor`$. At the height-one junction the first slots up to the lesser of these two numbers connect to genuine terminals. The other side has the same numbers with signs reversed. At height two the southwest and southeast interfaces pair in rank order, as do the northwest and northeast. In particular genuine prefixes meet genuine prefixes. A surplus of predictions can only join hanging slots to one another. The number of actual ends left unmatched **per region**, summed over channels, is exactly

```math
D=(2-\lfloor r/4\rfloor)\,rh/8 .
```

The three boundary groups with an inlet or exit have one genuine surplus each and no opposite unit available. The new count is therefore $`4(3+G(n^2/8)\,2D)`$ corrections, again with exactly one on the source component.

| Density | Charge magnitude per active leaf | Old corrections | New corrections |
|---|---|---|---|
| $`\lambda=1`$ | $`h/8=\Theta(p^{2/3})`$ | $`8K+12`$ | $`8K+12=\Theta(S^2/p^{4/3})`$ |
| $`\lambda=8\lfloor n/108\rfloor`$ | $`\Theta(p)`$ | $`\Theta(S^2/p)`$ | $`12`$ |

In the first row the charge is strictly above the square-root scale, yet every height-one estimate truncates to zero. In the second row estimates suffice to cancel all the isolated pairs despite their greater number. The examples hold with the same single word naming the mixed triple and the same upper supply. They also apply when the supply is omitted.

Run `python3 -B scales.py` with assertions. [The check](scales.py) compares the formula for $D$ with expanded paths on a single region pair at $`n=4,8`$ for $`\lambda=1,\ldots,8`$, using signed unit edges at small separations. It separately checks the physical tile capacity and scale arithmetic at $`m=7,\ldots,64`$ for both table rows. The proof above provides the placement at all the stated large sizes.
