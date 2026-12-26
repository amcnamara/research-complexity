# At linear arity a raw bit can disappear

The [raw-output necessity](force.md#two-consequences) has a genuine arity limit. On the complete eligible support it applies with $`V=O(v)`$ for every $`a=o(v)`$. Here is a map of arity $`v-1`$ with no raw occurrence of a designated edge, exact on **all** layers, at $`V=O(v)`$ on that support. It also works at $`V=O(v\sqrt{\ln v/\ln\ln v})`$ on every support in the stated sparse forbidden class. The latter is the known upper order. This example does not show how to obtain linear enlargement on the distributed supports.

## Two tests and one substitute vertex

Fix distinct old vertices $`i,j,t`$ and write $e$ for the bit on $`\{i,j\}`$. Form

```math
s=\bigwedge_{u\notin\{i,t\}}x_{tu},\qquad
y=e\lor s,\qquad z=e\land x_{ti}. \qquad (12)
```

Test a proposed old $k$-set $S$ as follows. Require all its internal edges other than $`\{i,j\}`$ by their raw bits. If both $i$ and $j$ are selected, require $y$ when $`t\notin S`$ and $z$ when $`t\in S`$. Otherwise neither is required.

Every old clique passes this test, since the extra bit in $z$ is already present when all three vertices are selected. Conversely, a passing set with a missing internal edge must be missing just $`\{i,j\}`$, so $`t\notin S`$ and $`s=1`$. Then $`(S\setminus\{i\})\cup\{t\}`$ is an old $k$-clique. Its retained pairs were checked directly and its new pairs follow from the star. Hence existence of a passing set is exactly the old bit.

## All outputs and the cost

Keep one raw copy of every other label. From their remaining copies use the $`v-2`$ bits of the star in (12) in a balanced AND tree. Each internal comparison passes the AND upwards and keeps the OR as an output. Compare the final star against one copy of $e$, yielding $y$ and $`e\land s`$. Separately compare the other copy of $e$ against the remaining copy of $`x_{ti}`$, yielding $z$ and $`e\lor x_{ti}`$. All untouched wires pass through. This is even a comparator network on the original doubled wires. The comparisons are disjoint within each layer.

There are $`2n`$ outputs of total weight twice the input weight. The $`v-3`$ internal comparisons and two final comparisons cost $`2(v-1)`$ binary gates. The largest essential arity is $`v-1`$, attained by $y$. Since all inputs in its star are distinct from $e$, each can be made pivotal.

Only $z$ and $`e\land s`$ certify $e$ by the all-ones deletion test. Both are low when $e$ alone is high. Thus **no output equals** $e$. For a planted clique through $`i,j`$ with $t$ isolated, both certifying outputs are low even after filling to a central weight away from $t$. Such fillings exist by [the capacity estimate](force.md#one-clique-certifies-every-internal-edge) with one excluded outsider and no test vertices. A physical clique can accept this input without using any certifying link for $e$.

Even the abstract pattern identity (5) for the global lists cannot hold on a test set containing $`i,j,t`$. Take a word containing $`i,j`$ but omitting $t$. To certify $e$ one must activate $z$ or $`e\land s`$. The former also certifies $`x_{ti}`$, the latter $`x_{tj}`$. Either violates the reverse direction for a test pair containing $t$. Failure on these test sets leaves open the possibility of using a different large set.

## Physical placement

Use [the groups, records and shift](mapping.md#placement-of-an-arbitrary-residual-vector), with these modifications.

* Reserve the same $`2v`$ separate vertices for the $`n-1`$ unused outputs. Additionally reserve an eligible two-edge star outside them for $`y,z`$, possible by average degree. Split the rest for the group construction. Omitting three further sites leaves the estimates unchanged for large orders. When all links are eligible, take singleton groups and $V$ a sufficiently large constant times $v$.
* Place $`n-1`$ raw links as before, omitting $`\{i,j\}`$. The extra center is a singleton part. Each of its two adjacent actual sites has its own part. The actual record requires exactly the corresponding condition on the three named membership bits, respectively $`(1,1,0)`$ and $`(1,1,1)`$ in order $`i,j,t`$. Give each part the other seven assignments as dummy records. Use $y$ and $z$ only between the center and their respective actual records. The center has no named bit. All other cross-part links agree exactly on shared names, except the ordinary raw data links. All within-part links are absent.
* These 17 additional record vertices preserve the padding bounds by increasing the fixed enlargement constant if necessary. Use the same singleton parts, independent spares and optional constants as before. The physical clique tests exactly the existence proved above. The span on $d$ consecutive old weights is $`2d-1`$. In [the conditional cost](mapping.md#conditional-circuit-size) take $`P=2(v-1)`$, shared across all shifted copies. The same extra signed-band premise is required.

## Checks

[Replace.lean](Replace.lean) proves `test_iff` for finite sets in any symmetric relation. The statement equates existence of a passing set with existence of a clique of the same size, including the substitution when $e$ is absent. Lean 4.19.0 on the [pinned build](force.md#verification-and-comparisons) reports `propext`, `Classical.choice` and `Quot.sound`. Use the same direct verification command replacing `Local.lean` by `Replace.lean`. Run `python3 -B replace.py` for [32,752 block words](replace.py) through $`v=14`$, checking the wire count, mass, conditions and certifying positions. The balanced wiring and the interpretation as a native placement are hand proofs.
