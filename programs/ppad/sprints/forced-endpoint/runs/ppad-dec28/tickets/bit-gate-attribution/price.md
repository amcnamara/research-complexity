# Charging two changing signs to one physical circuit

[Switch construction](switched.md) · [Earlier price](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/size.md) · [Corner lemma](Corner.lean) · [Gate accounting](Budget.lean) · [Controls](corners.py)

**Candidate for circuit, conditional on the stated first stage of elimination.** In the [printed setting](switched.md#print-and-available-pins) with $n$ data bits per map, the additional switched tests give

```math
\boxed{\displaystyle
G\ \ge\ \tfrac{11}{2}n-4r-2
\ =\ \left(\tfrac{11}{4}-o(1)\right) N .}
\qquad (1)
```

The asymptotic equality uses the indicated all-width choices of the name parameters. The family has a unique other endpoint on a path of at most five edges, so the same bound holds for the full common-colour promise. The circuit is nonuniform and exact. Charge one per physical binary gate, allowing every truth table, free constants, complemented wires, arbitrary reuse and arbitrary values outside the promise. No gate ownership or communication bound is used.

The [compared result](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/size.md) asks for projections on both sides but uses pairs and triples entirely on the successor side. The additional requirement here is that each successor bit can switch **both** signs of a conjunction of two other bits of either map, except within its row. This gives more tests on the same free data pins. The argument does not assert (1) for just the earlier collection of test inputs.

## The imported part

Use the following first stage of [Paul, Theorem 3, Cases I–IV, pp. 434–437](https://sites.math.rutgers.edu/~zeilberg/EM11/WJpaul.pdf#page=8), also used by [Blum, Theorem 3.1, pp. 340–341](https://sites.math.rutgers.edu/~zeilberg/akherim/blum83.pdf#page=4). The precise internal premise is the **three-gate elimination stage** in [the earlier comparison](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/size.md#eliminate-successor-data-at-three-gates-where-possible), applied to the union of the two sets of data variables. We use that stage up to the appearance of distinct single-entry gates. We do not use the crossing bound or the subsequent count there.

* Every remaining data variable has a setting of the controls projecting to that variable throughout the remaining data cube. Substituting any acyclic function of the other pins for one data variable leaves every requested test omitting it intact. This includes substitutions depending on controls. Take a new minimum circuit after each deletion. Keep all tests on the surviving variables and the original control pins.
* In this setting use the elimination rule that a variable with three or more direct uses, two direct uses, or a single direct XOR-type use can be removed with a **net** saving of at least three gates while at least two variables remain. The net charge includes the replacement XORs in Paul's chain argument. Its dependence tests use a projection of the variable being removed and a surviving projection to rule out a constant output. These projections are available on both maps. All our tests are total on the data cube after fixing only controls. No other query has to be answered by the substituted variable.
* This leaves $s$ data inputs, including $a$ successor inputs and at most $n$ predecessor inputs, or stops at $`s\le1`$. In the latter case $`G\ge3(2n-s)`$ suffices. Otherwise each survivor feeds one AND-type gate. No two share that gate, since one forcing input would destroy the other projection. Give the input and the gate the signs making this **entry** $`E_i=z_i H_i`$. Thus zero kills the entry. Both the static and switched families supply every choice of signs in these new coordinates, also when the switch is complemented.

The imported rule is a proof step with a specified interface. Paul and Blum state lower bounds for their own address functions. Neither paper states (1). What follows is a different count after this step.

## Paths and omitted gates

Cut all edges into entries, treating the entries as independent sources. Let $F$ consist of the paths from these sources to the output in the cut graph. Every entry has such a path. Setting all other surviving data to zero kills all other entries, and the projection still has to pass through. Write $h$ for the number of gates in $F$ other than its $s$ entries. The output is among these $h$ gates since $`s\ge2`$ and killing any one entry leaves another projection.

Let $d$ be the sum of outdegree minus one over the nonoutput vertices of $F$, counting only edges of $F$. A vertex with at least two such successors is a split. Let $u$ count incoming slots of the $h$ gates supplied from outside $F$. After trimming unary gates every such gate has two slots. The outside signals in these slots depend only on controls, since otherwise their producers would also be on paths from entries to the output. Let $b$ count the nonentry gates reachable from entries in the cut graph that have **no** path to the output there. Additional control gates need no charge in the next inequalities.

```math
2h=s+h-1+d+u,\qquad
G\ge 3(2n-s)+s+h+b=6n-s-1+d+u+b .
\qquad (2)
```

For now let the **stops** be every split, the output, and the following extra vertices of $F$. Partition the $b$ gates into connected components ignoring edge directions. For each component, mark as stops all except the topologically last **distinct producer** in $F$ with a wire into that component. Use one fixed topological order of the original circuit throughout. A component of $q$ gates has at least $`q-1`$ internal wires and at most $2q$ incoming slots. It adds at most $q$ stops. Thus the number $t$ of extra stops beyond the output and splits is at most $b$. This accounts for signals used to determine other entries even when those signals have no path to the output after cutting.

Assign each entry to the first stop on its path, including itself if applicable. Before that stop each vertex has just one outgoing edge in $F$. If two different entries have the same stop they first meet at a gate $C$ at or before that stop. Their paths strictly before $C$ are disjoint and contain no stops. In $F$ every path from either entry to the output goes through $C$.

## What a switch can see before two paths meet

Fix any two surviving entries $`i,j`$ with the same first stop, with $i$ earlier in the topological order. When there is a surviving successor bit $k$ outside both rows, use [the switched test](switched.md). In the entry coordinates choose the signs to make the output one just at $11$ when $`z_k=0`$, and just at $00$ when $`z_k=1`$. Set every other data bit to its killing value. The control pins are identical for both settings of $`z_k`$.

**Claim.** In this test the value of entry $`E_k`$ is $`z_k`$ on all eight assignments.

With $`z_k=0`$, the entries other than $`E_i,E_j`$ give constants. We have $`E_i=z_i`$ since its other operand is independent of both variables and dependence on $`z_i`$ is required. We have $`E_j=z_j H_j(z_i)`$, with $`H_j(1)=1`$ by sensitivity to the second bit at the point $11$. In particular both entries distinguish $00$ from $11$. Every gate in $F$ sees either a constant, a unary function of one of these entries before $C$, or a unary function of $C$ at or after $C$. This follows by treating the entry values as sources. No unbranched path can leave either private branch in $F$ before $C$. The output is unary in $C$, so $C$ itself distinguishes the diagonal points.

The other operand $`H_k`$ of the switch entry can be supplied directly by a control signal or a vertex of $F$. It may also be computed by a component of the $b$ gates excluded from $F$. Every producer in $F$ supplying that component except possibly its last one is a stop. If a supply comes from strictly before $C$ on one of the two private branches, it must be this last producer. All earlier supplies to the same component are then constant on the pair. They cannot lie at or after $C$ in the topological order and cannot lie on either private branch. If there is no such supply, all nonconstant supplies are unary in $C$. In either case $`H_k`$ is constant or is a unary function of a bit distinguishing $00$ from $11$.

At **both** these points $`H_k`$ must be one. Otherwise changing $`z_k`$ would leave the sole entry $`E_k`$ unchanged despite a required change of the output. Its side operand cannot depend on $`z_k`$ by acyclicity and the sole direct use. By [the clamp lemma](Corner.lean), $`H_k`$ is therefore one on the entire square. This proves the claim. For example, ignoring a second private signal without marking a stop would be unsafe. With $`C=z_i z_j`$, the output $`C\oplus(z_k[z_i=z_j])`$ implements the switch although the side operand is nonconstant.

## Comparing the two corners

There are two ways we will compare the $11$ and $00$ requirements.

* In the switched test just proved, vary only entry $`E_k`$ as an independent source in $F$. Call a vertex **live** when reachable from $`E_k`$ in $F$, including $`E_k`$ itself.
* If there is no surviving successor variable, use two different settings of the controls for the [static signed pairs](switched.md). Call a vertex live when reachable in $F$ from any of the $u$ slots supplied from outside, beginning at their respective receiving gates.

This is reachability, even when a gate suppresses the change on a particular assignment. For each pair all other data variables are killed, apart from the stated switch. In either comparison a side signal in $F$ independent of both entries can change between contexts only through a live path or, in the static case, an outside slot. Entry operands themselves can depend on both the earlier gates and the controls. We will account for these separately.

In either context the two signals presented to $C$ have the form

```math
A(z_i),\qquad B(z_j H_j(z_i)).
```

Indeed $`E_i=z_i`$ in both contexts and the two branches cannot meet in $F$ before $C$. The later entry may use a signal of the earlier branch in $`H_j`$. The final output is an invertible unary function of $C$ in each context. The function $B$ is nonconstant in both, by dependence on $`z_j`$. In the $00$ context $A$ is nonconstant because $`z_j=0`$ kills the later entry and the output varies with $`z_i`$.

**If $A$ is also nonconstant in the first context**, let $`p,q`$ denote the values of $`A(0),B(0)`$ there and $`p',q'`$ their values in the second. Using $`z_j=0`$ and then the setting of $`z_i`$ that exposes $`z_j`$ gives

```math
\begin{aligned}
 C(p,q)&=C(\neg p,q),&
 C(\neg p,\neg q)&\ne C(\neg p,q),\\[0pt]
 C(p',q')&\ne C(\neg p',q'),&
 C(p',q')&\ne C(p',\neg q').
\end{aligned}
```

The fixed binary table therefore has $`p\ne p'`$ and $`q\ne q'`$. For example the first column forces $`q\ne q'`$. Now the entries at $q$ agree and the other entry in row $`\neg p`$ differs from them, forcing $`p'=\neg p`$ by the last two inequalities. See [the flips lemma](Corner.lean). Each of the two branches needs a changing side input strictly before $C$.

**If $A$ collapses to a constant in the first context**, only its branch necessarily changes as a unary function. In that context the later entry by itself must distinguish $11$ from every other assignment. Since it vanishes at $`z_j=0`$, it is precisely $`z_i z_j`$. Hence $`H_j=z_i`$ in the first context. In the second context $`H_j(0)=1`$, by sensitivity at $00$. In particular the signal supplying $`H_j`$ must change at $`z_i=0`$. This is [the collapse lemma](Corner.lean). Both cases matter. Put $`p=z_i\oplus z_k`$. The expression $`(p z_k)\oplus(z_j p)`$ implements the desired switch with a constant first branch when $`z_k=0`$. Assuming two sign changes here would be wrong.

## Counting several leaves in one region

Trace backwards from each stop until reaching entries, outside input slots, or earlier stops. Use a separate port for every incoming edge from an earlier stop. The result is a binary tree because internal vertices cannot split before their stop. If an entry is itself a stop, its region consists just of that entry. The trees partition the nonsplit interiors. A leaf to be counted is an entry assigned to this stop, except for the omitted row specified below.

A **live port** is an incoming edge from a live stop. In the static comparison also include the outside slots. In the switched comparison include a single start at $`E_k`$ in its own region. A live subtree contains such a port or start. In a comparison between two leaves, a changing side input along a private branch needs a live port in the side subtree. The earlier and later entries of the tested pair are the starts of the private branches, so any variation in $`H_j`$ alone does not make $B$ change. Data leaves other than the pair and the switch have constant entry values in that comparison.

**Tree bound.** A subtree with no live port contains at most one counted leaf. In a live subtree the number of counted leaves is at most its number of live ports plus the number of exceptional bottom pairs defined below.

For the first assertion a pair would have no changing side input before its meeting, whereas $A$ must either flip or cease to be constant. For the second, induct up the tree. A single counted leaf in a live subtree is covered. A merger of two live subtrees adds their bounds. A side with no counted leaves needs no charge. The only issue is a live child containing one or more leaves meeting a child with one leaf and no live port. Call the meeting gate $C$ and the solitary leaf $j$.

Compare $j$ to **each** leaf $i$ of the live child. The side of $j$ cannot change as a unary function of its entry. By the two cases above $j$ must be the later entry, and the branch from $i$ must collapse in the $11$ context. For every $i$, the same physical operand $`H_j`$ must carry $`z_i`$ in that context. There must therefore be a **single** producer $V$ of $F$ lying on every path from those leaves to, but strictly before, $C$.

To justify this last inference, no path can leave a private branch in $F$ before $C$ and no signal at or after $C$ can feed $`H_j`$, by acyclicity. All other entries are fixed in each comparison except $`i,j`$, with the switch clamped when applicable. If the operand comes directly from $F$, take that producer. Otherwise its component outside $F$ can use only its last boundary producer from any of these private paths, since all other boundary producers are stops. That last producer is fixed by the wiring independently of which pair is tested. The statement follows.

In each comparison the signal at $V$ is nonconstant in $`z_i`$ in the first context, as needed to supply $`H_j`$. It must also be nonconstant in the second context since the private branch reaches $C$ nonconstantly there. Along the path **strictly after** $V$ and **strictly before** $C$ a side signal has to change. Otherwise the same unary map applied to a nonconstant bit would give a constant in just one context. Fix one such comparison. This supplies a live port outside the subtree rooted at $V$, which contains all counted leaves of the live child.

If the subtree at $V$ is live, apply induction there and spend this extra port on $j$. If it is dead, it has exactly one counted leaf $i$. Here $`H_j`$ must change at $`z_i=0`$ even though $V$ does not. Hence $`H_j`$ cannot be supplied directly by $V$. It uses a component of excluded gates, whose last boundary producer is $V$. Count one **exception** for this bottom pair. The subtree at $C$ contains exactly these two counted leaves. In the induction, exceptional subtrees are disjoint. They use distinct components because the last producer of a component lies in only one such private subtree. This proves the tree bound.

## Paying for the exceptions

In the static case the number of exceptions $e$ is at most $b$. In the switched case let $`t_0`$ count extra stops that are **not** live. Then

```math
t_0+e\le b .
```

Indeed in each exceptional component at least one of the boundary producers **other than** $V$ is live. With $`z_i=z_j=0`$ the operand $`H_j`$ changes, $V$ does not, and external controls are fixed. Only a signal reached from $`E_k`$ can account for the change. This additional producer is among the marked ones. A component with $q$ gates therefore contributes at most $`q-1`$ nonlive extra stops if exceptional and at most $q$ otherwise. A producer marked twice, or already counted as a split, can only decrease the cost. This is why the counting rule leaves the last boundary producer available.

For an example of the exceptional mechanism, use $`H_j=z_i\oplus z_k`$ from a gate outside $F$, and let $C$ compute the XOR of $`(\neg z_i)z_k`$ and $`z_j H_j`$. The first branch collapses at zero, while the later operand changes using the extra gate. A charge for physical wires of $F$ alone could overlook this effect.

## Price on both maps

Let $p$ now be the number of actual splits. Then $`p\le d`$ and the total number of stops is $`p+t+1`$. The output is always a stop. In the static case the sum of live ports is at most $u$ plus the number of outgoing edges of live stops. Each live stop contributes its outdegree minus one in addition to one port, except that the output has none. Every nonlive stop contributes capacity one. Thus for $`a=0`$,

```math
s\le p+t+1+d+u+e\le2d+2b+u+1 .
```

Suppose $`a\ge1`$. Choose $k$ among surviving successor entries whose **first stop** is latest in the fixed topological order. Omit its entire row from the counted leaves, at most $4r$ data bits in all. Every remaining pair has the required switched setting for this $k$. Use the tests separately. The marks, stops and reachability are features of the same circuit throughout. Write $`d_0,d_1`$ for excess fan-out at nonlive and live stops respectively, with $`d_0+d_1=d`$.

The first stop of $k$ is the earliest live stop. Its region has one start and no incoming port from a live stop. No exception can occur there since that would require a live marked producer strictly earlier than its meeting, as shown above. Thus it has at most one counted leaf. Every other first stop of a counted successor entry is earlier, hence nonlive. Each nonlive stop contains at most one counted leaf. The output is live, so

```math
a\le 4r+1+d_0+t_0.
```

For the total count, sum the tree bound. The outgoing edges from all live stops number the live stops minus one plus $`d_1`$, since the output is live. Include the single start, the omitted row, and the exceptions. With one leaf allowed at each nonlive stop this gives

```math
s\le4r+p+t+1+d_1+e .
```

Adding the two inequalities and using $`t\le b`$, $`t_0+e\le b`$ gives

```math
s+a\le 8r+2+2d+2b .
```

The static bound and this bound both imply from (2)

```math
G\ge 6n-\tfrac12(s-a)-4r-2\ge\tfrac{11}{2}n-4r-2 .
```

The last inequality uses only the number of surviving predecessor inputs. For the earlier layout this adds $`n/2`$ gates to the [earlier displayed bound](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/size.md), at the same $`n,r`$. The cost remains linear. There is no claim about the optimal crossing tradeoff or a lower bound for uniform polynomial time.

## Checks and remaining dependencies

[Corner.lean](Corner.lean) checks the two local truth-table cases and the diagonal inference with no axioms. [Budget.lean](Budget.lean) checks the slot bound for a component, the capacity sum and final arithmetic from the displayed counting premises. Its reported axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. The structural elimination premise, the graph and path arguments, placement of the marks, and tree induction are outside these formal results. [corners.py](corners.py) checks 32 noncollapsed and 64 collapsed local configurations, the two bypass examples, 12 diagonal controls and 306,171 price settings. It makes no global circuit search. The [printed test](switched.md#verification-scope) is separate. Use Lean 4.19.0 with the following mathlib.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution
python3 -B -Werror "$d/corners.py"
test "$(git -C ../math/.lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
(cd lean && export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" &&
  for file in Corner Budget; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done)
```
