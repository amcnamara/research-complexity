# Replacing two uses of one NOT on graphs of either parity

**Supervisor extension at alignment, 27 December 2026.** [REVERSE's two-use construction](https://github.com/amcnamara/research-complexity/blob/016581897f978af856b55b6d505d6817e79a0c55/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rewire/two.md) uses even order to guarantee a vertex that passes at the all-zero address. Here is a small change for **all connected simple four-regular graphs and every odd charge**. The only new issue is how to force rejection on the raw columns.

Use the [two-address closures](../../../CONTROL.md) on $`P=16v`$ ports. Write $`C_0`$ for minimum monotone separator size. Use the same accounting as REVERSE. An old binary AND or OR gate costs one, the one shared NOT costs one, and both uniform cut settings of every old wire are available free for the replacement experiment. Count the new binary gates once, with unrestricted sharing, free inputs, constants and wires. Let $`E_j`$ be their minimum when at most $j$ different signals replace the two outgoing uses without changing the rest of the circuit.

For this supplied circuit the answer is still $`E_2=0`$ and $`E_1=C_0`$. No circuit lower bound is assumed for the identity. The original already pays for one copy of a full monotone separator through transformed inputs.

## The empty column and its neighbors

When $v$ is odd, choose constant tables whose incidence sums are the public charge plus the all-ones vector modulo two. The target has even total, so a spanning tree realizes it. This raw column is empty. No increasing producer zero on all raw rows can take value one there.

At each vertex partition its sixteen addresses by fixing the last two coordinates. Within each of the four classes, compute an AND for **each** distinct unordered pair of its four ports. Let $h$ be the OR of the $`24v`$ results. Every gate in this network is zero on every raw row. A nonempty star of a raw column cuts at least one class in two or four tuples, since its parity test restricts there to one affine equation on two bits. Hence $h$ is one on every **nonempty** raw column. Nonempty columns exist. For any designated vertex $w$, use constant tables with incidence sums equal to the charge toggled just at $w$. The column is full except for the empty star there.

## Cost and exact replacement

Keep REVERSE's gate order. Fix any vertex $w$. With $u$ ranging over ports, use one physical $`z=\neg h`$ twice as $`z_1,z_2`$. Let $f$ be an optimal monotone separator with constants propagated away. Compute

```math
\begin{aligned}
L&=\bigvee_a(h\land u_{w,a}), &D&=\bigwedge_i(h\lor u_{i,0}),\\[0pt]
A&=z_1\lor L, &B&=z_2\land D,\\[0pt]
m_u&=(A\land u)\lor B, &F&=f((m_u)_u).
\end{aligned}
```

The index $i$ runs over vertices. Compute the inner gates of $`L,D`$ first. The cost is at most $`C_0+82v+32`$, counting $`48v-1`$ for $h$, $`31`$ for $L$, $`2v-1`$ for $D$, three for the NOT and its two parents, and $`32v`$ for the transformed inputs. On every positive $`A=1`$. On every negative $`B=0`$, since if $`h=0`$ the negative cannot contain the all-zero address row. Thus the transformation raises positives and lowers negatives. Substituting one and zero respectively makes it the identity, for free.

Under the uniform zero cut, $`F_0=0`$ on raw rows. Under the uniform one cut, $`F_1=1`$ on nonempty raw columns. A successful common replacement must itself separate these two sets. Apply the [saved-wire comparison](https://github.com/amcnamara/research-complexity/blob/016581897f978af856b55b6d505d6817e79a0c55/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rewire/two.md#every-saved-wire-and-the-lower-bound) on these sets only. The producer gates and the gates of $L$ are zero on raw rows. Every gate of $D$ is one on nonempty raw columns. At cut zero the controls, transformed inputs and internal copy vanish on raw rows. At cut one the controls, transformed inputs and internal copy are one on nonempty columns, and $`A\land u`$ is exactly $u$. Replace each such saved wire by zero, one or the corresponding input as indicated. This increases or preserves the replacement on raw rows and decreases or preserves it on nonempty columns.

The resulting ordinary monotone circuit rejects zero by comparison to **any one** nonempty column. It therefore separates all raw words and both closures. This proves $`E_1\ge C_0`$. The opposite bound uses a fresh monotone separator as the common signal, since on positives cut one succeeds and on negatives cut zero succeeds.

## Local check and scope

The following check covers all 32 local slope and offset choices. It compares the original three pairs at zero with the four-class version. The only missed star in the revised test is empty.

```python
from itertools import combinations

missed = []
for slope in range(16):
    for bit in (0, 1):
        star = {a for a in range(16) if (a & slope).bit_count() % 2 == bit}
        old = 0 in star and any(a in star for a in (1, 2, 3))
        new = any(a // 4 == b // 4 for a, b in combinations(star, 2))
        assert new == bool(star)
        if new and not old:
            missed.append((slope, bit))
assert len(missed) == 15
```

The global circuit comparison is a hand argument pending independent review. The [checked fixed-family lower bound](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) at $`k=0`$ makes the extra cost exponential on a chosen graph at each sufficiently large order under its packing, lifting and degree assumptions. This concerns the fixed rewiring experiment. It gives no additional lower bound against arbitrary redesign.
