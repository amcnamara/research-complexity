# Only payload addresses remain among primary pairs

For the [specified core](one.md#setting), the scratch inputs have few readers in **every** minimum graph. This argument uses the actual order of operations on the scratch inputs. It does not require identifying the point where the first crossing takes place.

## Both scratch bits

Write $`J=[y=0]\land[Z_1Z_2=10]`$. Outside $J$ neither scratch input matters. On $J$ the core has the form

```math
 r_1\lor F(Z,p)\lor (K(Z,p)\land h(r_2,Z,p)).
```

Here $F$ records all completed points. If there is no pending point, the last term is absent. Otherwise $K$ is a prefix conjunction of at most $`d-2+a`$ point literals. Normally $`h=r_2`$. During the three operations for a negative literal on $s$, the temporary values of $h$ are $`\neg r_2`$ and $`\neg(r_2\lor s)`$. The last negation gives $`r_2\land\neg s`$, extending $K$ and returning to the normal form. Indeed each substitution is **at the raw input**, with all prior literals above the substitution, as in [the source construction](https://github.com/amcnamara/research-complexity/blob/5c7b66a1619ec5eb7a5687129f8af64e00191fdf/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-guards/guards.md#parameters-and-exact-core). Setting the final scratch input to one transfers the point to $F$.

Let $`f_i`$ count direct readers of $`r_i`$. Specializing a scratch input drops at least one gate per reader. For the first, recover $G$ from the specialization $`r_1=0`$ by OR with $`J\land r_1`$. This costs at most six, including both negative literals in $J$. Therefore $`f_1\le6`$.

For the second, take the specialization of $`r_2`$ that makes $h$ pointwise smallest. This is zero normally and one in either of the two intermediate forms. OR the specialized core with $`J\land K\land h`$. This is exact because the specialized term implies the full term, including when $`h=\neg(r_2\lor s)`$. If no point is pending there is no charge. With $`K`$ present, at most $`2(d-2+a)`$ gates suffice to append the literals to $J$, at most two for $h$, and two for the last AND and OR. Hence

```math
 f_1\le6,\qquad f_2\le 2(d-2+a)+8=O_\mu(L). \qquad (6)
```

The same accounting gives $`f_y\le\Delta`$ by restricting $y=0$. Consequently the [primary classification](primary.md) shows that on its simultaneous good event all primary pairs together contribute only a polynomial number of answers **apart from** high $y$ paired with high $`p_i`$ for some address bit. The subcircuits using scratch bits need not be kept in their construction form in any minimum graph.

## A necessary static hazard at every variable entry

Fix such a remaining pair $`y,p_i`$, always forcing the chosen pins high. The answer on $T$ uses just the $`p_i`$ changes. Fix $`r_1,r_2`$ and the other address bits. Consider the two terminal addresses with $`p_i=0,1`$. On the high address the answer is $`E_\beta`$ regardless of choices. Except for at most four low addresses, **both** original outputs are one. The exception occurs only for $`\beta=0`$ when every other address bit is high.

For the other low addresses evaluate the original graph in three-valued logic, with only $`p_i`$ unknown. Use $`0\lt *\lt1`$, AND as minimum, OR as maximum and NOT fixing $`\ast`$ and swapping the endpoints. The output is either one or $`\ast`$. A star with both Boolean endpoints one is a static one-hazard in [Jukna's terminology, Definition 1](https://arxiv.org/pdf/2012.10976v1#page=5). Write $`h_i`$ for the number of low addresses of these nonexceptional pairs with this hazard.

Ternary evaluation encloses all values obtained by feeding different Boolean completions to different readers of $`p_i`$. At each use a star represents either value and induction through the gates preserves enclosure. Thus an address yielding one cannot change. Equivalently a lost one would require a decrease when raising the chosen uses from zero and an increase when raising the remaining ones. Trace these two changes backwards. One changed path starts at a chosen use and has odd NOT parity, the other at an unchosen use with even parity. This requires distinct direct uses with opposite signs. In particular for this primary pair

```math
 \#\{\text{supported terminal answers}\}\le 2^{h_i+4}. \qquad (7)
```

Neither arbitrary signs at other inputs nor arbitrarily many other gates are charged in (7). Uniform $`h_i=O(L)`$ suffices for a polynomial bound across all primary pairs on the good event. This condition need only be checked for the terminal directions above, and it is stronger than necessary. A ternary star can reflect incompatible choices at different outgoing edges of a shared gate. Even genuinely attainable single-bit changes need not combine independently or maintain support on other addresses.

There is also a useful endpoint check. For a supported mask pair, keep its changed $y$ uses and force **all** uses of $`p_i`$ high. The result on any input is the former changed result on the input with $`p_i=1`$. Hence it stays supported and gives the uniquely prescribed upper endpoint. The internal choices of a minimum presentation enter (7) only through its possible failures to keep the one label between the two endpoints.
