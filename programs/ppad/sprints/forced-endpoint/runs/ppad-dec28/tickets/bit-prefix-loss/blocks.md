# A fixed vertex prefix with an arbitrary verifier

Fix a Boolean verifier $V(x,w)$ with $n$ input bits and $h$ witness bits. The following synthetic [forced-bit](../../../../../../CONTROL.md) descriptions have locality two. All wiring is fixed for this verifier. Each bit of $x$ occupies exactly one printed position. The source edge is the same for every $x$. Its head has colour $b$, fixed in advance. The **only** other edges are disjoint pairs of that same colour, one per accepting $w$.

Take $b=1$. The root of the physical red vertex tree is constant one, yet for either phase $r$ and any string $p$ of at most $h$ bits the column at prefix $110p$ for $r=0$, or $111p$ for $r=1$, is

```math
A_p(x)=[\exists w\text{ extending }p,\ V(x,w)=1].
```

Here juxtaposition concatenates bits. In particular $11$, $110$ and $111$ all give the acceptance column. Every circuit can output both phase columns at the cost of one. Thus even a high price for $11$ would give **zero** deletion cost for either phase in the group of the two children.

## Exact layout

Use the [pair template](../bit-optional-statistic/maps.md#a-pair-for-each-fixed-point) and its printing convention at `2dd5348487fa91a2161634b92deb1e03788e7914`. In that template the gates evaluate one predetermined Boolean value and there is at most one extra pair. Here the witness slots copy themselves. A marker also keeps the base head fixed even on gates holding varying inputs. Repeated appearances of an input use its single cell.

Put the witness immediately after colour $c$, tag $t$ and phase $r$. In order, the remaining data are $g$ gate cells and one guard. Gate cells include a marker with constant rule one and $n$ cells whose rules on that marker are the two-entry tables $`(0,x_i)`$. All subsequent rules read at most two earlier cells or witness bits and implement the verifier, with acceptance in the last gate. Include a copy gate if needed. Write $y=(w,a,q)$ for the payload of witness, gate values and guard. Let $`G_x(w,a)`$ apply all the gate rules **simultaneously**. Use

```math
\begin{aligned}
F_x(w,a,q)&=(w,G_x(w,a),\neg a_g\land\neg q),\\[0pt]
S(c,t,r,y)&=(b,t,1,F_x(y)),\\[0pt]
P(c,t,r,y)&=(bt,t,0,ty).
\end{aligned}
```

Here $ty$ masks each bit of $y$ by the input tag. Both maps use only old coordinates. The updates of $P$ can use the same tag many times. There is no bound on fan-out.

The width is $m=h+g+4$. For fixed $`K\ge2`$ print $`1^m0`$, then all rows of $S$ and $P$ in physical order. Each row gives its arity in $`a_0=\lceil\log_2(K+1)\rceil`$ bits, $K$ one-based names of $`d=\lceil\log_2(m+1)\rceil`$ bits each and $`2^K`$ entries, with lexicographic addressing and zero trailing padding in both fields. The entire price parameter is

```math
N=m+1+2m(a_0+Kd+2^K)=\Theta_K(m\log(m+1)).
```

Constants, padding and names all count. This is a literal subcube at $b=1$ as $x$ varies freely. Restricting to a promise on $x$ takes the corresponding subset of that subcube. No computation of acceptance is involved in printing. In a polynomially uniform verifier family these rows are polynomial-time printable. In particular $n\le N$ and $N$ is polynomial in $n$ for polynomial-size verifiers with polynomial witness length.

## All mutual edges

At a tail $u$ the identity $P(S(u))=u$ forces phase zero and colour $bt$. At tag zero it also forces $y=0$, giving exactly the edge from $`s=0^m`$ to $`(b,0,1,F_x(0))`$. Its head is independent of $x$ since the *old* marker is zero. We have $P(s)=s$, and the phase change makes the edge nontrivial.

At tag one, $F_x(y)=y$. Fix the witness. Induction on the gate order forces exactly its true trace $`a=a(x,w)`$, including marker one and the actual inputs. The guard equation has just the solution $q=0$ if accepted and none otherwise. With $`Y_x(w)=(w,a(x,w),0)`$ the extra edges are exactly

```math
(b,1,0,Y_x(w))\longrightarrow(b,1,1,Y_x(w))
\qquad\text{for } V(x,w)=1.
```

Every head has phase one and a listed tail. Every tail has phase zero. Hence no edge shares a vertex with another and the rest are isolates. The non-distinguished endpoints number one plus twice the accepting witness count. They all have colour $b$. This proves the prefix formula and also accounts for the blue case, where every red column is zero. Varying $b$ gives both sides with a zero-gate root, since $b$ is printed. For the projection assertion fix it to one.

**Joint prices.** Use exact deterministic AND, OR and NOT gates of fan-in at most two, one unit each, and free inputs, constants, wires and fan-out. On any fixed set of $x$ rows, the joint price of any list of columns $`A_p`$ on $x$ equals that of the corresponding phase prefixes on its red image. Substitute input bits and constants for the printout in one direction, and take the input cells directly from the printout in the other. Both substitutions preserve the entire DAG and allow arbitrary completions outside the rows. The equality applies afresh to every sublist, including after any one deletion. For a **larger** domain containing the image this reasoning only gives individual inequalities for the two optima. Subtracting those inequalities would be invalid.

## Checks and limits

[Witness.lean](Witness.lean) derives the unique gate trace from dependence on earlier gates, the guard equivalence, all mutual edges, source identities and the two phase tests for any predicate on the witness. Take the predicate to be a physical prefix. It abstracts the zero payload and the array of gate rules. Locality, the marker, encoding and circuit substitutions are checked by the argument above. On Lean 4.19.0 the axiom reports use `propext` for `source`, also `Quot.sound` for `uniqueTrace`, and both plus `Classical.choice` for `fixed`, `edges` and `phaseBlock`.

[blocks.py](blocks.py) prints and parses two-bit input cubes with two witness bits. The relation requires the first witness bit to equal the first input and uses all sixteen tables for the other pair of bits. It compares all mutual pairs with the predicted list. It also flips only the extra head colour in a control, producing mixed instances precisely when there is an extra pair. For another control a last bit selects an extra copy paired by colour flips in both maps. This adds $`2^{m-1}`$ two-cycles to an original width $m$. A padded table can read its old names, its own slot and the selector, so locality at most four suffices. These cycles leave the tests unchanged. The replay checks the actual varying printed positions, including repeats from cycle padding.

```sh
T="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-prefix-loss"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/Witness.lean")
python3 -B -Werror "$T/blocks.py"
node graph/github_math.cjs "$T/blocks.md"
```

The finite check covers 264 descriptions, 1,114,112 vertex visits, 96 mixed descriptions and 2,352 promised phase-prefix tests. Witness counts zero, one and two occur on 64, 136 and 64 rows respectively. It does not estimate minimum circuit size.

The [opposite-colour construction](../bit-model/mixed.md) at the same revision uses satisfying assignments to produce *mixed* rows. The [Boolean-question example](../bit-selection/observations.md) uses concealed sets of valid replies. Here acceptance lies inside a prescribed block on fully promised rows, with access to all printed bits. The use of fixed points to enforce local checks has an earlier precedent in [Liao, Sotiraki and Zampetakis, v1, Theorem 3.11 and Lemma 3.12](https://arxiv.org/pdf/2612.13413v1#page=11) for exact search. No priority or independent review is claimed.
