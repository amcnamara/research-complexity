# Boundary and probability controls

These finite checks test the steps of the [error argument](mass.md). The small languages isolate individual inferences. None is used as an instance of the large parameter theorem.

## Same boundary, different weights

On input $`x0y`$ with binary $x,y$, place the first and second visits in adjacent work cells. Spend fixed time on the first bit and cross to the second cell while advancing to the zero. Always enter the second visit in the same state with blank work bits. Its first symbol, time, head and cursor are fixed. Read the delimiter and then the last bit. Finish in the same accepting state at the same time on success. Use no other crossings. Each visit draws one independent label from $`\{0,1,2,3\}`$ and can keep it in a transient state before clearing it. Each draw takes the same number of steps. Allow the first visit to continue on labels in $`I_x`$ and the second to accept on labels in $`J_y`$, where

```math
I_0=\{0,1,2\},\quad I_1=\{2,3\},\qquad
J_0=\{0,2\},\quad J_1=\{0,1,3\}.
```

The matrix of acceptance probabilities indexed by $x,y$ is

```math
\frac{1}{16}\begin{pmatrix}6&9\\4&6\end{pmatrix}.
```

Every successful path has the same interface. The two diagonal words have six successful label pairs apiece. Choosing the left visit from the first word and the right visit from the second gives 36 ordered donor pairs. They produce **nine** accepting label pairs on the upper-right word, each four times. Those nine pairs all produce the same word. On a common pre-exposed schedule the two diagonal words are both accepted on only one of the sixteen draws. These are three different counts.

For these fixed boundaries, the product of the two diagonal probabilities does equal the product of the two off-diagonal probabilities. Such an identity for a pair of paths or words alone says nothing about the probability of an individually selected adverse word after mixing. The proof of (6) counts distinct words per schedule first, then sums the full weights of schedules for each fixed word.

## Why the timing fields matter

* **Unequal durations.** On $`x0y`$, let the first part take $`1+x`$ steps and the second $`2+(1-y)`$. Implement the extras as input pauses. The state, head, cursor and symbol at the switch can be identical. Both diagonal words finish in four steps. Taking the first part at $`x=1`$ and the second at $`y=0`$ takes five steps. Dropping the timestamp and clock from the record would falsely preserve the deadline. Equal absolute switch times after padding exclude the pair.
* **Post-switch symbol.** On $`xy`$, consume $x$, check $`y=x`$ without advancing, clear the state and move right to the next work cell. There consume $y$ and accept. On the diagonal words the switch is after step two with the same cursor and state. It exposes different symbols. Combining the first consumed position of one word with the last of the other would reject. The recorded symbol blocks this combination.
* **Scattered masks.** Inspect all placements of four advancing steps among seven, recording binary membership of the active task in any selected family. All 4,480 patterns obey the cursor count in [changePrice](Changes.lean). Several port times can collapse to one change, and extra switches on a pause may cancel.

## Which success gap survives?

An unconditional acceptance with probability $`1/64`$ and immediate rejection otherwise has the same acceptance probability on every word. It meets a positive NO cap and gives every word a fast accepting path. It cannot meet a half-completeness promise.

For a genuine gap take two four-bit strings. Before reading, omit a uniformly chosen index, store the other three bits of the first string and compare at those positions with the second. A disagreement is missed only if all differences are confined to that one omitted position. The final answer has YES probability one and maximum NO probability $`1/4`$. For each draw some NO pair passes, even though no fixed NO pair passes more often than the cap. This control uses finite memory at one small length.

A smaller logical test isolates the mask cost. For reference $`0000`$, take a uniform choice among four accepting sets, each consisting of the reference and one different unit vector. Only the reference is YES. Each schedule has a one-coordinate mask of NO density $`1/2`$ near the reference. Each fixed NO word has acceptance probability at most $`1/4`$. Thus even with zero exceptional mass the bare inference from the existence of a dense mask to the same lower bound on a fixed NO word fails. This test concerns that inference alone. It gives no optimality claim for the size of the full library.

## Reproduction

Run `python3 -B controls.py` in this directory. Besides the controls above it checks the deletion inequality on 82,600 eligible four-color examples, including empty colors and costs exceeding volume. The 6,144 density checks count independent uniform replacements on every three-bit reference for every possible counted subset and three price cutoffs. This tests the counting identity even with the reference inside that subset. The script also checks 287 admissible integer parameter choices, including both endpoints of the deadline range.

As a concrete test, take $`n=256`$, $`S=2^{21}n^3=35{,}184{,}372{,}088{,}832`$ and $`L=N`$. The computed $`E+2`$ is $`26{,}815{,}509{,}010{,}578`$, below $`S-2`$, while $`B\gt S`$. With $`\rho=2^{-S}`$, (5) rules out half-completeness and the global count at the same parameters gives a vacuous upper bound. The test uses exact integers and fractions. It never enumerates large tables.
