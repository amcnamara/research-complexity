# Exactly three answers prevent the fourth batch for the bit

Use [the source and mutuality convention](../../../../../../CONTROL.md). Count **exactly three endpoints other than zero**, all the same colour. Maps are unary. A deterministic exact probe names a map, any vertex and one output coordinate. Charge the worst total number on promised paths with free computation, no coins and no within-batch feedback. Public tables include arities and truth tables, with names hidden. The hidden model can still give arities for free. Printed-bit access is a separate model.

Let $D$ bound the number of occurrences of any one input name across **both maps together**, including nonpadding names of dummy arguments. The conclusions also hold for counting just essential dependencies. All named arguments of the lower bound are essential on arbitrary probe strings.

| Joint bound | Hidden tables, first batch count for linear bit cost | Public tables, first batch count for linear bit cost |
|---|---|---|
| Zero | Empty promise | Empty promise |
| One | One probe suffices | Free |
| Two or larger, including unbounded | 3 | 2 |

At $`D\ge2`$ the cost is $`\Theta(m\log m)`$ below each threshold for any positive batch count, and $`\Theta(m)`$ from there on, even allowing unrestricted adaptation. The lower bound is [the paired change](pair.md). Thus **no use bound reaches four hidden batches or three public batches** for linear cost of the bit. Those latter thresholds for unrestricted unary common colour [allow the answer count to vary](../bit-unary-batches/batches.md) at `b69c129030a0a7d4738e10e327be5a515ccaa1bb`.

## A count and an XOR

Let $A$ be the tails, where $`P(S(x))=x`$, and $B$ the heads, where $`S(P(x))=x`$. Put $`I=A\cap B`$. These definitions count a loop in both sets. The restrictions of $S$ and $P$ give inverse bijections between $A$ and $B$. The set $`A\setminus B`$ contains zero. Both differences have equal size, and their sizes sum to four. Thus each consists of exactly **two** vertices.

Both compositions preserve ternary XOR, since unary Boolean outputs are constants, copies or complemented copies. So both fixed sets are affine over the binary field. Indeed each is closed under ternary XOR, and translation by any member gives a subspace. The intersection is empty or affine as well. Consequently

```math
|A|=|B|=|I|+2,
\qquad (|A|,|I|)\in\{(2,0),(4,2)\}.
```

For nonempty $I$ the two powers of two must differ by two, giving the second case. The argument in this section also works for affine maps of any arity.

When $`|A|=4`$, write the two internal vertices as $x,y$, the nonzero source as $z$ and the two sinks as $a,b$. In an affine plane of four points the XOR of all four is zero. Applying this separately to both planes gives

```math
z=x\oplus y=a\oplus b.
```

If the two sinks have equal colours, the colour of $z$ is zero. Under agreement every answer is therefore blue. In the other case $I$ is empty, so the first proposal $`U=S(0)`$ is itself a sink.

## The resulting decision

Write $`V=S(U)`$. Since $U$ is always a head, the common bit is

```math
b=U_1\,[P(V)\ne U].
```

If $U$ is a sink the expression simply reads its colour. If it continues then $I$ is nonempty, forcing the second case of the count and hence blue. This argument uses the stated promise only. Recognizing it is unnecessary. A test that returns blue upon continuation has yet to identify any full answer in that branch.

Three lists containing $`S(0),S(U),P(V)`$ in sequence cost $`3m`$ probes. Public tables supply $U$ in advance, saving one list. In one list use zero, the all-ones string and the $`\lceil\log_2 m\rceil`$ masks for the binary digits of the coordinate numbers, starting at zero. The extreme replies identify constants and the sign of a nonconstant output. Correcting the mask replies for that sign recovers its name. The fixed list thus determines both maps for $`O(m\log m)`$ probes.

## The small use bounds

Zero uses give a constant successor and the zero predecessor. There is only one other endpoint, so the exact-three promise is empty.

At one use the [joint support calculation](../bit-bounded-unary/costs.md#why-the-first-colour-matters-at-one-use) at `731db365827c149f2fdf31544c79d83bf3826cdd` gives $`I\subseteq\{U\}`$. Briefly, write $`S(x)=U\oplus Fx`$ and $`P(x)=Gx`$ using essential names. Source validity gives $`GU=0`$. At a tail $`x=GFx`$, neither copy matrix can lose weight. Every set bit of $x$ is read by $F$ and every set bit of $`Fx`$ by $G$. The latter bits avoid the support of $U$ and survive at the head. If that head is also a tail they must be read by $F$ too, impossible at joint use one. Thus the head in question is $U$. The exact count now forces $`I=\varnothing`$, so $U$ is always a full answer.

The [two examples with identical arities](../bit-bounded-unary/multiple.md#the-colour-of-the-first-successor-suffices) at that revision give both colours with exactly three answers. Thus for sufficiently large widths one hidden probe is necessary and sufficient for the bit in each observation model, and none with public tables. For **full search** the hidden cost is $`\Theta(m)`$ binary map or printed probes, or one whole observation, and the public cost is zero.

For this last lower bound, index $n$ groups cyclically and choose a hidden string $`e\in\{0,1\}^n`$. Use a leading constant blue bit, a constant marker, $n$ data bits and three blocks $r,t,d$ indexed by $`(i,a)`$ with $`a\in\{0,1\}`$. The successor outputs one on the marker, $e$ on the data bits and $`r_{i,a}`$ at $`t_{i,a}`$. The predecessor at $`r_{i,a}`$ reads $`t_{i+1,e_{i+1}}`$ if $`a=e_i`$ and $`d_{i,a}`$ otherwise. All unlisted outputs are zero. Every name occurs at most once and all arities are fixed.

The two tails are zero and the indicator of the selected $r$ positions, by the one cycle and forced zeros. The two heads both carry the marker and the string $e$. The sole nonzero source also determines $e$ by its support. The three answers are blue and the sets of answers are pairwise disjoint across strings. Thus $n$ binary replies are necessary at width $`7n+2`$, with zero padding available. This proof matters because making only the two heads vary would leave a fixed source available for free.
