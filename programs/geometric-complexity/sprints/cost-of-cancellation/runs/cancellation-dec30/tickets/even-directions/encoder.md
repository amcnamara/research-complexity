# A legal sampled list with incompatible even directions

**Author counterexample for fixed supports.** Use the [payment system (21)–(22)](../hamming-width/sharp.md) with [its binary linear encoder](../hamming-width/rank.md#paying-for-all-the-masks-at-once), both at `2eec908ffff9ad760dd55d9fb8002fc5c41c350d`. Take

```math
 d\ge128,\qquad u=3^d,\qquad t=p=q=m=17u,\qquad N=m^2,\qquad L=d.
```

For each such integer $d$ there is a choice of the encoder and sample from that construction such that **no joint assignment** of real signed directions exists on the two reserved lists, one per parity. This holds for each parity separately. In each list there are $L$ copies of each input bit and $`\lceil 8N/w\rceil`$ copies of each nonconstant sampled output, each in both orientations. The signed directions on a list are allowed only at its parity. No signed directions are allowed on residual products. No other restriction on coefficients inside the allowed supports is used.

The payment system is complete, satisfies the exact distance equations on every ordered pair, provides the actual odd-distance maps, and has width $`O(D\log D)`$ with $D=3m(3m+1)/2$. All the weighted rank inequalities [(17)](../hamming-width/rank.md) pass, including the separate tests on the remaining two parity blocks. I use the earlier result for these rank tests on the whole domain. The incompatibility proof below is independent of that rank theorem.

## The fourteen changes

Let $`M_i`$ denote the fourteen $m$ by $m$ signed permutations from [(1)](alignment.md) before repeating the right labels. Let

```math
                          K=\lfloor N/(2L)\rfloor+1 .
```

Choose an invertible binary $m$ by $m$ matrix $H$ of weight $K$ supported on the seventeen diagonal blocks of size $u$. This is possible using the diagonal and strictly upper triangular positions within blocks since $`m\le K\le17u(u+1)/2`$. The matrices $`H M_i`$ have entries in $`\{0,1,-1\}`$ and weight $K$ each. Their supports $`F_i`$ are pairwise disjoint because their fourteen residue shifts are distinct. Write $`F_i`$ also for the binary indicator of that support. Put a one in $B$ wherever some $`H M_i`$ has a negative entry, and zero elsewhere. Then

```math
                     A_i=B+H M_i
```

are binary, and each toggles precisely $`F_i`$ from $B$. They have the same parity since they toggle the same number of bits. Toggling a common cell outside all fourteen supports gives a second family of the opposite parity. The two families have the same matrix differences within each.

Consider the binary linear space

```math
          \mathcal K=\mathop{\mathrm{span}}\nolimits_{\mathbb F_2}
                        \{F_i+F_0:1\le i\le13\}.                     \qquad (12)
```

Here label zero denotes the first matrix. This space has dimension thirteen and minimum nonzero weight $`2K\gt N/L`$. Require all sampled parities to vanish on $`\mathcal K`$. They will then be constant on each of our two families. The next section verifies that this choice is available even with the sparse detection and circuit requirements.

## Choosing the sample in the original construction

Use the same padding to a power of two $`N\le n_0\lt2N`$ and the same recursion as in the [encoder proof](../hamming-width/rank.md#paying-for-all-the-masks-at-once). The padded positions of (12) are zero. Just before sampling the last layer we have $`65n_0`$ binary linear forms including all raw bits. Every nonzero input to the encoder has weight fraction at least $`\eta=1/(256\cdot65)`$ in this intermediate list. Indeed the input itself suffices above weight $`n_0/256`$, and below it the first bucket map preserves nonzeroness and the recursive output has weight at least $`16n_0`$.

Choose one raw pivot bit $`b_i\in F_i`$ for each $`i=1,\ldots,13`$. The linear map

```math
                \pi x=x+\sum_{i=1}^{13} x_{b_i}(F_i+F_0)
```

has kernel exactly $`\mathcal K`$. In particular every nonzero $x$ of weight at most $N/L$ has $`\pi x\ne0`$.

An ordinary last-layer output $g$ samples a constant number of intermediate positions with replacement, independently including each with probability $1/2$, and adds modulo two. Use enough trials that every nonzero input gives probability at least $2/5$ of a one. This follows from $`(1-(1-\eta)^{\mathrm{trials}})/2`$ as in the encoder proof. Allow thirteen more trials in the constant for every output. The extra trials can be fixed to realize the corrected function $`g(\pi x)`$ by including exactly the pivot bits with $`g(F_i+F_0)=1`$. This uses only positions in the intermediate list. Thus every corrected outcome is an admissible last-layer choice. No circuit for computing $`\pi x`$ is charged or needed.

Use the corrected outputs for the first

```math
                    w=\left\lceil128(N/L)\ln(2\mathrm e L)\right\rceil
```

positions and ordinary independent outputs for the rest of the $`128 n_0`$ positions. Here $`w\le8n_0`$, since $`128\ln(2\mathrm e L)/L`$ decreases for $`L\ge128`$ and is below seven at $128$.

* For any nonzero input the ordinary part alone has probability at most $`2^{32 n_0}(4/5)^{120 n_0}\lt2^{-2n_0}`$ of weight at most $`32 n_0`$, by the negative exponential moment with base two. The union bound over all nonzero inputs is less than $`2^{-n_0}`$.
* For an input of positive weight at most $N/L$, the first $w$ positions have probability at most $`2^{w/8}(4/5)^w\le\exp(-w/32)`$ of weight at most $w/8$. Here the independent ordinary forms are tested on the nonzero input $`\pi x`$. The union bound over at most $`(\mathrm e L)^{N/L}`$ inputs is less than $1/2$.

Fix an outcome meeting both demands. Taking these first $w$ positions is a possible sample with replacement. We assert existence only. No typicality of the encoder or sample is inferred. The result is a linear-size XOR circuit of the prescribed form, with the original distance guarantee. The reserved list has separation at least $N$ because the raw copies suffice at weight at least $N/L$ and the sampled repetitions suffice below that threshold. Removing constants does not affect either test. The exact complete-support payment construction (22) now applies without change for every chosen odd edge fraction $`0\lt\theta\lt1`$.

## Incompatibility at the same prices

Restrict one parity to its fourteen labels. All sampled parities are constant there. A constant bit cannot provide an active product in either orientation. The same is true of raw bits outside the $`F_i`$. The odd-distance slots have no product on this restriction, and the residual products have both signed directions fixed to zero. Each bit of $`F_i`$ singles out label $i$ against the other thirteen, in one of the two orientations. The two directed products per copy provide both orientations. Consequently each label has exactly

```math
                        c=LK\le N/2+L                               \qquad (13)
```

outgoing positions and as many incoming positions. This counts every physical position once, regardless of how many pairs it serves. In particular the use of these positions at all other tuples cannot relax (13).

For every pair in the family the required matrix is $`H(M_i-M_j)`$ repeated on $m$ columns. Apply $`H^{-1}`$ on the left to the outputs. This is a fixed invertible change of coordinates and it leaves each signed slot supported where it was. Now [the simultaneous obstruction (3)](alignment.md) requires

```math
                 c\ge N/2+\frac{3^d}{420000d^2}\gt N/2+d ,
```

contradicting (13). The strict inequality follows already at $128$ and $`3^d/d^3`$ increases thereafter. Two source tuples against the fourteen targets suffice. Every tie and zero is retained. Changing payment magnitudes or rescaling factors without opening new signed positions cannot affect this contradiction.

More generally, allow $b$ further arbitrary signed positions on these pairs, even without mask restrictions. Intersect each of the two source kernels in (4) with the kernels of all its new signed rows. This loses at most $b$ dimensions and eliminates every added contribution there. Thus (5) still holds with budget $c+b$ and both source dimensions at least $N-c-b$. The proof of (3) forces

```math
                   b\ge\frac{3^d}{420000d^2}-L
                         =\Omega(m/\log^2 m).                       \qquad (14)
```

The same bound holds for the number of physical positions whose permissions are changed. Remove the changed positions and treat them as arbitrary additions. This permits opening a previously tied or unused position. It does not count a new use of an unchanged position separately.
