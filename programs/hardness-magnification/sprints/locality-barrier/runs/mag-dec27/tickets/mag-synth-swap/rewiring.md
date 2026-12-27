# What fixed extreme rows protect

The [equal-cost example](orbit.md) exploits a permutation of the address inputs. Here is a restriction that excludes **every** such example. Let $P$ be a nonconstant Boolean function of the other address coordinates, with $`a,b`$ fresh. Use either of the two tables, with rows ordered $`00,01,10,11`$.

| Mask | $`00`$ | $`01`$ | $`10`$ | $`11`$ |
|---|---|---|---|---|
| Majority | $0$ | $P$ | $P$ | $1$ |
| Masked XOR | $0$ | $P$ | $P$ | $0$ |

Let $F$ be that table. Form $G$ by substituting raw inputs or fixed bits **globally** at the input ports of $F$, allowing repetitions. If $G$ agrees with $F$ off $`01`$, then it agrees everywhere. This statement does not require any assumption about the circuit cost.

## Reduction to permutations

The unchanged row $`10`$ forces every essential variable of $P$ to remain essential. The unchanged extremes compared to $`10`$ force $`a,b`$ both to remain essential too. For majority use one witness with $`P=1`$ and another with $`P=0`$. For XOR use a witness with $`P=1`$ twice. Hence the old essential inputs must map onto the same number of essential inputs. By finiteness the map on them is a permutation. Extend by the identity elsewhere.

Write $`\sigma`$ for the resulting permutation taking an old variable name to its new name. If $`\{\sigma a,\sigma b\}=\{a,b\}`$, then $G$ is symmetric on $`a,b`$ and row $`10`$ determines row $`01`$.

## Majority

If the new pair is disjoint from the old pair, its forced $`11`$ conflicts with the old forced $`00`$. If it shares just $a$, write $G$ as majority of $`a,c,H(b,x)`$ where $c$ is the new coordinate and $x$ collects the rest. The old $`00`$ with $`c=1`$ gives $`H(0,x)=0`$. The old $`11`$ with $`c=0`$ gives $`H(1,x)=1`$. Hence $`H=b`$, and $G$ is symmetric on $`a,b`$. If just $b$ is shared the same two tests give $`H=a`$.

## Masked XOR

Call a pair a factor of a table if every positive address has different bits there, and exchanging those bits leaves the table invariant. Here a positive address means a one of the table. A factor allows both mixed orientations independently of the other bits. We use two facts.

1. A factor $q$ of $G$ cannot meet $`p=\{a,b\}`$ in just one element. Take a one in row $`10`$. Exchanging a shared coordinate with its opposite in $q$ produces a one on a forbidden extreme row.
2. Every factor of $G$ is a factor of $F$. This is automatic for $p$. For a disjoint pair, the factor conditions hold in row $`10`$ of $G$, so they hold for $P$ itself. Thus they hold in both mixed rows of $F$, and the extreme rows of $F$ vanish.

Now $p$ is a factor of $F$. Whenever $q$ is a factor of $F$, the pair $`\sigma q`$ is a factor of $G$ by substitution, hence also of $F$ by the two facts. Iterating until the first return to $p$ gives that $p$ is a factor of $G$. This proves equality on $`01`$.

## Scope for the transfer

The result excludes a zero-gate operation on whole inputs. It says nothing about replacing only **some** uses of a wire, changing a gate type, or redesigning the circuit. In particular [the saturated majority example](majority.md#what-leaks-at-the-threshold) changes the second arm internally and evades this restriction. Excluding permutations by fixing the extreme rows does not justify pricing the unilateral edit by one more gate.
