# Why a square needs a variable edge price

Keep [the square notation](squares.md#charging-the-other-path). The bound $2h+1$ there is sufficient, but a finite check recorded no edge charged in both orientations. This has an exact reason. For a fixed upward edge varying coordinate $`i_d`$, the matched endpoint $`j_d`$ is unchanged throughout any square charging it. In the lower case $d=c$, its bit is zero. In the upper case $d=b$, its bit is one. Therefore **at most $h+1$ objects in total** charge that edge. In fact the allowance is $h$ when the bit is one. The right side of (10) can be replaced by

```math
                         2^k\big(|A|\sqrt{|B|}+|B|/4\big).
```

Exactly half the edges in each direction have the paired bit zero. The exponent is unchanged. The following tests show the need for a price that grows with the integer difference, even on good words.

## A concentrated lower charge

Use integer $`q\ge4`$ and $r=4q$. Put all starts first in two successive blocks $A,B$ of $2q$ starts each. Match to the suffix in any order. Write a prefix as its two sets of ones. In $A$ use the first $q$ coordinates as labels $`1,\dots,q`$ and fix the last $q$ to one. In $B$ reserve distinct coordinates $`b_1,\dots,b_q,c`$. Of the other $q-1$ coordinates fix $`\lfloor(q-1)/2\rfloor`$ to one and the rest to zero. Omit these fixed sets in the notation below. Use precisely the following prefixes with **all** suffixes.

```math
                 (\{i\},\{b_i\})\quad(1\le i\le q),
                 \qquad(\{1\},\{b_1,b_2,c\}).
```

For two distinct first labels the lexicographically later prefix gains the smaller label and at least its corresponding $B$ position. To check the extra prefix against label two, it gains the smaller label and $`b_1`$ and $c$. For equal labels there are two gains in $B$. Thus no comparison of distinct prefixes has a sole gain. At equal prefixes the starts agree. All specified pairs are unwitnessed.

Fix the suffix with ones at all matches to $A$ and to the $`b_i`$, zero at the match to $c$, and values agreeing with all fixed $B$ bits elsewhere. Each of the first $q$ words is good for the counts in the proof of (9), since both signs are available at every suffix position and the fixed bits give the required densities. The final section gives an extension if the preliminary prefix-tree filter is also imposed.

In this subcube let $z$ have just the fixed ones in its prefix and $`x=z+e_c`$, writing $`e_c`$ for the increment at the indicated start. Then $F(z)=q$ and $F(x)=1$. Indeed deleting a fixed $A$ bit produces a different background. Among the marked points above $x$ only the extra prefix with its label removed contributes. Each middle $`z+e_{b_i}`$ has label $i$ and uses the zero at $c$ for the upward choice. Hence the edge $`z\to x`$ of difference $q-1$ gets exactly $q$ lower charges including one tie.

## A concentrated upper charge

Keep the same $A$ convention. In $B$ use $q$ positions $`c_1,\dots,c_q`$ and fix the others with $`\lfloor q/2\rfloor`$ ones. Write $`C=\{c_1,\dots,c_q\}`$ and use the prefixes

```math
                 (\{i\},C\setminus\{c_i\})\qquad(1\le i\le q)
```

again with all suffixes. Two distinct prefixes give at least two gains as before. Use ones at all matches to $A$, zero at matches to $`c_1,\dots,c_{q-1}`$, one at the match to $`c_q`$ and the matching values on fixed positions elsewhere. Take $t$ with the fixed ones and all of $C$ in its prefix, and $`x=t-e_{c_q}`$. Then $F(t)=0$, $F(x)=q$. Each $`i\lt q`$ has a middle $`t-e_{c_i}`$ of label $i$ with $`b=c_q`$ and $`c=c_i`$. The edge $`x\to t`$ receives $q-1$ upper charges.

## What counts as good

The proof of (9) discards words of high prefix-tree cost only to ensure enough usable choices, and its lower count may retain **every word passing the three usable counts**. More formally, let $G$ be exactly the set meeting those three counts, without any condition on the route to its leaf. The exceptional estimate in that proof bounds $`|S\setminus G|`$, since failing any count implies a low initial count or many forced vertices. Run the same proof with $G$. The two examples then have all indicated charges.

Even the preliminary filter can be imposed. Insert $r+2$ unpaired bits between the starts and their mates. For every displayed prefix take marker $01$ followed by **all** $r$-bit strings. Include every other start prefix too, with marker $10$ and a repeat of that start prefix. Retain every matched suffix throughout. A comparison between the types has a gain in the marker. Between two different new starts there is a gain in the repeat. The old comparisons remain valid. No new marked point enters the fixed marker $01$ slice of the calculation, since only matched starts are varied in defining $F$. The old words now have only two forced vertices, precisely the marker, since all start prefixes occur. Thus they pass even the prefix-tree filter for $`r>128`$. The overall lists remain exponentially sparse. They disprove a uniform constant bound per edge under the three count conditions. They make no claim that most edges of a dense extremal family have large multiplicity.

[stress.py](stress.py) tests these two families using the explicit full-suffix rule. The [earlier replay](squares.py) also counts both kinds of charge on sampled interleaved lists.
