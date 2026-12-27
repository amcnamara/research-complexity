# What remains after an ordinary answer?

Take the [clause separator](separator.md) with $`m\ge2`$. Let $D$ count all nodes of a minimum binary rectangle DAG for the original full relation. After an ordinary answer the parties can still use their original private inputs. Give them a public promise that the output has the specified sign and coordinate. Charge the minimum further rectangle DAG size to return **any** clause violated on the same original pair.

**Every reversed singleton coordinate of a nonempty clause retains the full difficulty up to a factor of two and one node.** This strengthens the [fixed decoder obstruction](terminals.md) for this encoding. It holds without a lifting theorem.

## The two-copy bound

Fix a clause $C$, address tuple $t$ and a variable $`i\in S_C`$. The reverse sign means $`a|_{S_C}\ne t`$ and at least one $`b_j(t_j)\ne s_{Cj}`$ on the clause. These two tests define a product. Denote its minimum by $`D^-_{C,t}`$. Then

```math
\frac{D-1}{2}\le D^-_{C,t}\le D .
```

Restriction proves the upper bound. For the converse split the rows into two groups according as $`a_i=t_i`$ or not. In either group overwrite $`b_i(t_i)`$ with $`1-s_{Ci}`$. In the unequal group change nothing else. In the equal group send $`a_i`$ to a fixed spare address and put the **old** bit $`b_i(t_i)`$ at every address other than $`t_i`$. These are separate row and column maps within each group. Both images meet the reverse promise and every selected bit is preserved. The entire answer set survives.

Use one new root and two copies of the postprocessing DAG. In each copy pull back every rectangle and intersect the row side with its group. Every cover and merge survives, and even a reused sink retains its label. This gives $`D\le1+2D^-_{C,t}`$. The same argument works for any output relation on the selected word. For a reverse promise given on the encoded inputs, pulling back its DAG to the private inputs is free. A postprocessor returning a forward port also yields a clause at no cost.

[Reverse.lean](Reverse.lean) proves this construction. `row_hit` and `col_hit` check the promise. `word_preserved` checks all selected bits. `full` builds the entire new ranked graph on `Option (Bool × V)`, including the vertex sets, decreasing steps and cover or fixed answer at every vertex. The old root need only contain the promise, so the construction also applies to exact rooted graphs. The new root is exactly full. Counting this type as $`1+2|V|`$ gives the bound by hand. The Lean 4.19.0 axiom check reports only `propext` for the first two and `propext` and `Quot.sound` for the latter two.

For a nonsingleton box $P$ a reverse answer can occur only if at least one side $`P_i`$ is proper. Partition its address alphabet into $`q=\lceil m/(m-|P_i|)\rceil`$ parts of size at most $`m-|P_i|`$. On each part a fixed permutation moves that part outside $`P_i`$. Permute Bob's table by the same renaming, then overwrite one unused address in $`P_i`$ to satisfy the literal. This proves $`D+1\le q(D^-_{C,P}+1)`$. At two addresses every possible reverse port therefore has the two-copy bound, even with all address sets as coordinates.

## An ordinary protocol whose full transcripts still leave a hard problem

Here is a stronger side-information test on [Tseitin images](tseitin.md). Pick any vertex of degree at least two, name two different incident edges $i,j$, and take two wrong patterns $`s^0,s^1`$ with $`s^b_i=b`$. They exist by adjusting $j$. Pick two tuples $`t^0,t^1`$ differing only at $i$. Use the four singleton ports $`z_{b,e}`$ for pattern $`s^b`$ and tuple $`t^e`$. A **four-gate** ordinary promise separator is

```math
\neg\big((z_{0,0}\lor z_{1,0})\land (z_{0,1}\lor z_{1,1})\big).
```

At most one tuple is selected on a row. On a column the two different patterns cannot both be seen at the same tuple, so each OR is true. This circuit uses one NOT. It need not work on closures of the two images.

The next two-bit deterministic protocol chooses one of these four reversed answers. It may inspect all **encoded** inputs locally. Its choice at Bob's step can use ports outside the four. The protocol is distinct from simply evaluating the four-gate circuit.

1. Partition the $m$ addresses into two parts $`A_0,A_1`$ of sizes differing by at most one with $`t_i^e\notin A_e`$. Alice reads her selected tuple from the singleton row and sends the bit $e$ with $`a_i\in A_e`$.
2. At the chosen vertex Bob looks for any **zero** clause port with local address at $i$ equal to $`t_i^e`$. If found, send the bit $b$ of its wrong pattern at $i$. All such zeros give the same bit. If none exists, send zero. Output $`z_{1-b,e}`$. Alice's bit there is zero, and Bob's is one by incompatibility or absence of zeros.

For **each** transcript $`(e,b)`$ let $`D_{e,b}`$ be the postprocessing size on all pairs realizing it. This is a product since the first step depends only on the row and the second, once $e$ is fixed, only on the column. Then

```math
D+1\le 2\left\lceil\frac{m}{|A_e|}\right\rceil (D_{e,b}+1)\le 6(D_{e,b}+1).
```

For even $m$ the factor is four. To force a chosen transcript while preserving every selected bit, partition the original row addresses at $i$ into parts of size at most $`|A_e|`$. On each part use a permutation moving it inside $`A_e`$ and rename Bob's entries accordingly. Write $b$ at the unused $`t_i^e`$. Independently, partition the row addresses at $j$ into two parts of size at most $m-1$. Move each part by a permutation avoiding one prescribed address. Rename the column and set the avoided cell to the complement of a different cell. The table at $j$ now contains both bits. Some tuple with $i$ fixed to $`t_i^e`$ gives wrong parity, since varying $j$ can flip that parity. Bob must therefore find a zero and report exactly $b$. These permutations are fixed within each row group, so one binary tree over the groups and one copy per group prove the bound.

This last claim concerns all four histories of **this protocol**. The coordinate-only promise bound does not by itself give a bound for every narrower history in every possible protocol. Nor does the two-bit cost bound the local number of gates needed to search Bob's entire image. [parity.py](parity.py) tests 54,560 reverse cases and 41,984 forced transcript cases, including uneven parts at three addresses.
