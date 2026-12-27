# Linear size at inverse address-length error

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate construction · [Gate replay](scan.py)

For every integer $`t\ge2`$, put

```math
n=2^{4t},\qquad h=2^n,\qquad s=2^{n-t}-1.
```

On all $n$-bit words $x,i$ and binary tables $V$ of length $h$, the task is $`[x=i]V_i`$. Each seed specifies an acyclic binary branching program. Nonterminals query one wire. There is no other state. Every path tests each address wire once and at least $h-s$ distinct table wires without repetitions. Order, number of layers and number of table runs are unrestricted, descriptions free. Count all gates including terminals for the worst seed. The input precedes the independent public seed.

**The optimum is $`\Theta(h)`$.** There is a family of $n$ equally likely programs of size at most $20h+2$ each, with no false negatives and at most one erroneous program on each fixed input. Even one path costs at least $`h-s\ge3h/4`$ gates. Thus size $o(ht)$ is attainable at pointwise error $1/n$.

## Why a direct repetition costs too much

The [earlier scan](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/upper.md) keeps two random parity checks through the rejected table blocks. Replacing them by $4t$ independent checks provides error $`2^{-4t}=1/n`$ but the literal product construction replicates long scans $n$ times.

Even pruning unreachable copies need not help. Use the one-stage partition below. There is a seed whose checks just project onto the first four chunks. After four nonzero chunks, $`(2^t-1)^4\ge (3/4)^4 n`$ different check values can enter each later rejection chain. Just choose the intervening chunks nonzero too. The later chains together have length at least $`h((3/4)^4-1/4)`$ before replication. This is a cost of that implementation. The following program changes the timing of the tests.

## An exceptional set of address positions

Write

```math
R=2^t,\qquad Q=2^{2t},\qquad T=3t2^{t-2},\qquad c=tT.
```

We have $`c\le Q`$ because $`3t^2\le4\cdot 2^t`$. Check $t=2,3$ directly and use $`(t+1)^2\le 2t^2`$ thereafter. Identify the $`n=Q^2`$ address positions with points of the plane over the field of order $Q$. Fix $c$ distinct field elements in order. The public seed is a uniform pair $a,b$ of field elements. Put the points

```math
(u,au+b)
```

for those $c$ choices of $u$ in an ordered set $A$. **Any two distinct positions occur together in at most one seed.** If their first coordinates agree they cannot both lie in $A$. Otherwise subtraction determines $a$, then $b$. The seed uses $4t$ fair bits. Wire labels are part of the description. The program does no field arithmetic.

## Partition and scan

For each table index take its restriction to $A$, in the specified order, in $T$ chunks of $t$ bits. Bucket $j$ for $`1\le j\le T`$ consists of those whose first all-zero chunk is number $j$. The last bucket contains the indices with no all-zero chunk. Positions outside $A$ are free in every bucket. The bucket fractions, computed by counting all indices, are

```math
(1-1/R)^{j-1}/R,\qquad
(1-1/R)^T\le e^{-3t/4}\le 2^{-t}
```

respectively, since $`e^{3/4}\ge 1+3/4+(3/4)^2/2\gt 2`$. Thus every bucket has at most $`h/R=s+1`$ cells, regardless of the data.

1. Read $x$ on $A$ in chunk order, retaining one running parity. Test each chunk for all zeros, consuming all its bits. On failure, read its entire bucket and discard the replies before trying the next chunk. On success, read the rest of $x$ on $A$ for parity alone and select this bucket. If all chunks fail, select the last bucket. Exactly the earlier buckets have been read.
2. Read $i$ on $A$ by a full binary tree for the selected bucket, updating the same parity. If this restriction belongs to the bucket, keep it as the prefix of the representative and set a flag for even parity. Otherwise choose a fixed allowed prefix of this bucket and clear the flag. The membership and redirection are determined by the tree leaf. They require no extra query.
3. Read the remaining positions of $i$ and $x$ in pairs. Extend the representative by the actual bit of $i$ and clear the flag on a mismatch. This keeps every tested bit of $i$ outside $A$ in the tree position, including on a failed comparison. Each representative $j$ so obtained belongs to the selected bucket.
4. Read $`V_j`$, save its conjunction with the flag, and read all later buckets ignoring their replies. Enter a common chain in bucket order just after the selected bucket, one chain per saved answer. Return that answer.

The stages are acyclic. The tree and chain positions and the indicated binary flags are gate identities. The omissions are precisely the other cells of the selected bucket. In fact every path tests the real target, either in an earlier or later scan, or as the representative when $i$ belongs to the selected bucket.

## Error on a fixed input

If $x=i$, the representative is $i$ and the flag stays true, so every program is correct. If $`x\ne i`$, acceptance requires agreement outside $A$ and an even number of differences inside $A$. Fix any two differing positions **before** the seed. A difference set of size one cannot pass. For size at least two, acceptance requires both fixed positions in $A$, which happens in at most one of the $n$ programs. The argument is independent of the table values, including after redirection.

The bound is attained. Pick one line and take $x$ all zero. Set $i$ to differ only at the last two sampled positions on that line. The first chunk remains zero in both words. The all-one table gives a false positive on this seed and no other. Thus the pointwise guarantee permits a false positive in every individual program.

## Gate accounting

| Part | Gates per seed |
|---|---|
| Chunk tests, then finishing the sampled part of $x$ after a success | At most $`4c+2cT\le6h`$. Track the running parity and whether a one has occurred in this chunk. |
| Rejected buckets | At most $2h$ since each cell is in at most one such chain per parity. |
| Full trees on sampled positions of $i$ | At most $`2(T+1)(2^c-1)\le2h`$ including both parity values. |
| Remaining pairs | At most $`6\cdot2^c(2^{n-c}-1)\le6h`$. Each allowed prefix belongs to just one bucket. For each internal node of its suffix tree and each flag there is one gate for $i$ and two for the matching bit of $x$. |
| Representative, later buckets and terminals | At most $2h+2h+2$ for the two flag values at the target and the two saved answers. |

These estimates use $`T+1\le2^c`$ and $`2c\le 2Q\le n`$. In particular, a large equality sketch never has to cross a long table scan.
