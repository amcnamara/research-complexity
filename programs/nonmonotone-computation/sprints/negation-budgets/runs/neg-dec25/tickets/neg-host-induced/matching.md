# From induced expanders to one matching host at every budget

An induced expander by itself need not give a hard matching seed. We use the **isomorphic spanning expanders** supplied by [the construction](packing.md), then build a separate host that pays for powered moves, clones, degree reduction and centering. No change of host is made after seeing the budget or interval.

**Consequence for `extract`.** For every admissible $N=3m$ with $`m\ge3`$, take one logspace-generated simple connected cubic bipartite expander on $m$ vertices per side, with one independent bit per edge. All bits are essential. Take either PM or EVEN on the selected spanning subgraph, separately. These are total monotone Boolean functions. EVEN requires every component to have even order, counting isolated vertices. On a fixed family of these hosts, for all sufficiently large $N$,

```math
D = O\!\left(2^q\log_2(s+2)\right).
\qquad (1)
```

Here a one-output Boolean DAG has constants, binary AND and OR and charged unary NOTs, with unrestricted depth and fan-out. A finite input-independent distribution may use any such circuits. Each outcome has at most $s$ gates and at most $q$ NOTs. Success must be at least $2/3$ on each input in any one interval of $D$ consecutive weights containing either rounding of $N/2$. There is no success requirement off the interval. Deterministic circuits are included. The constants are independent of the budgets, the interval, the distribution and $N$.

