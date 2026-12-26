# Which draws can the same observations hide?

Retain the notation of [the profile](profile.md). For clarity, a law of Boolean pairs records the two functions $`(g,y)`$ on the full cube. Different gate implementations of the same functions have the same pair.

**Six means determine the guard law.** It suffices to match the acceptance means at weights $`k-1`$ through $`k+4`$ exactly. Every positive-probability draw of any alternative law has guard $`H_k`$, $`H_{k+2}`$ or $`H_{k+4}`$. Their probabilities are respectively $`d,\gamma,d`$. Thus equality forces much more than (2).

Choose any draw and a maximal chain formed by inserting input bits in permutation order. Let $s$ be the sum of the three signed drops in that draw's answer at the steps **entering** $`k,k+2,k+4`$. The value is at most one, since each actual fall requires the unique guard rise. Its expectation over the independent draw and uniform permutation is $`d+\gamma+d=1`$. Every positive-probability draw on **every** permutation therefore attains one. It has exactly one fall on the designated steps, no compensating rise on those steps and a guard whose first one occurs at the fall.

For this fixed draw compare two permutations differing by adjacent transposition. Their chains differ at only one intermediate word. The guard is increasing, so its first one can move by at most one. The allowed first positions $`k,k+2,k+4`$ have no neighbors among themselves. Hence the first position is unchanged, and adjacent swaps connect all permutations. Since every word is a prefix set of some permutation, the guard equals the corresponding threshold on the full cube. This argument also works for any set of permitted positions without adjacent members. [Rise.lean](Rise.lean) proves the permutation step. Equivalently, between two complete neighboring levels where no rise is allowed, all words have the same guard value by exchanging one occupied position at a time.

On each designated step the signed answer drop now equals the indicator that the guard enters there. Averaging gives the stated probabilities.

## Two further means determine the answer law

Suppose also that the acceptance means at zero and at $N$ agree. Then the entire Boolean pair law is the three-draw law in [the table](profile.md#three-draws). This covers exact preservation of the full acceptance profile, even if we only specify its average on each layer.

Indeed on levels $`k,k+2,k+3`$ the answer is forced on every word in every draw to be $`0,0,1`$ respectively by extremal mean values. Within either side of the guard the answer is increasing. Every chain falls at the assigned step, so both endpoints of that step are fixed on their respective full levels.

* A draw with guard $`H_{k+2}`$ therefore accepts precisely weight $`k+1`$ and all weights at least $`k+3`$.
* A draw with guard $`H_k`$ accepts at weight $`k-1`$, rejects throughout $k$ through $`k+2`$, and accepts from $`k+3`$ on. The other two types must reject at the bottom by monotonicity up to $k$. The required bottom mean $d$ now forces every draw with guard $`H_k`$ to accept at the bottom, hence throughout the weights below $k$.
* A draw with guard $`H_{k+4}`$ rejects through $`k+2`$, accepts at $`k+3`$, then rejects at $`k+4`$. The other two types must accept at the top. Their total probability is $`1-d`$, so the specified top mean forces this last type to reject throughout the weights from $`k+4`$ on.

## A charge on every physical guard

For six exact means, each guard separately needs at least $`N-O(\log N)`$ distinct binary OR gates and at least $`N-O(\log N)`$ distinct binary AND gates, with arbitrary sharing. To see this, take a positive circuit with $o$ OR gates and select one incoming wire per OR. Copy the choice to all uses of the same gate. Each selection leaves a conjunction of inputs or a constant. The disjunction over the $`2^o`$ selections is exact, since on a true word one can choose a true child at all true ORs and any child elsewhere. This is the positive disjunction version of [SHARE's reverse gate expansion](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/gates.md#a-positive-implication-for-dags).

A conjunction implying $`H_j`$ covers at most one word of weight $j$. Hence $`2^o\ge\binom Nj`$. Dualizing gives the analogous lower bound $`\binom N{j-1}`$ for two raised to the number of AND gates. Both binomial coefficients are of central order. Moreover each draw has signed mass of order $`2^N/\sqrt N`$ for its guard even at error $`\gamma/16`$. In [(5)](mass.md#concentrating-the-test-near-a-drop) center the weights at $`j-1`$, the sole guard increase. The score before approximation is $`\binom{N-1}{j-1}=(1-o(1))B`$, and at most $`12(\gamma/16)B\le B/4`$ is lost. The [bound for the mean](mass.md) additionally accounts for possible signed cancellation and survives noisy observations.
