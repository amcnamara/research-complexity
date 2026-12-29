# A common separating parity defeats interactive projection messages

**PRIOR · compare · candidate.** Use the [two-weight layout](interface.md#first-challenge). Even with unlimited rounds, simultaneous probes of all controls on each side and arbitrary joint processing of earlier messages, $s$ monotone bits obey

```math
 2^n\le 2s^2,\qquad n=\lfloor c\sqrt P/\ell\rfloor .\qquad (1)
```

The minor rounding convention for small $n$ is immaterial. Here is the precise model. In topological order each bit is an arbitrary increasing function of all earlier bits and **one** whole projected relation under inclusion. Which side is used may differ by bit. Include the final output. Each physical signal sent to many consumers counts once. Pure positive combinations use no local relation and are allowed. At a module with both local raw ports and incoming wires, presentation independence for each fixed incoming vector suffices by the one-coefficient extension argument. Require this interface even when the frozen incoming vector is not reached on every presentation. An arbitrary monotone decision on raw ports need not meet it.

Test positive pairs $`(C(\{z\}),C(\{z\}))`$ for every $`z\in E`$. For each message, record the set of points on which it is one. Start with the pool of all $2^n$ points. While any recorded set has between one and $2s$ points still in the pool, remove its intersection with the pool. Each removal empties one set forever. If (1) fails, a nonempty pool remains. Every recorded set meeting it now has more than $2s$ survivors.

Choose a uniform nonzero linear functional $f$ on $E$. Its probability of being constant on a set of more than $2s$ points is less than $1/(2s)$ by taking affine dimension as in [the one-sided calculation](interface.md#a-necessary-interface-cost). Thus one $f$ splits every nonempty surviving support. Input the **one negative** with left space $`f^{-1}(0)`$ and right space $`f^{-1}(1)`$.

Inductively its message vector dominates the vector on **each** surviving positive. If the next bit is high on any survivor, some survivor making it high has its point in the appropriate side of the negative by splitting. The local projected relation there contains that survivor's entire fiber. All earlier messages dominate that survivor's messages too. Monotonicity makes the new bit high. This includes the decision bit, contradicting rejection. This proof never selects a common orientation to witness the full computation.

The class handles all earlier independent blocks by checking control nonemptiness. It can even compute the join of two arbitrary correlated relations by sending one membership bit per possible common assignment and using an OR of ANDs, so (1) obstructs polynomial compression of such an interface. It is exponential at every fixed degree, including the supplier price below eight, throughout the two growing-width regimes. No NOT transcript frequency condition is used. Neither the existence of an unrestricted cheap supplier nor an unrestricted NOT improvement follows.
