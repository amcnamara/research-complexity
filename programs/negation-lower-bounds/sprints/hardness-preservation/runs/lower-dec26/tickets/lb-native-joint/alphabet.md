# Fixing wires, losing labels and changing outputs

Keep the [same graph](construction.md). There are three different questions. Do we preserve the individual functions already extracted? Can we keep all the labels essential in some hard outputs? How many of the incident edges have to change? The answers here are no, yes, and quadratically many for a linear number of outputs.

## Every individual specialization stays hard

Let $`F_{b,A}`$ be the single-block function with the two selector banks intact, $`y_{b,j}=1`$ just for $`j\in A\subseteq E`$, and every other block zero. Mixed certificates are impossible. Its core condition for a given cycle word is that some present matching $M$ has $`j\notin M`$ or $`j\in A`$. It still requires every mandatory flag and the cycle choices. This is precisely the earlier physical specialization for the two designated selectors, even allowing all subsets $A$ without a sparsity cutoff.

There is a dummy address $`j_0\in[d]\setminus E`$ since $`d=4^p`$ is one modulo three and $`e\le 3\lfloor d/3\rfloor`$. Force the cycle choices to a single codeword with first address $`j_0`$ and set every mandatory flag high. This recovers the hard core for **every** $A$. Thus each $`F_{b,A}`$ has cost $`2^{\Omega(v)}`$ under the premise. It depends essentially on all $`e+17d`$ labels. Use this same address for every core and mandatory pivot. To include any given cycle edge, choose its matching in that cycle while keeping the other prescribed choices. The one altered bit is within the decoder's tolerance for large $d$. With just those matchings present, deleting the chosen edge kills the cycle.

## Even unlimited additional fixes cannot preserve these functions

Suppose at least two distinct owners are retained and the desired identity is exactly the OR of their chosen $`F_{b,A_b}`$ on the original independent labels. Permit any further physical constants, including on either bank or any discarded owner. All other edges must keep their existing labels or original constants. We show **every** retained owner must have $`A_b=E`$ and every dispersed read must remain live. The original block itself is $`F_{b,E}`$.

By essentiality the cycle flags, each read once, must be live. Only a chosen owner $b$ can win on inputs confined to $b$. An owner different from $b$ can observe at most one mandatory label of $b$. Such a win would persist on the input having only that label high, contrary to the claimed identity. This reasoning includes any constants in the discarded blocks.

Take an arbitrary perfect matching $M$ of the core. Give owner $b$ exactly $M$, all mandatory flags and precisely one matching in every cycle, encoding $`j_0,b`$. The target accepts. Only an ordinary certificate of $b$ is possible. It must use $M$ itself. Otherwise deleting a flag of $M$ omitted by the chosen matching would preserve the certificate even though the target now fails. Thus all mandatory requests at both selectors and all first-bank requests of $M$ are enabled on this input. In particular the mandatory reads cannot be fixed zeros. This applies also to any other retained owner $a$.

Now choose $`j\in E`$ and $M$ containing it. Keep only this matching for the core of $b$, and leave the mandatory flags high.

* If $`j\notin A_b`$, force the word encoding $`j,a`$ for some retained $`a\ne b`$. Turn on just $`w_{a,b}`$ in block $a$. The first mixed form succeeds because it needs the already enabled first-bank reads of $M$ and the helper read at $`T_a`$. The target loses in both blocks. Hence every $`j\in E`$ must belong to $`A_b`$.
* For such a $j$, with every other block zero and the word encoding $`j,b`$, ordinary success again needs the matching $M$ itself. A different matching could omit a required flag of $M$ and would not read it even at the dispersed pair. Thus $`y_{b,j}`$ is enabled. If fixed, it has value one. Change the word to encode $`j,a`$, add just $`w_{a,b}`$ in the other block, and delete $`x_{b,j}`$. The second mixed form succeeds using that one. Neither target accepts. Hence the dispersed read must stay variable.

Their physical pairs form a matching of size $`e\ge h=\Omega(v)`$ per owner. A sublinear set cannot meet them all. This proves impossibility for the specified individual functions even if any number of additional fixes is allowed. A logical restriction on *all* occurrences of a label is still a legitimate way to get **different** outputs.

## A repair keeping every label essential

If the output functions may change, fix all second-bank reads at $`T_t`$ to one, for all $t$. Fix all dispersed reads to zero. Keep **every** first-bank wire. These $`d^2`$ additional bank fixes realize an exact OR. Every live request is now at its owner's first selector. In the table the mixed forms still choose a second selector, but all their helper reads are constants.

For owner $b$ the resulting function requires every mandatory flag and a cycle word with some present core matching $M$ satisfying
```math
j\notin M\quad\text{or}\quad a\ne b.
```
Indeed the ordinary form supplies the first case and the first mixed form supplies the remaining successes. The second mixed form cannot use the fixed-zero dispersed edge. No other block's input affects this test. The same dummy-address argument proves exponential monotone cost and essentiality of all original labels. On a single matching containing $j$, the answer can now depend on whether $`a=b`$, so these functions differ from every $`F_{b,A}`$.

Together with [the lower bound](cost.md), this gives a sharp order of cost with **zero loss of independent labels** when the outputs are allowed to change. In contrast, any repair in which every fixed bank occurrence also removes its entire logical label must lose $`\Omega(v^2)`$ labels to get linearly many hard outputs with sublinear occurrence covers. Each label accounts for at most two bank reads.
