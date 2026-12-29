# A common basepoint for a chain of torus knots

**Source claim.** For $n\ge1$ put $k=n+1$ and $b=2k+1$. The following $2b$-plat with $30k$ crossings presents the sum of $k$ positive $T(3,5)$ knots. It has a dictionary in both directions between the top meridians and the common-meridian presentation of the summands. This is an equality of based words modulo the respective relators, valid before filling and in arbitrary target groups. The whole preferred longitude takes $30k$ top letters. Add one relator of length $1+450k$ for the $1/15$ filling. This claim concerns the source of a possible geometric transfer.

## Interface for the two plat operations

Number slots from one, left to right, and read letters from top to bottom. Close consecutive pairs at both ends. At each end slots $2j-1,2j$ point down and up respectively. Start down slot one. A positive letter $r$ takes slot $r+1$ **over** slot $r$. On geometric meridians (all viewed as downward) it acts by

```math
R(x,y)=(y,y^{-1}xy),\qquad R^{-1}(x,y)=(xyx^{-1},x).
```

Use the same point in front of the projection for every Wirtinger loop. Reach the near side of an arc in the empty front half-space, take the positive meridian linking the oriented arc once and retrace the approach. For instance take a common front plane, a straight segment in that plane to the chosen port's projection, then a short normal approach there. Use regular points between crossings. The top geometric labels are $(d_j,d_j^{-1})$ at pair $j$, with $d_j$ the positive meridian of its down port. Words multiply in travel order. A downward underpass appends the geometric over-meridian to the power given by the braid letter's sign. Upward travel reverses the order and inverts the factors. Caps add nothing. With the page axes right and up and the third axis toward the viewer, at a positive downward crossing the underpass goes from left to right behind the overpass. With the overpass straightened downward it winds positively in the transverse (right, front) plane. This fixes both the linking and the sign convention. A program using the opposite generator drawing must negate the generator indices when importing.

For $i=1,\ldots,k$ in order repeat the two **ordinary braid** letters $(2i-1,2i)$ five times. Print each letter $j$ as three **plat** letters

```math
                 -(2j-1),\quad 2j,\quad 2j-1. \qquad (1)
```

These three crossings take the upward return at pair $j$ behind the two down strands and back to its lane. Their oriented signs are $+,+,-$ respectively. The writhe is $10k$. Every triple of letters restores the down/up pattern. In particular this gives $b\ge5$ pairs without stabilization.

All marks use only the top down ports. In the following formulas products over increasing indices are written from left to right. Use

```math
\begin{aligned}
m&=d_1,\qquad P_i=d_{2i-1}d_{2i}d_{2i+1},\\[0pt]
h_1&=1,\qquad h_{i+1}=h_i P_i^{-1},\\[0pt]
l_i&=h_i P_i^5 h_i^{-1}m^{-15},\\[0pt]
L&=l_1\cdots l_k
  =P_1^4\cdots P_{k-1}^4 P_k^5 P_{k-1}\cdots P_1 m^{-15k}.
\end{aligned}
```

Print $l_i$ for $i\le n$ and $l_i l_j^{-1}$ for $1\le i\lt j\le n$. Keep the last longitude for the filling. The surgery relation is $m L^{15}=1$. Neither the braid nor these words depend on the score. A transfer preserving the based top tuple and the filling condition in both directions can copy these very words. It need not locate summands in its output.

## Diagram and return paths

