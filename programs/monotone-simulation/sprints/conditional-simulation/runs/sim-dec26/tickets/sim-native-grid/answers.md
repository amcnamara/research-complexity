# An unrestricted joint computation on one side

The [repair test](repair.md) implies a positive result that covers the [array](array.md), including its complete and sparse forms. It permits different choices of side at different required positions.

Use the fixed partitions and support lists of the grid question, with degrees between $`as`$ and $`Bs`$ for $`s=\sqrt k`$, $`P=\Theta(k^2)`$ and $`R=P/k`$. The increasing vector has support at most $k$ per output and weight $`c+2|x|`$ everywhere. Fix one conjunction. Each requirement has at most $`Cs`$ listed stars covering its support. Choose its orientation in advance, calling the two sides rows and columns for that output alone. Allow the following information for computing it.

* All bits in all its listed rows can be used jointly and arbitrarily.
* Group its listed columns into disjoint groups of at most $`C'k^{1/2-\delta}`$ columns each, with fixed $`0\lt\delta\le1/2`$ and $`C'\ge1`$. Supply a list of increasing Boolean answers, each reading only the columns of one group. Groups can differ from one output to another.
* Use any function of this information that gives the specified output on the whole cube. Count only the column answers $`t_g`$, once per answer per output that takes it. A shared gate need only be built once in an actual circuit. This is a structural condition on the answers, independent of circuit size.

