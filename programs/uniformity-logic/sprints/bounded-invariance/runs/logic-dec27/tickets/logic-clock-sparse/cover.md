# Many windows on separate accepting runs

CLOCK · [clock register](../../../../../../OBLIGATIONS.md) · structural obstruction to a counting argument

**Claim.** A fixed binary deterministic one-way two-head automaton can use at least $`(1-o(1))2^d`$ different full length-$`d`$ intervals on raw accepting runs of peak $d$, for infinitely many $d$, with **no eligible lengths** at the unit coefficient. On each fixed header at most one continuation can accept. The paths even have mutually disjoint intervals at the cell boundaries of the paired scan. Thus one cannot obtain a little-oh estimate simply by bounding the union of usable records on all raw accepting runs without a pump. What matters to the unit question is the length of **one** such run. The [subunit argument](bounds.md) needs only a bound on one run.

## The paired scan

Use cells of three bits $`(a,x,u)`$, in that order. A mark means $`x=1`$, and $u$ is its payload bit or the free bit on an unmarked cell. Move both heads to the first bit. The leader alone reads through the first mark. This uniquely delimits a seed of $n$ cells, stored as the space between the heads. The last addend bit must be one and the preceding addend bits must include both zero and one. There is no test on the seed payloads. In particular $`n\ge3`$. Begin with carry $`c=1`$, remember the payload of the last mark seen by the leader, and have no pending prediction.

Hold separation $`d=3n`$. Read old and new cells in pairs until leader EOF. The addend bit is copied. For an old $x$ and new $y$ require

```math
x+a+c=y+2c',\qquad y,c'\in\{0,1\}.
```

The new carry is $`c'`$. At each old mark validate and clear any pending prediction of its payload. For a new payload $v$ use the following rules, with $l$ the last marked payload already read by the leader.

* If $`x=y=1`$, predict that the next mark read by the trailer will carry $`f=1\oplus u\oplus l\oplus v`$.
* Otherwise require $`v=u`$. Keep any outstanding prediction.
* At a new mark replace $l$ by $v$ after the preceding tests.

At leader EOF check carry one and scan the entire remaining queue with the trailer. Its first cell must have $`a=x=1`$ and must pass any pending prediction. Require every other cell there to be unmarked. Accept then. Reject missing bits, partial cells and failed tests. These are all deterministic finite checks. The gap counts both markers, the last paired move and the trailer scan.

### Why this particular test cuts a cycle

Whenever $`x=y=1`$, the next mark in the trailer stream exists among the still unread cells through the newly supplied cell. An accepting run checks it even if the paired scan has ended. If there is an intervening mark, the first and last intervening payloads $`f,l`$ are independent of the popped and appended bits as **coordinates**. They can be the same coordinate as each other. For the fixed middle string the unique valid map

```math
u\longmapsto v=1\oplus u\oplus l\oplus f
```

is a permutation. If there is no intervening mark, the last mark at the leader was exactly the old one, so $`l=u`$. The next one at the trailer is exactly the new one, so $`f=v`$. The equation now asks for $`v=1\oplus v`$. No continuation through this replacement can ever accept. This uses equality forced by one physical tape, with no bit read twice by the same head.

Call a cell boundary a **cut** when the queue starts with a marked cell of addend one, all other cells are unmarked and the carry is one. The EOF test demands a cut. Below we show that in the base dynamics ignoring payloads, every replacement of a sole mark by a mark is such a cut. Thus the first cut is forced. Up to it the payload vector undergoes a permutation at every step including a rotation when paired with the new bit. Predictions are checked at the correct time by the scan. This is a test for **forbidden continuation**, with EOF certifying the actual exit. Guessing an internal reset on the strength of equal payloads would be unsound. For example a middle mark can have the same payload as the old mark.

## The arithmetic of the base dynamics

Regard the $n$ old addend bits and $n$ old mark bits in queue order as little-endian integers $A$ and $X$. Put $`H=2^{n-1}`$, $`M=2^n-1`$ and $`V=X+c`$. Addends have at least two ones and at least one zero in every rotation, so $`2\le A\lt M`$. Consider the states with

```math
1\le V\le M,\qquad c=[V\le A],\qquad X=V-c .
```

Over $n$ steps add the unchanged digits of $A$ to the successive old bits of $X$ with the carry propagated, giving

```math
X'+(M+1)c'=V+A,\qquad
V'=X'+c'=
\begin{cases}
V+A & V+A\le M,\\[0pt]
V+A-M & V+A\gt M .
\end{cases}
```

