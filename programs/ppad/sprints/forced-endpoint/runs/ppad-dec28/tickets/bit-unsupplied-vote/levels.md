# One arbitrary endpoint bit before the parallel batch

[Finding an initial face](locations.md) · [Formal peak and decoding lemmas](Levels.lean) · [Truth-table controls](layers.py)

The following comparison uses **no geometric premises**. It gives a way to count the extra information needed when the initial vote is unknown. One formulation has a graph bit followed by a batch. The other has several levels of possible votes. Only agreement at the highest occupied level matters.

## Model

Fix a constant $`k\ge0`$ and a resource bound $s$ on inputs of length $n$. Use either polynomial size or $`s(n)=\lceil\log_2(n+2)\rceil^d`$ for fixed $`d\ge2`$. For total languages define $`E_k(s)`$ by this computation.

* Deterministic polynomial-time preprocessing of $x$ prints a valid-source graph in the [exact convention](locations.md#conventions). Charge the vertex width and both Boolean circuits together, $`O(s)`$ binary gates plus bits of width in total. All source-validity conditions are required on **every** input. A response is the **first bit** of any nonzero endpoint. Mixed bits are allowed.
* For either possible bit $z$, preprocessing on $`(x,z)`$ may specify at most $k$ parallel existential Boolean circuits with $`O(s)`$ binary gates each. The final bit is a polynomial-time function of $x,z$ and their answers. The resource bounds hold even on histories that do not occur. For every obtainable $z$, the correct parallel answers must produce the **same required decision**. No advice, randomness or other calls are allowed.

Both possible batches and all $`2^k`$ entries of each answer table can be prepared in advance. Only one batch is requested. Label circuits with cost included are equivalent to literal first bits. Encode $u$ by $`(L(u),u)`$, forcing $`L(0)=0`$, apply the old proposals there and encode each proposed neighbour, looping invalid names. The new zero is zero. This preserves the exact directed endpoints, charges a constant number of circuit copies and costs $`O(s)`$ total width plus gates. The normalization also works when replacing a label later. Truth tables, constants, fan-out and ordered indices use the [earlier query convention](https://github.com/amcnamara/research-complexity/blob/df35a69cc019fb2419b18b548ba5caa7be1fcd77/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions/questions.md#a-complete-input-with-exact-length). Prune each existential output cone and rename its used bits to obtain width at most the gate count plus one. The resulting indexed bit charge, including the graph outputs, is $`O((s+1)\log(s+2))`$.

The same definition makes sense with a polynomial-time initial choice of two budgets, **before** any graph bit. We prove each direction without changing the initial choice.

## Equivalent description by levels

Print one valid-source graph with a charged endpoint label at level zero. For each $`i=1,\dots,k`$ print two existential circuits, one per bit. Use the same bounds as above. Let $`A_i\subseteq\{0,1\}`$ contain the labels of all nonzero endpoints at zero, and the bits whose tests succeed at $`i\gt0`$. The graph makes $`A_0`$ nonempty. Require

```math
 r=\max\{i:A_i\ne\varnothing\},\qquad A_r=\{v\}.
```

Return $v$. All lower levels may mix votes or be empty, apart from the nonemptiness at zero. This gives exactly $`E_k(s)`$.

**From a computation.** Fill unused slots by false questions. With the possible graph bit fixed to $z$, write $`f_z(B)`$ for the decoder assuming exactly the set $B$ of yes answers. Let $`b_z=f_z(\varnothing)`$. Keep the graph, labelling its endpoints $`b_z`$ according to the original bit $z$. For positive $i$ and proposed vote $c$, require all three conditions for some choice of $z$.

1. Some genuine nonzero endpoint has original bit $z$.
2. Inside the true yes set for branch $z$, there is a strict chain from the empty set with $i$ inclusions changing $`f_z`$ at every step.
3. The bit $`b_z\oplus(i\bmod2)`$ equals $c$.

The first test needs one vertex and the two local composition tests on that vertex, costing $`O(s)`$. For each $z$ enumerate the possible terminal sets of the chains at construction time. The second test is a monotone disjunction of conjunctions over the old yes bits. Use disjoint witnesses per old question, copying each circuit once and reusing its output. Any guessed vector can set only true bits. All true bits can be witnessed together. The Boolean combination costs $`O_k(1)`$ additional gates, and disjoining over the two branches still costs $`O_k(s+1)`$ gates and witness bits. A witness for an unreachable branch cannot pass the endpoint test.

For each reachable bit the longest chain has the correct parity relative to $`b_z`$. Otherwise append the actual yes set to get another change. A branch contributing at the global maximum is at its **own** maximum. Every such branch must therefore vote correctly. This proves the peak promise even when level zero is mixed. The single-branch argument is the classical mind-change method in [Beigel and Chang, author version, pp. 6–7 before Lemma 12](https://cis.temple.edu/~beigel/papers/bc-cqueries-journal.pdf#page=7), also [journal record](https://doi.org/10.1006/inco.2000.2918). Here the joint maximum and endpoint test account for ambiguity of the first bit.

**From levels.** Obtain any $`z\in A_0`$. For $`i=1,\dots,k`$ ask the following in parallel, with $`f(i)=z\oplus(i\bmod2)`$.

```math
 Q_i=[\,\exists a\ge i:\ f(i)\in A_a\,].
```

Only levels through $k$ exist. Each query is a disjunction of constantly many small existential circuits. Declare zero a hit and output $`f(i)`$ at the last hit. If $`f(r)=v`$, level $r$ hits and nothing higher does. Otherwise $`r\ge1`$, and $`r-1`$ hits using $`A_r`$ or the declared base. Nothing higher does. This proves the converse. The suffix in this rule is important for nonnested levels.

## Removing the graph call

Instead take $`f(i)=c\oplus(i\bmod2)`$ for a fixed $c$. Ask the same tests for **all** $`i=0,\ldots,k`$. At zero this includes a guessed endpoint bearing bit $c$. If all answers are negative return $`1-c`$. The previous proof applies unless $`r=0`$ and $`f(0)\ne v`$, precisely the empty-answer case. This gives $`k+1`$ parallel existential questions with the same asymptotic gate budget. The constant $c$ is a direction for testing. It is never counted as an observed vote.

For $`c=1`$ replace each $`Q_i`$ by $`\bigvee_{j=i}^k Q_j`$. The number of yes answers is now odd exactly on acceptance. For $`c=0`$ it is odd exactly on rejection. These separate reductions implement both sides by descending sequences of $`k+1`$ NP tests with the same size convention. This is the finite difference formulation of [Buss and Hay, author copy pp. 12–13](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/ttreducecs/paper.pdf#page=13), [journal](https://doi.org/10.1016/0890-5401%2891%2990075-D). Each count starts at the first set. There is no use of a polynomial number of queries. Off the peak promise the two orientation choices need not agree after complementation.

For polynomial budgets, writing $`T_i`$ for $i$ ordinary parallel NP queries and $`\mathrm{BH}_i`$ for the odd-count test on $i$ descending NP sets, this proves

```math
 T_k\subseteq E_k(\mathrm{poly})
 \subseteq \mathrm{BH}_{k+1}\cap\mathrm{coBH}_{k+1}
 \subseteq T_{k+1}.
```

The first inclusion ignores the graph. The last queries the descending sets. The same first and last comparisons hold with small existential circuits in place of ordinary NP queries. For the first inclusion fix a two-vertex graph with sole edge from zero to one and compile ordinary verifiers with input fixed in the polynomial case. Unconditional strictness or a need for the extra question on arbitrary prints is not asserted.

## What was checked

[Levels.lean](Levels.lean) proves existence and unanimity at the peak from nonempty base, a cap and the rule that every incorrect member forces a correct member one level higher. It proves suffix decoding for either initial orientation, including empty answers. The reports use at most `propext`, `Classical.choice` and `Quot.sound`. The model translations and circuit accounting are hand proofs. [layers.py](layers.py) exhausts 43,690 allowed profiles through seven positive levels, with 510 empty answer vectors across the 87,380 fixed orientations. Paired truth tables through three questions, counted by their initial bit, maximum change count and final bit, yield 10,496,170 admissible combinations with a nonempty set of obtainable graph bits. Of these 1,033,164 have different reachable initial votes. These are checks on abstract truth values.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsupplied-vote
python3 -B -Werror "$d/layers.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Levels.lean")
```
