# A single test at degree five

Write $C(K)$ for the number of connected five-sheeted covers up to isomorphism over the preferred $1/15$ filling of $K$. Use the [six-plat](../framed-period/sharp.md#a-family-with-three-adjustable-slots) and the [fixed torus cap](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/unmarked-icosahedral-fillings.md#L27-L39). For every even $P\ge0$, put

```math
D_P=T(3,5)\mathbin{\#}K(60+P,15,15).
```

Use the six-strand comb $C$ of that plat around $(R_1 R_2)^5$ for the torus summand, and the two top crossings of the [plat join](../short-witness/proof.md) to join the factors. There are twelve strands and $22+2+104=128$ initial crossings. The only edit is from $60$ to $60+P$ on the middle power in $R_1^{-1}R_2^{60}R_1$ of the right factor. It has the same wiring for every even increment. The comb and the odd powers give a knot with the indicated orientation as in the six-plat calculation.

**Claim.** With brackets denoting truth,

```math
C(D_P)=37+44[3\mid P]+88[5\mid P]-21[4\nmid P].
```

Its initial value $169$ recurs exactly for $60\mid P$. The two-slot example in [the earlier list](../short-witness/uniform.md#degree-five) used separate edits for the odd and even parts. Here the cap lets loss of exterior colorings and change of preferred longitude both decrease the same count.

## Counting per joining meridian

As in [the cap calculation](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/unmarked-icosahedral-fillings.md#L11-L39), every nontrivial filled action into $S_5$ is onto $A_5$. Indeed the homology sphere group is perfect, so sign vanishes and every solvable image is trivial. A proper subgroup of $A_5$ either acts intransitively and lies in a product of smaller symmetric groups, or has order divisible by five. In the latter case simplicity excludes indices two and three, so the proper subgroup has order five, ten or fifteen and a normal Sylow five-subgroup. All these proper subgroups are solvable. The longitude commutes with the meridian and has fifteenth power one for meridian order three or five by the cyclic centralizer. The filling relation excludes both orders. A meridian normally generates.

Fix the joining meridian $a=(12)(34)$. Simultaneous conjugacy on the nontrivial actions is free since the centralizer of $A_5$ in $S_5$ is trivial (each point stabilizer fixes just its point). Each orbit has $120/15=8$ representatives with this $a$. They are all transitive. The torus summand supplies eight representations with longitude $a$ and one with longitude $1$ at this meridian. Thus an exterior coloring on the right with longitude $1$ has eight extensions, and one with longitude $a$ has one. The preferred longitudes multiply at the join. The [replay](five.py) also checks the cap table directly on the comb.

## Closing the six-plat for arbitrary even increments

Let $d=60+P$. The comb exposes the three downward involutions $(a,c,b)$, each a double transposition. On involutions $R^d(x,y)=(x(xy)^d,y(xy)^d)$. After $R_1^{-1}R_2^dR_1$ the first letter is therefore $a'=a(ab)^d$. The power $R_1^{15}$ acts as the identity on involution pairs of odd product order and swaps the two entries on pairs of product order two. The last power $R_2^{15}$ misses the first letter. To restore $a$, either $a'=a$ or $a'$ commutes with $a$. In both cases $(ab)^d=aa'$ has order at most two. If $ab$ has odd order this forces $(ab)^d=1$, and if $ab$ has order two then $d$ already kills it. The inserted subword therefore returns all colors. As in the six-plat, closure is exactly

```math
(ab)^P=(ac)^{15}=(cb)^{15}=1.
```

There are thirteen choices of $c$ for $b=a$, and twelve for each of the two distinct $b$ commuting with $a$. Indeed, the three involutions fixing any one point form the nonidentity part of a Klein four. Only the two other involutions fixing the same point as a given involution have product of order two with it. For a different fixed point of $b$ there are eleven allowed $c$, since the two forbidden pairs of involutions are disjoint. For each of the four such fixed points, one of the three $b$ shares an edge with $a$ and has product order three. The other two form alternating paths on five letters with $a$ and give order five. This gives $37+44[3\mid P]+88[5\mid P]$ closed triples.

## Framing

Apply [the path calculation](../framed-period/sharp.md#the-color-test-and-the-missing-path-test) on the closing triples only. The writhe is $d+30$, even. Without the insertion the raw longitude is one and the path $T$ from $a$ to $b$ satisfies $T^{-1}aT=b$. Put $h=ab$ and $n=d/2$. The inserted paths are $a^n h^n,b^n h^n$ and the path on $c$ cancels. If $n$ is even then $h^n=1$ by closure and the possible orders, so both paths are trivial. If $n$ is odd and $h$ has odd order, then $h^n=1$ again and the total is $a T b T^{-1}=1$. When $n$ is odd and $h$ has order two the total is $b T a T^{-1}=a$ by the Klein four calculation there. Thus exactly $24[4\nmid P]$ triples give longitude $a$. Each replaces eight extensions by one. Dividing the total by eight proves the claim.

Without the torus summand the same six-plat would give just $3[4\nmid P]$ classes. In particular the torus factor is essential to detecting the odd primes in this example.

## Starting the distinguished exponent at one

If desired, replace $R_2^{60+P}$ in the right summand by

```math
R_2^{59}R_4\,R_2^{1+P}\,R_4^{-1}.
```

The two separators commute with $R_2$ and cancel, including on paths. The initial diagram now has $130$ crossings with a maximal positive slot of exponent one. The same count formula holds. [five.py](five.py) compares the complete traces of the two joined versions on the closing tables.
