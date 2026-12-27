# Two flags per address group suffice for ternary clauses

**Frequency tradeoff.** Use the [same cubic source and local reduction model](switch.md). There are $n$ source edges and $M$ addresses per table, $`M\ge4`$. The target has $m$ addresses with $`2\le m\le M`$. Set $`B=\lceil M/(m-1)\rceil\ge2`$. For every integer cap $`f\ge4`$ on the number of occurrences of any target variable, the simultaneous optimal costs for an unsatisfiable CNF with **exactly three distinct variables per clause** are

```math
N=\Theta\left(nB+\frac{nB^3}{f}\right),\qquad P=\Theta(nB^3).
```

Constants are uniform in $f$. The lower bounds allow fixed decoding to a defective source vertex alone. The upper bounds decode each legal target label to a falsified source clause, with no output-dependent work by either player. Without a cap the variable optimum is $`\Theta(nB)`$. For $m=2$ this is $`\Theta(nM)`$, growing to $`\Theta(nM^3)`$ under a constant cap. There is no dependence on a chosen source refutation. As before Alice pays $`N\lceil\log_2 m\rceil`$ bits and Bob pays $Nm$ bits.

Indeed $`B=\Theta(M/m)`$. The row and column injections and the cubic projection estimate in [switch.md](switch.md) give $`N\ge n(M-2)/m`$ and $`P\ge |V|M^3/(72(3m)^3)`$. Counting literal positions gives $`fN\ge 3P`$, proving both lower bounds. An exact ternary formula with $`f\le3`$ cannot be unsatisfiable. Every set of clauses uses at least as many variables by incidence counting, so Hall's theorem gives each clause its own variable, which can be set to satisfy it.

## Raw construction

Use the same $B$ on every edge. Two flags per group replace the auxiliary graph of the [switched product](switch.md). Write $j$ for a group from one through $B$ and $a$ for a bit. For each edge $e$ allocate two flags $`z_{e,j,0},z_{e,j,1}`$ per group. A false flag for $a$ permits value $a$. Use selectors $`s_{e,j}`$ and prefix variables $`p_{e,1},\ldots,p_{e,B-1}`$. Take $`p_{e,0}=0`$ and $`p_{e,B}=1`$ as constants. Impose the following for every $e,j$.

```math
(p_{e,j-1}\lor\neg p_{e,j}\lor s_{e,j}),\qquad
(\neg s_{e,j}\lor\neg z_{e,j,0}\lor\neg z_{e,j,1}).
```

At each endpoint of the prefix, the first clause reduces to a binary one. Replace that binary clause $C$ by $`C\lor d`$ and $`C\lor\neg d`$ with one fresh variable for that endpoint. Thus two extra variables and two extra clauses per edge suffice even for $B=2$.

At each vertex $v$ order its three incident edges $`e_1,e_2,e_3`$. For **every** triple of groups and every bit triple $a$ with parity disagreeing with the charge at $v$, include

```math
z_{e_1,j_1,a_1}\lor z_{e_2,j_2,a_2}\lor z_{e_3,j_3,a_3}.
```

If all edge clauses hold, each edge has a prefix transition from zero to one. The corresponding selector is true, hence at least one of the two flags there is false. Choose one such group and bit per edge, using that same choice at both endpoints. Their bits violate a vertex by odd total charge. The clause for those three choices at that vertex is false. This argument allows arbitrary helper inputs, multiple transitions and even two false flags on the same group.

All clauses have distinct variables. Each variable occurs at least twice, including each padding variable. For flags, each endpoint uses a fixed flag in $`2B^2`$ clauses. Different stars give distinct sets of edges. With $`|V|=2n/3`$ we obtain

```math
N_0=n(4B+1),\qquad P_0=n(2B+2)+4|V|B^3.
```

## Local table map

Group the source addresses into runs of $m-1$, padding the last with zeros. On an edge let Alice's address lie in group $g$ at offset $`t\in\{1,\ldots,m-1\}`$. She sets $`p_{e,j}=[j\ge g]`$ and $`s_{e,j}=[j=g]`$ using public tables returning zero or one. Padding variables are set to one. For both flags in group $j$ she chooses $t$ if $j=g$ and location zero otherwise. In Bob's table for flag $a$ put **one** at location zero. At each other location put the corresponding source bit XOR $a$.

