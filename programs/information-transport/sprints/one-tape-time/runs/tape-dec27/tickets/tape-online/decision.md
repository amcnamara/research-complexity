# The parity of all answers without reading back data until the end

ONLINE · [Online obligation](../../../../../../OBLIGATIONS.md) · Counterexample to a proposed transfer, independent review open

On exactly the same input $`F\#x`$ with $`m=n`$, compare two contracts for the [binary convolution](deadlines.md). One requires the bits in order before advancing to the next symbol. The other asks, at the end, for the parity of **all** those bits. On the public power-of-two pattern the first takes $`\Omega(n\log n)`$ time on average under independent fair data by (1). The second takes $`O(n)`$ time on **every** pattern and data word, from blank, including preparation and output. The comparison concerns a specific proposal to infer compulsory early reads from sensitivity to the answers. It gives no lower or upper bound on MCSP.

## One decision for every fixed linear summary

Over binary vectors of any fixed dimension, choose a fixed linear map $A$ and vector $b$. Start at zero, update $`s_{i+1}=A s_i+b y_i`$, and ask any fixed Boolean question about $`s_n`$. Identity $A$ and scalar $`b=1`$ give parity. Zero $A$ and the same $b$ retain the last answer. Taking a direct sum permits a constant list of summaries and a final selector bit **after** the data if desired. That optional selector is extra input, absent in the parity comparison.

Read $F$ oldest to newest, so $`F[j]=f_{n-1-j}`$. Compute the weights from lag zero upwards, keeping just the current weight and accumulator in finite control.

```math
w_0=b f_0,\qquad w_{k+1}=A w_k+b f_{k+1},
\qquad
s_n=\bigoplus_{k=0}^{n-1} x_{n-1-k}w_k .
\qquad (3)
```

Indeed $`x_j`$ contributes $`\bigoplus_{i=j}^{n-1} A^{n-1-i} b f_{i-j}`$ per unit coefficient by expansion of the state rule. This equals $`w_{n-1-j}`$ by the weight recurrence. The identity holds for every word. No distributional or error allowance is used. [Summary.lean](Summary.lean) proves (3) as `TapeOnline.terminal` for bit vectors, newest input first in the list, with an arbitrary lag function, zero-preserving additive $A$ and zero start. Finite dimension is needed for the implementation.

### Paid one-head implementation

Use the [slot and tape conventions](deadlines.md#experiment-and-source). The only length information is the pattern and its delimiter. Reject malformed words outside the language $`F\#x`$ with both words binary and of the same positive length. Put left and right sentinels around a copy of the pattern in consecutive cells. During the separator pause, walk back once to the first cell. During the data, visit cells in increasing order and record each bit in a fresh field beside the corresponding pattern symbol. A product alphabet implements the two fields with one head. Advance without keeping the data bit in control. No prior data cell is probed. Test the end marker against the right sentinel and reject a second separator, a length error, an empty pattern or a missing separator. A rejecting scan can consume the rest through the end marker. On a valid word, pause there and sweep once left. Each cell supplies $`f_k`$ and $`x_{n-1-k}`$ together. Update the weight and accumulator of (3). At the left sentinel give the decision. There is one probe per transition and a bounded number of transitions per cell on each pass, including turns and stalls. Thus the total is linear in encoded input length even for malformed inputs. No reset service, advice, free work head or prewritten pattern is used.

## Where the attempted decoder fails

Take the explicit kernel from [§4.2 of Clifford, Jalsenius and Sach](https://theoryofcomputing.org/articles/v015a002/v015a002.pdf#page=15). Its lag-zero coefficient vanishes. The first answer is constant. The next is $`y_1=x_0`$. More generally, $`y_i=x_{i-1}`$ plus a function of earlier inputs for $`1\le i\lt n`$. Consequently every word of $`n-1`$ nonconstant answers occurs, and changing just **one** of those answers can flip the requested parity. An optional addition of the lag-zero tap makes the whole output map invertible and preserves every sibling cross-matrix in (1).

The decision machine need not resolve even $`y_1`$ in its slot. At that time its probe, state and new data field are independent of $`x_0`$ for fixed $`x_1`$ and pattern. An online machine could instead remember this single bit in control. A compulsory physical revisit does not follow from that one answer. The online bound uses blocks of answers to exceed control capacity.

* **A failed reconstruction.** Set $`n=m=16`$, use lags $`1,2,4,8`$, and take sibling slots $`[0,4)`$ and $`[4,8)`$. Compare the zero word to the word with just $`x_0=1`$. The outside is identical. The first right answer $`y_4`$ flips, yet the final parity agrees because exactly four answers flip. Work-cell overlap in these slots is empty for the logging machine. All control and head data needed to replay the right slots agree. Even adding the final bit does not recover the first right answer.
* **Two continuations of one state.** Fix the first eight data bits to a one followed by seven zeroes. Complete by zeroes or set just $`x_{14}=1`$ in that completion. Only $`y_{15}`$ changes. The two decisions differ and the common state can postpone the distinction until the backward sweep. The stored prefix serves both futures without a separate read at each possible deadline.

For blocks away from the last slot the head never returns to a logged data cell during the stream. The final sweep may use all those cells. Treating that sweep as many different earlier deadlines would count counterfactual observations. A free trie could defer even the cost of computing its transitions. Here actual transitions on the single work tape achieve the separation.

## Scope and replay

The transfer fails at the requirement in step 3 of [the decoder](deadlines.md#which-bits-have-to-cross) to obtain the missing answers **during the charged run**. To reopen it for [exact truth-table membership](../../../../../../STATE.md), exhibit an extraction with charged access to the one deterministic state, including probes, restoration or copying and every suffix trial, and show how the charged work sums on a single input or a common distribution. The parity machine supplies no transformation of those truth tables. A guessed accepting path need not reproduce the same pre-left state across different completions. Nothing here strengthens the known threshold dependence.

Run the algebraic check from `lean/` using the repository's pinned Lean 4.19.0.

```sh
$HOME/.elan/bin/lean -t 0 -DwarningAsError=true ../programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online/Summary.lean
```

`#print axioms` reports `propext` and `Quot.sound` only. The machine construction, time accounting, lower bound and transfer obstruction are hand arguments. No novelty or independent verdict is asserted.
