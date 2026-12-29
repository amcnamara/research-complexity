# Physical gates for the ordered endpoint print

**Confirmed for the assigned statement.** I checked [the ordered-name bound](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/stronger.md#L1-L22) of `bit-observable` at `19540bf22b62739b79a662feea7b8b984505c299` under obligation `circuit`. For each fixed integer $`K\ge1`$ there is an unbounded sequence of widths on which every exact circuit has the following lower bounds. The two bases use the same widths.

| Binary basis | Lower bound on physical gates |
| --- | --- |
| All two-input Boolean functions | $`(2-1/K-o(1))N`$ |
| AND and OR | $`(3-2/K-o(1))N`$ |

Constants, negations and fan-out are free. Only the promised paths from zero with one or two edges, no other edges, and the stated source conditions are used. The output is coordinate zero of the last vertex. Every other string can be assigned arbitrarily.

I previously checked the model, agreement, locality-two and shared-pool parity statements. I knew the sprint context and the gate-elimination method. Before inspecting this proof I froze a test of single-bit edits, address collisions, extra edges, and gate charges under sharing, especially at $K=1$ and $K=2$. The result record gives the full disclosure and pin.

## Which input bits must be present?

Let $`m=2^w`$ and $`a_K=\lceil\log_2(K+1)\rceil`$. Count the entire specified header, the two arrays of ordered records with fixed-width arity and names, and all truth table and padding bits. There are $W$ name bits among $N$ printed bits, where

```math
W=2mKw,\qquad N=2w+1+2m(a_K+Kw+2^K).
```

Consider one physical bit in a particular name slot of either map. For $`w\ge3`$ and $`m\ge K+4`$, the pairs of addresses differing just there form a matching of size $`m/2`$. Avoid coordinate zero and the edited row, losing at most two pairs. Pick $`K-1`$ more distinct addresses avoiding those two coordinates and both addresses of the chosen pair. In the edited record of arity $K$, use the selected input AND the negations of all these dummy inputs. Call it $`T_a`$ for selected address $a$. The truth table, including its slot order, stays fixed. All other records use constants or at most one name. Unspecified outputs below are zero.

In [both edits](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/stronger.md#L24-L34), $P$ takes values only in $`\{0,e_i\}`$ for a unit vector $`e_i`$. These are the **only possible tails**, regardless of how many other proposals coincide. In each pair $`S(0)=e_i`$ and $`P(0)=P(e_i)=0`$.

* Change predecessor row $i$ between addresses $`j,j'`$. Set $`P_i=T_a`$ and $`S_j(x)=x_i`$. For $`i\ne0`$ set $`S_i=1`$ and $`S_0(x)=x_i`$. For $i=0$ set $`S_0(x)=\neg x_0`$. Thus $`S(e_i)`$ has support $`\{0,i,j\}`$ in the first case and $`\{j\}`$ in the second. It differs from zero and has colour opposite to $`e_i`$. Its dummy inputs vanish. It maps back to $`e_i`$ exactly for $a=j$.
* Change successor row $j$ between addresses $`i,i'`$. Set $`S_j=T_a`$, $`S_i=1`$, $`P_i(y)=y_j`$, and $`S_0(x)=x_i`$ only if $`j\ne0`$. At $`e_i`$ the selected test passes exactly for $a=i$. In that case $`S(e_i)`$ has colour one, even for $j=0$, while $`e_i`$ has colour zero. For $`a=i'`$ the proposed second edge is absent, so its proposed head needs no colour constraint.

Thus every pair consists of valid prints differing in one input bit with opposite required answers. Every one of the $W$ positions must occur in the output cone, even though the witnesses differ from bit to bit. With $g$ binary gates, connectivity gives $`2g\ge W+g-1`$. This alone proves both claims for $K=1$.

## Why the fixed positions add to the restricted cost

I checked [the additive charge](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/stronger.md#L36-L53) by decomposing the trimmed circuit. Absorb unary gates into signed wires. In a restriction with nonconstant output and $n$ free name bits, mark fixed inputs and, recursively, gates with both parents marked. The root is unmarked. Ignore orientation within the marked subgraph. In a connected component with $f$ input vertices and $t$ gates, connectivity gives $`f+t-1\le2t`$, counting parent positions even for repeated connections. Thus $`f\le t+1`$.

Each component has an edge to an unmarked gate on a path to the root. Two distinct components cannot use the same exit gate, since then both its parents would be marked. The $t$ gates in a component disappear, and its chosen exit disappears because at most one parent remains variable. Every unary Boolean function is free in both bases. Summing over components accounts for at least $`W-n`$ disappearing gates. If $`C(F)`$ is the minimum binary cost of the restricted function in the chosen basis, the original cost satisfies

```math
g\ge W-n+C(F).
```

This argument tolerates unused values, repeated fan-out and later reconvergence. A fixed position pays only once.

## The free positions really form a cube

For $`K\ge2`$ put $`h=K-1`$, $`q=2^r`$, $`w=r+1+\lfloor\log_2(r+1)\rfloor`$. Take $r$ large enough that $`r\ge4`$ and $`(h+1)q\le m`$. Reserve coordinates zero and one for colour and tag. Use the $h$ data intervals $`[bq,(b+1)q)`$ for $`1\le b\le h`$, and all remaining $`p=m-2-hq`$ coordinates as flags. Put the same fixed table $d$ of length $q$ in each data block, giving the vector $D$.

For each flag on each side take one ordered name per interval followed by its own flag name. The disjoint intervals and the flag position guarantee distinct names within each record. The high bits are fixed. All $r$ low bits vary independently, without any table change. Even coincident reads in different records have different **printed** variables. This gives $`k=2hp`$ blocks and $`n=kr`$ free bits. Let $`A_j(z)`$ and $`B_j(z)`$ be the conjunctions of the selected data bits on the two sides. The [restricted maps](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/stronger.md#L55-L76) are

```math
\begin{aligned}
S(c,t,z,u)&=(t,\neg t,D,(A_j(z)\land\neg u_j)_j),\\[0pt]
P(c,t,z,u)&=(0,c,cD,(B_j(z)\land u_j)_j).
\end{aligned}
```

The nonflag rows need at most one name. Since $`h\ge1`$, $`A_j(0)=0`$. The source maps to $`M=(0,1,D,0)`$ and both zero and $M$ have predecessor proposal zero.

I enumerated possible **heads** algebraically. For a vertex $`y=(c,t,z,u)`$ to receive an edge we need exactly $`S(P(y))=y`$. This forces $`t=\neg c`$, $`z=D`$, and

```math
u_j=A_j(cD)\land\neg(B_j(D)\land u_j).
```

At colour zero only $M$ qualifies. At colour one each equation forces $`u_j=A_j(D)`$ unless both selected conjunctions are one, in which case it has no solution. Therefore the only possible second head is $`(1,0,D,A(D))`$. It has predecessor $M$ precisely when all the equations are consistent. The three possible path vertices are distinguished by their first two coordinates. No other edge, including a self-loop, is possible. The answer on the full free cube is

```math
F=\bigwedge_{j=1}^{p}\bigl(\neg A_j(D)\lor\neg B_j(D)\bigr).
```

## Charges after restriction

Expand $F$ as a binary AND/OR tree with $k$ disjoint leaves, each a complemented lookup of $d$ on $r$ printed bits. A circuit computing it can have any topology. In both inductions allow unequal live block lengths $`l_i`$. Every leaf can take either value, so any off-path subtree can be set to its parent's neutral value independently. Throughout, trim the circuit and bypass constants, repeated parents and unary functions. The first remaining gate $G$ takes distinct raw variables $x,y$ up to polarity.

**All binary gates.** Take $d$ to indicate that the index has weight divisible by three. Allow any residue and polarity per leaf. Keep live lengths at least four and use potential $`2\sum_i(l_i-3)`$. I checked [the residual argument](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/wiring.md#L61-L71) using just the three assignments $`00,01,11`$ to $`(x,y)`$.

* In the same block these shift the residue by zero, one and two. The remaining bits can realize weights zero, one and two. The three sections are distinct for either polarity.
* In different blocks expose the least common ancestor by neutralizing all other branches. Each leaf has two distinct nonconstant sections. At AND the true sets are nonempty rectangles, and at OR the false sets are nonempty rectangles. Projection recovers both factors, so all four settings are distinguishable.

If $G$ were the only user of both inputs, two of the three assignments would agree at $G$ and then everywhere downstream for each setting of the other inputs. This contradicts distinctness, even for an affine gate. Fix a multiply used input to zero, losing two distinct gates. A block shortened to three has zero potential. Fix its remaining bits to give the neutral value and splice it out, or stop at zero potential if it was the last block. These steps give $`C(F)\ge2n-6k`$ by induction.

**AND and OR.** Take $d$ to be parity. Allow either polarity, and use potential $`3\sum_i(l_i-1)+k-1`$. A sole singleton costs zero. For a singleton with a parent, set the literal to the neutral value and splice in its sibling. Its variable was essential and at least one gate disappears, paying the unit drop in potential.

Otherwise fixing either of $x,y$ to either value leaves the other essential. This follows within one parity block by toggling the other variable. Across blocks the fixed variable's block still has a free bit, so its value can be set to neutral at the joining operation. Since either input can force $G$ constant, each input must have another user. Also $G$ cannot be the output up to sign.

Here is a direct alternative to [the minimality step](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/wiring.md#L54-L59). Choose **any** child $U$ of $G$. It has room for at most one of the two raw inputs in addition to $G$. Choose an input it misses and fix that input to force $G$. Then $G$, $U$ and another user of the chosen input are three distinct physical gates that simplify away. The affected block shortens by one with a possible polarity change. The potential drops by three. This proves $`C(F)\ge3n-2k-1`$.

## Rates and scope

Adding the fixed-position charge gives $`g\ge W+n-6k`$ over the full basis and $`g\ge W+2n-2k-1`$ over AND/OR. For fixed $K$ the non-name cost is $`O_K(m+w)`$, so $`W/N\to1`$. Along the displayed widths, $`q/m=2^{-1-\lfloor\log_2(r+1)\rfloor}\to0`$, $`p/m\to1`$, and $`r/w\to1`$. Hence

```math
\frac{k}{N}\to0,\qquad
\frac{n}{N}=\frac{W}{N}\frac{K-1}{K}\frac{p}{m}\frac{r}{w}\to1-\frac1K .
```

The two choices of $d$ need no common settings of the hardwired bits. Every correct circuit must work throughout each subcube. The result is linear and tied to ordered zero-based names. A superpolynomial bound for one fixed locality remains open. These restrictions have linear upper bounds by a parity chain or a three-state residue computation per block followed by the tree.

## Coverage and replay

* [prints.py](prints.py) flips actual name bits and parses the resulting words, checking arity, distinctness and padding. It evaluates $`S(P(y))`$ in parallel for every $y$, recovers the full edge set, and checks the path and its last bit. All 480 pairs at $w=3$ and 1,280 at $w=4$ passed for localities one through four. It also checked all 6,144 subcube words across $`(w,K,r)=(3,2,1),(3,2,2),(3,3,1)`$ including every table, and 464 selected words at width four. The wider tests are samples of the name choices.
* [Names.lean](Names.lean) checks both single-slot constructions under the address and dummy-mask conditions, including the source and all possible edges. [Heads.lean](Heads.lean) checks the subcube edge classification for arbitrary data and flag types when the successor tests vanish on zero. [Sections.lean](Sections.lean) checks the three-section tests under the stated projections, propagation through ranked circuits, unary simplification, controlling values and the local distinct-gate arguments. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` across these checks. The encoding, realization of masks and projections, whole-circuit inductions and limits are hand arguments.
* I replayed the [pinned count](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/GateCount.lean), [two-name graph](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/Wiring.lean), [wiring checks](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/wiring.py) and the `sensitivity` and `wider` tests in [the pinned print checks](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/sensitivity.py). The [pinned comparison](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/wiring.md#L75-L77) credits Schnorr's elimination method. No external lower bound is needed here. Priority, other parent claims and later revisions were outside the review.

Run from the review directory.

```sh
python3 -B prints.py
for file in Names.lean Heads.lean Sections.lean
do
  lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true "$file"
done
```
