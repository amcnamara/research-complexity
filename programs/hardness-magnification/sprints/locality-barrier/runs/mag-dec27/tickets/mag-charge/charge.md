# Charging a shared gate across restrictions

The two-corner trace of [Artsemyeu, §2, equation (4)](https://hexagonmath.org/pdf/2612.02342v2#page=3) works for any two accepted extensions. To add several such estimates, it suffices to bound the total load at **each physical gate**. Even one-bit restrictions of parity preserve the smaller parity problem and can overcount by an unbounded factor. This tests a proposed iteration of the calculation. The published argument uses one pair.

## Destination and two benchmarks

Write $N=2^n$. The input is a complete, arbitrarily ordered but fixed truth table, the threshold is $`n^2`$, and the output is one exact membership bit. Both circuits use free inputs, paid binary AND and OR, paid unary NOT and paid nullary constants, with unrestricted fan-out and depth. Permuting the outer input wires to the library order costs no gates. See [CSLib Basic](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Basic.lean#L29-L33) and [the size premise](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification.lean#L726-L738). Set $g$ to the number of **outer** gates.

* [Artsemyeu, Hexagon 2612.02342v2, Theorem 1 and Corollary 2](https://hexagonmath.org/pdf/2612.02342v2#page=2), manuscript dated December 4, 2026. At $`n\ge13`$, $`n^2\ge12n+8`$. For $`B=(n^2+1)(2\lceil\log_2(n+n^2+1)\rceil+3)`$ the claim is $`210(g+1)+437B\ge422N`$, giving $`(2+1/105)N-(437/210)B-1`$ as a lower bound. The same $B$ bounds the log number of accepted tables by encoding inner circuits.
* [Thistlethwaite, Zenodo 25138478 v3, December 6, 2026](https://zenodo.org/records/25138478), Theorem 1.1, Corollary 1.3 and Definitions 2.1–2.2. The range for fixed integer $`k\ge2`$ there is $`\lceil n^{5/3}\rceil\le s\le2^{n-\lfloor n/k\rfloor}`$. Its $k$ controls the upper cutoff. Taking $k=2$ there includes $`s=n^2`$ eventually. My initial prediction from the opening summary missed the range and the explicit paid De Morgan **inner** option. For the outer full binary basis each De Morgan gate costs at most one gate, using ignored operands as needed, and the output predicate can be identity. Thus the stronger reported asymptotic lower bound applies unchanged to the destination.

```math
\forall\lambda\in\mathbb Q,\qquad
\lambda\lt 2+\frac{\log_2 7-2}{14}
\quad\Longrightarrow\quad
\exists n_0(\lambda)\ \forall n\ge n_0(\lambda),\quad g\ge\lambda N.
```

In particular $`72/35`$ works. Both sources are external preprints with author-reported Lean coverage. These are comparisons, with no local rebuild or independent certification of those papers. Neither coefficient supplies the required growth beyond $`cN(n+1)^c`$ for every positive integer $c$ at the same inner exponent.

## An inequality for concurrent tests

Fix **one** outer DAG. Each test $i$ supplies a nonempty family of accepted full inputs. One example is two extensions that agree on the pins and take complementary values on all free coordinates. Follow each accepting trace backwards on the original DAG, without simplifying away pinned inputs. Starting at the accepting output state, a demanded AND or OR requests the first absorbing operand in a fixed order if available, otherwise both operands. NOT requests its input, constants nothing. States are physical wires paired with their values.

Within a test take unions of states. Let $`d_{iv}`$ count values demanded at gate $v$, $`a_{iv}`$ count distinct operand states it requests, and $`D_i`$ count distinct requested raw states, including a raw output if relevant. Take $`e_{iv}=\max(0,a_{iv}-d_{iv})`$. Every demanded state except the initial one is requested at least once. Therefore

```math
D_i+\sum_v d_{iv}\le1+\sum_v a_{iv},
\qquad
D_i-1\le\sum_v e_{iv}.
```

For nonnegative rational weights $`w_i`$, any pattern of overlaps, and any common bound $L$ on the loads,

```math
\left(\forall v,\ \sum_i w_i e_{iv}\le L\right)
\quad\Longrightarrow\quad
\sum_i w_i\max(0,D_i-1)\le Lg.
\qquad (1)
```

This follows by summing the preceding inequalities in the opposite order. In particular $L=1$ is a sufficient condition for additive charges. No independence, layout, or probability law is used. A lower bound obtained by optimizing these weights needs a guarantee for **every** implementation. Charging separately optimized residual DAGs has no such justification.

At a binary gate, encode the requests by three flags for left absorbing, right absorbing and both nonabsorbing. If these are $l,r,b$ in $`\{0,1\}`$, then $`a\le l+r+2b`$ (operand aliasing can only decrease this), $`d=\max(l,r)+b`$. Hence $`a\le d+1+lrb`$. Two anchors cannot set all three flags. NOT and constants have $`a\le d`$. This recovers the unit allowance for a pair. It fails when one unions three traces. For $`u=x\land y`$ and $`f=(u\lor z)\land\neg(u\land z)`$, the accepted rows $110,011,101$ force all three flags at $u$, yielding $a=4$ and $d=2$. Conversely a single unrestricted XOR would need both operand values on both $01$ and $10$ for a local certificate of value one, giving $a=4$ and $d=1$ already on two inputs. The local inequality uses the ordinary basis.

For any function with at most $`2^B`$ accepted inputs each trace fixes at least $N-B$ coordinates, since fixing the requested raw values forces acceptance by induction on the gates. With $p$ common pins and opposite values elsewhere, a pair has $`D_i\ge 2(N-B)-p`$. This remains valid for MCSP whenever both extensions are accepted. Even if the family retains this bound at many restrictions, (1) still requires control of their common loads. Collapsing all contexts into one union leaves at most $2N$ raw states and can incur the three-flag loss. This ceiling concerns only the raw term. The structural analysis of repeated requests and unused allowance in Artsemyeu's Lemma 3 carries extra information.

## Linear parity control

Take odd $`m\ge3`$ and the odd-parity bit on $m$ raw inputs. A chain or a balanced tree with each XOR implemented as above has exactly $`4(m-1)`$ gates. In test $j$ pin bit $j$ to one. The residual is even parity on $m-1$ bits. Both constant free settings accept, and every trace must read all $m$ bits since any single flip rejects. Thus $`D_j=2m-1`$. Naive addition gives $`m(2m-2)`$, exceeding the implementation size by the factor $m/2$. Even discarding the pinned coordinates would leave a quadratic sum. In both implementations the output AND always has both operands requested at value one, so $`e_{j,\mathrm{root}}=1`$ for every test. The maximum load at unit weights is exactly $m$. Parity is a control for the trace calculation alone.

The same issue arises when using the *sparse* bounds. Artsemyeu's Theorem 6 on the remaining rows needs all projected rank-one probes to lift to accepted tables, plus the sparse count. Arbitrary pins do not guarantee this. For example, for sufficiently large $n$, on any fixed set of $B+1$ rows, some pattern never occurs among the at most $`2^B`$ accepted tables. Thistlethwaite's Proposition 3.4 and §7 instead carry a projected list of required tables inside a projected catalog. An allowed pin mask consumes a slot by prefixing that mask. Private XOR projection uses recovery on the required list. The descent decreases size relative to width on a single sequence, so it never sums sibling restrictions. Neither argument identifies the residual with a fresh exact MCSP slice.

## Checks and provenance

[Charge.lean](Charge.lean) checks the flag inequality, its sharp failure, and (1) with denominators cleared given the cover and load hypotheses. The circuit interpretation and the application to MCSP are handwritten. With the repository's Lean 4.19.0 pin, the first two declarations use no axioms and `pack` uses `propext`, `Classical.choice` and `Quot.sound`. [traces.py](traces.py) checks physical state unions and the two implementations at widths 3, 5, 7 and 9. From the repository root run

```sh
dir=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge
python3 -B "$dir/traces.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin) < "$dir/Charge.lean"
```

[Matsuo, October 8, 2026, equations (12)–(13)](https://zenodo.org/records/23234961) separates formula substitution costs from DAG size. Here the failure is already in stacking traces of one DAG. The direct sources above and [the program record at the start](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/hardness-magnification/LITERATURE.md) informed the test. Local searches included gate elimination, two-corner accounting and sparse MCSP. The academic snapshot had arXiv changes through December 25, 2026 and partial S2AG dated November 10. Citation lookup resolved neither Zenodo record nor the alternate DOI `10.83249/7hgq-hs18`. The local history and DOI vectors were stale and searches there fell back to lexical matching. Priority remains open.
