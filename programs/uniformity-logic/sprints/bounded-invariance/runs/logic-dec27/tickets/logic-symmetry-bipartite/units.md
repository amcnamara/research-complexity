# Two exits per detour

## The first failed premise

The [fixed-girth construction](https://github.com/amcnamara/research-complexity/blob/66019b44c9dbc976bdd75996d87e24873d4d6c94/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-girth/arms.md) uses a cap attached to one site by one edge. In a finite bipartite cubic graph no set has just one edge leaving it. If the parts of the induced graph have sizes $`s,t`$ and deficits $`u,v`$ from degree three, summing internal degrees gives $`3s-u=3t-v`$. With at most two deficits their difference must be zero. Thus two exits are possible only on opposite parts, and a single exit is impossible. [Units.lean](Units.lean) proves this from Mathlib's equality of the two degree sums.

A second issue is the parity of the joins. Keeping both horizontal directions at the same hub and joining two equal arms by an edge would already make an odd cycle for a permutation fixed point. We move **both outgoing arms to one hub and both incoming arms to the other**.

## Units and votes

Give a unit two consecutive sites $`p,r`$ joined directly. Provide a second route from $p$ to $r$ by using $m$ copies of $`K_{3,3}`$ with one edge missing, where $`m=1`$ for a short unit and $`m=2`$ for a long unit. One copy has ordered groups

```math
 z,\quad A,\quad B,\quad w,\qquad
 |A|=|B|=2 .
```

Here $`z,w`$ are single vertices. Use all edges between consecutive groups and no others. The missing edge is $zw$. Attach $p$ to the first $z$, each $w$ to the next $z$ if present, and the final $w$ to $r$. Only the sites need one further edge each. Call the interior of this second route the detour. The groups from $p$ to $r$ thus have indices zero through $`4m+1`$. At the level of groups the unit is a cycle of length $`4m+2`$. Every interior vertex has degree three.

| Unit | Group sizes from the first site to the second | Eligible group indices | Vertices | Eligible |
|---|---|---|---:|---:|
| Short | $`1,1,2,2,1,1`$ | $`0,1,4,5`$ | 8 | 4 |
| Long | $`1,1,2,2,1,1,2,2,1,1`$ | $`0,1,2,7,9`$ | 14 | 7 |

The long unit deliberately omits the single vertex at index eight while admitting both its neighbors in group seven. These sets will be read using the orientation from the hub down the arm. Swapping the ends of a bare detour is an isomorphism. No orientation is assumed to be encoded inside one unit.

## Cells with two invisible parts

Start with a nonempty set of cells with labels $`0\le j\lt q`$ and two permutations $`H,V`$. Let $`k=q+5`$, so $`k\ge6`$. Each cell has hubs $`X,Y`$ with three arms each. Each arm consists of $k$ consecutive units. Join the hub to the first site, and each second site to the next first site. The final second site is the tip. An arm of code $s$ has exactly one long unit at position $s$, numbering from one. Use the following codes.

| Hub | Internal | Horizontal | Vertical |
|---|---|---|---|
| $X$ | $1$ toward $Y$ | $2$ outgoing | $3$ outgoing |
| $Y$ | $`6+j`$ toward $X$ | $4$ incoming | $5$ incoming |

Join internal tips in the same cell. Join the tip of arm two to the tip of arm four at the image under $H$, and arm three to arm five at the image under $V$. The resulting graph is simple and cubic. Even coincident images and fixed points use separate sites. Give all $X$ hubs one color and all $Y$ hubs the other. Alternate along the sites. Each tip is $2k$ steps from its hub, so **every** joined pair of tips has opposite colors. Each detour has odd length between adjacent sites and extends the coloring. Hence bipartiteness is global, irrespective of the cycle lengths of either permutation. No colors are given to the formula.

Allow $X$ to vote and withhold $Y$. The total vertices $C$ and eligible count $M$ per cell are

```math
 C=2+6(8(k-1)+14)=48k+38,\qquad
 M=1+6(4(k-1)+7)=24k+19=C/2 .
```

## Reading distance layers

In ordinary two-variable first-order logic let a name be a unary formula. A point name is required inhabited and unique by comparing any two satisfying vertices. Starting with the first singleton $F$, take Boolean operations and neighbor sets $`N(U)(y)=\exists x\,(U(x)\land E(x,y))`$. Test equality, containment and disjointness of names. For example all members of $A$ having exactly the set $B$ as neighbors is

```math
 \forall x\forall y\,\bigl(A(x)\to(E(x,y)\leftrightarrow B(y))\bigr).
```

Each unary subformula may rebind the other name internally. All loops have finite limits depending only on the description. Expand all trials as finite disjunctions with their conditions.

From any named point grow balls by neighbors and take differences to obtain distance layers $`D_i`$. A vertex in layer $i$ **continues** for $t$ further steps if it has a path in successively higher layers through $`D_{i+t}`$. Compute this unary set backwards by intersecting each preceding layer with the neighbors of the current set. A forward neighbor belongs to the next layer.

For the intended graph temporarily ignore detours. Each connection between hubs has length $`4k+1`$ and its endpoints are distinct, so every cycle uses at least two whole connections. Thus every walk without immediate reversal of length at most $4k$ is the unique shortest path to its endpoint. A different path of no greater length would give a cycle of length at most $8k$. Restoring detours cannot shorten these distances since each joins adjacent sites.

From a center on this hub and site graph, any forward path entering a detour stays there. It could only leave via the original site or its adjacent mate, both too close for an increasing exit. When $p$ is the nearer site, distances from the center to group $i$ inside the unit are the distance to $p$ plus

```math
 \min(i,4m+2-i).
```

Indeed one can enter from either end, and all consecutive group links are complete. The same formula with reversed indices holds from the other end. In particular the maximum extra depth is $`2m+1`$, equal to three or five, attained by following the detour from $p$. From a point in the unit, distances **within** the unit are at most five, since two distinct twins are at distance two and all other distances are bounded by walking around the group cycle.

### From a site

The unique neighbor of a site failing to reach layer six by forward steps from that site is its detour neighbor. Both other directions can continue along sites and hubs. Given a preceding vertex require adjacency and inequality to the detour neighbor, then take the unique remaining neighbor as the next step. This works in either direction.

To check a unit from consecutive named sites $`p,r`$ start with the detour neighbor $z$ of $p$ and predecessor $p$. For each required copy take $`A=N(z)`$ minus the predecessor, $`B=N(A)`$ minus $z$, $`w=N(B)`$ minus $A$ and the next vertex $`N(w)`$ minus $B$. Require $w$ and the next vertex singleton. Check the exact neighbor sets at all four groups against the described pattern, including the predecessor and next vertex. Continue with predecessor $w$ and the next vertex as $z$, or require arrival at $r$ at the end. Require the last $w$ to be the detour neighbor of $r$. Require disjointness of all groups and sites. Cubicity forces $`|A|=2`$ at $z$ and $`|B|=2`$ at any member of $A$. Thus all group sizes are certified without counting quantifiers.

### From a hub

For $`1\le s\le k`$ put $`i=2s-1`$. In layer $i$ mark points that continue for six more steps and have a forward neighbor reaching layer $`i+5`$ but failing to reach $`i+6`$ by increasing steps. In the intended graph the only candidates continuing that far are the three first sites of the units at position $s$. Their forward direction along the sites reaches $`i+6`$. Their detour direction reaches $`i+5`$ exactly for a long unit. Here $`i+6\le4k`$.

Propagate each mark back to layer one through consecutive layers by neighbors. For each code require the resulting set empty or a singleton. Require the nonempty codes to match one row of the table, partitioning the three hub neighbors. This reads the role, the directions and at $Y$ the label. All these tests are deterministic from a singleton hub.

### From an eligible start

Try the start itself as $X$. Also try $`d=0,1,2`$ from the start for a unique point in $`D_d`$ continuing six more steps. In an intended unit choose $d$ equal to distance to the nearer site $p$, reversing indices here if needed. Then $`d\le m`$ by the voting table and the other site has distance $`d+1`$, since the alternative detour length $`4m+1-d`$ is strictly greater. The only route of length $`d+1`$ to that other site goes through $p$ for its final step.

The site $p$ can continue along six outside steps. To see shortestness, a route leaving the unit by the other site must already spend $`d+1`$ steps and that site is seven core steps from the chosen endpoint by the core girth. Any other vertex at distance $d$ is still inside the unit. It cannot reach the nearer exit in increasing layers, or the farther exit at layer $`d+1`$ by the preceding strict inequality. The diameter bound precludes continuing six steps inside. This establishes uniqueness. The restriction on votes matters. From either middle group of a short unit both directions can reach a site and continue, producing two candidates in layer two.

From the recovered site take fresh layers. Use the first layer from one through $2k$ containing a point with a forward neighbor and whose **every** forward neighbor continues for five more steps. Require uniqueness there. That site's own hub has distance at most $2k$, while the opposite hub along this connection is farther. Every intervening site has its detour neighbor forward with fewer than five further steps. Detour vertices cannot pass either. At the hub both forward directions work because $`2k+6\le4k`$. This recovers the hub, even when the two permutations both fix the cell.

The [cell checks](decoder.md) will demand membership of the original start in the recovered eligible set. Soundness on malformed graphs does not require any of these searches to find the intended position. [blocks.py](blocks.py) exercises the distance and group tests, including the ambiguity for excluded starts.
