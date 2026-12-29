# A robust gap under arbitrary fan-out

Use the [printed family](pins.md) with $n$ separately testable pins per side. Let $G$ count all two-input Boolean gates and $c$ all distinct crossing values, including input pins. For every correct separator, every allocation of internal gates and every choice of off-promise outputs,

```math
 2n+1\le 5c+9(G+1-2n). \qquad (1)
```

In particular, if $`G\le 11n/5-1`$ then $`c\ge n/25+1/5`$. This is a linear crossing cost in the full printed length $N$, surviving a ten percent increase in the leading constant of minimum size. More generally $`G\le(2+\delta)n-1`$ gives a linear lower bound for every fixed $`0\le\delta\lt 2/9`$. A budget of $`4n+O(\log^2 n)`$ suffices to reduce the cost to the exact optimum $`\lceil\log_2(n+1)\rceil`$. The constants in (1) are upper estimates of the possible savings from extra gates. The optimal size threshold between the two regimes remains open.

## A tree with free inputs

Consider a Boolean formula with $p$ occurrences of parameters at its leaves. Each occurrence may be any Boolean function of an arbitrary auxiliary input. The other leaves are pins set to nominal constants. Record the functions of the auxiliary input obtained by either leaving the pins unchanged or flipping one of them. The number of different functions so obtained is at most

```math
 B(0)=2,\qquad B(p)=4p\quad(p\ge1). \qquad (2)
```

There is no independence assumption on parameters. They may stand for all incoming wires, with a separate formal bit for every occurrence.

**Induction.** At a subtree keep one Boolean function $x$ of the parameters. The nominal response is $`a(x)`$ for a unary Boolean function $a$. All single changes are covered by the four unary functions of $x$ and a list of at most $`4\max(p-1,0)`$ extra responses. With zero parameters $x$ must be constant. These statements hold at leaves. A unary gate can be composed onto every response. At a binary gate with one parameter-free child, retain the function for the other child. Changing the constant child just changes the unary map on the other nominal response. Changes in the other child's extra list are mapped through the gate with the constant fixed.

When both child parameter counts are positive let the two functions be $x$ and $y$, the nominal responses $`a(x),b(y)`$ and the gate $g$. Use $`f=g(a(x),b(y))`$ as the new function. Propagate the two extra lists separately with the opposite nominal response. The remaining possibilities are

```math
 g(u(x),b(y)),\qquad g(a(x),v(y))
```

over all four choices for each unary operation. At most four distinct truth tables among these lie outside $`\{0,1,f,\neg f\}`$. This finite statement tests independent Boolean arguments, so substituting actual functions cannot create a new exception. The [Lean proof](Responses.lean) checks all 256 triples of operations by kernel reduction. A direct check groups the triples by exception count.

| Extra tables | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Triples | 72 | 0 | 96 | 32 | 56 |

For child counts $i$ and $j$ the new list has length at most $`4(i-1)+4(j-1)+4=4(i+j-1)`$. This proves the induction and hence (2).

**Sharpness of (2).** Use an XOR tree on $p$ different parameters. Above every original node, including each leaf, replace its value $z$ by $`(z\land\neg a)\lor b`$ with two fresh zero pins. Above the resulting root add XOR with a fresh zero pin. A single change at a node forces the value there to zero or one. This removes exactly that subtree's nonempty set of parameters from the XOR and optionally complements the answer. All $`2p-1`$ subtrees have distinct sets of leaves. The remaining two functions are the unaltered whole XOR and its complement. Thus there are $`2(2p-1)+2=4p`$ responses. Sharpness for a single tree does not imply equality in (1).

## From a shared circuit to trees

Prune everything that cannot reach the output and identify repeated copies of the same input pin. Both operations can only decrease the charged resources. Count wire occurrences with multiplicity. The output has no outgoing wires. Write $e$ for the sum over other vertices of the outdegree minus one. If the circuit has $I$ input pins and $W$ wires, then

```math
 e=W-(G+I-1)\le G+1-2n .
```

Indeed $`I\ge 2n`$ by the [two distinguishability tests](pins.md#the-input-pattern-needed-for-the-bounds) and $`W\le 2G`$. Extra input pins only strengthen this bound. Constants can be gates of arity zero or fixed local inputs. A unary gate can also be viewed as a binary operation with an extra fixed local leaf for the purpose of (2).

Cut at every producer that crosses sides or has at least two outgoing wires. Retain that producer as the root of its own tree and replace **each use** by a free parameter leaf in the consuming tree. The original output is also a root. Every other original nonroot now has exactly one parent, every remaining wire is local, and acyclicity makes these monochromatic trees. If $t$ is the number of trees and $P$ the total number of free leaves, then

```math
 t\le c+e+1,\qquad P=t-1+e\le c+2e.
```

There are at most $e$ producers with more than one use. The first wire of each cut producer accounts for $`t-1`$ free leaves and the remaining wires account for exactly $e$. This is where reuse of a physical gate enters the argument. The communication charge still counts that gate only once.

For each Alice tree set Alice's cutoff to $r$, fix all other nondesignated local pins accordingly and give all her designated pins nominal value zero. Use the symmetric convention for a Bob tree. Treat its free leaves as arbitrary inputs, even if this admits inconsistent settings. Every designated pin occurs in exactly one tree, including a cut input that forms a tree by itself. If a tree contains $k$ such pins, its nominal and $k$ single changes must yield $`k+1`$ distinct functions of the free parameters.

To prove this last claim, suppose two of these changes, allowing the nominal case, yield the same function. Apply the appropriate distinguishability test from the printed family. The opposite half is identical in the two promised descriptions under comparison. On the fixed-cutoff side only the pins of this one tree differ. Contracting the trees gives an acyclic network of their roots, since each free input comes from an earlier root on a directed path. Substitution in topological order yields the same root values for the two descriptions, including the output. This contradicts the required bits. It is legitimate to use different fixed-cutoff contexts to count pins on the two sides, because the wiring and allocation are the same throughout.

Thus a tree with no parameters contributes at most one pin and one with $p$ positive parameters contributes at most $`4p-1`$. Some tree has positive parameter count. Otherwise there would be just one monochromatic tree despite necessary inputs on both sides. Summing gives

```math
 2n\le 4P+t-2\le 5c+9e-1 ,
```

proving (1). This uses only the two tests with one fixed local context per side. Arbitrary answers on the other cells cannot help.

## Verification

[Responses.lean](Responses.lean) uses the pinned Lean 4.19.0 with `Std`. The theorem `four` checks the table bound. The lemmas `binary_step`, `compress` and `response_list` prove the induction and list bound including arbitrary constant pins, one variation and arbitrary parameter functions. The theorem `tradeoff` proves (1) from the displayed counting inequalities. All five `#print axioms` reports use at most `propext`, `Classical.choice` and `Quot.sound`. The physical decomposition, the distinguishability argument, conversion from list to cardinality and the XOR example are hand proofs.

```sh
work="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings"
(cd lean && "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true --root="$work" "$work/Responses.lean")
python3 -B "$work/responses.py"
```

The [Python check](responses.py) independently enumerates the 256 triples, tests the XOR examples through twelve parameters, and cuts 192,000 small circuits. The latter use three pins, three gates, distinct operands per gate, both inputs essential at each gate and every assignment of internal owners. There are 24 ordered acyclic shapes with operand order absorbed into the gate and every vertex reaching the output. The test checks the number of different restricted rows and columns against the sum of the capacities of the trees. It tests the accounting on arbitrary shared graphs without assuming that these small circuits are separators.
