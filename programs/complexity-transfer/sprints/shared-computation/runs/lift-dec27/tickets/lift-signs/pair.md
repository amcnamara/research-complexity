# A two-sign switch that survives exact regularization

**Construction lemma.** Start with any contradiction $S$ on $u$ used variables with $m$ binary or ternary clause occurrences and $`\ell`$ literal occurrences. Variables within each clause are distinct and $`m\ge2`$. Add a four-clause block and $b$ disjoint satisfiable binary clauses. For each $`0\le j\le174`$ we obtain two deletion-minimal contradictions $`F_E,F_H`$ on exactly

```math
N=435m+60\ell-15u+2190+525b+12j
```

variables. Their ordered lists of $4N/3$ ordered triple scopes coincide. Every variable appears four times. Two positions on a **single variable** exchange signs. All other signs are unchanged. The same simultaneous filling by signed original bits and constants projects both formulas to their respective starting lists.

For full binary Index let $D$ count the minimum number of physical nodes of a rooted binary rectangle cover DAG, including terminals, returning any violated clause. Then

```math
D(F_E)=O(N),\qquad D(F_H)\ge D(S).
```

These statements are unconditional. The supervisor suggested the disjoint block and the choice of the two chain heads. The other ingredients come from the [simultaneous construction](https://github.com/amcnamara/research-complexity/blob/d56ba56c2e9cb65f9845a699173c9dc08f791c95/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-minimal/minimal.md) and its [binary DAG transfer](https://github.com/amcnamara/research-complexity/blob/348a2a18a9138e7a22776c01117b1f71422e6c81/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-projections/transfer.md). We specify the coupled choices, the extra lengths and the assumptions used below.

## The switch

Describe a clause by its **violation**, a conjunction of tests fixing its variables to the unique falsifying pattern. Use two new variables $y,x$ in that order. Before $S$ place four binary occurrences forbidding

```math
E:\quad 11,\ 10,\ 01,\ 00,\qquad H:\quad 10,\ 10,\ 01,\ 00.
```

Only the second test of the first occurrence differs. In $E$ the block alone contradicts. In $H$ it permits $11$. The temporary duplicate is intentional. Each occurrence gets its own guard and its own label. In both lists also append $b$ positive binary clauses on fresh disjoint pairs. Call the resulting lists $`T_E,T_H`$. Their counts are $`m'=m+4+b`$, $`\ell'=\ell+8+2b`$, $`u'=u+2+2b`$.

For either list use three switches $`A,B,H_0`$, guards $`g_i`$ and bits $`Y_i`$. A jump is a disagreement between $`Y_i`$ and $`Y_{i+1}`$ with $`Y_{m'+1}=1-Y_1`$. A jump always exists. Use the following forbidden patterns, writing $`R_i`$ for the original violation. Include each indicated orientation and value separately.

| Group | Forbidden pattern |
|---|---|
| Off | $A=B=0$ |
| Main | $`A=g_i=1`$ and $`R_i`$ |
| Test | $`A=g_i=1`$, $B=0$, one specified test of $`R_i`$ fails |
| Selection | $A=1$, specified jump at $i$, $`g_i=0`$ |
| Equality | $B=1$, specified disagreement of $`g_i,H_0`$ |
| Agreement | $A=0$, $B=1$, specified jump at $i$, $`g_i=H_0`$ at a specified value |

At $AB=00$ use Off. At $10$ a jump forces its guard on and the tests force Main. At $01$ the jumping guard cannot both agree and disagree with $`H_0`$. At $11$ all guards must equal $`H_0`$ and one is on, so the original contradiction applies.

For a private witness, take a unique jump of the chosen orientation by a constant prefix followed by its complement. At $00$ only Off fails. At $10$ all guards off isolate Selection. Turning on just the jumping guard isolates Main or the specified Test by matching all the original tests or missing only the indicated one. At $01$ set all guards to $`H_0`$ to isolate Agreement, or flip just the jumping guard to isolate Equality. None of these witnesses depends on uniqueness of an original clause.

## Coupling the two signings

**Splitting.** Pad Off by both values of one fresh bit. For a forbidden pattern of length $`k\ge4`$ take $k-2$ successive blocks with two tests at the ends and singleton interiors. Each resulting triple requires its own block and the descent $`z_{i-1}=1,z_i=0`$ with fixed endpoints one and zero omitted. Split variables are private to their group. A matching pattern gives a failed triple at a descent for every setting. On a private assignment put the only descent at the desired block in that group and at a mismatching block everywhere else. Triples already of length three stay unchanged.

Order the groups by occurrence and test position, independent of the test value. Order Main with first original test and switch $A$ in the first block, then the guard and remaining original tests. For the changed binary occurrence its blocks are $`(y,A),(g_1,x)`$ where signs are implicit. In the changed Test use $`(x,A),(B,g_1)`$ with the opposite test on $x$ and the test $B=0$. All other group orders are fixed. Thus exactly two post-split triples change, each once. Their remaining variable pairs are disjoint.

For the simultaneous filling put all guard-stage auxiliaries at one. Put every Main split variable equal to the value of the first original test, unchanged because the edited test is second. This kills every Main triple except the last, whose violation equals $`R_i`$. Every other split group has a fixed mismatch on an auxiliary test. Choose its unique descent there, in particular in the second block of the changed Test. Choose the pad constantly. This gives identical signed substitution maps in both versions. The split formula has

```math
M=2+22m'+3\ell',\qquad v=u'+15m'+2\ell'+4
```

triples and variables respectively, by counting blocks and boundaries in the table.

**Occurrence chains.** At each variable use one chain for each falsifying value. Both groups occur by minimality, since a pure literal would let an assignment satisfying the remaining clauses extend to satisfy everything. Keep the first test on the representative. Use a fresh bit tested for one at every later occurrence, and require each successive implication starting with the representative test.

Before copying, each of the four block occurrences contributes one $x$ test in Main and its opposite in Test. There are no other $x$ tests. Put the two edited positions first in their respective value chains. In each construction there remain exactly **three unchanged positions per value**. Keep those tails in the same order, assign all fresh bits by value and tail index, and order implications by the value they propagate. The tails and the two outgoing antecedents $`[x=0],[x=1]`$ are unchanged. The two head positions still use the same representative in both signings. The representative uses exactly four slots, the two exchanged heads and two fixed antecedents. All other chains can use exactly the same orders. This step preserves common scopes and the signed filling by repeating each chain's first test.

**Length adjustment.** Subdivide one unchanged implication with $j$ new intermediate chain bits. This leaves the number of copied occurrences unchanged. There are now $`e=3M-2v+j`$ links. For each implication $`p\Rightarrow q`$ require $`\neg p\lor q\lor\neg t`$ with private $t$ and the six [Berman–Karpinski–Scott clauses, §2.1](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3). In the [pinned display (5)](https://github.com/amcnamara/research-complexity/blob/d56ba56c2e9cb65f9845a699173c9dc08f791c95/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-minimal/minimal.md#one-directed-chain-per-sign) the four other private bits are ordered $A,B,C,D$ locally. All ones work. At $t=0$ the last two clauses force $A=0$, then $B=C=0$ and the requirements on $D$ conflict. In display order the four-bit words `0100`, `0010`, `0001`, `0000`, `1011` and `1010` isolate the six failures at $t=0$.

A violated representative triple propagates to its copy or yields a broken link, so no arbitrary assignment escapes. A private witness of a triple extends by copying first tests and setting enforcers to ones. To isolate a link, take the private witness of the occurrence it feeds, using the next actual occurrence for a subdivided link. Give this chain a unique drop at that link. The occurrence is repaired. Changing a copied test from one to zero creates no new violated triple. All other links hold. Keeping all enforcers one isolates the implication, while switching just its $t$ off allows the six individual witnesses. In the simultaneous filling intermediate bits repeat the first test and all enforcer bits are one.

**Deficit repair.** There are $v+6e$ bits and $M+7e$ triples before repair. All occurrence counts lie in $`[2,4]`$, including two for each new intermediate. To add a use to the variable of literal truth value $X$ in a clause with truth values $X,Y,Z$, introduce bits $u,w$. On their four words $00,01,10,11$ require $Z,Y,X,X$ respectively, one clause per word. Only the variable of $X$ gains one occurrence and the new bits have four. A false clause produces the selected failure, so one may isolate any descendant of a private failure. For a satisfied clause use $`u=X,w=Y`$. This very filling makes only the $00$ violation potentially survive, equal to the previous one.

Assign repair targets by unsigned variable and ordered position. Whenever the distinguished representative $x$ is present reserve **slot $Z$** for it. It is already full and is never a target. Thus every edited position has exactly one descendant, both helper values are unchanged and further repairs retain this invariant. The two final edited triples share exactly $x$. There are $`f=4(v+6e)-3(M+7e)`$ repairs. Therefore

```math
N=v+6e+2f=30M-15v+12j=435m'+60\ell'-15u'+12j.
```

These counts include all representatives. Every final clause has three different variables, every variable occurs four times, and the clauses are indispensable, hence no two signed clauses coincide. Parallel unsigned scopes are permitted. For any excess $`L\ge2088`$ divisible by three, take $`j=44(L/3)\bmod 175`$ and $`b=(L-12j)/525`$. Since $`4\cdot44\equiv1\pmod{175}`$, these are admissible integers.

## Physical graphs and sharp distance

For $H$ fix the binary block at $11$ and the extra pairs at $11$. Map the input of $S$ through the simultaneous filling. A signed bit uses its source address and the entire source table with the required polarity, and a constant uses a fixed address and constant table. Each final violation on this image equals a particular source violation or is impossible. Pulling back every rectangle preserves the full root, each binary cover and every merge. Relabel the sinks. This proves the claimed lower comparison for every redesigned DAG.

For $E$ the original search takes constant size by reading the two block variables and returning the corresponding forbidden pair. Use the [arbitrary-helper graph](https://github.com/amcnamara/research-complexity/blob/348a2a18a9138e7a22776c01117b1f71422e6c81/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-projections/transfer.md#graph-on-arbitrary-rows-and-tables). Each test splits first on the row address and then on the corresponding column bit. Retaining a constant number of these tests and addresses costs a constant number of rectangles per state. For switches $00$ use Off. For $10$ or $01$, and for $11$ with $`H_0=0`$, scan to a jump, retaining first and current values and addresses. The case rules above then return a violated group after constantly many more tests. At $`11,H_0=1`$ use the constant block, reporting Equality if its guard is off. Read the bounded split bits to find the violated triple on representatives.

If the copied triple does not fail, some chain position is false despite a true first test. Walk backward until a true predecessor is found. Share this walk by chain, position and the two endpoint addresses, retaining just the true and false endpoint tests. Each step decreases the position and each such physical state costs constantly many nodes across all entries, including multiple drops and subdivided links. Inspect the private link bits on a break. Finally descend through the selected repair words. Each pre-repair triple has at most six repairs among its descendants since its old variables have deficits at most two and fresh ones are full. All children cover their incoming rectangle, including after forgetting restrictions at a merge. Thus all phases together cost $O(N)$ physical nodes for unrestricted helpers.

**Sharpness.** Any edit confined to a single clause of a deletion-minimal contradiction that flips at least one literal makes the old private witness satisfy every clause. Distance one is therefore impossible. The pair above attains distance two and preserves even the two polarity counts at every variable.

## Reproducible checks

[Signs.lean](Signs.lean) checks the one-clause obstruction and the local repair semantics. Its `distance` theorem starts from the four paired positions at the representative and unchanged other positions. It proves exactly two differing positions, exactly four representative uses, and exactly one occurrence of each paired sign after arbitrary coupled padding, concatenation and permutations. The chain order producing this hypothesis and the graph proof are hand arguments.

[align.py](align.py) uses the published private-witness constructor on small source controls of widths two and three. It requires the stock constructor's bounded occurrence test only on those controls. No such numerical cutoff is needed in the proof. It adds the chosen chain subdivisions before the final repair and checks every final clause in isolation, all scopes in order, both simultaneous images, and every table on the five variables of the changed triples. The stock constructor prints intermediate counts **before** subdivision.

| Extra link bits | Variables | Clauses per signing | Binary tuple ports | Edited clause indices, zero based |
|---|---:|---:|---:|---|
| 0 | 4,380 | 5,840 | 46,720 | 21 and 39 |
| 1 | 8,127 | 10,836 | 86,688 | 21 and 39 |
| 174 | 6,993 | 9,324 | 74,592 | 21 and 39 |

All 175 length residues passed the arithmetic replay. These finite instances test alignment and private witnesses. They do not estimate the asymptotic hardness.
