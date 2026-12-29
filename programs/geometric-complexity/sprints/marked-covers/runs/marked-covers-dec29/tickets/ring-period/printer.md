# The reflected printer has least positive even parameter 60

This is a second minimum, for the specific [reflected printer](../one-filling/proof.md) at `99227fa4c09bfe7ecdf8caad4b58339b8cbc9523`. Require the same top tuples after its fixed stabilization, and the natural oriented rings on the matched covers through degree five over the three prime fields of orders two, three and five. Within its positive even parameter domain the successful parameters $T$ are precisely the multiples of **60**. This does not impose a lower bound on other coordinated constructions.

Every changed exponent differs from the source by a multiple of $2T$, so [the slot result](upper.md) proves sufficiency. Also, for the **same** source, increasing $T$ by $60$ changes each output exponent by a multiple of $120$. The differences are $240$ in the prefix, $`60(2e-4)`$ at reflected exponents for prefix letters $e$, and $-120$ or $-240$ in the center. Therefore every top tuple and its oriented ring on the output are preserved under this increase. A failure at one even residue in the range $2$ through $60$ suffices to exclude the entire residue class.

## One fixed input for all exclusions

With the convention of [the six-plat check](obstruction.md), start on **eight** strands with adjacent caps, top port one down, literal word and upper colors

```math
(-1,2,1,-3,4,3)^5(2,3,3,2,6),
\qquad (21435,42513,15432,15432).
```

No width change occurs. The last five letters are part of this input. The first four of those letters change the position of the lower arcs without changing their endpoint permutation. The last letter is the right curl, so the closure is a knot. The first three upper labels already act transitively. The signed walk checks lower closure, preferred longitude equal to the meridian permutation, and the filling relation. Here $b=4$, $L=35$ and the exponent sum is $15$, so the printer has $`2042T+15`$ literal crossings.

[printer.py](printer.py) emits and reads back the full crossing list at every positive even $`T\le 60`$. It walks every letter on the specified tuple. At all 28 values outside $`\{30,60\}`$ the very **first** bottom pair has nonidentity product. At the two remaining values the tuple gives a filled connected cover.

## Binary certificate at the two closing values

The replay lifts the four cap relations and the preferred surgery relation, from each starting sheet in increasing order. It stores chains modulo four as two masks with a carry. The tree of [the slot certificate](obstruction.md#the-relation-matrices) is unchanged. The eleven columns there are followed by the five edges of the fourth generator, ordered by sheet. Thus there are 25 rows on 16 variables. The rank modulo two is 14 in each case.

| Diagram | Crossings | Rank of the degree-one square |
|---|---:|---:|
| Input | 35 | 0 |
| $T=30$ | 61,275 | 1 |
| $T=60$ | 122,535 | 0 |

Here are cochain columns in digit notation. Both binary columns are in the kernel in all three cases. Their displayed lifts work on the input and at $T=60$.

```text
binary              lift modulo four
1100110001101100    3100310003103100
0111011100010001    0133013300212001
```

At $T=30$ the first lift works. The sum of rows $`1,3,7,10,11,13,21,25`$, numbered from one, is $`(2,2,2,2,0,2,0,2,2,2,0,0,0,0,0,0)`$ modulo four. This is even and pairs to two modulo four with the second binary column, preventing **every** lift. Thus $T=30$ already fails for abstract ring preservation. The evidence is a finite Python calculation with the printed words and the stated rank and lifting tests. The Lean certificate in the slot proof covers its separate six-strand test only.

## Replay

Use Python 3.12 or later from the root. The Git check pins the other published evidence used by this script. The shared helper in [witness.py](witness.py) takes the actual number of matrix columns for both the eight- and six-strand tests.

```sh
t=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets
d="$t/ring-period"
rev=99227fa4c09bfe7ecdf8caad4b58339b8cbc9523
git diff --exit-code "$rev" -- "$t/one-filling/filling.py" "$t/planted-orbit/transport.py" "$t/planted-orbit/trace_check.py" "$t/cover-products/cycles.py"
PYTHONPATH="$t/planted-orbit:$t/one-filling:$t/cover-products" python3 -B "$d/printer.py"
python3 -B "$d/witness.py"
```
