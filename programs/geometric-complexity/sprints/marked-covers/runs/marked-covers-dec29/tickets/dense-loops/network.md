# One local window per pair in a single filled plat

**Statement at diagram level.** For every $n\ge1$, the [printed hyperbolic family](../based-plat/result.md#one-expanded-plat) admits a drawing with $n$ disjoint four-port windows and $\binom n2$ disjoint eight-port windows. Each required trace is the trace of a word on just the straight parallel strands of its own window. No action, score or choice among maximizers enters the drawing. The words use at most $254$ letters. The width and the number of parallel crossing levels are both $O(n)$. Below, disjoint windows mean disjoint interiors, with all probing inside the interiors.

## Which family and which action?

Use the following results at repository revision `b3ebd63eb4f4bdbb8b5e5e14cad952e7435298b1`.

1. For $k=n+1$ and $b=2k+1$ take [the based source](../based-plat/source.md) on $2b$ strands with consecutive caps at both ends. For each $i=1,\ldots,k$ repeat the ordinary pair $(2i-1,2i)$ five times, printing each ordinary $j$ as $(-(2j-1),2j,2j-1)$. This represents the sum of $k$ positive $T(3,5)$ knots.
2. Apply [one-filling](../one-filling/proof.md) to those $30k$ signed letters with period $60$ and slope $\mu+15\lambda$ in the positive meridian and preferred longitude. There is no stabilization. The argument uses actual bridge number $b$, Johnson–Moriah distance $\lceil 2(30k+b)/(b-2)\rceil\gt2$, Jang for the exterior, and exceptional slope distance $15\gt8$ by Lackenby–Meyerhoff. We take its hyperbolicity conclusion for **that** filled diagram. In either filling the longitude dies in first homology and the slope kills its meridian generator, so the filling is an integral homology sphere.
3. Use the [framed period](../framed-period/period.md) in **both directions**. Every homomorphism from either filling to $S_5$ has trivial sign. The exponent of $A_5$ is $30$, so the even period $60$ preserves the endpoint action and preferred longitude on the relevant exterior maps, including the cap orientations. Thus the same top tuples describe both sets of filled actions equivariantly. The classification and basing formulas below are used on the source side of this bijection. No decomposition of the hyperbolic knot into summands is intended.

Read the diagram downwards in slots numbered from one. Use geometric meridians as for downward travel, reached from the common front half-space. Top slots $2a-1,2a$ carry $(d_a,d_a^{-1})$. A positive crossing moves the right strand over the left by $R(x,y)=(y,y^{-1}xy)$. A negative one acts by $R^{-1}$.

Recall the [local classification and short words](../based-plat/short.md). In a nontrivial filled action $m=d_1$ is a double transposition. For triple $T_i=(X_i,Y_i,Z_i)=(d_{2i-1},d_{2i},d_{2i+1})$, put $P_i=X_iY_iZ_i$. For a fixed $X_i$ the possibilities are one constant triple with bit $x_i=0$, or eight active triples with $P_i^5=1$ and bit $x_i=1$. Together the active triples form one simultaneous $S_5$ orbit, each generating $A_5$. Indeed the source variables give $A=P_i^2X_i^{-1}$ with $A^3=P_i^5$. A nontrivial common power forces an abelian image by its even centralizer, giving the constant case. Otherwise $A$ is a three-cycle linking the three orbits of $X_i$, giving eight choices and $P_i=(AX_i)^3$. The next first label is forced by $X_{i+1}=Z_i$. Using the common basings the preferred factors evaluate to $l_i=m^{x_i}$.

The filling gives $1+15\sum_{i=1}^k x_i\equiv0\pmod2$. Thus the last bit is forced, including when all visible bits vanish. For each visible vector the total weight is the least odd integer $w$ at least its weight. With $15$ possible initial labels there are $15\cdot 8^w$ labeled actions, all transitive since at least one triple generates $A_5$. The centralizer of $A_5$ in $S_5$ is trivial since each point stabilizer fixes only its point. Hence simultaneous relabeling acts freely and gives exactly $8^{w-1}$ classes of connected five-sheeted covers **over the base**. The trivial homomorphism gives a disconnected cover. With only the last block active there is exactly one connected class.

## Split a cap instead of copying a coordinate

Place the following braid and its inverse immediately **below the top caps and above the expanded rows**. This is an isotopy of the unmarked knot, relative to the ends of the inserted region, preserving the preferred slope. In particular the high-distance proof need only apply before insertion. The cut below the inverse has exactly the starting labels. A fixed tuple upstairs forces every intermediate tuple. Nothing is summed over at the new cuts.

Use disjoint four-strand blocks $B_i$ for $1\le i\le n$, starting at slot $4i-2$. At the first cut their labels are

```math
             (X_i^{-1},Y_i,Y_i^{-1},Z_i).
```

The shared $Z_i=X_{i+1}$ uses **opposite legs** of a single cap in neighboring blocks. Leave slot one and everything after slot $4n+1$ straight in this region. Recover a triple from any current block $g$ as $(g_1^{-1},g_2,g_4)$. Reserve a singleton window on each block at the first cut.

In layer $t=0,\ldots,n-1$, match adjacent block positions $p,p+1$ with $p\not\equiv t\pmod2$ and $1\le p\lt n$. Reserve a straight eight-strand window at each match, then interchange the two blocks. If the leftmost slot of a match is $a$, for $u=0,1,2,3$ in turn use

```math
                  a+3+u,\quad a+2+u,\quad a+1+u,\quad a+u .
```

Thus the successive strands of the right block $B$ go over the left block $C$. Writing $H=B_1B_2B_3B_4$ for the ordered product of that block's labels, the interchange sends

```math
                (C,B)\ \longmapsto\ (B,H^{-1} C H)
```

with componentwise conjugation. In particular the extracted triple of each moving coordinate is conjugated as a whole. Different triples can be conjugated differently. Parallel matches use disjoint slots. Undo the full sequence in reverse order with opposite signs after the last layer. This is literal braid cancellation with the windows forgotten.

## Exactly one meeting

This is odd-even transposition on the reverse ordering, as in [Kivlichan et al., pp. 2–3](https://arxiv.org/pdf/1711.04789#page=2) and [O'Gorman et al., p. 5](https://arxiv.org/pdf/1905.05118#page=5). The argument also applies at odd widths. An initially odd position travels right, waits one step at the boundary, then travels left. An even one starts left, waits once, then travels right. This follows from the matching parity changing every step, including a wait. After $n$ layers the position of $i$ is $n+1-i$. For even $n$ the half of the layers starting at position one use $n/2$ matches each and the others use $n/2-1$. For odd $n$ every layer uses $(n-1)/2$. Thus there are exactly $\binom n2$ matches. Every pair must interchange to reverse, so each interchanges exactly once with smaller original index on the left. This includes $n=1$ with no matches.

[Meet.lean](Meet.lean) proves the initial position, recurrence and final position over integers. It also proves the following direct lookup is in range, identifies the matching event in both directions of the equivalence, and rules out a reversed meeting. For $i\lt j$ the unique layer is given by

```math
2t=\begin{cases}
 2n-i-j & i,j\ \text{odd},\\[0pt]
 j-i-1 & i\ \text{odd},\ j\ \text{even},\\[0pt]
 2n+i-j-1 & i\ \text{even},\ j\ \text{odd},\\[0pt]
 i+j-2 & i,j\ \text{even}.
\end{cases}
```

With pinned Lean 4.19.0, `--trust=0 -DwarningAsError=true`, `#print axioms` gives `propext` and `Quot.sound` for `start` and `finish` and additionally `Classical.choice` for `advance`, `occurs` and `unique`. The block action, topology, word evaluations, counts and implementations are outside this formalization.

## Read in the window that exists

Let $T=(X,Y,Z)$ denote a **current** extracted triple, using a front point inside the window. A common path from the global front point to the local one through the empty front half-space recovers the standard basing of all these meridians at once. This comparison path is used only in the proof. No edge of a mark need leave the window. Products are read in travel order.

Use the following words from [the endpoint calculation](../based-plat/short.md#one-explicit-word).

```math
\begin{aligned}
 U(T)&=X(XYZ)^5,\qquad r=XYXZ,\qquad s=YXZY,\\[0pt]
 W(a;T)&=a\big((ar)^{15}s\big)^3 .
\end{aligned}
```

On the connected actions $U(T)=X^x$ and $W(a;T)=a^x$ for **every** double transposition $a$ and the bit $x$ of this triple. For the inactive case use $r=s=1$ and $a^{46}=1$. For the active case take the representative $X=(12)(34)$, $Y=(13)(25)$, $Z=(12)(45)$, composing permutations rightmost first. Then $r=(14)(25)$ and $s=(142)$. The product $ar$ has odd order or order two. In the latter case $a$ commutes with $r$. Thus $(ar)^{15}$ belongs to the Klein four in the stabilizer of $3$ in $A_5$. Multiplying it by $s$ gives a three-cycle. Conjugate the argument for any other active triple, allowing arbitrary relative position of $a$.

* At a singleton window print $U(T_i)$.
* At a meeting of $i\lt j$ print $U(T_i)W(X_i;T_j)^{-1}$, using $X_i$ from the **current left** block for both terms.

The lengths are $16$ and $16+1+3(15\cdot5+4)=254$. At the meeting the value is $X_i^{x_i-x_j}$. Both marks for a given bit and marks for different pairs may have different bases. These identities only require one base **within** a reading. Just multiplying two local singleton values would already fail at the first meeting of two active neighbors since $X_2=Z_1\ne X_1$ in the representative.

For trace equal to the number of fixed sheets, $d=(5-\mathrm{tr})/4$ detects a double transposition against the identity. The results on **the same cover** are $x_i$ and $x_i\mathbin{\mathrm{xor}}x_j$. Thus $(x_i+x_j-d_{ij})/2=x_ix_j$ for each pair reading $d_{ij}$. This yields exactly the binary correlation vectors with the counts above, hence their full convex hull. Every linear score on those vectors gives the same maximizing vectors including ties, by pointwise equality. No common conjugation of the whole list of evaluated elements is claimed.

## Charge the levels

The [expanded rows](../one-filling/filling.py) have $R=4(30k+b)-1$ rows of disjoint slots. Run each row in $360$ unit levels, padding each shorter exponent with straight strands at the end. Within a row, disjoint letters commute by isotopy. Each match costs $16$ positive crossings and later $16$ negative crossings. The total crossing count is

```math
           240(4k+1)(62k+1)-1190k+32\binom n2 .
```

With one level for all singletons, one for reading before each forward layer, one each for the two cap rows, and unit empty margins on the four sides, the rectangular grid has

```math
        W=2b+2,\qquad H=360R+33n+5.
```

These dimensions include unmatched positions, inverse layers and the unused padding strands. Depth perpendicular to the page can be constant. The grid spends $\Theta(n^2)$ cells even though $n$ is the maximum number of readings incident to one bit. Passing to any bounded-degree sublist without changing this grid would still spend that much. The remaining issue is to make these readings disjoint simple edge loops while charging the full triangulation, including the preferred filling.