The [earlier all-budget estimate at `5c9a04ba3`](https://github.com/amcnamara/research-complexity/blob/5c9a04ba3d3905f4db751036f4db1b940d21b918/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-scales/budgets.md) has $`\min(D,N/(\log_2 N)^\eta)`$ on the left, for each fixed $`\eta=2^{-r}`$ with a different family for each integer $`r\ge1`$. It already gives (1) at polynomial size or at zero NOTs. Here the change is for intermediate budgets. On the full cube with $`q=\lfloor(\log_2 N)/2\rfloor`$, the new log-size lower bound is $`\Omega(\sqrt N)`$ in place of $`\Omega_r(\sqrt N/(\log_2 N)^\eta)`$.

## A single sparse graph of hard copies

Use the graph $`F_n`$ from [packing.md](packing.md), before choosing the requested copy order $v$. Its maximum degree $`\Delta`$ and the expansion $h$ of the retained graphs are absolute constants. For each integer $`\lceil\log_2 n\rceil\le v\le n`$, at least $`\rho n/v`$ disjoint isomorphic retained graphs are available on $v$ points each. Fix a coloring of the edges of one such graph with $`d=2\Delta`$ colors by greedy coloring, and transport it by the isomorphisms. Each color acts as an involution swapping the two ends of each edge of that color and fixing the other points. Add $d$ identity colors. The uniform walk on these $2d$ labels is $`I-\mathcal L/(2d)`$ for the unnormalized Laplacian of the retained graph. The coloring is only used to exhibit a restriction.

This lazy walk has mean-zero norm bounded below one uniformly. Indeed take a median of a real function, subtract it and split into positive and negative parts. Each is supported on at most half the points. For either part $f$, summing the cut inequality over level sets of $`f^2`$ and applying Cauchy–Schwarz gives

```math
\sum_{xy\in E}(f(x)-f(y))^2\ge \frac{h^2}{2d}\sum_x f(x)^2.
```

The two energies sum to at most the original energy, and the squared deviations from a median sum to at least the squared deviations from the mean. The walk is positive semidefinite by laziness. Thus a fixed power $k$ gives mean-zero norm at most $1/2$. This is the hypothesis of [the checked powered-walk specialization](https://github.com/amcnamara/research-complexity/blob/91a860f1e557f2ba944972185c6f2ebc76a16ef6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-nonabelian/Transport.lean#L34-L49). In particular the [CF blow-up theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/BlowUp.lean#L102-L122) supplies one fixed clone count $t$ and threshold for all these sizes and all $n$. The separation bound is $`2^{2v}`$.

Construct the unsplit ambient graph on $Kn$ vertices per side, $K=2t$. Its labels on either shore are a point of $`F_n`$, a node bit and a clone index. Join all clones of equal points and equal node bits across shores. For opposite node bits join all clones of points at distance at most $k$ in $`F_n`$, including distance zero. This gives a simple graph of constant maximum degree at most some fixed integer $C$ and a diagonal perfect matching. It contains the [required blow-ups](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Pigeons.lean#L39-L62). Indeed a word and its inverse both use at most $k$ edges, so every required opposite-bit adjacency is present. Repeated words naming the same edge contribute a single bit. The space bound for generating the host follows by scanning bounded-length paths in $`F_n`$. It does not require finding packings or colors in logspace.

Call the actual predicate on one blown-up copy $g$ on $`e\le CKv`$ bits. It accepts all ones by the diagonal matching. Either predicate accepts every perfect matching and rejects every [surplus input](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Definitions.lean#L117-L126). The closed union with one extra right vertex has odd order and cannot be perfectly matched. Hence if $g$ has an exact zero-NOT test of size $r$, then

```math
2^{2v}\lt e+r+2.
\qquad (2)
```

This charges a CF input node for each edge and allows two more constants. [Stock.lean](Stock.lean) checks the implication for any decision predicate with the two required behaviors, given separation. The conduct of the test on the other inputs is unrestricted by the separating promise.

## Paying for uniform degrees and the central interval

Let $`a=\lfloor\sqrt{m/17}\rfloor^2`$. For large $N=3m$ use

```math
n=\left\lfloor\frac{a}{(2C-1)K}\right\rfloor,\qquad
U=Kn,\qquad u_0=(2C-1)U\le a.
```

In particular $`n=\Theta(N)`$. Replace each vertex of the unsplit graph by a path of $2C-1$ vertices, beginning and ending on the original shore. Assign all external edges to distinct majority-shore positions in edge order. This yields a subcubic bipartite source with $`u_0`$ pairs. Force the path edges high. For PM exactly one external edge must be matched on each path, and every choice extends by the even paths left over. For EVEN every component size is multiplied by the same odd number. Use [the cycle embedding](https://github.com/amcnamara/research-complexity/blob/11e739389fd41dc6bd529553d76822ec671cf823/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/cycles.md) of this source for the final cubic host with $N$ independent edges. It is chosen before either center or interval. This also supplies ambient expansion, edge relevance and the logspace bound. Use its empty-source or initial cases for finite exceptions.

Put $`Q=2^q`$ and $b=6(Q-1)+1$. Suppose for now that

```math
\lceil\log_2 n\rceil\le v\le n,\qquad bv\le \rho n,\qquad CKbv\le D-1 .
\qquad (3)
```

Select $b$ isomorphic copies at order $v$. On those points, keep their blown-up edges free, each once. Off the selected points keep exactly the diagonal matching high. Set all other unsplit edges low. With the forced paths this gives the conjunction of $b$ independent copies of $g$ on the full $M'=be$ bit cube. Its weight in the subcubic source is the free weight plus

```math
h_0=2(2C-2)U+(U-bKv).
```

Let the promised interval be $[l,l+D-1]$, containing $w$, either nearest integer to $N/2$. Put $`j=\min(w-l,M')`$. Apply the [weight adjustment in the embedding](https://github.com/amcnamara/research-complexity/blob/11e739389fd41dc6bd529553d76822ec671cf823/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/cycles.md#restricting-the-bits) at source weight $`h_0+j`$, between zero and the source edge count. It sets exactly $`w-(h_0+j)-m-3a-(a-u_0)`$ of the optional neutral edges high. The entire cube now lies at weights $[w-j,w-j+M']$ within the promise by (3). This uses one fixed coordinate restriction for all coin outcomes. No seed-size cover and no identification of different edge bits is involved.

## A single scale suffices for the estimate

First $`N\le12s+6`$ by the [same-layer swap](https://github.com/amcnamara/research-complexity/blob/11e739389fd41dc6bd529553d76822ec671cf823/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/result.md#an-estimate-at-every-budget-on-the-same-family). Briefly, for each edge choose a partner by cyclically advancing both its left endpoint and matching color. Partners form a permutation. Start with the perfect matching of its color minus the edge, and fill to weight $w$ avoiding its left endpoint and including the partner. This rejects. Exchanging the partner for the missing edge restores the matching and accepts. With probability at least $1/3$ the same outcome is correct on both, so reads at least one partner-pair coordinate. Each coordinate occurs twice, and an outcome reads at most $2s+1$ coordinates. Summing gives the claim.

Set $`L=\lceil\log_2(s+2)\rceil`$ and $v=64L$. For all sufficiently large $N$, this exceeds the fixed separation threshold and is at least $`\lceil\log_2 n\rceil`$. Choose an absolute integer $`A\ge CK`$ large enough that $`(N+1)/A\le\rho n`$ for large $N$. If $`D\gt Abv`$, then $`D\le N+1`$ forces all of (3), so the preceding restriction exists. In particular $`Q\le b\le M'\le N`$.

Now apply [the checked finite AND transfer](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/AndTransfer.lean#L110-L142). It charges two shared constants for the projection. Since $`b\gt6(Q-1)`$ and $g$ accepts all ones, a successful mixture implies an exact monotone test of size at most the [pinned vote cost](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L181-L198)

```math
R=J(s+2+q+1)+40(J+1)^3+6,\qquad J=1024(M'+1)Q .
```

But $`e+R+2\le 2^{128L}=2^{2v}`$, contradicting (2). For instance with $`z=2^L\ge2`$, we have $`N+1\le z^5`$, $`J\le z^{20}`$, $`J+1\le z^{21}`$ and $`s+2+q+1\le z^6`$. These bounds suffice even with the cubic vote term. Therefore $`D\le Ab(64L)`$, giving (1) without assuming $q$ or $s$ small.

## Verification boundary

[Stock.lean](Stock.lean) checks `seed_cost` from the separation premise and the two predicate implications, `price` against the CF vote definition and `all_budgets` from the stock implication, the linear size bound and success on the interval. The latter imports the existing finite AND theorem. The actual graph, isomorphic copies, slot choices, parity argument, stock implication and swap bound are hand proofs using the cited inputs. No kernel check of these graph constructions or independent review is claimed.

In the [same pinned scratch environment](gap.md#checks), starting in this ticket directory, use

```sh
file="$PWD/Stock.lean"
export ELAN_HOME="$scratch/elan"
export LAKE_CACHE_DIR="$scratch/lakecache"
export LEAN_NUM_THREADS=3 MATHLIB_CACHE_DIR="$scratch/mathcache"
work=$(mktemp -d)
prior=bf6b132256758aaf731d17ec3d3ff73bc102461d
git show "$prior:./../neg-host/Slots.lean" > "$work/Slots.lean"
git show "$prior:./../neg-host/AndTransfer.lean" > "$work/AndTransfer.lean"
cd "$scratch/frontier"
lake env lean -R "$work" -o "$work/Slots.olean" "$work/Slots.lean"
lake env lean -R "$work" -o "$work/AndTransfer.olean" "$work/AndTransfer.lean"
LEAN_PATH="$work" lake env lean "$file"
```

All three stock declarations and both imported files passed under Lean 4.38.0-rc2. The printed dependencies were only `propext`, `Classical.choice` and `Quot.sound`.