This gives $`c'=[V'\le A]`$. In fact every single step preserves the displayed state convention. For a direct check write $`X=2z+x`$, so $`X_{\rm new}=z+Hy`$. Then

```math
2V_{\rm new}=V+a+My .
```

Hence $`1\le V_{\rm new}\le M`$, since the only upper extreme to exclude is $`2M+1`$, which is odd. Every state in the convention is reached after $n$ steps from another one, by subtracting $A$ in the displayed lap calculation. Shift such a history by one step. Its first new value still lies between one and $M$, and the lap calculation uses only this range for its input, so its endpoint satisfies the convention as well. The lap permutation also makes the single step a permutation of these states.

A sole leading mark means $`X=1`$, forcing $`c=1`$ since $`A\ge2`$. This is precisely $`V=2`$. The next mark bit equals $a$, proving the cut characterization. From a cut the base step would give $`X_{\rm new}=H`$, carry one and an addend whose high bit is one. Conversely each seed has this form with $`A\ge H+1`$, hence is in the convention and immediately follows a cut by rotating back the addend. It follows a finite permutation path until the next cut.

Every base period divides $`nM`$ by the lap calculation. An accepting word, including the seed, has length

```math
m\le3(n+nM)=3n2^n\lt2^{3n-1}-1\quad(n\ge3).
```

Thus every such word fails the unit cap. A departure from the forced sequence cannot help. It violates a base or payload test before acceptance, or tries to cross a cut and then contradicts the next payload check.

## Counting the union

Take a prime width $n$. For any $A$ coprime to $M$ in our family the lap map visits all $M$ values of $V$. The $n$ phases have distinct addend rotations since $A$ is nonconstant and $n$ is prime. This base cycle encounters a cut for each phase with low addend bit one. Splitting it after every cut partitions the whole cycle into seed-to-cut paths, including both endpoints of each such path. For each base vertex reached this way the $`2^n`$ seed payload vectors give **all** $`2^n`$ possible payload vectors there. Indeed each non-cut transition in the path is invertible on them. Distinct base vertices already have distinct pairs $`(A,X)`$. For fixed $A$, the possible $X$ are $`0,\ldots,A-1,A+1,\ldots,M`$.

For completeness, a prime divisor $p$ of $M$ has $`n\mid p-1`$. Multiplication by two on the nonzero residues modulo $p$ has orbits of length exactly $n$ since $n$ is prime and two is not one modulo $p$. Thus $`p\ge n+1`$. There are at most $`n/\log_2(n+1)`$ distinct such divisors since their product is at most $M$. The fraction of the integers from one through $M$ divisible by any of them is at most the sum of their reciprocals, at most $`n/((n+1)\log_2(n+1))`$. Discarding also the constant words and the $n$ singleton addends leaves $`(1-o(1))2^n`$ allowed coprime addends. Multiplying by $M$ and $`2^n`$ proves the claim on the full intervals at aligned cell boundaries. One can discard the last cut of each path if a fresh *bit* is required after the interval. At most $`2^{2n}`$ intervals are lost.

This calculation does not concatenate those paths. Each starts with a fresh seed. In particular it cannot replace the missing estimate on [one four-letter path](four.md).

## Checks

[Gate.lean](Gate.lean) checks the contradictory equation, unique solution and inversion, the single-step identity, the lap calculation given the addition equation, and the characterization of the value two. Lean 4.19.0 at trust zero printed subsets of `propext`, `Classical.choice` and `Quot.sound`. The paired-scan implementation, arithmetic over a lap, permutation partition and counting argument are hand proofs.

[cover.py](cover.py) compares a generator using the whole queue with the pending-bit verifier on the letter stream. It tests every allowed seed including payloads at widths three through six, checks both attempts to cross the first cut up to the next cut, and changes each paired payload separately through width four. At widths three through eight it sums base path vertex counts for the coprime addends and compares with the formula.

| $n$ | Base vertices for coprime addends | All tested payload paths | Distinct records over those paths |
|---:|---:|---:|---:|
| 3 | 21 | 16 | 168 |
| 4 | 60 | 96 | 1,696 |
| 5 | 775 | 448 | 24,800 |
| 6 | 1,890 | 1,920 | 171,456 |
| 7 | 15,113 | — | — |
| 8 | 30,600 | — | — |

```sh
dir=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-sparse
python3 -B "$dir/cover.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$dir/Gate.lean")
node graph/github_math.cjs "$dir/cover.md"
```
