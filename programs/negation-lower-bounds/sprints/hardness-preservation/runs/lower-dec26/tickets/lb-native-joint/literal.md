# A common restriction and an exact test for split wires

Use the full positive projection on $`n=\binom v2`$ bits, $`k=\lceil v/2\rceil`$, with $`B=\Theta(v)`$ disjoint blocks. Write $`f_b`$ for each original monotone output. All reject zero. No input distribution or promise is used. Assume monotone cost $`M(f_b)\ge 2^{cv}`$ for a fixed $`c\gt0`$. Take the sets $`H_b`$ supplied by [the previous witness bound](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/obstruction.md). Their total size and the sum of the worst isolated exceptional occurrence counts are both $`o(v^2)`$.

## Literal restrictions compose

For each block choose a set $`A_b`$ of logical labels to fix. Include at least the labels having no occurrence at $`H_b`$. Delete from the alphabet labels without any occurrence, which are immaterial by exactness. Let $`t_b`$ be the maximum number of distinct labels of $`A_b`$ in a minterm of $`f_b`$. The sufficient condition is

```math
\sum_b t_b=o(v^2).
```

This holds for just the labels without incident occurrences. Indeed an isolated clique on a minterm must read each of that minterm's labels. Otherwise the unread label could be turned off. It also holds if all labels with **any** outside read are included and the additional distinct labels in a worst minterm per block have subquadratic sum. That stronger hypothesis concerns labels that may also be read at the designated vertices.

Use $`f_{b,S}`$ for the restriction setting $`A_b`$ to one exactly on $`S\subseteq A_b`$. For the set $X$ of true labels in one block,

```math
f_b(X)=\bigvee_{\substack{S\subseteq A_b\\ |S|\le t_b}}
\left[(S\subseteq X)\land f_{b,S}(X\setminus A_b)\right].
```

On a yes input take $S$ from a contained minterm. In the reverse direction the guard makes the tested assignment a subset of $X$. Let $`N_b`$ count these choices of $S$. Since each label has an occurrence and the alphabets are disjoint, $`\sum_b |A_b|\le n`$. A tuple of choices determines one distinct subset of the union. Hence

```math
\prod_b N_b\le\sum_{i=0}^{\sum_b t_b}\binom ni=2^{o(v^2)}.
```

For positive upper index $`t=o(n)`$, eventually use $`(t+1)(\mathrm e n/t)^t`$ for the sum. Thus outside $`o(v)`$ indices we have $`\log_2 N_b=o(v)`$ uniformly, by discarding values above the square root of the sum of the logarithms. The displayed circuit costs at most $`N_b(\max_S M(f_{b,S})+n+2)`$. Some restriction per retained block therefore costs at least $`2^{cv-o(v)}`$ and still rejects zero, since a monotone function passing zero is constant.

Choose these restrictions independently, and set discarded blocks to zero. Apply **one** assignment per label to every occurrence in the graph. Substitution in the original OR identity proves the resulting exact OR on the Cartesian product of the remaining alphabets. Every mixed clique is already accounted for, even if it uses the new ones from several blocks. The guards were used only to infer the existence of hard restrictions. No guard gates are added to the native circuit. Each surviving label now has an incident read, and under the stronger hypothesis every surviving occurrence is incident. For single-use variables the two guarantees coincide. Each hard output still has $`\Omega(v)`$ essential labels by its monotone DNF upper bound. Since there are at most $n$ total labels, a linear number of these outputs also have $`O(v)`$ labels.

## Exact support criterion

More generally fix individual physical occurrences, keeping their other copies on the original positive labels. Delete every candidate $k$-set containing a constant zero, including a newly fixed zero. For each remaining $k$-set $C$ write $`U_C`$ for the set of distinct live labels it reads. Fixed ones never enter this support. For proposed output functions on disjoint groups let $`\mathcal M`$ be the union of their minterm families, in the **surviving** alphabet. The exact joint identity holds if and only if both conditions hold.

1. For every surviving $C$ some $`M\in\mathcal M`$ satisfies $`M\subseteq U_C`$.
2. For every $`M\in\mathcal M`$ some surviving $C$ satisfies $`U_C\subseteq M`$.

To prove necessity turn on exactly the support on the left of each test, respectively $`U_C`$ and $M$. Sufficiency follows by monotonicity. Equivalently one can recover the only possible outputs rejecting zero from the group slices. After taking inclusion-minimal surviving supports, each must lie in one group. This is a characterization by finite families, with no efficiency claim. The [mixed certificate](cost.md) violates the first test for the slice outputs.

**A useful sufficient repair.** Start with the original graph. Among outside occurrences set some to zero and some to one. Leave any others on their original labels for now. If each original minterm retains an isolated witness avoiding the deleted edges, the second condition holds. If in every surviving clique each label on a newly enabled occurrence is also read by a still-live edge of that clique, the first condition holds. Indeed every such clique still demands all its original labels, which include a passing minterm. One may then use the literal result on the remaining outside labels whenever the displayed sum condition holds. This permits repeated reads and arbitrary mixed successes. Checking the second-read condition on isolated witnesses alone would miss the mixed choices in the example.

[Supports.lean](Supports.lean) proves both support implications, the guarded formula on a supplied term family with a pattern bound, and the common substitution. The witness estimates and monotone size consequences are separate hand arguments.

## If the alphabet itself may be repartitioned

There is a canonical form for every fixed set of physical choices, including choices involving many incident pins. Assume the specialized function rejects zero. Keep only its distinct inclusion-minimal surviving supports. On the labels they use join two labels when some such support contains both. Take the connected components, counting singleton vertices too. For each component take the monotone DNF of the retained supports in it.

* These functions give an exact OR on disjoint alphabets. Each minimal support belongs to a single component, and the minimal supports generate every success.
* Any decomposition into an OR on independent alphabets rejecting zero puts each component entirely in one group. Each group is precisely the OR of the component functions assigned to it, by setting the other groups to zero. Isolated unused labels have no effect. This follows from the minterm test above.
* Thus, up to sublinear losses in the exponent, linearly many exponentially hard outputs exist exactly when linearly many component functions are exponentially hard. A hard group needs a hard component, since the OR of at most $n$ circuits costs at most $n$ times one plus the maximum size. Conversely keep the hard components separate, adding the remaining components to one of the hard groups. Its cost cannot fall because setting all added variables to zero recovers the original hard component.

This finite criterion gives no small description of the minterms and makes no claim about efficiently detecting hardness. The ingredients are the usual prime implicants and positive Shannon expansion. Compare [Bioch, section 5, equations (8)–(9)](https://repub.eur.nl/pub/99/erimrs20010614160249.pdf#page=10). The new issue is the cost of achieving enough hard components by changing the physical reads in a fixed projection.
