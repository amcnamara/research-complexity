# Reader costs in an actual answer and in a random core

Use [the fixed experiment and notation](one.md#setting). In a minimum graph choose two distinct wires $u,v$. Write $`f=f_u+f_v`$ for their total number of readers with multiplicity and $D$ for the number of distinct gates reading either. Then $`f-2\le D\le f`$. At most one AND and one OR can read the same two sources, since duplicates could be merged.

## Deleting all readers for one part of an answer

A supported table $V$ obtained by changing any subsets of these uses, with either forced value for each, splits as a disjoint union of four tables $`V_{ij}`$ on the slice. Each **nonconstant** part satisfies

```math
 C(V_{ij})\le c-D+4-(d+1)\le c-f-d+5 . \qquad (12)
```

The partition is by the two source values **after** the interventions. A part is the output AND the test that this pair equals $`(i,j)`$. Its support is contained in $T$.

To prove the bound, feed constants to every pin reading one of the two sources. At changed pins use the specified intervention. At all others use the guesses $i,j$. Keep the computed values of both sources as well as the output. All $D$ readers disappear by propagation, even if one source is itself a reader of the other. Test the two computed values against the guesses and conjoin the tests with the output, for at most two inversions and two ANDs.

These two equality tests pass exactly when the guesses match the recomputed source values in the changed graph. If correct, all evaluations agree by induction. Conversely, if both tests pass, the constant-fed signals solve the defining equations of the changed graph at this input. Its acyclic evaluation is unique. This argument avoids using the original value of a later source when an earlier change affects it.

Restrict the $d$ bits of $Z$ and $y$ to the values for $T$. Throughout, every remaining one of those bits is essential, by a positive address and its neighbor with that bit flipped. For a nonconstant final part there is always another essential input. Thus each restriction saves at least one gate. Constant parts can just be supplied free, or charged one each. As usual propagation gives the same price for every nonconstant final table in both conventions.

For example, in the surviving [high primary pair](scratch.md), on $T$ the source values are exactly $`(1,p_i)`$. All variation is in the part at $`p_i=0`$. Its restriction to that half, if nonconstant, has cost at most $`c-D-d`$. In fact no equality tests are necessary for primary sources. Fix $y=1$ and $`p_i=0`$ in the changed graph, which deletes the $D$ gates immediately, then restrict the $d$ essential $Z$ bits. This prices a function of the two scratch bits and the remaining address bits.

## A pointwise price for the original positive sets

Apply the four-part construction to the **unchanged** graph, then specialize $y=0$. By [the joint exclusion (4)](one.md#a-quantitative-obstruction-for-two-sources), on each $`E_i`$ the other source has the value opposite to its forced bit. Each $`1_{E_i}`$ is therefore one of these four masked outputs. With (5) we obtain, for each source $i$,

```math
 f_i-\Delta-3\le C(1_{E_i})\le c-D+4,
 \qquad f\le \frac{2c+2\Delta+18}{3} . \qquad (13)
```

The last inequality uses $`D\ge f-2`$ and sums over both sources. This part holds without any probability bound.

## Simultaneous bound for all minima on a draw

Let $`e=m+q^2`$. Let $`\mathcal C(G)`$ be the set of trimmed minimum graphs for the drawn function, with ordered pins and with gate names identified up to renaming. Let $`\nu(C)`$ count NOT gates. Write $`f(C)`$ for the largest total number of readers of two distinct wires, including primary inputs. Set

```math
 R(C)=\sum_w f_w\log\max(1,f_w),\qquad
 W(C)=\nu(C)L+\max(f(C)L,R(C)).
```

For any fixed $`\delta\gt0`$, except on mass at most $`2^{-\delta B+O_\mu(S)}`$,

```math
 \sum_{C\in\mathcal C(G)}2^{W(C)}
 \le 2^{cL-e+\delta B} . \qquad (14)
```

In particular the graph and pair may be chosen **after** seeing the entire draw. Simultaneously for all such choices,

```math
 \nu(C)+f(C)
 \le c-e/L+\delta S
 \le (\epsilon-q^2/B+\delta)S+1/L
 \le (31\epsilon/32+\delta)S+1/L . \qquad (15)
```

Here $`\epsilon B/32\lt q^2\le\epsilon B/8`$ by rounding. The sets of paired choices $A$ are unrestricted and the result holds in either experiment and their fair mixture.

**Encoding proof.** Traverse from the output gate by depth first search in pin order. Give each gate its discovery number. Record the gate types and whether each pin discovers a new gate or refers to a known gate or primary. Write $`h_w`$ for the number of references of the latter kind to wire $w$. Record this vector by unary counts in discovery and primary order. This costs $`O_\mu(S)`$ bits altogether. Recording the remaining sequence of destinations suffices to reconstruct the graph up to renaming, including sharing.

There are $`2c-\nu`$ pins and $`c-1`$ discoveries, since all gates are reachable. A repeated operand is impossible in a minimum graph. Therefore $`\sum_w h_w=c+1-\nu`$ and $`0\le f_w-h_w\le1`$. With the vector given there are at most $`(c+1-\nu)!/\prod_w h_w!`$ possible sequences. Their log count satisfies

```math
 \log\frac{(c+1-\nu)!}{\prod_w h_w!}
 \le (c-\nu)L-\sum_w f_w\log\max(1,f_w)+O_\mu(S).
```

Indeed $`\log(h!)=h\log h-O(h)`$ for positive $h$, by integration or Stirling. Reducing each positive multiplicity $f_w$ by at most one costs $`O(1+\log f_w)`$ in the corresponding summand and $`O(S)`$ in total. Also $`R(C)\ge f(C)L-O(S)`$, since $`t\log(S/t)=O(S)`$ from above for $`t\gt0`$, applied to the two largest counts.

The gate records, the discovery flags and the multiplicities already determine $`W(C)`$. Thus summing its exponential over all graphs of size $c$ with these properties gives at most $`2^{cL+O_\mu(S)}`$. This counts all functions together.

Every fixed graph computes one core and hence has probability at most $`2^{-e}`$ of occurring as a minimum graph for the random core. Indeed the final $Z$ at $y=0$ recovers the payload and one complete [leading-zero block](primary.md#simultaneous-event) recovers the seed. The adjustment procedure changes neither. Thus the expected sum in (14) is at most $`2^{cL-e+O_\mu(S)}`$. Markov's inequality proves (14).

In particular for fixed $`0\lt\alpha\lt1`$, all wires of fan-out at least $`S^\alpha`$ together have at most $`(c-e/L+\delta S-\nu(C))/\alpha`$ readers counted with multiplicity, by the $`R(C)`$ term.

For one graph let $`M(C)`$ count the union of distinct supported answers from the two sufficient tests. Even charging every pair and every choice separately gives

```math
 \log(1+M(C))\le f(C)+O_\mu(L)
 \le (\epsilon-q^2/B+\delta)S-\nu(C)+O_\mu(L).
 \qquad (16)
```

The second inequality holds on (14). Every event of mass $`2^{-o(B)}`$ retains relative mass $`1-o(1)`$ there for each fixed $`\delta\gt0`$. The estimate is exponential in $S$ at fixed slack. It cannot settle polynomial growth. In particular it would be invalid to send $`\epsilon`$ to zero with length in the given experiment. The [projection bound](probes.md) uses the actual answers and can be much smaller than (16).
