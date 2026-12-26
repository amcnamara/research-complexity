# Why whole single-group exchanges can have unbounded congestion

The [path condition for COPY](https://github.com/amcnamara/research-complexity/blob/ee87275d6e43edf51ee59f56dbf752923962e2aa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/assembly.md#why-a-choice-between-two-locations-does-not-remove-the-area-loss) only asks for joins. Consider a stronger reading of an exchange. For each selected group take **any** pair of perfect matchings whose chosen names differ just there. Route the full change, including the alternating cycle that removes the old choice and inserts the new one. The two matchings, and the other chosen names, can be different for every group. Even with these freedoms the requirement can fail for binary ORs.

For each $m\ge1$ there is a simple bipartite graph of maximum degree three for an AND of $m+1$ disjoint two-way ORs, with two occurrences of every name. Every perfect matching must double a name in one special group. Every group admits a disjoint join between its two left anchors. At congestion $J$, **at most $J+1$ groups** admit simultaneous whole single-group changes. This holds even if the changes are allowed to occupy different physical regions as a function of the contexts.

## Two states

As in [the complementary-word test](lanes.md#construction), edges $`a_Lb_R`$ represent directed arcs $`a\to b`$. Every label except the root $r$ has a high loop. Use two branches for group zero. For $`b\in\{0,1\}`$ use

```math
r\longrightarrow u_b\longrightarrow w_b\longrightarrow v_b
\longrightarrow s_{0,0}.
```

The first and last arcs of each branch are high. Its two internal arcs both read $`z_{0,b}`$. There are two states $`s_{i,0},s_{i,1}`$ at each level $`0\le i\le m`$. For $`1\le i\le m`$ and bits $c,b$ use

```math
s_{i-1,c}\longrightarrow s_{i,c\mathbin{\mathrm{xor}}b}
\quad\text{with name } z_{i,b}.
```

Both final states have a high arc to $r$. All other edges are absent. There are $`7+2(m+1)`$ vertices per shore. Loops included, every label has at most three incoming and three outgoing arcs.

Each cycle cover has one root cycle and loops off it. The root cycle chooses one branch, starts in state zero and follows one transition per level before returning to the root. Every choice of one available name in each group gives exactly one such cover. Thus on the whole cube this computes precisely the claimed AND of ORs. The path through the state labels records the running parity of the ordinary choices. This is a Boolean use of the usual path and loop representation of cycle covers, compare [Hüttenhain and Ikenmeyer v2, proof of Proposition 2.3](https://arxiv.org/pdf/1410.8202v2#page=3). No signed sum is evaluated.

## A common right vertex

Fix two perfect matchings differing in choice only at an ordinary group $i$. The terminal state must change, so the edge at $r_R$ must change. In fact the symmetric difference is one alternating cycle.

To see this, the removed and inserted marked transitions of group $i$ are on the same cycle. Switching only a cycle with the removed transition and no replacement would miss group $i$, impossible in any perfect matching. Switching just the cycle with both gives exactly the new choices. Other changed transitions on that cycle can at most change an occurrence of the same name elsewhere, since only one name per group outside $i$ occurs in the union. Each cover with those choices is unique. Therefore this cycle already gives the second cover, proving the assertion. It includes $r_R$.

At most $J$ ordinary groups can make these changes simultaneously at congestion $J$, even with the contexts chosen separately. Group zero adds at most one. In contrast at each ordinary group the two transitions from $`s_{i-1,0}`$ have the **same left anchor**, allowing the single-vertex path. Both are genuine positions accessible on a word. For group zero join the two $u$ left endpoints via their loops and $r_L$. These paths are disjoint.

The obstruction concerns whole changes of one binary choice at a time. It permits paths between occurrence endpoints, and a cycle changing several groups can preserve final parity. It gives no bound for every large alphabet or for COPY's assembly.

## Checks

[parity.py](parity.py) enumerates the prescribed witnesses for one through ten ordinary groups and checks the two occurrences, degree bound, perfect matching, choice counts, cycle connectivity, and final vertex in each difference. Of 20,480 single switches on 4,092 covers, 18,434 are ordinary switches and exactly those pass through $r_R$. [Parity.lean](Parity.lean) proves the parity change and the implication from predecessor preservation to hitting the root. The cover and uniqueness arguments are by hand. The first two declarations are axiom-free and the last uses `propext`, `Classical.choice` and `Quot.sound`. Run from here.

```sh
python3 -B parity.py
~/.elan/bin/lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Parity.lean
```
