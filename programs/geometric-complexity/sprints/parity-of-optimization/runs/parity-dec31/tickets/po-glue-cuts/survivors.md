# Counting surviving and deleted comparisons at a bit face

Use the two-wire model in [the bit restriction](restriction.md) at `83586d89d18f9048817743f36d41341d4a98fd9b`. Write $w(y)$ for the common response at $a=h(y)$. No graph evaluating $w$ on input $y$ is assumed. A word is **flat near** a boundary price if it ties there and $w$ is affine on the part of its own strict winning cone in a neighborhood of that price. Different words can have different affine responses. Flat near the origin means affine throughout the strict cone by homogeneity.

**Two payments.**

1. At any one boundary price at most $g+1$ words are flat nearby, where $g$ counts physical maxima. This applies to any admissible graph, in particular every residual after any valid cleanup.
2. Fix the bit and side, with retained words $Y$. Use any point $`c_*`$ in the **closure** of the center cone in [equation (2)](restriction.md#the-entire-set-of-centers), including zero. Let $X$ be any set of opposite words tying there. If all words in $`X\cup Y`$ are flat near $`c_*`$, then at nearby generic centers on the retained side one can delete at least **$`\lvert X\rvert`$ physical maxima**. The deletion includes a specified trace pruning on the required boundary. No price oracle or new arithmetic is needed in the resulting graph. The addition payment is separate.

In particular, on a graph of size $s$ this gives

```math
       J(d-1)\le s-(d-1+e)-\max\{d,|X|\}.                                 \qquad (9)
```

For flatness on the full cones of all words this deletes at least half the word count in maxima on **each** side. The hypothesis itself is strong. Flatness of $Y$ alone already implies exponential size by the first payment. Below we give a version without flatness of $Y$ and specify the remaining reuse problem.

## Binary variation in a shared graph

Take $`L\ge2`$ words flat near one price. For each word $x$ take a trace at a nearby strict price on its apex facet, with one common choice per maximum and both slots of each sum. Trace from **both** outputs. The two chosen output terms stay maximizing throughout that local strict part. Indeed, substituting $`a=p(x)\cdot y`$ gives a linear form dominated by an affine response, with equality at an interior point. It agrees on the whole local part. By continuity the terms also maximize on its closure. The difference of the two slopes is an odd multiple of $`v_x=(1,-p(x))`$.

At a wire $i$ use all the labels $x$ reaching it, with their chosen slopes $`f_i(x)`$. Every term at a reached wire has the same formal height parity. Two different parities there could be propagated along a fixed path to a distinguished output, making identical sibling choices. The formal expansion permits a single occurrence to change, even at a repeated slot.

Suppose labels $x,y$ both reach $i$. In each trace, replacing one occurrence of its chosen wire term by any other formal term produces a formal output term. Thus whenever the original output term maximizes, the chosen wire term maximizes as well. This holds even if the two labels reach the wire from different outputs. There is a relatively open patch of prices near the center tying the apex with just $x,y$. Indeed the negative product of the two Hamming distances exposes just that pair after reduction to singles and products and removal of the constant. Perturb the center toward that price, adjusting the apex accordingly. At every price of this patch both wire terms maximize. Hence

```math
              f_i(x)-f_i(y)\ \in\ \mathrm{span}_{\mathbb R}\{v_x,v_y\}.
```

Reading height and one single on which $x,y$ differ gives a two-by-two determinant of magnitude one. Thus the coefficients are integers. Their sum is even by the height parity of this wire. Reducing modulo two leaves just

```math
          \bar f_i(x)-\bar f_i(y)\ \in\ \{0,\bar v_x-\bar v_y\}.             \qquad (10)
```

These are two-dimensional **apex** spans before reduction. There is no assumed graph of the common response and no required adjacency of actual vertices of either wire.

On its reached set each binary map is constant or an injective translate of the labels. For any two unequal images the translation agrees. Compare any third label to an image different from its own to get the same translation. At least one distinguished output is nonconstant since their difference is the label. At a nonconstant sum, select one child nonconstant on the parent's reached set. It is nonconstant on its own reached set too. At a nonconstant maximum keep both slots. Continue to nonconstant children in this auxiliary graph and stop at slots leading to constant children. Make the sum selection once per **physical** node.

Follow each word from the nonconstant root using those sum selections and its own maximum choices. The reached set at every visited node includes the word. The path ends at a terminal slot since inputs are constant. At most one label can select a given terminal slot by injectivity of its parent. With $I$ total auxiliary nodes and $M$ maxima there are $I+M$ slots. At least $I-1$ distinct slots lead to nonroot nodes. Thus $`L\le M+1\le g+1`$. The cases $`L\le1`$ need no trace.

## Actual pruning at one center

Move from $`c_*`$ to a nearby center $c$ satisfying (2) strictly and generic there. This is possible by a small move toward the indicated canonical center and then a generic perturbation in the normal span. All retained words still tie. For each retained word take its previous two traces. They remain valid at $c$ and along sufficiently small steps in **every** retained direction where that word wins on the residual boundary. This follows from the local affine equality, also at ties. Every reached maximum choice in these traces is a winning choice there, by the substitution argument.

In the original graph mark the nodes and individual slots used by the retained traces from both outputs. Both slots of every marked sum are marked. A marked maximum with one marked slot can be bypassed. Delete unmarked nodes. Also make all the ordinary [center and zero simplifications](restriction.md#the-entire-set-of-centers), sharing the redirected wires. The chosen traces keep the old values on the required residual boundary. Discarded alternatives could only decrease values, so equality still holds. The remaining formal expansions retain the stipulated parities. The trace family is a proof of existence of a single smaller graph, with a fixed selection of slots. It is never a list of price-dependent instructions for that graph.

Apply the auxiliary count to $`X\cup Y`$. Classify its nodes by their marks in the **full** graph, including uses outside the auxiliary paths. Its root is marked. Write $`D_0`$ for the number of unmarked auxiliary nodes, $`M_0`$ for the maxima among them and $H$ for the marked auxiliary maxima missing one slot. The number of unmarked auxiliary slots equals $`D_0+M_0+H`$. Each unmarked node has an incoming unmarked slot, choosing distinct ones. No such slot is terminal. The terminal slots assigned to $X$ are unmarked too. A retained trace using one there would contradict injectivity on the parent's whole reached set. Thus

```math
                       D_0+|X|\le D_0+M_0+H.                             \qquad (11)
```

The $`M_0+H`$ maxima are actually removed. Additional simplifications cannot restore any of them. The $d$ strict maxima may overlap them, so (9) takes the larger count. The $d-1+e$ additions in [the earlier payment](restriction.md#an-independent-payment-in-additions) are removed by the usual restriction already and have a different operation type.

**Arbitrary retained behavior.** An auxiliary graph can instead come from any family of at least two flat labels at one price, possibly solely on the opposite side. Mark the full graph using any simultaneous collection of center-winning traces covering both outputs at every required projected direction. There are finitely many distinct traces even if all directions are used. Indeed one may start with the full graph after center restriction and retain all choices winning on the boundary. Count the auxiliary terminal slots **actually missing** from these marks. Equation (11) holds with this missing count in place of $`\lvert X\rvert`$. The observation needs no assumption about the other labels. A new trace can reuse a former terminal slot. Merely counting the old labels says nothing about that reuse.

For several auxiliary families with the same marks, the union of missing terminal slots costs at least half its size in deleted maxima, since each physical maximum has just two slots. This is a constant on the deletion count only. It incurs no multiplicative overhead on the survivor cost. One must take a union of physical slots for **one** marked restriction. Neither counts from separate families with repeated slots nor counts from different centers can be added.

## A necessary condition on survivors with many bends

Work now in any valid residual of $k$ bits with $g$ maxima. For word $x$ write $`m_x`$ for the number of distinct unoriented lines of nonzero changes of the common slope **inside** the strict word cone. Count actual changes of the response, not gate labels. For any integer $`B\ge1`$ and any set $Z$ of residual words,

```math
  |Z|\le (kB+1)(g+1)+\sum_{x\in Z}\min\{1,m_x/B^2\}.                       \qquad (12)
```

This uses the [simultaneous level proof](../po-glue/slices.md#3-a-grid-of-simultaneous-price-tests) at `a3a5a482db943b07882616ae3289764caa3d4c33` with one change. That proof uses adjacency in the actual positive output to charge unsplit words. Here the first payment applies instead, with **no graph for the common value**. In detail, the common support is the support of

```math
 C_k+\mathrm{conv}\bigcup_{(m,b)\text{ a formal term of }V}
                    \big(b+(m-1)C_k\big).
```

This follows by substitution since all $m$ are positive odd integers. The identity is geometric and charges no circuit conversion. In an exposed face with just one vertex over $x$, the common response is affine near that price inside the strict cone of $x$, by finite gaps. Multiple vertices there force an internal edge in the face by moving between exposing directions while $x$ is strict.

Use one row $`a\in\{1,\ldots,B\}^k`$ and at most $kB+1$ levels of $`a\cdot z`$. On the level through $x$ use the price from $`-L^2+LH`$ for $`L=a\cdot(z-x)`$ and small generic affine $H$. A surviving internal edge must annihilate $LH$ for every affine perturbation. Flip bits to put $x$ at zero. With singles $s$ of the transformed line and its symmetric matrix $R$ of pair entries with diagonal $s$, the flipped row must be killed by both $`s^\top`$ and $R$. The stacked matrix has rank at least two. Otherwise its minors give $`R_{ij}^2=s_i s_j`$ and $`s_i R_{ij}=s_i s_j`$, forcing a line from zero to another binary lifted point. This cannot be an internal edge with zero price change while the word wins strictly. Two pivots give probability at most $`B^{-2}`$ for each line over the common uniform row. Counting the flat words at each level and taking expectations proves (12). There is no addition of gate losses at the separate prices.

For example $`\#\{x:m_x\le m\}\le2(kB+1)(g+1)`$ with $`B=\max(1,\lceil\sqrt{2m}\rceil)`$. Any polynomial-size parent therefore requires $`4^k/\mathrm{poly}(k)`$ distinct internal lines at almost every word in **every** residual, using $`B=\lfloor2^k/(k^2(g+1))\rfloor`$ for large $k$ and threshold $`\lfloor B^2/2\rfloor`$. These lines alone give no price for changing which slots are used.

## Failure tests and verification

* The [matching projection](restriction.md#sharp-comparison-with-a-matching-projection) has an affine response in every strict word cone. A pair of cube vertices differing in several bits has no patch exposing just that pair. The two-dimensional span argument fails there.
* Adding the same [invisible bank](../../../../SPRINT.md#what-could-break-the-lower-bound) on all pair fields to both outputs preserves the contact and height parities. Every free pair input is zero at every center. For at least two remaining bits its positive part still has a bend inside **each** residual word cone, by varying that pair at zero while signed singles fix the word. Convexity prevents cancellation of that bend. This inexpensive addition defeats compulsory flatness on supplied graphs. The [one-comparison control](restriction.md#sharp-comparison-with-a-matching-projection) likewise defeats counting varying labels as distinct physical slots. The [stronger bend test](bends.md) concerns the cost of preserving specified bends under redesign.
* [Exact replay](survivors.py) checks 16,250 normal-plane projections, all 4,096 binary tables on four fixed labels, and 472 active-slot masks including 393 allowing outside accesses. It also tests 3,576 signed perturbations on the free pair. [Lean](Survivors.lean) checks normal coefficients, binary reduction, the translate dichotomy, nonconstancy, terminal existence and both finite counts. The pair patches, preservation of selected traces, slot injections and geometric use of the earlier level proof are hand proofs. This extends the earlier [physical counting method](../po-glue/slices.md#1-a-clique-of-actual-output-vertices) to a different witness. Independent review and priority remain open.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-glue-cuts
python3 -B "$d/survivors.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Survivors.lean")
node graph/github_math.cjs "$d/survivors.md"
```
