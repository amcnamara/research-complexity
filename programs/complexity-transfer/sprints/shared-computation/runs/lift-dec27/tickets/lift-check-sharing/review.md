# Checking the cost of sharing in the two-rail circuit

**Confirmed under the Dymond–Tompa graph lemma.** For the stated fixed constants and all sufficiently large $N$, one positive $c$ works simultaneously in

```math
g\ge cN\log_2 N,\qquad
g\ge 2^{cN}\quad\text{or}\quad e\ge cN\log_2 N .
```

I checked [the argument through the private formulas](https://github.com/amcnamara/research-complexity/blob/3f43759cd3e9d1570f22db493886a18b62ac1db9/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-completion/sharing.md#L1-L40) and the required [partition and mask estimates](https://github.com/amcnamara/research-complexity/blob/3f43759cd3e9d1570f22db493886a18b62ac1db9/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-completion/kernel.md#partition-bound) at `3f43759cd3e9d1570f22db493886a18b62ac1db9`. This verdict is limited to the two displayed requirements. I use unit weights on the retained levels, so the optimization over weights in the parent is unnecessary.

**Exposure.** Before disclosure I froze a fresh test at 09:20:01 UTC on 27 December 2026. I had previously checked TRACE, SIGNED, two-address hosts, Boolean range, the regular family, certificate-free estimates, the bare pyramid, literal maps, masks, one-bit products and restricted address order. I had seen program state, assignments, search hits and commit text. My exposure to the rail encoding, mask setting, bounded projections, circuit and DAG conventions and related lower bounds was substantial. I had not audited this precise gate and excess fan-out statement as a whole. I pinned the approved parent once at 09:20:17 UTC and checked all 24 digests, including its result.

## A disjoint partition must be large

Let $`K=\lfloor\delta N\rfloor`$, $`h=\lfloor\eta N\rfloor`$, $`d=\lfloor K/2\rfloor`$, with $`0\lt\delta,\eta,\beta\lt1`$ fixed. Alice's sign word has law $`\nu`$, uniform on every projection through order $K$. Use its whole support $E$. The circuit accepts every word of $E$, with exactly the rail of its sign on at each position. Bob draws a fresh uniform sign word and independently a uniform mask of exactly $h$ positions. In the **numeric** word $Y$ use zero on the mask. In the **circuit** both rails there are one. Let $`\pi`$ be this column law, $B$ the rejected columns, and $`\rho=\pi(B)\ge\beta`$. We measure rectangles using the original laws before conditioning on rejection.

In a rectangle of $`E\times B`$ certified by a directional rail $`(i,a)`$, every row has $`x_i=a`$ and every column has $`y_i=-a`$. A masked position can never certify it. For a set $S$ let $`x_S,y_S`$ be the corresponding products, with empty product one. Use the signed function

```math
T(x,y)=\sum_{|S|\le d} x_S y_S .
```

The mean over rows at every column is one. The row monomials are orthonormal because each nontrivial cross term is a product of at most $`2d\le K`$ signs on a nonempty symmetric difference. No property of the individual atom weights is needed beyond the projection hypothesis.

On a nonempty certified rectangle $`U\times V`$, pair each term involving $i$ with the term omitting $i$. They cancel pointwise. Only sets of size $d$ avoiding $i$ remain. Writing $`T[U,V]`$ for the integral on the rectangle gives

```math
T[U,V]=\sum_{|S|=d,\ i\notin S}
\mathbb E_\nu[\mathbf 1_U x_S]\,
\mathbb E_\pi[\mathbf 1_V \mathbf 1_{\{y_i=-a\}}y_S].
```

The column functions $`\mathbf 1_{\{y_i=-a\}}y_S`$ are orthogonal by conditioning on the mask and the sign at $i$. Each squared norm is $`r/2`$, where

```math
r=\frac{\binom{N-d-1}{h}}{\binom Nh}\le(1-h/N)^{d+1}.
```

Indeed the $`d+1`$ positions must all be outside the mask. Successive conditional survival probabilities are at most $`1-h/N`$, and the unmasked sign at $i$ is fair. The probability is zero if too few positions remain. By Bessel and Cauchy–Schwarz, including that zero case,

```math
|T[U,V]|^2\le (r/2)\nu(U)\pi(V).
```

For a partition into $L$ such rectangles the sum of the signed integrals and the sum of the masses are each $`\rho`$. Thus $`\rho^2\le L(r/2)\rho`$, giving $`2\beta\le Lr`$. A zero survival probability is inconsistent with a positive rejected mass and such a partition. More directly, if $`N-h\le K`$ then every partial word extends a support word by uniform projection, and monotonicity rules out rejection altogether.

This check needs an actual partition. For instance with $K=4$ the integral on each whole disagreement rectangle for one rail is zero. After cancellation every remaining row moment has the factor $`\mathbf 1_{\{x_i=a\}}x_S`$ with $`|S|=2`$ and $`i\notin S`$, of mean zero. Yet the union of these rectangles contains all pairs in $`E\times B`$ since agreement outside the mask would imply acceptance. The transcript construction below avoids that failure.

## How many vertices need the pebbling strategy

Discard unused vertices and orient wires from suppliers to users. A shared gate has at least two outgoing wire occurrences. Write $s$ for the number of shared gates and $R$ for their total outgoing occurrences. Counting both pins when they agree,

```math
R=e+s,\qquad 2s\le R,\qquad s\le e,\qquad R\le 2e .
```

For $`g\ge1`$ there is a second check. With $u$ occurrences supplied by primary inputs or constants, the other $`2g-u`$ are supplied by binary gates. All but the output among these gates have at least one user. Hence $`e=g+1-u`$. In particular $`e\le2g`$. When $g=0$ an output constant violates one of the probability requirements and a rail cannot accept all rows once $`K\ge1`$.

Root a formula at each shared gate and at the output. Stop on each encounter with a lower shared gate and record a reference. Each nonshared binary gate is displayed exactly once, by following its unique user to the first root. This remains true when the two pins have the same supplier, since a repeated binary supplier is itself shared. Literal and constant **occurrences** may be copied freely. Altogether there are $R$ references.

Here is my explicit count. A root with no references gives a single public source evaluating a private formula. Otherwise, with $j$ references, retain only paths to them. After suppressing unary steps there are $j$ reference leaves and $`j-1`$ forks. Put one possibly empty unary chain above each of these $`2j-1`$ sites, including above the top site. Its side trees have no reference. For a fixed rail vector, the chain is monotone in its bottom value $z$, so

```math
f(z)=f(0)\lor(z\land f(1)).
```

Use two new public sources for the two constant substitutions and two binary gates. A reference connects to an earlier computed root. It adds no vertex. A fork contributes one gate. Thus even allowing an identity chain at every site gives $`4(2j-1)+(j-1)=9j-5`$ new vertices. The compressed graph has at most

```math
M\le s+1+9R\le19e+1
```

vertices. Its indegree is at most two and it is acyclic by the old ordering of the roots. If parallel edges are collapsed for the game, a gate reading the same argument twice is a unary monotone map of that argument. The original accounting still includes both occurrences.

A source evaluates either a whole reference-free formula or a chain with its bottom replaced by a constant. Each is a binary formula on original rails and constants with at most $g$ binary gates, hence at most $`g+1`$ leaves. This bound concerns **one selected formula**. The different substituted formulas may overlap extensively as computations on the original inputs.

## External premise and directional simulation

**EXTERNAL-PUBLISHED.** I use [Dymond and Tompa, Waterloo report CS-83-08 (1983), section 2](https://cs.uwaterloo.ca/research/tr/1983/CS-83-08.pdf#page=4), specifically [Lemma 1 on printed page 3](https://cs.uwaterloo.ca/research/tr/1983/CS-83-08.pdf#page=5). The work appeared in [JCSS 30 (1985), 149–161](https://doi.org/10.1016/0022-0000%2885%2990011-X). I checked the game and statement in the report. I take the graph lemma as an external input.

On an acyclic graph of $M$ vertices with bounded indegree, for any initial challenge there is a strategy using $`O(M/\log_2(M+2))`$ total placements. This form absorbs small graphs by adjusting the constant. Each turn marks vertices permanently. The challenger stays or moves to a vertex from that move. Termination is checked at the start of the next pebbler turn when all parents of the challenge have been marked. Here parents are immediate suppliers. Use the public graph above and start at its output. The total budget $b$ therefore satisfies

```math
b\log_2(e+2)\le C(e+1)
```

for some absolute $`C\ge1`$. Indeed $`x/\log_2(x+2)`$ is increasing for nonnegative $x$, by differentiation, and $`M\le19e+1`$.

Fix the strategy publicly. The compressed output starts true on Alice's side and false on Bob's. A challenge always has this directional discrepancy, with no earlier marked discrepancy in a public topological order. Each party sends its own values on the announced marks, in public order. Among the old challenge and new directional discrepancies take the earliest. This is legal and preserves the invariant, even if there are earlier discrepancies in the **reverse** direction. At termination a nonsource challenge would have a discrepant immediate supplier by monotonicity. That supplier would be earlier and already marked, a contradiction.

The source is determined by the transcript. A move with $q$ marks partitions the current rectangle by the two local bit strings, into at most $`4^q`$ disjoint rectangles. The next challenge is determined by these strings and public history. Induction on the strategy tree therefore gives at most $`4^b`$ rectangles, with no charge for vertex names or a stopping time. In the selected private formula, Alice chooses a true child at an OR and Bob a false child at an AND, breaking ties publicly. This refines the transcript by at most $`g+1`$ leaves. Constants cannot be discrepant. Each nonempty final rectangle certifies a rail, giving

```math
L\le (g+1)4^b .
```

This is where the logarithmic saving on $e$ occurs. Unfolding a chain of $e$ repeated binary inputs alone could multiply the number of leaves by $`2^e`$.

## Uniform constants including the floors

For all sufficiently large $N$, $`h\ge\eta N/2`$ and $`d+1\gt\delta N/2`$ since $`\lfloor\lfloor\delta N\rfloor/2\rfloor=\lfloor\delta N/2\rfloor`$. Using $`1-u\le2^{-u}`$ on the unit interval gives

```math
\log_2(g+1)+2b\ge\log_2 L
\ge\log_2(2\beta)+\delta\eta N/4
\ge\theta N,\qquad \theta=\delta\eta/8 .
```

Take $`c=\theta/(32C)`$. For this fixed $`0\lt c\le1`$ assume also $`2\log_2 N\le cN`$ and $`N\le(8cN)^2`$, both eventually true.

* If $`b\lt8CcN`$ then $`\log_2(g+1)\gt16CcN`$. Thus $`\log_2 g\ge cN`$, using $`g\ge1`$ and $`cN\ge2`$. We have $`g\ge N^2\ge cN\log_2 N`$ as well.
* Otherwise the placement budget gives $`e+1\ge8cN\log_2(e+2)\ge8cN`$. Hence $`N\le(e+2)^2`$. Substituting back, $`e+1\ge4cN\log_2 N`$, giving $`e\ge2cN\log_2 N`$ and $`g\ge cN\log_2 N`$.

The disjunction is per instance. Only the threshold in $N$ needs to absorb the fixed rejection probability.

## Independent checks and limits

The [finite checks](audit.py) use original circuits with explicit ordered input pins. For two primary rails, two constants and a designated last gate I checked all 116,832 descriptions with one to three binary gates, on all four primary bit pairs. This includes 9,792 descriptions with shared gates after pruning and 99,456 with discarded gates. The four possible direct outputs were tested separately. At each exposed root the compiled and original values agree.

I then took $N=8$ and $K=4$. Let $`S=\{0,\ldots,4\}`$ and $`T=\{3,\ldots,7\}`$. Use rows with $`x_S=1`$ weighted proportionally to $`2+x_T`$. The density against uniform is $`(1+x_S)(1+x_T/2)`$. All nonconstant characters have degrees five or six, so all the required projections are uniform. The script verifies the 1,697 patterns explicitly. This gives 128 rows with two distinct atom weights. The circuit accepts even parity on the first five positions, extended monotonically to the partial words.

| Construction | Gates $g$ | Excess $e$ | Public vertices | First-stage leaves | Final leaves |
|---|---:|---:|---:|---:|---:|
| Private formula | 80 | 0 | 1 | 1 | 80 |
| Shared parity gates | 21 | 4 | 59 | 22 | 46 |
| Repeated pins | 33 | 16 | 215 | 22 | 46 |
| Reconverging diamonds | 53 | 12 | 163 | 64 | 80 |
| Long private chains | 142 | 5 | 72 | 22 | 46 |

Each row compares all $`3^8`$ partial inputs. For $`h=0,1,2,3`$ the nonempty transcript counts in the table are the same across mask sizes. The rejection fractions are $`1/2,3/16,3/56,1/112`$ respectively. At $h=4$ no rejection occurs. On each tested nonempty domain the code checks the overlapping-cover failure, the surviving top-layer sum and the squared integral bound at every terminal, then the total mass and signed integral. It uses the legal strategy of marking missing immediate suppliers. These tests exercise the direction and partition rules. They do not establish the asymptotic placement bound.

**Formal coverage.** The three independent files passed under Lean 4.19.0 with trust level zero. Printed dependencies lie in `propext`, `Classical.choice` and `Quot.sound`.

* [Game.lean](Game.lean) checks the binary monotonicity consequence and `SharingCheck.simulate`. From a bounded winning strategy and the downward discrepancy property it constructs a tree of disjoint local message partitions with at most $`4^b`$ leaves and source discrepancies on every nonempty leaf.
* [Compress.lean](Compress.lean) checks the compiled functions and counts above on retained trees, including $`9j-5`$ and the arithmetic giving $`19e+1`$. The semantic identity `SharingCheck.value` uses no axioms.
* [Cost.lean](Cost.lean) checks `SharingCheck.invert` with the two eventual cutoffs, the budget, the gate-to-wire inequality and the combined lower bound as hypotheses.

I replayed the pinned [Kernel.lean](https://github.com/amcnamara/research-complexity/blob/3f43759cd3e9d1570f22db493886a18b62ac1db9/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-completion/Kernel.lean) and [replay.py](https://github.com/amcnamara/research-complexity/blob/3f43759cd3e9d1570f22db493886a18b62ac1db9/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-completion/replay.py) from `git show` in a temporary directory. The former checks `LiftCompletion.paired` for abstract orthogonal systems with the two sign identities supplied, and `LiftCompletion.partition` given the two mass sums and local bounds. It reports only the same three standard axioms. The latter reported 6,860 leaf checks on its examples. I relied on the hand proof here for the instantiation by sign monomials, mask counting, decomposition of a physical circuit into the retained trees, placement theorem application, private formula sizes and descent, and eventually valid inequalities. There is no end-to-end formalization of the verdict.

Run the independent checks from the repository root.

```sh
set -eo pipefail
d=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-sharing
python3 -B "$d/audit.py"
node graph/github_math.cjs "$d/review.md"
test "$(git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(
  cd lean
  "$HOME/.elan/bin/lean" --version
  for f in Game Compress Cost
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j 3 "../$d/$f.lean"
  done
)
```

## Attribution and comparison

The signed partition method has precedent in [Høyer, Lee and Špalek, Theorem 7 and Lemma 8](https://arxiv.org/pdf/quant-ph/0611054#page=10). The sign and mask cancellation used here was checked directly. The private descent uses the [monotone Karchmer–Wigderson relation](https://doi.org/10.1137/0403021). The graph bound is the external input identified above. The directional protocol and the price of shared-gate references require the separate arguments given here.

I searched the program index and public sources for fan-out, monotone formula simulation, directional disagreement and two-person pebbling. I checked the [1983 conference record](https://doi.org/10.1145/800061.808763) and signed adversary identifiers in the academic index. The S2AG CS v2 snapshot of 10 November 2026 and arXiv metadata through 25 December 2026 are incomplete. Citation leads were available, while the older outgoing reference lists were missing and the journal DOI did not resolve in that local snapshot. I checked the report directly. Priority remains open.