**Theorem.** For any fixed $`\eta\gt0`$, either of
```math
\sum_{g\ {\rm required}} t_g=O(Pk^{\delta/2-\eta}),
\qquad\text{or}\qquad
\max_{g\ {\rm required}}t_g=O(k^{1/2+\delta/2-\eta}) \qquad (15)
```
suffices for
```math
D(E)=\Omega(R\ln k).
```
Here $E$ requires acceptance with at least $`P/8`$ distinct present pivots. As usual the same proof works for any fixed positive fraction. With individual columns ($`\delta=1/2`$), the two cutoffs in (15) are $`Pk^{1/4-\eta}`$ and $`k^{3/4-\eta}`$ up to constants. The [earlier use condition](https://github.com/amcnamara/research-complexity/blob/0edd77db95f8bed55497a2ea80bb6c1729636f1c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-blocks/reads.md) counts **both** sides and uses an exponent below $`1/6`$, allowing arbitrary part sizes and intersections.

On the array (1), take all the bundle rows, the listed horizontal probes and the rows containing the private bits for the free side. Use one threshold on each listed column. This has only $`\Theta(\sqrt k)`$ column answers per variant. It therefore satisfies (15) even though [every two-partition description charging both sides](uses.md) needs $`\Omega(P k^{1/4})`$ uses. Its deficit (2) gives sharp order here.

## Keep a family with controlled local probabilities

Assume along a sequence that $`D(E)=o(R\ln k)`$. Choose $`A\ge1`$ with $`A=o(\ln k)`$ and $`D(E)=o(AR)`$. Use the [pattern restriction](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/entropy.md#step-1-fix-patterns-of-excess-density). While a specified pattern on $l$ remaining bits has probability greater than $`2^{-l}\exp(Al/k)`$ in the uniform remaining family, fix that pattern and pass to the fiber. Relative to fair bits on the unfixed labels, the deficit drops by more than $`Al/k`$. Thus only $`o(P)`$ labels are fixed and the final nonempty family $F$ still has deficit $`o(R\ln k)`$. Every word retains at least $`P/9`$ present pivots eventually. The uniform law $Q$ on $F$ gives every nonnegative statistic on at most $`C'' k`$ remaining bits expectation at most $`\exp(C''A)=k^{o(1)}`$ times its expectation under the remaining fair law, for fixed $`C''`$.

Call an output short if $`t_g\le k^{1/2+\delta/2-\eta/2}`$. Under the second bound of (15) all are short eventually. Under the first there are at most $`O(Pk^{-1/2-\eta/2})`$ long outputs. Each has expected present pivotal count at most $`\sqrt k`$ under the remaining fair law by the [increasing-test estimate](selection.md#entropy-cost-without-assuming-independent-successes). This statistic depends only on its own remaining support. Thus under $Q$ the expected total from long outputs is $`o(P)`$.

## How many column bits can change the supplied information?

Fix $`0\lt\epsilon\lt\min(\eta/8,\delta/4,1/8)`$ and put $`M=k^\epsilon`$. Fix a short output $g$ and its orientation. At a remaining fair word, count the absent labels in each column group $J$ whose individual insertion changes at least one of its listed answers, writing $`Z_J`$ for the count. These counts are independent across groups of this output. The group sizes are at most $`b_0=BC' k^{1-\delta}`$. Each answer contributes mean at most $`\sqrt{b_0}`$ by the increasing-test estimate, using the bijection of changing edges at their two ends. Consequently
```math
\sum_J\mathbb E Z_J\le t_g\sqrt{b_0}=O(k^{1-\eta/2})=o(k/M^2).
```
For any fixed $`c_0\gt0`$, the probability of $`\sum_J Z_J\ge c_0 k/M^2`$ is at most
```math
\exp\!\left(\frac{(\mathrm e-1)\sum_J\mathbb E Z_J-c_0 k/M^2}{b_0}\right)
=\exp(-\Omega(k^{\delta-2\epsilon})).
```
This follows by the chord inequality for $`\exp(Z_J/b_0)`$ and independence. The event reads at most $`CBk`$ bits. Therefore the same bound with changed constants holds under $Q$. Sum over at most $`2P`$ nonconstant outputs, by comparing the extreme weights. Constant outputs need no answers. With probability tending to one no short output reaches the indicated count.

## Give a broken output only one insertion per group

Use [the experiments (13) and (14)](repair.md#a-random-experiment-independent-of-the-lists) on the remaining free bits with the original $s$ and $M$, in both orientations. No increase in degrees or numbers of rows is possible. In each orientation discard from the count all labels in rows that shrank below $`as/2`$. This costs $`o(P)`$ because each such row lost at least as many labels as remain. Bound (13) is unchanged as the original upper bounds on row size and number still hold, and the error term in (14) on counted rows still tends to zero. Thus for almost all words of $F$, all but $`o(P)`$ labels have both forced-deletion failure probabilities below the fixed $`\xi`$ of [the repair argument](repair.md#from-a-likely-repair-to-many-disjoint-repairs), taking $`H=1`$.

We need its single-deletion conclusion with at most one addition per **group**. In that argument bound the probability of a pair retained outside the tested row $v$ in some group as follows.

* In different rows, the two retentions are independent. The number of possible ordered pairs is at most $`CBk\,b_0`$. Their total probability is $`O(M^2 k^{-\delta})`$.
* A given row meets a group in at most $`C'k^{1/2-\delta}`$ bits by simplicity. Thus at most $`CBk\,C'k^{1/2-\delta}`$ ordered pairs share a row. Each has probability $`pq^2=M^2/s^3`$. The same bound $`O(M^2 k^{-\delta})`$ follows.

The sum tends to zero. With this change the disjoint repair argument still gives $`\alpha^2 k/(64M^2)`$ repairs at an eligible deletion, avoiding the free rows of the broken output and using at most one bit per group. Here $`\alpha=\exp(-2(C+2))`$ works for either orientation. All adding and deleting uses only unfixed labels.

Take a word satisfying the conclusions above and with fewer than $`P/18`$ distinct pivots breaking long outputs. Such a word exists by Markov. There is a pivot $i$ with both small failure probabilities breaking a short output $g$. At $`x-\{i\}`$, each repair of $g$ needs some column answer to change because it changes none of the free row data. That answer sees exactly one inserted bit. The repairs are disjoint. Ignore repairs meeting the group of $i$, if it exists. This loses at most $`b_0=o(k/M^2)`$ repairs. In every other group the information at $`x-\{i\}`$ coincides with that at $x$. We have therefore found at least $`\alpha^2 k/(128M^2)`$ distinct insertions counted in $`\sum_J Z_J`$ at $x$. This contradicts the tail estimate at $`c_0=\alpha^2/128`$.

This proves (15). Its first missing step for general supports is a bound on the column information needed after permitting all listed row bits as inputs, or the reverse. Raw answers can take order $k$ per list. Neither conservation nor the grid geometry has supplied the necessary saving here.
