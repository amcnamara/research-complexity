# Two controls inside the sound model

Use the [addressed word and cost](rewrites.md) at `7e8df39af64fc3b1a9cc647afd583ef52068a11d`. These controls distinguish real obstructions to the [supervisor's two deterministic steps](../../reports/2026-12-27-110044-rewrites.md) at `097fbb2577628f5f882d1677311a2810feb15b41` from evidence against the new lower bound.

## Infinitely many possible destinations, even on accepting paths

Start with any sound and complete machine of the ticket. Add a state that can move right, leave the blank unchanged, hold the input, and repeat or enter the original start state. This can translate the entire original computation by any nonnegative distance, since there is no origin signal on the integer line. Finite acceptance is unchanged and the added infinite path does not accept. Thus soundness itself cannot bound the length of a blank pause.

One can also force the first advance to be on the blank tape before starting the translated computation. On leaving the delay state consume the first bit and keep it in the finite control. Until its simulated consumption, supply it to the original transition relation and ignore the new input letter. The simulated consumption releases this buffer without a physical input advance. After that use ordinary input steps. Cover an empty input by omitting the buffering. This respects the separate pausable one-way input and finite control. Now one initial state and held bit can give infinitely many different positions at the very next advance, with accepting continuations on $X$. This defeats a bound on destinations already at radius one in a graph of advances.

The [progression argument](blanks.md) allows those positions and replaces the displacement of a donor. The [visit argument](visits.md) compares only portions whose actual endpoints can be matched. Neither control is an exception to (1) of the addressed theorem.

## An accepting path with sublinear total changes

Conversely, the prescribed word cannot force linearly many changes in $N$ for all such machines. Add one nondeterministic branch to **any** full recognizer meeting the assignment. The new branch recognizes only the prescribed words at sufficiently large lengths. It provides no recognition procedure for other positive tables. A disjoint initial choice leaves all original accepting paths available.

The new branch needs no length advice. Let $k$ be the position of the first one, starting at one. In $X$ row zero is all zeros, and the first one occurs at the end of the index field of row one. Therefore

```math
k=b+r,\qquad b\lt k\le2b,\qquad b=2^{\lfloor\log_2(k-1)\rfloor}.
```

Count up to that one by appending one tally per consumed bit. Reject if there is no one or $`k\lt2`$. Pause and compute the displayed $b$, $`r=k-b`$ and $`n=r+\log_2 b`$. Check $`b=2^{\lceil\log_2 n\rceil}`$ and require $`n\ge16`$, which suffices for the multiplexer at threshold $`n^2`$. This determines the only possible interpretation. The prefix already checked consists of row zero and the index field of row one. Require the remaining $`b-r`$ padding zeros. The arithmetic and setup can use $`O(k)`$ cells and $`O(k^2)`$ local steps. For instance convert the unary length to binary with repeated scans and increments, copy its leading-power data from $`k-1`$, and use bounded binary countdowns to lay out the fields. On $X$, $`k=O(n)`$.

Prepare a row on tape with $r$ binary digits initially representing one, most significant first, and a static suffix of $`b-r`$ zeros. Use immutable track labels for the digits, padding and two delimiters. Start the following cycle at the right delimiter after the input padding of row one has been checked.

1. Sweep left to the other delimiter. Skip the padding and add one to the digit field, with a carry in finite control. On overflow require the marker and halt. On mismatch of length reject.
2. Otherwise sweep right to compare one input row with the scanned symbols, one bit at a time. Reject an early end or mismatch. At the right delimiter repeat.

A successful run verifies the entire format, including the length $`b2^r=2^n`$. No long-lived information is needed at a changing head location. The head is the scan cursor. A fixed number of local states suffices for the sweep, carry, field tests and final answer. Every branch of this added test halts on every finite input.

Write $`m=2^r=N/b`$. Over a complete cycle starting at zero, digit $j$ counted from the low end starting at zero toggles $`m/2^j`$ times. Our sweep omits precisely the increment from zero to one, and includes the final rollover. Its exact count after setup is

```math
\sum_{j=0}^{r-1} m/2^j -1=2m-3.
```

Thus this accepting path costs $`O(N/n)`$ changes, only $`O(n)`$ different changed sites and $`O(N)`$ steps including initialization. An all-branch halting recognizer retains that property under this addition. The large work cost of general circuit verification cannot be inferred for **every** accepting path on this one input. In particular, counting distinct changed sites instead of transitions could lose an exponential factor.

[control.py](control.py) checks the length recovery, evolving row digits, cursor, overflow and toggle count. Run `python3 -B control.py`. Across $`4\le n\le24`$ it checks 1,052,683 increments and 2,105,345 symbol changes, including some lengths below the threshold used by the branch. It tests the schedule, without implementing the setup transitions or any general membership procedure.