Exactly one flag per edge is false, namely the flag for the selected group and the actual selected bit. Every edge clause is satisfied. A vertex clause is false precisely when it gives all three selected groups and all three selected bits of a defective vertex. Drop its group indices to report the source clause. Assign any fixed source label to outputs that never occur on the image. Changing the dummy one to zero would make both inactive flags false, allowing arbitrary wrong patterns to be reported on a correct star. This map uses no randomness. Taking local preimages of a target DAG reuses every node and preserves all binary covers.

The usual CNF index substitution in [de Rezende, Fleming, Janett, Nordström and Pang, equation (5) before Theorem 2.8](https://jakobnordstrom.se/docs/publications/TrulySupercriticalTrade-offs_STOC.pdf#page=7) expands a clause of width $k$ to clauses of width $2k$ and uses auxiliary bits for address selection. Here the reserved table location handles inactive groups and two signed flags keep the tuple clause ternary. The frequency tradeoff concerns separate input maps to another full index lift with a fixed output map.

## Limiting occurrences

Follow [WIDTH's use of implication cycles](../lift-width/width.md) at `b17b22d8af279e640c0116c137e3d3ed8b77ec4f` with the [Berman–Karpinski–Scott enforcer, 2003 report, Section 2.1](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3). Each arc from $u$ to $v$ uses five private bits $t,a,b,c,d$ and seven clauses.

```math
\begin{aligned}
&(\neg u\lor v\lor\neg t),\quad(t\lor a\lor\neg b),\quad(a\lor b\lor\neg c),\\[0pt]
&(b\lor c\lor\neg d),\quad(b\lor c\lor d),\quad
(t\lor\neg a\lor\neg d),\quad(t\lor\neg a\lor d).
\end{aligned}
```

If $t$ were false, the last two clauses force $a$ false, then the second forces $b$ false and the third forces $c$ false, contradicting the middle pair. Hence the arc implies $`u\to v`$. Equal endpoints and all private bits one satisfy it. The private counts in order are $4,4,4,3,4$.

For a raw variable with $r$ occurrences partition them into $`\lceil r/(f-2)\rceil`$ nonempty groups of size at most $f-2$. Give each group a copy. With at least two groups add a directed cycle of the displayed arcs. Each copy in a cycle gains two occurrences and the cap holds. Satisfaction of the arc clauses identifies all the copies, proving unsatisfiability on every target assignment. The local maps just repeat both player inputs on the copies and force every private bit to one. Only copied raw clauses can fail there, so keep their original decoding.

Each split variable needs at most $`2r/(f-2)`$ groups. If $A$ counts all arcs then $`A\le 6P_0/(f-2)`$. This gives $`N\le N_0+6A`$ and $`P=P_0+7A`$, proving the stated upper bounds.

**Exactly four.** On these same raw instances use one copy per literal position and an arc out of every copy. There are $`L=3P_0`$ copies and $L$ arcs. Each copy and each private bit $c$ now occurs three times. In each consecutive triple of copies $`u_1,u_2,u_3`$ with outgoing private bits $`c_1,c_2,c_3`$ add the two clauses

```math
(u_1\lor u_2\lor c_1),\qquad (u_3\lor c_2\lor c_3).
```

These hold on the image. Each variable now occurs four times. The exact costs are $`N=6L=18P_0`$ and $`P=P_0+7L+2L/3=24P_0=4N/3`$. Each added clause has a different support from every earlier clause. No padding to other input lengths is asserted here.

## Width and full-product consequence

There is a specific difference from the [product construction](application.md). On the raw two-flag formula, subcube width is at most $n+2$ even as $B$ grows. Process edges one at a time, retaining one false flag for each earlier edge. Scan the prefix to its first transition, keeping only two adjacent bits. Test its selector. A false selector yields a violated transition clause, using the padding bit if the transition is at an endpoint. There is at most one nonconstant prefix bit in that case. With a true selector, forget the prefix and test the two flags. Either report the violated edge clause or retain one false flag. Thus at most three extra bits are needed at a time. At the end the retained flags determine a wrong triple. Each test is a binary split and each forgetting enlarges a subcube.

In the reverse direction select only the first group on each edge and fix all selectors, prefixes and padding accordingly. Give each flag of group one the corresponding source bit XOR its sign, setting every other flag to one. Repeat these substitutions on copies, and fix the private bits to one. Every target variable is now a constant, a source bit or its complement. Hence a subcube pulls back to a subcube of no greater width or to the empty set. This gives at least the width of the source for all three constructions. This substitution also works on lifts at identical ranges by copying or complementing the **whole** source table and copying its address.

For a concrete specialization take the cubic expander sequence of [WIDTH](../lift-width/width.md) at the revision above. Fix the large external $`M_0`$ of [the degree comparison](application.md), set $m=2$ and $`B=M_0`$, then use the exact-four construction. Both $N$ and $P$ are linear in $n$ with large fixed factors. The source-width pullback gives width $`\Theta(N)`$. The two-address map from $`M_0`$ and the previously stated McGuire degree premise give $`2^{\Theta(N)}`$ rectangle nodes. On the same formulas the identical-range pullback gives $`m^{\Theta(N)}`$ for $`m=\lceil(\log_2 N)^3\rceil`$ by the tradeoff at the source. The full row tree and label partition give the matching upper bounds. At one address distinct possible unique defects at each original vertex force $`\Omega(n)`$ labels, and the upper bound is $`2P-1`$. These results concern the unpadded sequence just constructed. The separate all-length comparison belongs to WIDTH.

## Scope of checks

[Flags.lean](Flags.lean) in Lean 4.19.0 checks existence of a transition, the contradiction for arbitrary flags given totality of the source, the local table identity for every triple and the seven-clause truth table. Run the [face replay](width.md) with `Flags.lean`. The first two axiom reports use `propext`, `Classical.choice` and `Quot.sound`. The triple identity uses `propext` and `Quot.sound`. The arc check has no axioms. [Cost.lean](Cost.lean) covers the single-label lower estimate as described in [switch.md](switch.md).

Run `python3 -B flag_check.py` here for incidence counts on the complete four-vertex graph with two, three and four groups, testing caps $4,5,6,9,33,100$ and the exact-four variant. At four groups the raw counts are 102 and 1,084, becoming 19,512 and 26,016. The local output checks cover 1,024, 2,000 and 5,488 choices of star addresses, selected bits and charges at range pairs $(4,2)$, $(5,3)$ and $(7,5)$. They include partially filled final groups. Global composition, the asymptotics and the DAG implications are hand proofs. No external Lean rebuild, independent confirmation or priority claim.

### Counting all labels together

[Lower.lean](Lower.lean) imports [Cost.lean](Cost.lean). Theorem `TripleCost.lower` checks $`|V|M^3\le72b^3P`$ for arbitrary codes of at most $b$ bits per label. Here $M$ is the cardinality of the address type and $P$ the number of target labels. For each $v$ it assumes a prescribed triple of bits, coverage by some label decoded to $v$ whenever the selected bits equal that triple, and wrong parity at the decoded vertex for every trigger. The [private word and local table argument](switch.md) supplies these hypotheses with $b=km$ by hand. The background off the star can depend on $v$ because each label decodes to exactly one vertex.

The formal counting step plants the prescribed bits at an arbitrary triple of addresses in an arbitrary table. A covering label, the modified table, the triple and its three overwritten bits recover the original vertex, table and triple. This costs a factor eight against `TripleCost.per_label`. The axiom report lists `propext`, `Classical.choice` and `Quot.sound`. Replay from the repository root with the same pinned Mathlib as in [switch.md](switch.md).

```sh
set -e
d="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-gadget"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
python3 -B - "$d" <<'PY'
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import os, sys
d = Path(sys.argv[1])
with TemporaryDirectory(dir=d) as tmp:
    env = dict(os.environ, LEAN_PATH=tmp+':'+os.environ['LEAN_PATH'])
    lean = ['lean', '-j', '2', '-DwarningAsError=true', '--root='+str(d)]
    run(lean + ['-o', tmp+'/Cost.olean', d/'Cost.lean'], env=env, check=True)
    run(lean + [d/'Lower.lean'], env=env, check=True)
PY
```
