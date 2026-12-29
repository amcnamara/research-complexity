# Independent review of the eleven-quarters gate bound

I reviewed [the price argument](https://github.com/amcnamara/research-complexity/blob/7fe83ce03f6b447a8bce4c8ccb583846b592e4ac/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution/price.md) and [its printed tests](https://github.com/amcnamara/research-complexity/blob/7fe83ce03f6b447a8bce4c8ccb583846b592e4ac/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution/switched.md) in `bit-gate-attribution` at `7fe83ce03f6b447a8bce4c8ccb583846b592e4ac`. This is a statement check under `circuit`. The verdict covers these claims only.

| Required first bit | Every integer $`m\ge 64`$ | All growing widths |
| --- | --- | --- |
| Unique nonzero endpoint | Confirmed, $`G\ge 11n/2-4r-2`$ | Confirmed, $`G\ge (11/4-o(1))N`$ |
| Common to all nonzero endpoints | Confirmed, same finite bound | Confirmed, same asymptotic bound |

**No additional mathematical premise is needed.** The parent explicitly imports a three-gate elimination step. I give the argument for these tests below. The proof includes hand arguments about arbitrary circuits. Formal and finite checks have narrower coverage.

The inputs are the two full ordered locality-two prints on $m$ bits, with arity, two one-based names and four table bits per row, unused fields zero. Put $`\ell=\lceil\log_2(m+1)\rceil`$, $`r=\max(1,\ell-\lceil\log_2\ell\rceil-4)`$, $`D=2^r`$, $`n=2r(m-24-8D)`$ and $`N=2m(6+2\ell)`$. A single deterministic nonuniform DAG sees all $N$ bits. Every physical binary gate costs one, every table is available, and constants, signs, wires and fan-out are free. Only the specified answer on the respective promise is required.

**Independence.** I previously reviewed the five-halves bound on these prints, including the earlier simultaneous restrictions, parity substitution and first-meeting arguments. My recorded freeze discloses that exposure and the related reviews in this session. Before opening this parent I chose to attack double charges under reoptimization or reconvergence, low fan-out, common stops, row overlaps, off-promise dependence, detached edges and width jumps. I used an explicit changed-signal argument in an ancestor cone and checked both ends of every local step from arbitrary tails.

## Same data positions in every test

Let $`B=D\lceil25/D\rceil`$. For $`r=1`$ the eight blocks end at coordinate $41$. Otherwise $`8D\le 2^\ell/(2\ell)\le m/\ell`$ and $`B\le24+D`$, so $`B+8D-1\le23+9m/(8\ell)\le m`$. Both cases leave at least three rows outside the first $24$ and the eight blocks. At $`m=64`$ there are $24$ such rows, $`n=48`$ and the claimed price is $258$.

The low $r$ bits of each data name select one coordinate in an aligned block. Its high bits select the block and stay fixed within a test. The two fields in each of the $`m-24-8D`$ data rows give $n$ independent pins in each map. Number the blocks from zero through seven. The extreme blocks are zero, so OR with the appropriate extreme permits use of either single field with its mate still free. OR of both extremes ignores the row. AND combines two active fields in increasing block order. The two label ranges in each row are disjoint, ordered and entirely legal. In auxiliary rows sort the distinct inputs, transpose the table when needed and pad unused positions with zero.

For two distinct pins of either map use any successor pin in a different row from both as switch $K$. A static test uses $`K=0`$ and a spare third row. Within one selected name, even two tested digits give just a unary function of $K$ at each offset, namely the conjunction of the signed bits shifted by $K$. A row records the conjunction $`A_d`$ on its successor side and $`B_d`$ on its predecessor side. An empty side uses one active field with constant-one contribution. Two selected rows use at most one block per side each. One selected row uses at most two blocks per side. This covers the same row across maps, two names in a row, and two bits in one name.

### Check all reciprocal edges

For a tail and head use unprimed and primed letters. Eliminating the head clock from the [clock rows](https://github.com/amcnamara/research-complexity/blob/7fe83ce03f6b447a8bce4c8ccb583846b592e4ac/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution/switched.md#clock-and-the-switch) gives $`t_5=0`$ and $`t_j=t_j t_{j-1}`$ for $`2\le j\le4`$. Thus each edge advances a prefix of $p$ ones to one of $`p+1`$ ones, $`0\le p\le4`$. The colour is zero at the tail and $`t_4`$ at the head.

Block one exposes the selected switch digit from time one. For its data row $E$, the two observation blocks give $`E'=t_1 K`$ and $`E=t_2 E`$. Each early literal $L$ gives $`u=t_2\neg u\, L(E)\neg L(E')`$. For both literals to be consistent requires $`E=t_2E'`$ and both auxiliary $u$ values zero. At vertex time $p$, $`E=[p\ge2]K`$, block two holds $`[p\ge3]K`$, and each early tuple $`(a,v,g,u)`$ is $`([p\ge3],[p\ge2],[p\ge3]L(K),0)`$.

For any programmed offset contribution $`L_z`$, the successor blocks three and four hold $`[p\ge3]L_z(K)`$. Predecessor blocks five and six hold $`[p=5]L_z(K)`$. The masks expose $E$ only once it holds $K$. Each selected row thus requires $`d'=t_3 A_d`$ and $`d=t_4 B_d`$. Substitution in its [late guards](https://github.com/amcnamara/research-complexity/blob/7fe83ce03f6b447a8bce4c8ccb583846b592e4ac/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution/switched.md#the-two-requirements-on-the-final-edge) gives

```math
h=t_4\neg h\,\neg d', \qquad v=t_4\neg v\,\neg d .
```

Before the fifth step both variables vanish. On the fifth step consistency requires both data values one, and again both variables vanish. The entire late tuple $`(h,w,u,g,v)`$ at a vertex is $`([p=5],[p=5],[p\ge4],0,0)`$. In particular the fourth head has $`d=A_d`$ and $`u=1`$. Every admissible fifth tail agrees with it, including when both maps use the same row. All remaining data rows read the two zero blocks. Unused auxiliary coordinates are zero. The $24$ reserved coordinates suffice for colour, five clocks, two early tuples and two late tuples.

These values force both endpoints at every admissible step and satisfy every row there. The first tail is zero, $`P(0)=0`$ directly, and the first head witnesses $`S(0)\ne0`$ and $`P(S(0))=0`$. All reciprocal edges therefore form one path. There are no extra components with edges or loops. Its unique nonzero degree-one vertex has first bit one just when every selected contribution passes. Thus all projections, static signed conjunctions and the tests

```math
(x_i\oplus \alpha\oplus K)(x_j\oplus \beta\oplus K)
```

hold on **the whole cube** of the same $2n$ positions, by fixing only controls. The projection uses just one requested digit. This is why values assigned on other prints cannot affect the proof.

## Rechecking the imported elimination

I use just the first stage of [the referenced earlier argument](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/size.md#eliminate-successor-data-at-three-gates-where-possible). Here is a derivation for the union of the two maps.

For a remaining set $R$ minimize gate count subject only to all tests using data in $R$, keeping the original control pins. The initial minimum is at most $G$. Replacing a deleted bit $x$ by any acyclic function of other inputs preserves every test omitting $x$, even if the replacement reads controls. This follows pointwise on each whole cube. If a deletion saves three gates, the next minimum is at most the current minimum minus three. These inequalities telescope. No identity between their gates or their internal signs is needed.

Remove unused gates, constant and unary operations and gates taking two copies of a signal up to sign. Of the remaining binary tables, a unique exceptional cell gives AND type up to signs. Two opposite one-cells give XOR type up to signs. A constant input removes the gate at no further charge. With at least two data bits, projections force every bit to occur and prevent a constant output after any allowed deletion.

1. If $x$ has at least three direct consumers, fixing it deletes all of them. With two consumers including an AND type, force that gate constant. It has an immediate successor distinct from both consumers. It cannot be the output by the surviving projection. If it fed only the other direct consumer, replace their composition by one binary gate of $x$ and the other operand, contradicting minimality.
2. Suppose the one or two direct uses are all XOR type. In topological order take the first reachable **gate** which branches, is AND type or is the output. Before it, the paths are unbranched XOR chains. A first join at XOR, including at the event, would exhaust both direct uses and cancel $x$ at the join. Indeed until that join the two signals are $x$ XOR values independent of $x$, with signs included. This also covers a direct wire joining its sibling chain. The projection of $x$ rules this out.
3. Follow one chain through the event if XOR, up to its incoming wire if AND. Its $`q\ge1`$ XOR gates have side wires unreachable from $x$ by the no-join argument. Substitute their signed parity, optionally complemented, for $x$. This costs at most $`q-1`$ new gates, including reuse at the other direct gate, and creates no cycle. It fixes the chain end to either chosen bit and deletes the $q$ gates. An XOR output alone is impossible. A branching XOR loses at least two additional consumers. At an AND event choose the forcing value, deleting that gate and a successor. Even a first join at AND is covered since the other arm need not be constant. A forced output would violate a surviving projection. Thus the net saving is at least three in each reduction.

Stop at $`s\le1`$ survivors or when each survivor feeds just one AND-type gate. The former already gives $`G\ge3(2n-1)`$, sufficient for the claim. In the latter case the entry gates are distinct since forcing one input of a shared gate would erase the other projection. Choose wire signs so $`E_i=z_i H_i`$, where $`z_i`$ is the signed input bit. Each polarity induced on a tested pin or the switch is absorbed by the freely chosen literal signs. There is no need to restrict entry fan-out.

## Counting gates that can reach the output

Assume $`s\ge2`$, including $a$ successor pins. Cut incoming entry wires and take $F$ to be all paths from entries to the output in this graph. Killing every other entry by its zero input still leaves each chosen projection, so every entry occurs and the output cannot itself be an entry. For the $h$ nonentry gates of $F$ let $u$ count slots supplied from outside. Such signals come from controls alone, since the only original uses of the remaining data are at entries. Write $d$ for the sum of outdegree minus one in $F$ over nonoutput vertices. Let $b$ count the other cut-graph gates reachable from entries but unable to reach the output. They are physically disjoint from $F$. Counting slots gives

```math
2h=s+h-1+d+u,\qquad
G\ge 3(2n-s)+s+h+b=6n-s-1+d+u+b .
```

Use one topological order **before** cutting. Stop at each split in $F$ and at the output. For each weak component of the $b$ omitted gates, mark as stops all its distinct supplying vertices in $F$ except the last. A component with $q$ gates has at least $`q-1`$ internal wires and hence at most $`q+1`$ such suppliers. This bounds the number $t$ of extra stops by $b$, even if two components mark the same vertex.

Trace back from each stop to entries, outside slots or earlier stops. Replace each incoming edge from an earlier stop by its own leaf. These are trees since every interior vertex has just one outgoing edge in $F$. The trees have disjoint physical sites and fresh port labels. An entry which is a stop forms its own singleton tree. Charge each counted entry to the region at its first stop.

With a successor survivor, choose $k$ whose **first stop** is latest among successors and exclude its row from counted leaves, at most $4r$ bits across both maps. In every comparison switch $`z_k`$ between zero and one with controls unchanged. Without a successor use static settings and exclude nothing. In either case compare peaks at $11$ and $00$ on every pair of counted leaves within a tree, killing all other data except the switch.

## Stress test at the first meeting

Write $i$ before $j$ in the original order and call their first meeting $C$. Every path in $F$ from either entry to the output passes through $C$. Neither arm has a stop strictly before $C$. Treat entries as sources with their actual values.

**Why the switch is available as an independent source.** When $k$ is present, start with the $11$ test at $`z_k=0`$. By the order of the sole uses, $`E_i=z_i`$ and $`E_j=z_j H_j(z_i)`$ with $`H_j(1)=1`$, since the output needs both bits. Every signal in $F$ is constant, unary in one of these entries on its private arm, or unary in $C$ after the meeting. In particular $C$ distinguishes $00$ and $11$, as do both entries.

The operand $`H_k`$ cannot depend on $`z_k`$. If supplied by a component of omitted gates, any supplier on either private arm must be its last supplier. All earlier ones then precede $C$ and are off both arms, hence constant. Without such a supplier the only varying inputs factor through $C$. Direct supply from $F$ or controls is simpler. Thus $`H_k`$ is constant or factors through a single bit distinguishing the diagonal. It must be one at **both** diagonal points, since at either a switch toggle changes the required answer and can act only through $`E_k`$. This forces $`H_k=1`$ on the square. Consequently $`E_k=z_k`$ throughout, without having presumed this in the argument at zero. The marks matter here. An uncharged operand $`[z_i=z_j]`$ could otherwise let $`(z_i z_j)\oplus (z_k[z_i=z_j])`$ pass the switch test.

**The two arms.** In each context $`E_i=z_i`$ by dependence and order. The inputs of $C$ have form $`A(z_i),B(z_jH_j(z_i))`$, since no split or earlier meeting permits a side input to use either entry in $F$. Here $A,B$ can depend on context. The output is a nonconstant unary function of $C$. The map $B$ must be nonconstant in both contexts and $A$ in the $00$ context by setting $`z_j=0`$.

If $A$ is nonconstant in both, write $`p,q`$ for the zero values of $A,B$ in the first context and $`p',q'`$ for those in the second. The fixed gate table satisfies

```math
\begin{aligned}
 C(p,q)&=C(\neg p,q)\ne C(\neg p,\neg q),\\[0pt]
 C(p',q')&\ne C(\neg p',q'), \qquad C(p',q')\ne C(p',\neg q').
\end{aligned}
```

Comparing the two columns forces $`q'\ne q`$. The other column has unequal entries and only row $`\neg p`$ changes between columns, so $`p'=\neg p`$. Both arms change as unary maps. If instead $A$ collapses in the first context, the later entry alone must distinguish $11$ from the other three cells and vanishes at $`z_j=0`$. Thus $`H_j=z_i`$ there. In the second context $`H_j(0)=1`$ by dependence at $00$. Only the earlier arm is guaranteed to change as a map in this case.

## From changed signals to a count without reuse

Call vertices reachable in $F$ from $`E_k`$ live, including the start. In the static case begin instead at receiving gates of the $u$ outside slots. In region trees count one live port per edge entering from a live stop. Also count the single switch start in its own tree, or the outside slots in the static case. Call subtrees with a live port live and the rest dead. For a tested pair, side inputs unrelated to either private entry can change only through such ports, since the other entries are killed. A change in the operand of $`E_j`$ alone does not change the unary map $B$.

A dead subtree has at most one counted leaf, since even a collapsed earlier arm needs a side change before $C$. In a live subtree I claim the leaf count is at most the live ports plus the number of eligible last producers in the subtree. In the static case all omitted components are eligible. In the switched case require a live supplier **other than** the last. Count each last producer only once, even for several eligible components.

Induct on the tree. The singleton case, two live children and a child without counted leaves satisfy the bound immediately. The difficult merger has a live child with data opposite a dead child with one counted leaf $j$. Compare that leaf with **each** counted $i$ in the live child. The dead arm cannot change as a map. Thus $j$ is always later and each earlier arm collapses in the first context. This imposes $`H_j=z_i`$ in each such test even though their controls may differ.

1. **One physical supplier.** Take the cut ancestors of the wire delivering $`H_j`$ and include a fresh terminal for that wire. Intersect $F$ with this cone. The boundary of interest is either the singleton direct supplier from $F$, or the full set of suppliers from $F$ to the fixed omitted component producing the operand. A pure control operand cannot carry $`z_i`$. With $`z_k=0`$ when present, fix $`z_j=0`$ and toggle $`z_i`$. The terminal changes. Following changed predecessors backward must reach $`E_i`$, the only changed source. A kept path from $`E_i`$ in the cone cannot leave its private arm since $C$ lies downstream of $`H_j`$. A path leaving $F$ cannot reenter before the terminal, else its intervening gates would be in $F$. Its exit therefore uses the indicated boundary. All but the last supplier are stops and the arm contains none. Hence the **same** last producer $V$ lies on and changes on every tested arm. This is the setting of `Cone.common` in [Producer.lean](Producer.lean). A supplier outside the cone can stay in the boundary set with no cone edges.
2. **A separate port.** In the first context $V$ sees both Boolean values but the input to $C$ on this arm is constant. In the second context that input varies. With unchanged side signals the suffix from $V$ to that input would compute the same unary function on both values, which is impossible. By [the suffix check](Chains.lean) there is a side change strictly after $V$ and before $C$. Its port is outside the subtree at $V$, which contains every counted leaf of the live child. If that subtree is live, use induction there and allocate the extra port to $j$.
3. **When the subtree at the supplier is dead.** It has exactly one counted leaf $i$. At $`z_i=z_j=0`$ the value at $V$ is unchanged between contexts, yet $`H_j`$ changes. A direct feed is impossible. In the switched case the controls are identical and the only changed entry is $`E_k`$. Following changed inputs to the terminal now requires another supplier in $F$, necessarily live and marked. This is `Cone.reserve`. In the static case controls may change, which is why all components qualify there. In either case pay for the two leaves with the extra port and the eligible last producer.

The subtree argument is precisely the supply condition in [the pinned tree induction](https://github.com/amcnamara/research-complexity/blob/7fe83ce03f6b447a8bce4c8ccb583846b592e4ac/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution/Trees.lean). Taking fresh labels at incoming stop edges keeps the physical sites disjoint, including at reconvergence. Thus over live trees the total credit is at most the number $e$ of eligible components, even if their last producers repeat. In particular $`e\le b`$. In the switched case let $`t_0`$ count nonlive extra stops. Each eligible component of size $q$ can mark at most $`q-1`$ nonlive producers since one mark is live. Taking unions gives $`t_0+e\le b`$. The exceptional credit and the nonlive marks together stay within the component’s gate count.

## Final sums

Let $p$ now denote the number of splits, at most $d$. There are $`p+t+1`$ stops. For $`a=0`$, a dead stop contributes at most one leaf and each live stop contributes at most one outgoing edge plus its excess. Adding the $u$ outside slots and the eligible credits gives

```math
s\le p+t+1+d+u+e\le 2d+2b+u+1 .
```

Otherwise write $`d=d_0+d_1`$ for excess at nonlive and live stops. Every output path in $F$ from $`E_k`$ passes its first stop, so that stop is the earliest live one. Its tree has one start and no earlier live stop feeding it. Nor can it use the exceptional dead-subtree case, which would require an earlier live mark feeding the later operand. Applying the local induction there with no exception gives at most one counted leaf. Every other first stop used by a counted successor must precede it by choice of $k$. The output is live. The nonlive stops number at most $`d_0+t_0`$. The live stops together have as many outgoing edges as their number minus one plus $`d_1`$. Include the one switch start, then restore the skipped row in each estimate. This gives

```math
\begin{aligned}
 a&\le 4r+1+d_0+t_0,\\[0pt]
 s&\le 4r+p+t+1+d_1+e,\\[0pt]
 s+a&\le 8r+2+2d+2b .
\end{aligned}
```

In both cases substitution in the physical count and $`s-a\le n`$ give

```math
G\ge 6n-\tfrac12(s-a)-4r-2\ge\tfrac{11}{2}n-4r-2 .
```

To check both roundings, compute the exact deficit

```math
N-2n=4\bigl[m(\ell-r+3)+r(24+8D)\bigr].
```

Here $`\ell-r=O(\log\ell)`$ and eventually $`8D/m\le1/\ell`$, so $`2n/N\to1`$ and $`(4r+2)/N\to0`$ along every sequence $`m\to\infty`$. All tests have a unique answer and hence belong to the common-colour promise. This proves the four verdicts above. The bound is linear in this print length and supplies no separation of ordinary complexity classes.

## Evidence and limits

* [Producer.lean](Producer.lean) proves the changed-predecessor statements for ranked cones with the indicated arm and marking hypotheses. [Chains.lean](Chains.lean) checks signed parity cancellation, forcing, the net arithmetic and the required side change after a common producer. I also replayed the pinned `Guards`, `Corner`, `Trees` and `Budget` files. `Guards`, `Corner` and the two parity identities report no axioms. The other checked declarations use at most `propext`, `Classical.choice` and `Quot.sound`. The physical wiring, construction of the regions and cones, admissibility and cost of rewiring, and unbounded print assembly are hand arguments.
* [profiles.py](profiles.py) checks all $64$ clock tails, $`20{,}480`$ early and $`327{,}680`$ late local tail cases. It compares complete reciprocal pairs with the vertex formulas, including cases where the fifth step must be absent. Fixed offset values suffice because a nonzero mask exposes only $K$. The check also covers $`28{,}569`$ widths. These local tests complement the pinned `switches.py` checks of $`10{,}752`$ and $`92{,}160`$ printed path cases at two small block sizes and $753$ widths. The latter path cases use three data rows at widths $43$ and $59$. The pinned `corners.py` reproduced $32$ noncollapsed and $64$ collapsed cases, $12$ single-signal checks and $`306{,}171`$ price checks.
* [Paul, Theorem 3, Cases I–IV, pp. 434–437](https://sites.math.rutgers.edu/~zeilberg/EM11/WJpaul.pdf#page=8) and [Blum, Theorem 3.1 and Lemmas 3.3, 3.4, 3.7, pp. 340–344](https://sites.math.rutgers.edu/~zeilberg/akherim/blum83.pdf#page=4) are the primary comparisons for elimination and free paths. Their addressed functions have their own hypotheses. Here the extra cost over the earlier five-halves argument comes from switching both signs on either map and charging the losses from omitted components. I used the scoped program index, cumulative and DOI search for gate elimination and switched conjunctions, and bidirectional academic lookups. S2AG CS v2 of 10 November 2026 covers citing years from 2020 and abstracts from 2018, with arXiv 316 updated through 25 December and Crossref-to-arXiv from July 2026. The [Paul conference record](https://doi.org/10.1145/800116.803750) and [Blum](https://doi.org/10.1016/0304-3975%2883%2990029-4) yielded $15$ and $13$ incoming S2AG records and no outgoing records. The [Paul journal DOI](https://doi.org/10.1137/0206030) did not resolve there. The local graph and DOI vectors showed staleness warnings. I have no priority verdict, including on the unresolved hypotheses of the Saarland report A 81/05 discussed in [the parent's source notes](https://github.com/amcnamara/research-complexity/blob/7fe83ce03f6b447a8bce4c8ccb583846b592e4ac/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution/sources.md).

### Replay

Run from the repository root with the pinned Lean toolchain and built sibling mathlib.

```sh
set -eo pipefail
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-eleven-quarters
parent=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution
pin=7fe83ce03f6b447a8bce4c8ccb583846b592e4ac
pkgs=$HOME/Workspace/math/.lake/packages
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
check_lean_file() {
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$@"
}
unset PYTHONOPTIMIZE
for part in Guards Corner Budget Trees; do
  git show "$pin:$parent/$part.lean" | check_lean_file --stdin
done
for part in switches corners; do
  git show "$pin:$parent/$part.py" | python3 -B -Werror -
done
check_lean_file "$here/Producer.lean"
check_lean_file "$here/Chains.lean"
python3 -B -Werror "$here/profiles.py"
```
