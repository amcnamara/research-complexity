# The least period for marked five-sheet filling actions

**Confirmed for the statement assigned to CHECK.** The least universal positive period is $60$ half-twists, even if only the endpoint permutation and number of based $`S_5`$ homomorphisms of the preferred $1/15$ filling matter. A single $14$-crossing plat detects all three prime powers. For $`E\ge1`$ and every finite permutation target of exponent dividing $E$, the period $2E$ preserves the full requested data on the exteriors and every common filling.

I checked [framed-period](https://github.com/amcnamara/research-complexity/tree/9d1a19ddd6e66811604dcea96859f04cf56db2f9/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/framed-period) and its [result](https://github.com/amcnamara/research-complexity/blob/9d1a19ddd6e66811604dcea96859f04cf56db2f9/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/results/framed-period.json) at `9d1a19ddd6e66811604dcea96859f04cf56db2f9` under the default pin. I had previously checked the source fibers and the separate conditional filling construction. That exposed me to the project strategy, the two-color action and its square, the intended framing approach, the meridian filter and commit subjects about period bounds. The freeze records this exposure. I chose to attack residual paths, signed changes, disappearing letters and proper divisors of $60$. I obtained the four filled counts below before reading the pinned proof and code. My upper-bound check incorporates the preferred correction at every crossing.

## Tracking the preferred longitude

Read the braid from top to bottom, taking positive to mean that the left strand goes under the right. Use geometric downward meridians based on the viewing side. The ordinary meridian of a strand with direction $`\epsilon`$ is its geometric label to the power $`\epsilon`$, with down positive. Put

```math
R(a,b)=(b,b^{-1}ab),\qquad R^{-1}(a,b)=(aba^{-1},a),\qquad h=ab.
```

Use [Eisermann, Theorem 3.1 and Figure 4, p. 319](https://msp.org/pjm/2007/231-2/pjm-v231-n2-p04-s.pdf#page=16). Along knot travel the preferred longitude is the ordered product of $`u^{-r}v^r`$ at successive underpasses, with ordinary incoming meridian $u$, ordinary over-meridian $v$ and oriented sign $r$. The paper also explains the redundant closing relation just below the theorem.

Let $s$ be the geometric sign, $x,y$ the downward incoming under- and over-labels, $`\epsilon,\delta`$ the respective directions and $`\tau=\epsilon\delta`$. Then $`r=s\tau`$. Carry a frame $F$ along each physical strand, with arbitrary initial value. Multiply it on the right at the underpass, reading **downward**, by

```math
C=x^{-r}y^s.
```

When the under-strand goes down, this is the preferred factor since $`v=y^\delta`$. When it goes up, the ordinary incoming meridian is $`(y^{-s}xy^s)^{-1}`$. Its preferred factor is $`y^{-s}x^r=C^{-1}`$. Thus upward travel uses the inverse of the whole downward product, including reversal of order. This check keeps the factors in their noncommutative order.

The product $h$ of the two port labels and the direction product $`\tau`$ stay fixed throughout the slot. In two positive crossings each original strand goes under once. The over-labels encountered are $`b=a^{-1}h`$ and $`b^{-1}ab=b^{-1}h`$ respectively. Therefore for either input strand, writing $`A(x)=x^{-1-\tau}`$, the full twist and its iterates give

```math
\begin{aligned}
(x,F)&\longmapsto (h^{-1}xh,\ F A(x)h),\\[0pt]
(x,F)&\longmapsto (h^{-n}xh^n,\ F A(x)^n h^n).
\end{aligned}
```

Indeed $A$ commutes with conjugating its argument, which cancels the intermediate powers of $h$. For opposite directions $A(x)=1$, and for parallel directions $`A(x)=x^{-2}`$. At $n=E$ both frames and both labels return. The inverse crossing cancels on the same physical strand, so arbitrary signed exponents differing by a multiple of $2E$ agree, including a change across zero. [Frames.lean](Frames.lean) checks these identities in an arbitrary group.

At either set of adjacent caps the ordinary labels agree, the downward labels are inverse, and there is no underpass. Parity fixes the endpoint permutation and hence the oriented cycle through the slots. Copy the upper tuple and propagate across the other diagram. All retained ports agree by induction and exactly the same tuples satisfy the lower caps. The Wirtinger presentation gives a unique homomorphism per such tuple. The two scans are inverses. The upper tuple generates the image, and every update commutes with simultaneous relabeling. At a retained anchor the meridian and the ordered preferred product agree, so restricting to any common filling gives the same bijection.

As a check against the [pinned raw path argument](https://github.com/amcnamara/research-complexity/blob/9d1a19ddd6e66811604dcea96859f04cf56db2f9/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/framed-period/period.md), omitting the self factor gives $`x^{-n}h^n`$ starting from identity on strand $x$. Each raw prefix $D$ carries the ordinary meridian $m$ to $`D^{-1}mD`$. Moving the self factors to the front gives $`m^{-w}U`$ for raw tour $U$ and writhe $w$. A slot changes writhe by $`(e'-e)\tau`$. This agrees with the local correction above. Equality of the port colors by itself would miss the change in the example below.

## Literal translations, including a deleted slot

For each wanted letter choose an occurrence. Copy a retained port directly. At a cut of signed offset $t=2j+r$ with $`r\in\{0,1\}`$, use the other diagram's two entry letters $a,b$ expressed in downward convention. Print the required component of the following pair, using conjugation component by component.

```math
h^{-j} B_r h^j,\qquad B_0=(a,b),\qquad B_1=(b,b^{-1}ab).
```

This is $`R^t`$ by the full twist formula and invertibility, also for negative $j$. Invert for an upward ordinary meridian and for a requested inverse as appropriate. Each output costs at most $`4|j|+3`$ letters. There is no dependence on the action. Apply the same dictionary throughout all words including whiskers. Interchanging the diagrams supplies the reverse dictionary, with joint equality of evaluations in both directions.

For an internal peripheral mark, the raw downward prefixes by original physical strand have particularly short spellings

```math
D_1(t)=a^{-j}b^r h^j,\qquad D_2(t)=b^{-j}h^j .
```

The possible extra crossing contributes $`h^{-j}bh^j`$ on the first strand. For an upward passage starting at the bottom of the source slot of exponent $e$, the prefix is $`D_i(e)^{-1}D_i(t)`$. From the corresponding retained anchor use this oriented prefix $D$ to conjugate the peripheral pair by $`D^{-1}(\,\cdot\,)D`$. This follows by cyclically moving the prefix to the end of the raw tour and conjugating the meridian in the writhe correction as well. Thus even a mark inside a deleted slot can be supplied as based words. Printing this prefix directly avoids expanding every letter of an already long prefix separately.

Write $M$ for the combined literal diagram size including cuts and strands and $L$ for the list size including separators and explicit changes of basing. With incidence and arc indices recorded in one scan, an action costs $O(M)$ group operations to transport. The translations and a peripheral pair use $O((M+1)(L+1))$ output letters and comparable work, with $`O(\log(M+2))`$ bits per arc name. A permutation operation on degree $k$ costs $O(k)$ array operations on $`O(\log(k+1))`$-bit entries. The construction is deterministic, exact and per supplied action. These bounds charge the literal diagrams, even when a period is large.

For $1/15$ surgery the relation is $`m\lambda^{15}=1`$. In abelianization the preferred longitude vanishes and the meridian generates, so the filling has trivial abelianization. Every map to $`S_5`$ has trivial sign and lands in $`A_5`$. Its element orders divide $30$ by cycle type. Apply the exterior result with $E=30$ to this subgroup on **both** sides and restrict by the relation.

## Independent obstruction on one six-plat

Use adjacent caps at both ends and orient the first top strand down. Index from one. Keep the three powers as separate slots, including the cut before the next occurrence of $`R_4`$.

```math
W(a,b,c)=\mathrm{plat}\big(R_2^a R_4^b (R_4R_3R_5R_4)R_2^c\big).
```

For odd $a,b$ and even $c$ the bottom order of initial names is $(1,3,4,6,2,5)$. The tour is $1,3,4,6,5,2$, alternately down and up, so this is a knot. The first row below has $14$ crossings. The middle column counts closed triples of double transpositions only. The last column includes the trivial action.

| Slots $(a,b,c)$ | Closed triples | Filled maps to $`S_5`$ |
|---|---:|---:|
| $(3,5,2)$ | $135$ | $121$ |
| $(23,5,2)$ | $75$ | $1$ |
| $(3,17,2)$ | $15$ | $1$ |
| $(3,5,32)$ | $135$ | $1$ |

Here is a hand proof of the last column. A meridian of order three or five has cyclic centralizer in $`A_5`$ of that order by cycle type. Its commuting longitude would have fifteenth power one, contradicting the filling equation. An identity meridian gives the trivial map by normal generation. The only remaining meridians are double transpositions, with top labels $(x,x,y,y,z,z)$. They are their own inverses.

For involutions $u,v$ the pair after $j$ crossings is $`(u(uv)^j,v(uv)^j)`$ by induction with constant product $uv$. Write

```math
A=(xy)^a,\quad B=(yz)^b,\quad X=xA,\quad Z=zB,\quad H=(XZ)^c .
```

After the first two powers the labels are $(x,X,yA,yB,Z,z)$. The four middle letters move $Z,z$ over both $yA,yB$, conjugating these last two by the same product $Zz$. Thus the last bottom cap tests $A=B$. The first two caps test $XH=x$ and $ZH=z$. Equivalently closure is $A=B$ and $AH=1$.

**A nontrivial filled map requires $A=B=1$.** If the common value is nonidentity, each of $x,y,z$ inverts it. For order three or five this gives a nontrivial homomorphism from the image to the two-element group acting on that cyclic subgroup. For order two they all lie in its centralizer in $`A_5`$, the Klein four on the moved letters. Both contradict trivial abelianization of the filling. Thus $`(xz)^c=1`$ as well. This step matters because the cap equations alone can accept additional triples.

At $a=23$ this forces $x=y$ and at $b=17$ it forces $y=z$. In either case the image is generated by at most two involutions. Their product generates a cyclic normal subgroup of index at most two, so such an image with trivial abelianization must be trivial.

For $(a,b)=(3,5)$ and $c=2,32$, the only remaining candidates have product orders $3,5,2$ for $xy,yz,xz$ respectively. Indeed $32$ and $2$ exclude odd orders greater than one for $xz$, and any equality between two meridians again leaves at most two involutions. Choose $x$ in $15$ ways. Its distinct commuting partner $z$ fixes the same letter and has two choices. The involution $y$ must share one edge with $x$ and move the common fixed letter. To see the order test, matchings with different fixed letters either share an edge, leaving a two-edge path and product order three, or form a four-edge path with product order five. Matchings with the same fixed letter commute. The shared edge has two choices and the partner of the fixed letter has two choices. This gives four choices for $y$, each sharing no edge with $z$.

These $120$ candidates form one relabeling orbit. Any simultaneous stabilizer centralizes the five-cycle $yz$, so it lies in the cyclic group generated by that cycle. No nonidentity power can centralize $x$, since each such power has the same cyclic centralizer. It remains to check one triple

```math
x=(12)(34),\qquad y=(12)(35),\qquad z=(13)(24).
```

Use one-line permutations with $(gh)(i)=g(h(i))$. To reproduce the following small computation, start the six raw paths $`F_i`$ at identity. At each positive crossing append the right label to the left strand's path, conjugate that strand's label by the right label and swap positions, keeping paths with physical names. The block moving $Z,z$ contributes $zz=1$ on each under-strand for this triple. In the final slot $x,z$ commute. Each of names $3,4$ goes under $c/2$ times, appending $z,x$ respectively.

| $c$ | $`F_1`$ | $`F_2`$ | $`F_3`$ | $`F_4`$ | $`F_5`$ | $`F_6`$ | $`\lambda`$ |
|---|---|---|---|---|---|---|---|
| $2$ | $12345$ | $12453$ | $35214$ | $31524$ | $31452$ | $12345$ | $21435$ |
| $32$ | $12345$ | $12453$ | $21354$ | $13254$ | $31452$ | $12345$ | $12345$ |

The writhe is even by crossing parity. Therefore $`\lambda=F_1F_3^{-1}F_4F_6^{-1}F_5F_2^{-1}`$. It equals $x$ for $c=2$ and the identity for $c=32$. Exactly the first case fills. This proves the table of filled counts independently of the [pinned six-plat family](https://github.com/amcnamara/research-complexity/blob/9d1a19ddd6e66811604dcea96859f04cf56db2f9/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/framed-period/sharp.md). I also checked the latter's critical ordering. Its two odd powers send middle positions $1,3,2$ to $3,2,1$ respectively. Closing via the right strands therefore puts the two inserted paths on opposite sides of the transport $T$ from $a$ to $b$ in the parent's notation. When $a,b$ commute and differ, $T$ fixes their common fixed letter and belongs to its even stabilizer. Conjugation by this stabilizer acts through the cyclic group of order three on the nonidentity Klein elements. Hence $`T^{-1}aT=b`$ forces $`TaT^{-1}=ab`$, as required in the parent's equation (3).

Any universal period $P$ must be even by the endpoint permutation. The period $60$ works, so Bézout's identity gives $`\gcd(P,60)`$ as a period too. Both signs of each change are allowed, and intermediate even shifts keep the knot wiring. Every proper divisor of $60$ divides one of $20,12,30$. The last three rows forbid these respective shifts of just one slot. Hence $`60\mid P`$. In this example the nontrivial orbit is transitive because it contains a five-cycle in its image, so the same test also distinguishes one connected five-sheet cover up to relabeling from none.

## Prior results and scope

* **Unmarked overlap.** [Gilmer, 2007, Proposition 2.12, p. 1773](https://msp.org/agt/2007/7-4/agt-v7-n4-p04-p.pdf#page=7) gives strong $E$-congruence after inserting $E$ full twists in a surgery diagram with unchanged rational labels, for $`E\gt1`$. The two geometrically parallel strands can be taken at the entrance to a slot. For a single component the framing correction from the encircling unknot is a multiple of $E$ regardless of the orientations. Indeed if the linking number is $`\ell`$, filling the circle at $`\pm1/E`$ replaces its meridian in homology by $`\mp E\ell`$ knot meridians. The old knot longitude represents $`\ell`$ circle meridians, so the correction is $`\pm E\ell^2`$. The congruence is symmetric. [Proposition 2.8, p. 1772](https://msp.org/agt/2007/7-4/agt-v7-n4-p04-p.pdf#page=6) then identifies the quotients obtained by imposing $`g^E=1`$ for every element $g$. Every homomorphism to a group of exponent dividing $E$ factors through this quotient. Thus even an abstract equivariant bijection on the common fillings follows from prior work, including here with $E=30$ after the sign reduction. The two propositions alone leave the specified ports, basings and literal word costs to check. Compare [Gilmer v6](https://arxiv.org/pdf/math/0612282v6#page=7) and [Dąbkowski and Przytycki v1, Theorem 1.6 and proof](https://arxiv.org/pdf/math/0309140v1#page=5) on Burnside groups of double branched covers.
* **Paths and padding.** See also [Eisermann, Lemma 3.12](https://msp.org/pjm/2007/231-2/pjm-v231-n2-p04-s.pdf#page=19) on lifted colorings and longitude, [the preprint, Theorem 3.1](https://arxiv.org/pdf/0707.3895v1#page=11), [Clark and Saito v1, Lemma 6.3](https://arxiv.org/pdf/1802.08899v1#page=14) for the longitude of an odd two-strand torus knot, and [Samperton v4, Proposition 10](https://arxiv.org/pdf/2201.00857v4#page=9) on preserving a fixed ribbon invariant in plat padding. The archive already has [signed frames](https://github.com/amcnamara/research-complexity/blob/9d1a19ddd6e66811604dcea96859f04cf56db2f9/branches/longitude-phase-gates.md#L9-L25) and [the color period with common tuples](https://github.com/amcnamara/research-complexity/blob/9d1a19ddd6e66811604dcea96859f04cf56db2f9/branches/high-distance-cover-transfer.md#L5-L17). This check tests the marked action on the actual surgery, with no restriction to one conjugacy class in the upper bound.
* **Priority open.** On 29 December 2026 I compared the semantic history and program index, scholarly searches for longitude colorings and Burnside congruence, external searches on twist moves and peripheral data, and primary statements above. The snapshots were arXiv release 316 with changes through 29 December, S2AG CS v2 of 10 November 2026 with citing years from 2020, and Crossref to arXiv of July 2026. I checked citation and reference records under preprint and journal identifiers for Eisermann, Gilmer and Dąbkowski–Przytycki. Semantic Scholar had $41$ citing records and $49$ references for the Eisermann preprint. OpenAlex had $36,9,40$ incoming records respectively on the journal identifiers, with overlapping preprint results. Outgoing lists and journal comparisons are incomplete, particularly for the PNAS version of Dąbkowski–Przytycki. These searches do not settle priority of the combined marked or least-period statements.
* **Decision boundary.** The pinned proof passes the assigned test. No assertion about uniqueness of the dictionary, the smallest possible example, hyperbolicity, or optimal growth in the degree is needed here. The period is universal over literal slots. An adaptive choice depending on a particular knot has different quantifiers. For a broader test, compare connected unmarked counts across all growing degrees and separate universal shifts from choices adapted to one diagram.

## Reproduction and coverage

Run from the repository root. The Lean file uses the checkout's Lean 4.19.0 toolchain and a built mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The example below uses the sibling math checkout for its compiled packages.

```sh
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/check-period
python3 -B "$d/example.py"
python3 -B "$d/words.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Frames.lean"
)
node graph/github_math.cjs "$d/review.md"
```

[The count replay](example.py) checks all $`15^3`$ triples in each of eight diagrams, directly compares the cap equations, and tests the filling relation on the ordered tour. This includes signed changes and an empty last slot. [The word replay](words.py) compares internal letters and both directed raw paths at all $25$ cuts of a deleted $24$-crossing period, for both signs and all $`24^2`$ ordered pairs in $`S_4`$. All $28{,}800$ choices passed.

In [the independent formalization](Frames.lean), `oriented` and `cancel` use `propext`. The axioms printed for `square`, `iterate`, `period` and `shift` were `propext` and `Quot.sound`. The last lemma permits arbitrary signed shifts by multiples of $2E$ on the pair of framed strands. The interpretation as preferred peripheral words, plat closure, literal cost and least-period argument are human proofs. I also ran the pinned [Python](https://github.com/amcnamara/research-complexity/blob/9d1a19ddd6e66811604dcea96859f04cf56db2f9/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/framed-period/replay.py) and [Lean](https://github.com/amcnamara/research-complexity/blob/9d1a19ddd6e66811604dcea96859f04cf56db2f9/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/framed-period/Twist.lean) replays successfully. Those runs supplement the distinct tests above.
