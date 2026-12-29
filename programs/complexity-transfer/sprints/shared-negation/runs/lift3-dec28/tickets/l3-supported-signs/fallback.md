# A second rejection branch cannot simply remove the count obstruction

**WINDOW · circuit · conditional candidate.** The [first ternary family](range.md#many-independent-choices-on-the-original-graph) itself has a linear-size positive test. Here we couple the same choices to hard permission blocks. This eliminates an arbitrary extra polynomial monotone test on the raw ports. With unrestricted sharing, even an extra branch containing NOTs must itself pay essentially the old counting lower bound if the remaining negatives are handled by the proposed common score.

## Statement

Keep [the full comparison and the actual pair](receiver.md#promise-and-target), including all labels, split link trees, matching, requests, first-core singleton charge, $`P=16v`$, $`\ell=\log_2P`$ and $`L=\log_2\ell`$. Use the [three lower inputs](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) of induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree. Require deterministic zero error with all binary AND, OR and unary NOT gates charged once, including input complements and shared producers, with free inputs, constants, depth, wires and reuse.

Consider any $T$ antitone trials on cells of size at most a fixed $b$ and increasing score $S$ satisfying [the loss comparison (1)](range.md#the-range-obstruction) for their counts $`d_j`$ of nonproduct cells. The lists can depend on the full word. Take $`r=O(\ell)`$ and $`T=P^{O(1)}`$. Allow a separate bit $H$, required to be high on all $`U\cap Z`$. Require trial coverage **only** for words of $`V\cap Z`$ on which $`H=1`$, meaning some trial retains an odd witness and has $`d_j\le r`$. For instance the receiver may use

```math
 F_-\lor\big(F_+\land H\land G\big)
```

with the [guarded trial decision](range.md#one-nonlocal-supply) for $G$. This requirement is necessary for such a circuit by exactness at a low guard. One can combine any number of additional rejecting tests in $H$. Permit even the entire list of the pair's final individual answers as extra inputs of $H$. Do not grant uncharged rank flags or arbitrary intermediate gates.

Count the actual cone of $H$ as a circuit with $k$ NOTs and at most $`P^a`$ gates at any fixed $a$, cutting at the allowed extra observations. Sharing with the rest is free. Write $`\Delta S=\max_{V\cap Z}S-\min_{V\cap Z}S`$. There are $`m=\Theta(P)`$ independent ternary choices and $`M=\Omega_a(P/\ell)`$ blocks. Put $`h=\lceil\ln(2T)/\ln(4/3)\rceil`$ and $`p=\min(M,\lfloor m/(2h)\rfloor)`$. Then

```math
 2^k-1+\frac{\Delta S}{m/(4b)-r}\ \ge\ p . \qquad (1)
```

In particular any score of range $`O(P\,\ell^{O(1)})`$ forces

```math
 k\ge \ell-L-O(1)
```

**inside the extra cone**, including at the literal $`P^8`$ cap. For a monotone $H$ the range bound (2) of [the previous test](range.md#the-range-obstruction) survives in full, even for $H$ of size $`2^{o(P)}`$. The claim does not add NOT counts of the two branches. A branch already using $`\ell-L+O(1)`$ NOTs is left open.

## Couple by parity on the given core

Use the [direct installation](https://github.com/amcnamara/research-complexity/blob/86682b0a0c758623998ecc4f32f4378a58c4789a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product/product.md#the-map-and-constants) at the original fixed alphabet $`q=2^{32784}`$. We detail the needed hardness and change of connection. The [core carrier](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-003129-core.md#what-each-permission-word-means) supplies the idea of passing a required bit through an anchor request. The earlier equality tree requires all the attached blocks. In this construction the central parity asks for **at least one** successful block, so fresh blocks can start at bottom in an increasing sequence of failures.

### Hard independent variables

Use $`n=\lfloor v/(10A)\rfloor`$ skeleton owners with the supplied constant $A$. Take an integer scale $`t=\lceil C\ell\rceil`$ for a sufficiently large fixed $C$, so there are at least $`\rho n/t`$ disjoint packed owner sets. Retain their socket cycles and internal links. By [the reviewed cycle bound](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md), the inclusive middle-third boundary of each connected socket graph is at least $`\lambda t`$, for a fixed $`\lambda\gt0`$.

Each socket has a permission for each tuple of incident $q$-ary coordinates. Success asks for binary tuple coefficients supported on the permissions, giving equal sums at both ends for every edge and every coordinate value, with total one at one marked reserved socket. Summing the marginal equalities shows that **every** socket then has odd total. A common choice of addresses gives successful singleton permissions. Put arbitrary independent $q$-entry bit tables at the edges. Permit exactly the tuples whose incident entries sum to the single logical charge at the marked socket. This fails by weighting those equations with the coefficients and summing. No surjectivity condition is needed.

Any monotone circuit of $g$ gates separating those rows and columns gives a full rectangle DAG with at most $`2g+1`$ nodes. At each gate take rows with one times columns with zero. The one-side choice at OR and the zero-side choice at AND cover each rectangle. Each reached input difference identifies a defective socket, and the input count follows by counting binary wires in the connected cone. By the fixed lifting and degree inputs,

```math
 \lambda t\le 768\lceil\log_2(2(2g+1))\rceil .
```

Choose $C$ so this fails for $`g\le P^a`$ and the socket count exceeds the size of every tested region of the pair, uniformly for all large orders. For the monotone-only strengthening use one block of $`t=n`$, which has the same linear boundary estimate and rules out $`g=2^{o(P)}`$.

### A single fixed physical map

Use the [ternary tree construction](range.md#many-independent-choices-on-the-original-graph) inside just the cubic core with its positive edge expansion. Take trees of size $3b$, a connected remainder $D$ of more than half the core, and distinct contacts. Before choosing blocks take the deletion fraction sufficiently small that fewer than $`\rho n/2`$ core vertices lie outside $D$. Indeed for deleted set $Y$ and core expansion $\delta$, the number outside $D$ is at most $`3|Y|/\delta`$ by the cut of $D$. Such a fixed fraction exists since $`n=\Theta(P)`$. The core has linear size. There are still $`m=\Theta(P)`$ trees with private contacts.

Each packed set has $t$ distinct reserved anchors, each with a matched request at the core. Distinct anchors have distinct endpoints for those requests. Fewer than $`\rho n/(2t)`$ blocks lose all candidate endpoints. Keep $`M=\Omega(P/\ell)`$ blocks in the logarithmic case and the whole block for $`t=n`$. For each kept block choose one anchor with request into $D$, marking its socket. Avoid clashes with the ternary contacts by discarding at most one tree per chosen anchor. There are still linearly many trees since $`M=O(P/\ell)`$ or $`M=1`$. Fix these choices before the permission inputs or ternary states.

* Use the actual tuple vertices with omitted coordinates padded by zero. Give each its zero star and, by its permission bit, the star carrying one on exactly the retained cell incidences and also the unit incidence at the marked socket. At retained cell-tree and marked unit-tree interiors impose even parity on their tree edges. Set unused incidences of these vertices to zero. Unused tuple vertices give only zero. At the marked anchor equate the unit edge with the chosen request and fix its other incidences to zero. Every retained tree admits a filling exactly for even leaf sum by summing the equations and eliminating towards a root. Thus a block can always supply zero, and it can supply one on its request precisely on success.
* On $D$ use all edges internal to $D$ and all chosen requests for the main parity. Impose odd demand at one fixed vertex of $D$ and zero elsewhere. At the private ternary contacts modify just these parities by the [three states](range.md#many-independent-choices-on-the-original-graph). Impose the homogeneous tree equations there as before. Every other incidence at these vertices is free. Outside the stated installation use zero singleton stars. These choices use only the existing edges. A permission is still one raw input wire, and changing $\ast$ to either bit adds ports.

Every ternary contact address must be zero by summing its tree equations. Summing over $D$ now demands odd total on the chosen requests. Success of any one block suffices, since one can set just that request to one and solve the remaining even system inside $D$. Failure of all blocks is inconsistent. All lists here are affine, including the one- and two-point lists at tuple vertices. At inconsistency a sum of their equations yields zero coefficients and right side one, by separating the right side from the column space of the global system. Collecting the equations locally gives agreeing slopes and odd total. Edge offsets realize the original first-core charge as in [the receiver](receiver.md#which-extra-negatives-are-decided). Thus these words are truly in $V$, and every successful word is in $U$.

Every tested region omits a vertex of $D$. Give all requests and tree edges zero addresses and solve the internal parity system in $D$ with a defect there. This proves all free tests. Every vertex except the one with odd demand can respond by zero. A response there would be a full coherent solution because every other list is linear. Some block would have to take one. It then needs at least one nonzero tuple vertex per socket. Each such star uses an edge, so the internal support requirement would put all those vertices in the tested region. This contradicts the scale choice. Thus all individual answers, and $`(F_-,F_+)=(0,1)`$, are fixed on the **entire** product.

On failures, every global odd witness must use the main parity at the odd vertex since all other lists contain zero. Along the internal edges of $D$ this forces the main parity at every vertex there. The three states therefore still fix or release the contact slopes as claimed. Every realizable cell label keeps the repeated-slope equality inside each connected cell fragment of a tree. The [product-cell argument](range.md#each-product-cell-fixes-a-repeated-slope) applies unchanged even for cells meeting both a block and some trees.

## Force one of two payments

Start at bottom permissions and all stars. At the current failure fix $h$ further stars to eliminate every trial with at most $`m/(4b)`$ nonproduct cells exactly as in [the chain proof](range.md#charge-the-loss-on-a-chain). At least $`m/2`$ stars were available before the step. Conflicts persist under all further port additions. Vary one fresh block above bottom, leaving all earlier failed settings in place and all future ones at bottom.

Let $a'$ be the current word of NOT inputs in the cone of $H$ **before** the new fixings, most significant first in topological order. This word cannot decrease at any new completion. Indeed the raw ports only increase, the granted answers are constant and the first differing NOT input has only positive gates after substitution of the equal earlier NOT outputs. There is a monotone comparison of at most $`P^a`$ gates on the fresh permissions. Substitute the complements of $a'$ for the NOT outputs and start with the resulting output. In reverse order OR the running answer with the cut input if its digit of $a'$ was zero, and AND it with that input otherwise. The first differing position decides the larger word, equal earlier digits pass the running answer, and full equality returns $H$. There is one new binary gate per removed NOT and no replication of the cut cone.

The comparison is high on every successful block input by correctness of $H$ and the nondecrease just shown. By block hardness there is a failed setting where the comparison is also high. Fix it. Either the NOT word strictly increased, or it is unchanged and $`H=1`$ at this new failure. In the latter case a trial retaining a witness there has at most $r$ nonproduct cells, but had more than $`m/(4b)`$ before the fixings. Hence the score rose by more than $`m/(4b)-r`$. At every other step it did not decrease.

Repeat $p$ times. There are at most $`2^k-1`$ strict increases and the score pays for every other step, proving (1). The choice of the next trial or failed block does not need to be computed by the separator. This is a single sequence of actual failed words with comparisons to genuine successful completions of the same physical map.

For a monotone $H$, instead start with the whole block at all stars. Hardness supplies one failed permission word with $`H=1`$. Hold it fixed. The word stays failed and $H$ stays high under **every** star fixing. Now the entire [range bound](range.md#the-range-obstruction) applies without allocating a new hard block at each step. This proves the stronger monotone statement.

## What can still escape

The earlier positive parity filter loses its guarantee here. It cannot discard the free contribution from the requests. In the all-star case a locally allowed request one can repair the main parity even when the associated block is globally unavailable. Directly testing the blocks separately is possible on this particular logarithmic placement with a rank selector, as in [the reviewed local implementation](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md#paying-for-the-two-outputs-together). For each block compute its feasibility bit on $`O(\ell)`$ permissions by signed elimination, clip all its shifted weights at width $`c'\ell`$ for sufficiently small fixed $`c'\gt0`$, append all other permissions and select once. All local subsets up to that width cost at most $`P^{1/2}`$ per block for a sufficiently small constant, times polynomial factors in $\ell$. Including the quadratic global tables per block, the total is $`O(P^3)`$ gates and $`\ell-L+O(1)`$ NOTs. OR the returned answers. This works on the whole constructed logarithmic product, where the locations are fixed. It does not solve the full residual or the whole-block strengthening.

The tradeoff does not apply to unrestricted fusions where rejecting while $`H=1`$ need not entail trial coverage, or to arbitrary decreasing scores on the changing trials. In particular it gives no separate NOT lower bound that can be added to that of the pair. The fresh-block proof uses the original alphabet and all three inputs above. The [prior large-piece test](https://github.com/amcnamara/research-complexity/blob/2a57189b3bc9e38cb0d47acfc32dd726abadf04b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-large-piece/large.md) addressed surviving columns on the original anchored placement. The [earlier full-cube variant](https://github.com/amcnamara/research-complexity/blob/b6c967996f8e5dcee57ae8e75c5613cd22981789/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-large-piece/face.md) and the core carrier above already put whole subcubes into the residual. The point here is the increasing OR of fresh failures coupled to the repeated-slope tests. See the [replay](checks.md).