Formula (1) uses the return-under isotopy of [Cavicchioli and Lambropoulou, v2, §3.1, equation (1) and Theorem 3.2](https://arxiv.org/pdf/2308.07291v2#page=5). Ignoring the returns gives the ordinary braid on $b$ downward lanes. Each block occupies three consecutive lanes, and adjacent blocks share one. In isolation the block closes to $T(3,5)$ by the positive three-strand torus braid description. It permutes its down strands by sending the first to the second, second to third and third to first.

For a direct splitting sphere after block $i\lt k$, set $j=2i+1$. Start a separating line above the diagram between slots $2j-1$ and $2j$. Cut their top cap. Stay in this gap through the first $i$ blocks, then cross just the vertical down strand in slot $2j-1$ in the empty interval before the next block. Continue to the bottom between slots $2j-2$ and $2j-1$. All earlier crossings are on the left and all later ones are on the right. Complete the curve outside the diagram. It gives the two-point connected-sum cut. Closing the left arc restores the idle last return of the prefix. Closing the right arc restores the first down port of the suffix. Iterating proves the claimed oriented knot type.

One cannot simply discard the undercrossings of the returns in a based calculation. The following argument also works for a signed ordinary braid with the middle letter in (1) signed accordingly. Write $D_j$ for the current down labels at the boundaries of the three-letter substitutions and $Q_j=D_1\cdots D_j$ for their prefixes. Use $Q_j^0=d_1\cdots d_j$ initially. During the substitution at $j$ with down inputs $(x,y)$, let $v$ be the first down output of the ordinary crossing. The down pair undergoes precisely that crossing. The return in lane $j$ travels down geometrically under $x$ with negative sign and then under $v$ with positive sign. Its downward transport word is $x^{-1}v$. Only prefix $Q_j$ changes, by right multiplication by that word. Thus at the bottom the accumulated downward transport of return $j$ is

```math
                      t_j=(Q_j^0)^{-1}Q_j .
```

Its geometric bottom label is $t_j^{-1}d_j^{-1}t_j$. The bottom cap demands $D_j=t_j^{-1}d_j t_j$. If all earlier lanes close, then $t_j=d_j^{-1}D_j$ and the condition becomes $D_j=D_j^{-1}d_jD_j$, forcing $D_j=d_j$. This starts at the empty prefix. Conversely if the down tuple closes, every $t_j=1$ and all caps match. This proves two facts at once. The plat relations are equivalent to ordinary closure, and each **whole** upward path contributes $t_j^{-1}=1$ even when its internal factors fail to commute.

## One triple and the change of generators

For the first block the first two down outputs cannot be changed by any later block. They equal their inputs by closure. Since the three-strand product is preserved, its third output also equals its input. Repeat from left to right. Hence the relations are exactly separate closure of all the triples

```math
        (x_i,y_i,z_i)=(d_{2i-1},d_{2i},d_{2i+1}),\qquad z_i=x_{i+1}\quad(i\lt k).
```

Suppress $i$ and put $P=xyz$. One pair of ordinary letters sends $(x,y,z)$ to $(y,z,P^{-1}xP)$. Five pairs close precisely when

```math
     x=P^{-1}zP,\qquad y=P^{-2}xP^2,\qquad z=P^{-2}yP^2 . \qquad (2)
```

In particular $z=P x P^{-1}=P^{-4}xP^4$ and $P^5$ commutes with $x$, hence with all three meridians. Put $A=P^2 x^{-1}$. Then

```math
 A^3=P^6(P^{-4}x^{-1}P^4)(P^{-2}x^{-1}P^2)x^{-1}
    =P^6 z^{-1}y^{-1}x^{-1}=P^5.
```

Conversely given $A^3=P^5$, put $x=A^{-1}P^2$, $y=P^{-2}xP^2$, $z=P x P^{-1}$. The common power commutes with $A,P$ and thus with $x$. It gives $z=P^{-4}xP^4$ and (2). Reversing the cube calculation gives $xyz=P$, which is essential since the braid computes its own product. This recovers $A$ too.

Use a based meridian $m$ common to all factors and the presentation

```math
        \langle m,a_i,b_i\ (1\le i\le k)\mid a_i^3=b_i^5,\quad a_i^{-1}b_i^2=m\rangle .
```

**Plat to summands.** Prepend the loop $h_i$ to the front path for the first port of the triple. Indeed $h_{i+1} x_{i+1} h_{i+1}^{-1}=h_i x_i h_i^{-1}=m$ by (2). Use this same change of path for the entire triple. These loops are explicit products of the top meridian loops and their reversals, independent of any target representation. Read

```math
        b_i=h_iP_i h_i^{-1},\qquad a_i=b_i^2m^{-1}.
```

**Summands to plat.** Put $H_1=1$ and $H_{i+1}=b_i^{-1}H_i$. Print the down triple by conjugating the following three entries by $H_i^{-1}$ on the left and $H_i$ on the right,

```math
                  (m,\ b_i^{-2}m b_i^2,\ b_i m b_i^{-1}).
```

Its last entry is exactly the next first entry after basing. Its product is $H_i^{-1} b_i H_i$ by the converse above. Pair with inverse geometric labels and propagate each printed crossing. Starting in either presentation gives $h_i=H_i$ inductively because $h_i P_i^{-1}=b_i^{-1}h_i$. Equation (2) recovers all down entries, and $m,b_i$ recover every $a_i$. This proves the two round trips on generators and hence on words. Internal labels are uniquely propagated. Substitution commutes with simultaneous conjugation, preserves the generated subgroup in both directions and therefore preserves transitivity of permutation actions.

## Which longitude is based at the first port?

In a forward traversal of the ordinary pair of letters the strand starting first passes under the other two with raw multiplier $yz=x^{-1}P$. The other strands acquire no multiplier. Whenever this strand starts first again, its label has been conjugated by $P$ in the sense $x\mapsto P^{-1}xP$. Thus after $r$ such passages its product telescopes to $x^{-r}P^r$. The five pairs give the three raw transports in input order

```math
       x^{-2}P^2,\qquad y^{-2}P^2,\qquad z^{-1}P.
```

No down strand goes under a return. Starting on the first strand, follow the first two transports in order, traverse the entire suffix on the shared strand, then take the third. This follows from the permutation above, since the suffix is below the triple and returns via the shared top port. Each intervening return is complete and contributes the identity. For a suffix transport $W$ starting and ending with meridian $z$, one has $Wz=zW$. The resulting word is

```math
\begin{aligned}
 x^{-2}P^2 y^{-2}P^2 W z^{-1}P
   &=x^{-4}P^4 W P x^{-1}\\[0pt]
   &=(x^{-5}P^5)(P^{-1} W P).
\end{aligned}
```

Here $P^{-1}WP$ commutes with $x$. For the empty suffix take $W=1$. This calculation explains the basing $P^{-1}$ at each seam. The raw word for one factor has linking number ten. Removing the writhe gives $P^5 x^{-15}$, the preferred longitude of that factor. Equivalently the transport is the near-side parallel of the diagram, with one signed meridian per undercrossing and none elsewhere, as in [Eisermann, Theorem 3.1](https://msp.org/pjm/2007/231-2/pjm-v231-n2-p04-s.pdf#page=16). The preferred parallel subtracts its linking number in meridians.

Iterating the displayed identity gives the ordered product of the based raw words. They commute individually with $m$. Removing $10k$ meridians gives exactly $L$ above. The short spelling follows by moving all meridian powers to the right and cancelling $h_i^{-1}h_{i+1}=P_i^{-1}$. This never interchanges two factors. In the other presentation each $l_i$ is $a_i^3m^{-15}$. Consequently the dictionaries carry the exact slope relator to the other slope relator, so descend after filling. The numerator one kills the meridional abelianization. The closed oriented filling is an integral homology sphere.

[Proposition 2.5 and Corollary 2.6 of Eisermann](https://msp.org/pjm/2007/231-2/pjm-v231-n2-p04-s.pdf#page=9) already give meridional amalgamation, ordered longitude multiplication and multiplicativity of the colouring polynomial. Here the seam calculation identifies the actual paths for this plat. It avoids choosing an independent conjugate of each local longitude from its trace.
