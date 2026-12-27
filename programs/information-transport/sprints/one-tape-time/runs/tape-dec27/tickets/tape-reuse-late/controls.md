# Paid controls for the delayed selector

Use the [machine and theorem](late.md) at `b514bc1393897cb28685d9488fc7f12f7439fcee`. All upper bounds start on a blank tape, use a fixed finite control and alphabet, and include input checks and the last decision. There is no reset operation. A rejected format can halt immediately. The tape may store several bits per cell in a fixed product alphabet.

## One marker for a proposed shift

Make one slot for each initial one in the header, with left and right sentinels. Reject if the first symbol is not a one or there is no delimiter. Number the slots $`0`$ through $`m-1`$ for the description. The machine uses no numerical slot index. Start at the right sentinel.

* **Supplied early.** On $`1^m0\,1^s0\,x\,y`$, move left once per selector one and then left one more time on its delimiter. Reject a missing delimiter or a walk off the slots. Mark the resulting slot $`p=m-1-s`$.
* **Guessed.** On $`1^m0\,x\,y\,1^s0`$, choose to stop or to take another left step before reading the data. Force termination of this choice at the left sentinel. After $`t`$ chosen steps move left once more and mark $`p=m-1-t`$. Reject the branch if the walk goes beyond the slots. This costs at most $`m+1`$ moves on every path and encodes a choice among $`m`$ values with a single marker.
* **Deterministic late.** Use the same construction with $`t=0`$. In the supplied-early case write $`t=s`$.

Rewind by walking to the left sentinel. Store $`x`$ in slot order. Return to the mark and start storing $`y`$ at the successor of the mark. Wrap at the right sentinel by walking to the left sentinel and returning to the first slot. Stop just after filling the marked slot, without moving off it. This takes exactly $`m`$ symbols of the second block and at most one wrap, including when the mark is in the final slot. Reject an early end. The two tracks now hold

```math
X[i]=x_i,\qquad Y[i]=y_{(i+t)\bmod m} .
```

In the supplied-early case require the end marker now. For an exact guess move right once from the mark and demand one selector one per remaining slot up to the right sentinel. Demand a zero and immediate end. Thus a returning path must have $`s=t`$. Compute the parity by one sweep over the aligned slots. This costs $`O(N)`$ on every input including malformed ones, for either the supplied-early decider or the guessed recognizer. A guessed path with an invalid guess can reject. There is one valid guess on a well-formed word, and it computes both possible verdicts correctly. A branch with a wrong guess can never certify either verdict.

## A tight tradeoff on the same machine

Now allow $`s\ge t`$. After checking the first $`t`$ ones as above, walk back to the mark and move one slot left for each further one, flagging each newly reached slot. Abort on the left sentinel. There are $`m-1-t`$ slots available, so this enforces $`s\lt m`$. Demand the delimiter and end marker. No data comparison has taken place.

At the end marker, repeatedly find and erase one extra flag and cyclically rotate the $`Y`$ track left by one. To rotate, save its first bit, walk to the right edge, then sweep left, writing the carried bit and retaining the old bit for the next slot. The other tracks stay unchanged. When no flags remain, compute the inner product by one sweep. A successful branch therefore tests shift $`s`$ and costs

```math
O(m(1+s-t)) \quad \text{for }0\le t\le s\lt m . \qquad (6)
```

All branch lengths are $`O(N^2)`$ on arbitrary inputs. With $`t=0`$, the shifts $`0`$ through $`k-1`$ each take $`O(mk)`$, giving the upper bound for rank $`k`$. This algorithm makes one final decision and can wait for the end marker to perform **all** rotations and comparisons.

Fix $`1\le B\le m`$ and consider the $`B`$ realizable choices $`t_j=\lfloor jm/B\rfloor`$ for $`0\le j\lt B`$. The post-data configurations for these choices suffice to serve all shifts. Use $`t_j`$ on $`[t_j,t_{j+1})`$, setting $`t_B=m`$. The interval lengths differ by at most one. The sorted residuals $`s-t_j`$ at ranks $`k=1,\ldots,m`$ equal $`\lfloor(k-1)/B\rfloor`$. Thus one set of $`B`$ preparations attains $`O(m\lceil k/B\rceil)`$ at rank $`k`$, including preparation cost on each path.

This statement concerns the number of configurations **used** by witness paths, just as in [equation (2)](late.md#the-stronger-statement-about-configurations). A single branching machine allows all $`m`$ choices, each made by actual left steps. The balanced subset demonstrates the upper bound without giving the machine a table of chosen indices. There is no claim that this machine has at most $`B`$ reachable configurations on all branches, or that it selects the right preparation deterministically before seeing $`s`$. For ordinary nondeterministic membership only paths certifying one are accepting. The rank comparison here includes certified zeros as well.

Conversely, on typical data, answering $`k`$ distinct shifts with verified paths of cost at most $`T`$ forces $`B\ge a m k/T`$. For a deterministic machine let $`P(x,y)`$ be the common work-head motion after the header through first arrival at the selector. If $`Q_{(k)}`$ is the rank-$`k`$ cost from there through halt, [equation (1)](late.md#candidate-theorem) gives

```math
Q_{(k)}\ge a m k-P(x,y).
```

For instance, if $`P(x,y)\le a m^2/4`$ on a typical pair, every rank from $`\lceil m/2\rceil`$ onwards requires at least $`a m^2/4`$ more moves. A paid linear copy followed by one linear scan cannot suffice there. If preparation itself is quadratic, the total charge can already be paid before the selector.

## One set bit, and what a free table would change

If exactly one $`x_i`$ equals one, the answer is $`y_{(i+s)\bmod m}`$. Store the marker for $`i`$ and verify uniqueness while reading $`x`$. Store $`y`$ in order, rewind to $`i`$ and move right once per selector one. Wrap by walking back once and reject if the starting mark is reached again. Require the zero and immediate end. Return the indicated $`y`$ bit. This gives a linear-time decider even when the restriction on $`x`$ must be checked. It can defer the only query to the end. For $`x`$ fixed to have its one in position zero, the post-data configurations must distinguish all $`2^m`$ strings $`y`$, since some selector separates any two. The radius count in [the linear bound](late.md#one-exceptional-set-for-every-shift-and-offset) then gives a matching linear movement cost on all but exponentially few $`y`$. High residual count alone is compatible with this scan.

If an arbitrary **data-dependent** table were free at the cut, the machine could put all $`m`$ answer bits in order on tape with its head at the first and use the selector as a unary index. Even charging a linear walk to copy the table would leave a linear algorithm if the mapping from $`(x,y)`$ to its contents were free. The proof charges precisely the actual construction or later use of a representation. It permits an arbitrary **data-independent** initial tape at the header cut. It never demands that the machine materialize the full vector of correlations, reproduce supplied answers, or return the head to a prescribed place.

## Reproduction

Run `python3 -B scan.py` here. The simulator reads the current input and work symbol, updates one work cell, and takes at most one work-head step at a time. The external loop over branch choices enumerates possible left walks. The counters and absolute positions in the harness are instrumentation. Branches access only the marked cells and sentinels. The harness treats an abort as `None` and a returned zero as a certified bit.

The checks cover all binary strings through length eleven, both placements for all data and shifts through $`m=4`$, and every balanced menu size through $`m=120`$. They compare verdicts with direct indexing and check a generous step bound for the simulated walks. The finite tests complement the sweep counts above.
