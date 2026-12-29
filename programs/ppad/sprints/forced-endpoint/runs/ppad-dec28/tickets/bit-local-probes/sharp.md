# Exact price for reproducing the previous traces

This strengthens the $`[18m-1,18m+2]`$ interval in [the first construction](local.md#nearly-exact-price-for-reproducing-these-traces). With the same fixed-set convention, the minimum possible maximum number of other rows is exactly

```math
18m+1. \qquad (6)
```

This numerical constant concerns agreement at every generated gate with [the particular earlier rule](https://github.com/amcnamara/research-complexity/blob/166f70161083fa02389c381a32c7529a979a3090/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors/law.md). For arbitrary sparse laws the [matching argument](matching.md) gives an order-of-growth result. The exact price does not assume all possible operands can be generated.

## Two recognition bits suffice

In [the address table](local.md#which-addresses-are-read) omit the first recognition probe from the common reads, retaining the token probes. Continue writing all three recognition bits. Replace the positive predicate by the conjunction of two tests. The last two recognition bits must be $10$, and every token probe must read zero.

All generated positive states pass, and their complements fail. Between the second and third recognition probes the only changes are from zero to one in the first truth entries of the noncolour successors. Thus the only signed raw terminals with pattern $10$ are the negations of those entries. Each is one at all but one of the token probes, and $`m\ge4`$. This excludes every signed terminal. The modified predicate is equivariant on arbitrary columns. The same induction as before gives exact equality of all generated traces at the lower budget (6).

## Necessity of the last address

Take the fixed red print $x$ with constant all-ones successor, zero colour predecessor and $`P_i(y)=y_i\land\neg y_0`$ for $`i\ne0`$. It lies outside $T$, is fixed by every noncolour permutation, and has only the edge from zero to all ones. Let $`u_i`$ be the raw first truth entry of successor record $i$. Every $`u_i(x)=1`$.

Apply the disjoint tests of [the first lower bound](local.md#nearly-exact-price-for-reproducing-these-traces) at this $x$. They work with either value of the common noncolour truth bit. Indeed the last preparatory OR with the same raw token makes the two local values identical. One can use any desired written name, including changing a padded zero, even when the resulting data do not describe a legal print. All the **operand columns** still come from valid binary circuits.

For specificity take essential other addresses for the right input to AND at $x$. Reversing the disjoint tests gives the requirements on that input. Every address at which changing just the right operand can affect this output in some context is included. Equivariance on arbitrary columns makes these addresses invariant as a set. They must include disjoint contributions of

* all $`12m`$ unary data cells,
* one or more cells in each of $`4m`$ relation rows,
* at least one of the status bits of weights one and two per coordinate, by contrasting complete and marked,
* an orbit of size at least $`m-1`$ on which the raw noncolour truth entries vary within each print, to distinguish the raw noncolour tokens.

One more address is forced. Take a left state for the word $x$ missing only the colour mark. On the right compare a zero constant with the result of applying AND to two uses of $`0\land0`$. This double reset is the positive empty state with zero at the flip probe and at all outside rows. Its only one is at the middle recognition probe. The raw zero selects colour for the last mark, whereas the double reset is positive and prevents the flip. This forces the middle probe.

Suppose now that there are at most $`18m`$ essential other addresses. Every one of the counts above must be tight. At each relation row the sole inspected cell must be the one requested by $x$, since changing the requested name to each of at least two alternatives must be detected. The status weight used at each noncolour coordinate is the same by symmetry. Colour may use a different one. The extra orbit $Q$ with varying noncolour truth entries has size $`m-1`$. It is either exactly the token probes or entirely outside $T$, since all other dictionary rows have identical noncolour truth entries within each row. The value of $`u_0`$ is constant across $Q$ by symmetry.

We will match $`u_0`$ at every inspected address and at $x$ by a **positive generated state**. This is impossible for an exact reproduction. With the left operand missing only the colour mark of $x$, the raw $`u_0`$ selects colour and triggers a flip. Two positive operands instead reset. The ordinary inputs at $x$ will coincide.

Write ones in all twelve data layers and write the names of $x$ in the relations. Mark precisely those coordinates where the budget uses the bit of weight two. Thus each inspected status bit reads one, whether the final status is $17$ or $18$. The inspected data and relation cells all read one as well. These agree with $`u_0`$, since every probe except a token probe has colour truth bit one. The middle recognition bit is one and the token bits are zero. The written arities are invalid, so even marking every coordinate cannot trigger an outside error at this gate. It remains to arrange the values on $x$ and the possible outside orbit $Q$.

1. If colour is marked, use the zero-preserving choices in the first construction through filling and all noncolour marks. Mark colour last by OR with $`u_0`$. This makes the outside column exactly $`u_0`$.
2. If nothing is marked, use the same zero-preserving choices until the final data bit of the final record. Write that one by OR with $`u_0`$. This too copies the raw column outside.
3. Otherwise precisely the noncolour coordinates are marked. Write the last data bit by OR with constant one, making the outside column one. Then supply every noncolour raw token once to mark its coordinate. Use OR throughout if $`u_0`$ is one on $Q$ and AND throughout if it is zero there. The value at $x$ remains one. For an outside $Q$ in the AND case the product of all noncolour truth entries is zero at every member, by nonconstancy. If $Q$ consists of the token rows, their values are already zero by the code.

Every case produces the promised collision. This contradicts the assumed budget, proving (6) for the right operand alone and hence also for the shared set. The same argument applies to the left operand.

## Checks

[inspect_rows.py](inspect_rows.py) supplies **only** the allowed addresses to each output calculation. It checks equality against the previous implementation at each generated transition, equivariance on valid and malformed columns, disjoint changes of data, names and statuses, and explicit collisions at budget $`18m`$. It imports the earlier generator after checking its published bytes. Run with `python3 -B "$here/inspect_rows.py"` using the path in [the first construction](local.md#formal-check). The numerical constant and the symmetry reduction are hand proofs.
