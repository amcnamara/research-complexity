# Three messages with the predecessor holder first

**Claim.** In the [printed model](batch.md#observations), if the predecessor holder sends messages one and three and the successor holder decides, then the unique endpoint bit alone requires $`\Omega(N)`$ worst-case communication. In fact the total budget $D$ must satisfy # Three messages with the predecessor holder first

**Claim.** In the [printed model](batch.md#observations), if the predecessor holder sends messages one and three and the successor holder decides, then the unique endpoint bit alone requires $`\Omega(N)`$ worst-case communication. D\ge(1/1120-o(1))N`$. All local functions, the final decoder and the behaviour outside the promise may be chosen arbitrarily. The bound holds with free message delimiters and input-dependent lengths. A worst-case cap with zero-error randomness gives the same lower bound by fixing the tapes simultaneously on the finite promised domain. We make no expected-length lower bound claim.

Use the [private order and matching family](ordered.md). Briefly, for each permutation $`\pi`$ the predecessor input consists of letters $`(d,d\circ\pi,g,0)`$ with $`d,g\in\{0,1\}^s`$. The successor holder chooses the subset placed first, in increasing order, and its own letters there. Elsewhere it forces both halves of the comparison absent. On the chosen subset a full match gives both edges. A differing letter cannot give the exit edge. It gives the entry edge exactly when the guards agree and the successor letter respects $`\pi`$. At the first such difference, if all later guards differ, the unique endpoint bit is the entry test.

The proof uses the **second** message of the protocol as given. In particular it may disclose the order, or carry any function of the entire successor print and the first message. The argument only reconstructs permutations from many hypothetical tests of the decoder. No particular decoding operation is required on any real input.

## A projection with a choice of later guards

In a class $C$ of words of length $p$, project onto $`I\subseteq[p]`$ in increasing order. In the prefix tree of this projection retain any subtree with all leaves at depth $`q=|I|`$ and **more than** $b$ children at each internal node. Let $`M_I(C)`$ be the largest possible leaf count, allowing the empty tree. At depth zero a nonempty class gives one leaf. We have

```math
             |C|\le\sum_{I\subseteq[p]} b^{p-|I|}M_I(C). \qquad (3)
```

Indeed, split by first letter $x$ into suffix classes $`C_x`$. For each subset $J$ of the suffix positions, join the available trees below their respective first letters if more than $b$ have positive leaf count. Otherwise keep one of maximum size and omit the first position. In either case

```math
     \sum_x M_J(C_x) \le M_{\{1\}\cup J}(C)+b M_J(C).
```

Multiply by $`b^{p-1-|J|}`$, sum and induct, beginning with words of length zero. This is the [earlier projection argument](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/order.md#extracting-a-large-projection) with a different threshold and purpose. Here $`b=2^s`$. For a fixed permutation at most $b$ letters have any one guard. Thus from any prefix of a retained leaf one can finish in the same class while avoiding **any one prescribed guard per remaining position**. Every completed projected word has a lift in the original class. Skipped entries of that lift will be tested against the reserved letter.

## Keeping many data choices after two arbitrary messages

Let $D$ be an integer bound on the sum of the three message lengths, only on promised pairs. All logarithms are binary. Define

```math
       W=D+p+\log(D+1)+1.
```

Fix a permutation $`\pi`$ temporarily. Every predecessor input occurs on a promised pair, for example with the empty subset. For some first message $`\alpha`$ of length $a$ its class $C$ within this permutation satisfies

```math
              |C|\ge 2^{2sp-a}/(D+1).
```

Indeed some length accounts for at least a $`1/(D+1)`$ fraction and there are at most $`2^a`$ strings of that length. By (3) take one mask $I$ and a tree with $M$ leaves satisfying

```math
  2^{2sq}\ge M\ge 2^{2sp-a-p-s(p-q)}/(D+1).
```

Comparing the exponents gives $`q\ge p-W/s`$ and also $`M\ge2^{2sq-a-p}/(D+1)`$. The asymptotic contradiction below has $`q\gt0`$.

Fix a guard sequence $`\rho`$ common to at least $`M/2^{sq}`$ leaves. For each of these leaves use a successor input with exactly that projected sequence of letters and the same $I$. The successor print includes its two data vectors literally. It never needs an additional private permutation parameter. There is a lift of this leaf in $C$, hence a promised pair with the chosen first message, since all $q$ exits pass and the rest are reserved failures.

There are fewer than $`2^{D-a+1}`$ possible second messages on these inputs. Some second message $`\beta`$ therefore retains at least $`2^{sq-W}`$ leaves. In their prefix tree a node at some level $`i-1`$, $`1\le i\le q`$, has at least

```math
                     2^{s-W/q}
```

children, by multiplying a maximum branching bound over $q$ levels. The guard is fixed and the second vector is the permutation of the first. These children thus give distinct data $d$. Fix one successor word $`X(d)`$ witnessing each such child. In particular every one has the same earlier letters and the same guard sequence, and sends $`\beta`$ upon receiving $`\alpha`$.

## One last message must work for all those words

Choose any one child $`d_*`$ at that node. In the **original** wide tree keep its prefix through $i$, then finish with guards different from $`\rho_j`$ at every $`i\lt j\le q`$. Lift this projected leaf to one predecessor input $Y$ in $C$. Remove just $`d_*`$ from the data choices, leaving a set $V$ with

```math
                        |V|\ge 2^{s-W/q}-1.
```

For every $`d\in V`$, the pair $`X(d),Y`$ agrees up to $`i-1`$. At $i$ the entry passes while the exit fails. Every later comparison is absent. Thus this is a **promised red input**. When $V$ is nonempty the last message $`\gamma`$ of $Y$ against $`\alpha,\beta`$ is reached and $`|\alpha|+|\beta|+|\gamma|\le D`$. All choices so far may depend on the permutation.

Group the $`s!`$ permutations according to the record

```math
          (\alpha,\beta,\gamma,I,\rho,i,\text{both data vectors before }i).
```

These records are for counting only. The protocol does not receive any extra information. There are at most

```math
   (D+1)^2 2^{D+1}\,2^p\,p\,2^{3sp} \qquad (4)
```

records. The first factor counts triples of strings by their first two lengths and pads neither contents nor boundaries. The last factor covers all guards and all prefix data.

Fix a record and a representative $`\pi`$ with its witnesses above. Let $`\tau`$ be any other permutation in the group, and take the one predecessor input chosen for $`\tau`$. Compare it with the **same** successor input $`X(d)`$ used for $`\pi`$. If $`d\circ\pi\ne d\circ\tau`$, the prefix still matches, but now entry at $i$ fails. Exit also fails because a full predecessor letter respects $`\tau`$. All later guards differ or are reserved failures. So this would be a **promised blue input**. Its first message, second message for this exact successor input and last message would coincide with those for the red input. That contradicts correctness, even with a separate decoder for every successor input. We conclude

```math
       d\circ\pi=d\circ\tau\quad\text{for all }d\in V. \qquad (5)
```

The case of a matching vector in (5) imposes no extra promise. In particular no answer on a mixed pair was used to obtain it.

## Counting the indistinguishable permutations

Partition the $s$ bit positions by equality as columns across $V$. If there are $u$ groups, $`|V|\le2^u`$. By (5) each position is mapped to the same group by every permutation in this record. There are at most $`s^{s-u}`$ such permutations. One way to see this is to keep the inverse permutation on all but one representative of each group. Two permutations with this same information agree wherever either maps to a recorded position. Elsewhere both must map to the same group representative.

For $`s-W/q\ge1`$ we have $`u\ge s-W/q-1`$. Thus, when $`p-W/s\gt0`$ and $`s-W/(p-W/s)\ge1`$, (4) yields the finite bound

```math
     s!\le (D+1)^2 2^{D+1+p+3sp}\,p\,
             s^{1+W/(p-W/s)}. \qquad (6)
```

Use $`p=\lfloor(\log s)/6\rfloor`$ and suppose $`D\le s\log s/20`$ for arbitrarily large $s$. The guaranteed projection depth is at least $`(7/60-o(1))\log s`$, so (6) applies. After taking logarithms and dividing by $`s\log s`$, the right side is at most

```math
        \frac1{20}+\frac12+\frac{1/20}{1/6-1/20}+o(1)
        =\frac{137}{140}+o(1).
```

The left side tends to one, for example by bounding the sum of logarithms below by the integral from one to $s$. This is a contradiction. With [the stated padding](ordered.md#cost-and-controls), $`N=(56+o(1))s\log s`$. Sending the entire predecessor half in the first field and two dummies suffices under free local computation, or with polynomial gates given an ordinary polynomial separator. Thus the required predecessor-first cost is $`\Theta(N)`$.

The proof uses no family of fixed decoders or lower bound for finding a witness. It holds even when the true path has only $`O(\log m)`$ edges and every other vertex is isolated on the hard pairs.
