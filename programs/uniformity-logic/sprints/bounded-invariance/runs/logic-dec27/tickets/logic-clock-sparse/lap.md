# A complete cycle with the wrong lap boundaries

CLOCK · adverse test for [the four-letter example](four.md)

The full-lap maps have a transitive product on all $`4^n`$ words. The product does **not** give the physical cycle length. This distinction matters since using it as a lower bound would give an immediate positive answer.

## Two different numerals

Call the letter scan with initial active bit one $A$ and with zero $B$. For old letter $a$ and bit $c$ emit $`y=(a-c)\bmod4`$. The new bit $`c'`$ equals $c$ at zero output and $`[y=2]`$ otherwise. For either initial bit, read $n$ old letters, returning the $n$ emissions in their original order. The following lists of digit values are indexed by the physical letter $`a=0,1,2,3`$.

```math
u=(0,3,2,1),\qquad v=(0,3,-2,1),\qquad
v(y)+4c'=u(a)+c .
```

Write $U,V$ for the corresponding sums with the first digit least significant in base four. The eight cases of the identity telescope to

```math
V(Aw)+4^n c_A=U(w)+1,\qquad
V(Bw)+4^n c_B=U(w) ,
```

where $`c_A,c_B`$ are the respective outgoing bits. Each numeral runs bijectively over the residues modulo $`4^n`$. Its low digit is recovered from the residue modulo four, then subtract that digit and divide by four. Thus both maps are bijective and

```math
V(AB^{-1}w)\equiv V(w)+1\pmod{4^n}.
```

The composite is one full cycle. In contrast, the actual controller always uses a **forward** scan with initial bit set by the most recent nonzero letter, which at any nonzero queue is the last nonzero letter of the queue. For the real $n$ moves from $w$ let $T(w)$ be the new queue and $`p(w)`$ that initial bit. Directly,

```math
V(T(w))\equiv V(w)+4\sum_{i=0}^{n-1}4^i[w_i=2]+p(w)
\pmod{4^n}.
```

The extra term comes from $`U(w)-V(w)`$. In particular a queue of ones is fixed by $T$ and moved by the transitive product. This calculation concerns the actual rule even if the continuation has already missed its only accepting exit. On the completed permutation of [the return question](four.md) the exceptional final transition is different again.

There is also a size problem with scheduling the transitive product externally. Two whole passes per value through a full cycle would require $`2n4^n`$ letter moves at gap $`2n`$ bits. For fixed finite control this violates the no-repeat bound on any progression-free raw accepting word for all large $n$. Cutting it short or changing the representation would require a new forcing argument.

## Can one order the circular words instead?

No rotation-invariant scalar can strictly rank a nonempty part of the active cycle while remaining nondecreasing on **every** ordinary transition of the completed permutation. This remains true if one asks for monotonicity only on transitions whose surviving suffix ends in two. Indeed any word containing a two can be rotated to put a chosen two last. The permitted transition decrements its circular successor modulo four and rotates. Up to rotation, repeat it one, two or three times as needed to turn that successor into two. The chosen predecessor stays two. That change is also reversible by further decrements. Moving around the circle makes the entire word twos. Thus every such scalar is constant on all words with a two, including the seed and exit. The same argument rules out any nontrivial conserved **cyclic** local statistic distinguishing two such words, irrespective of the statistic's radius.

The control bit is no help for a conserved quantity which is the sum of a cyclic statistic and a function of that bit. On a queue ending in one with initial letter two, a copy changes the bit from zero to one while merely rotating the queue. The two bit corrections must therefore coincide. These statements place no restriction on a general potential sensitive to the position of the cut.

## Verification

[Lap.lean](Lap.lean) verifies the table, the full telescoping equality including final carry, and the difference formula. From `lean/` run `~/.elan/bin/lean -t0 -DwarningAsError=true` on the relative file path. Lean 4.19.0 printed subsets of `propext` and `Quot.sound`. The interpretation as residues, control comparison and rotation argument are hand proofs.

Run `python3 -B lap.py` here. [The check](lap.py) compares the maps on every word through width eight starting at two. The product cycles have sizes $`16,64,256,1024,4096,16384,65536`$. The cycles containing the seed in the completed single-letter permutation instead have sizes $`7,30,59,708,1664,6466,45013`$.
