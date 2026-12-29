# What a fixed circuit budget forces across the cut

We sharpen the [first bound](tradeoff.md) on the [same printed family](pins.md). Write $`n=ur=\Theta(N)`$ for the number of designated pins on each side, $G$ for total gate count and $c$ for distinct crossing producers, including pins. Allow arbitrary binary gates, any allocation, arbitrary reuse and any completion.

**Two simultaneous bounds.**

```math
\begin{aligned}
 10n &\le 4(G+1)+3c &&\text{always},\\[0pt]
 13n &\le 4(G+1)+6c &&\text{when all messages go one way toward the output}.
\end{aligned}
```

In particular $`G\le(5/2-\epsilon)n-1`$ forces $`c\ge 4\epsilon n/3`$ for every fixed $`0\lt\epsilon\le1/2`$. For any fixed factor below $`5/4`$ times minimum size the cost is linear in $N$. This exceeds $`O(m\log\log m)`$. At infinitely many lengths **every** circuit attaining the minimum $`c=\log_2(n+1)`$ satisfies the second inequality, hence needs at least $`13n/4-O(\log n)`$ gates. Compare the [upper bound](pins.md#optimal-crossings-with-a-larger-size-budget) $`4n+O(\log^2 n)`$. This narrows the budget question. It leaves open the optimal leading cost, and permits a redesign using polynomial size.

## Why mere distinctness leaves slack

Use the [decomposition](tradeoff.md#from-a-shared-circuit-to-trees) after pruning. Each crossing producer and each producer with multiple uses becomes the root of a tree. Each use is replaced with a parameter occurrence, including local uses. The final output is also a root. Every tree has just one owner and its only influence downstream is through its root. Let $e$ be the sum of outdegree minus one over nonoutput vertices. The number $P$ of parameter occurrences satisfies

```math
 e+2n\le G+1,\qquad P\le c+2e.
```

Consider one tree with $k$ designated pins. Set **its entire side** to empty with cutoff $r$ as the nominal input. Order its pins $`1,\ldots,k`$ by increasing column, breaking ties arbitrarily. For tester $i$ put the matching singleton on the other side and set that side's cutoff to the matching column. With this same opposite input the required outputs are zero for nominal, one for change $i$, and zero for every later single change $j$. Indeed, if the local side is Alice all later columns are allowed, and if Bob every other column is allowed. All these pairs are promised. No requirement is made on earlier changes.

The parameters entering this tree are identical under those local changes. They originate in earlier trees and the designated pins occur only in this tree. All other raw pins are fixed for this tester. Downstream the answer is therefore a unary function of this root. It is nonconstant, since the nominal and matched answers differ. Hence the root itself changes at $i$ and stays unchanged for every later $j$.

Treat the incoming parameters as functions on the tester set. Write $`d_j`$ for the XOR of this root's nominal and altered responses at change $j$. Then $`d_i(i)=1`$ and $`d_j(i)=0`$ for $`i\lt j`$. The $k$ responses are linearly independent over $`\mathbb F_2`$ by looking at the first index of any proposed nonzero combination. This triangular test uses the one-bit output of each cut tree. It need not hold for a bundle of several outputs.

## A dimension bound for trees

For a tree with $`p\ge1`$ parameter occurrences, its nominal response, all responses to one local pin change, and the constant one belong to a space of dimension **at most** $`2p`$. These are Boolean functions on an arbitrary common test set. Zero parameters give just constants. Constant-valued parameters can always be removed from the count.

At a parameter leaf use the span of that function and one. At a fixed pin use the constants. Negation preserves a space containing one. With one constant-only child, changes in that child yield unary functions of the opposite nominal response. Changes in the other child pass through a fixed unary map. Thus the other child's space suffices.

Suppose both child counts are positive. Gates ignoring an input need only the other space. Write $`A,B`$ for the two spaces, $`X\in A,Y\in B`$ for the baseline functions after absorbing input negations.

* For XOR, $`A+B`$ suffices.
* For AND, the responses, including an optional output negation, belong to the following space.

```math
 b\oplus uY\oplus vX,\qquad b\in\mathbb F_2,\ u\in A,\ v\in B .
```

If $`X,Y`$ are both zero this gives only constants. Otherwise adding $`X,Y`$ to $`u,v`$ in parallel gives another distinct representation since the extra products cancel. Thus the number of functions is at most $`\lvert A\rvert\lvert B\rvert`$. This adds the dimension bounds and proves the induction. The same formula with $`X=Y=1`$ covers XOR. In particular $`k\le 2p`$ at positive $p$, and $`k\le1`$ at zero.

This local dimension and the triangular test can be sharp simultaneously. Take an AND tree on $p$ different parameters. Permit a fresh zero pin at each node to force its value to one by OR, and a further pin to force the final output to zero. For the change associated with a subtree, set its leaves to zero and the others to one. The baseline is zero and exactly the pins for this subtree and its ancestors now change the answer. Order subtrees from largest to smallest and finish with the output-zero pin tested at all ones. This gives $`2p`$ triangular changes. It makes no assertion about simultaneous sharpness of the circuit bound.

## Accounting for local reuse

Call a tree local if no crossing enters it or any ancestor tree. At the fixed local input every same-side parameter supplied by such a tree is constant throughout the tests of its consumers. Drop these occurrences. Write $q$ for the number of remaining occurrences. A local tree now has none and each other tree has at least one, by following some incoming path back to the last crossing. We can count any accidentally constant retained occurrence as a parameter too.

Let $a$ count the local trees whose roots do not cross, and $b$ those whose roots do. The output tree cannot be local since the output depends on both sides. Every root counted by $a$ therefore has at least two uses, all dropped in the preceding count. Thus

```math
 b\le c,\qquad q+2a\le P,\qquad
 2n\le a+b+2q\le 3c+4e.
```

Substituting the bound on $e$ proves the first inequality. A producer feeding both owners is counted once in $c$. Every use beyond its first is still included in $e$.

If all messages go to the output owner, write $`e_S,e_R`$ for the two parts of $e$ by **producing** side, sender and receiver respectively. All sender trees are local. Each has at most one designated pin, and their roots either cross or have excess outdegree. Thus $`n\le c+e_S`$. For each crossing root with $h$ receiver uses, assign $`h-1`$ of the sender's excess wires to the receiver count. Write $f$ for the sum assigned. This preserves the sender count since crossing roots were already paid by $c$. The number of receiver parameter occurrences before dropping constants is bounded by $`c+f+2e_R`$, counting each incoming cross wire and at most twice the excess outdegree for each receiver fan-out. No producer at the receiver crosses. Applying the same dropping argument as above gives

```math
 n\le c+(e_S-f),\qquad n\le 2c+2f+4e_R .
```

The receiver estimate uses the previous dropping argument with no crossing roots on that side. Combining four times the first inequality with the second gives $`5n\le6c+4e`$ and hence the second gate bound.

## When the direction is forced

Suppose $`n+1=2^k`$ and $`c=k`$. Take the full product from [the printed family](pins.md#the-input-pattern-needed-for-the-bounds). Call the nonoutput party the sender and the output party the receiver, provisionally allowing messages both ways. Topological order fixes the speaker at each of the $k$ positions. The $`n+1`$ diagonals have distinct transcripts, so **every** $k$-bit string is a diagonal transcript. The sender's empty row can use only the empty diagonal transcript. If it used the transcript of a nonempty diagonal, the rectangle property would include the empty sender paired with that diagonal's receiver. The receiver would have to return both answers for identical local data and transcript.

Now suppose some position were sent by the receiver. Flip just that bit in the empty diagonal transcript and choose a diagonal realizing the resulting string. With the same receiver input and an empty sender the prefix would coincide and the bit would differ. This contradicts deterministic transmission by the receiver. Hence the entire circuit communicates toward its output owner.

These lengths occur at the required printed scale. For $`a\ge2`$ set $`r=2^a-1`$ and $`k=a\lceil 3r/a\rceil`$. Then $r$ divides $`2^k-1`$, so take $`u=(2^k-1)/r`$ and zero padding. Since $`k\sim3r`$ and $`2^{2r}=o(u)`$, we have $`m\sim2u`$ and $`n=ur=\Theta(N)`$.

## Verification

[Rank.lean](Rank.lean) verifies growth of XOR-closed sets under the triangular test, the two-representation argument, closure, the combination step for AND and XOR, the local capacity implication, saturation and the two arithmetic conclusions. For `oneway` charge $`e_S-f`$ and $`e_R+f`$ to the two sides. Its receiver inequality then has slack. The nine axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The decomposition, fixing of parameters, application to physical circuits and remaining tree induction are hand arguments. [rank.py](rank.py) checks all triangular examples through twelve parameters, the first thirteen divisible lengths and every fixed sender sequence of length one through three by recursive rectangle splits. With full saturation only the sequence consisting entirely of transmissions toward the output is possible.

Use Lean 4.19.0 and [Mathlib at the tested revision](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b). The replay below uses the adjacent Mathlib environment.

```sh
work="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings"
python3 -B "$work/rank.py"
(
  cd ../math
  export PATH="$HOME/.elan/bin:$PATH"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean -t 0 -j 2 -DwarningAsError=true --root="$work" "$work/Rank.lean"
)
```
