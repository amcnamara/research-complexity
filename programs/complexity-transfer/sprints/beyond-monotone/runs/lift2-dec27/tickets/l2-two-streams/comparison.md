# Two arbitrary serial circuits share one extra NOT

**REVERSE · reuse · candidate.** Yes. On any common input cube, suppose two Boolean circuits have at most $k$ NOTs each, placed anywhere. Let $u,v$ count their binary gates separately, choosing the second circuit so $`v\le u`$ if desired. A single circuit returns **both** answers exactly on the entire cube with at most $k+1$ NOTs and total size at most

```math
 (k+2)u+\big((k+2)(k+1)+1\big)v+100(k+2)^3 . \qquad (1)
```

Here the binary basis is AND and OR. Count every physical gate once including unary NOTs on inputs or internal producers. Wires, constants, inputs, depth and fan-out are free. If the original circuits share gates we can count those binary gates in both $u$ and $v$ for this upper bound. For total size $s$ this gives $`O((k+1)^2s+(k+1)^3)`$ even with shared gates in the original. Thus for $P$ ports and $`k\le\lceil\log_2 P\rceil`$ we can take $c=2$ in the question. There is no restriction on bypass wires, common producers, or which earlier negations a gate can read.

The construction replaces the exposed monotone cuts of [the earlier asymmetric merge](https://github.com/amcnamara/research-complexity/blob/405f76f37e1019129044825247b9306123d0d5e4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-ambiguity/merge.md) by comparisons with a variable threshold. Its main point is the order in which to ask those comparisons. We give the full gate argument here.

## A serial circuit as a comparison

Put $`N=2^k`$. Record the inputs to the NOT gates in topological order, high bit first, padding with trailing zero positions for a shorter circuit. Call the resulting integers $`p,q\in[0,N-1]`$. Padded positions have no uses. This transcript convention includes negated inputs and permits two NOT gates in succession.

A pair of rails for a bit $z$ consists of wires for $z$ and $1-z$. They will be used as inputs to binary gates. Reversing their roles costs nothing. Reliable rails can be added by a binary ripple adder using only AND and OR. For instance an XOR uses two products and one sum per rail, and a majority uses three products and two sums per rail. Two XORs and a majority give both sum and carry in at most 22 gates per digit. This also gives subtraction modulo a power of two by complementing the subtrahend rails and starting with carry one. On inconsistent rails this is still an acyclic circuit, with no specified arithmetic meaning required.

Given rails for the digits of a proposed integer $w$, compute $`[q\ge w]`$ by traversing the second circuit **once** with its NOTs cut. Supply the low rail $`1-w_i`$ of the proposed digit in place of the NOT output at position $i$. Keep the producer $`d_i`$ at each cut. Use the reverse fold

```math
 M(d,b,z)=(d\land b)\lor((d\lor b)\land z),\qquad
 G_{k+1}=1,\qquad G_i=M(d_i,1-w_i,G_{i+1}). \qquad (2)
```

Through the first difference every producer is exact, since all earlier substitutions agree with the true NOT outputs. At an agreement the two arguments are opposite and pass the tail. At the first difference they are both one for a win and both zero for a loss. Thus $`G_1`$ is correct even though all later gates may have received wrong supplies. On a tie the terminal one passes. This argument works also with fixed high bits prepended to $q$, using them as further producers without actual NOTs. We will use $N+q$ with two leading bits zero, one. A comparison costs $v$ binary gates and at most four more per compared digit. In particular no table of $N$ settings is built.

## First try the midpoint

For $`[p+q\ge N]`$ let the two circuits supply one another's cut outputs. At position $j$ compute both incoming producers before either replacement. Give each circuit the **other** producer as its proposed NOT output. As long as their bits are opposite the replacements are exact. The first equal pair of bits decides, two ones winning and two zeros losing. An entirely opposite pair of strings has sum $N-1$ and loses. So use $M$ on the two producers at each position with terminal **zero**.

This rule alone does not implement arbitrary thresholds. For example at $k=2$ both $(0,0)$ and $(1,1)$ have initial bit pair $(0,0)$, yet the outcomes differ at threshold two. The first pair cannot already decide. Changing the terminal value alone also fails.

## Move the boundary one digit at a time

Suppose the threshold $`a\in[0,2N-1]`$ is supplied in both rails. For analysis put

```math
 r=\min\{N-1,\max\{0,N+q-a\}\}.
```

Then

```math
 [p+q\ge a]=[q\ge a]\ \lor\ [p+r\ge N]. \qquad (3)
```

If $`q\ge a`$ the first term suffices. If $`N+q\lt a`$ then $r=0$ and both comparisons on the right fail. In the remaining interval the substitution is exact. The first term costs one comparison (2) with a leading zero on $q$.

For the second term we would like to cross $p$ with $r$. We have no circuit giving the digits of $r$ in both rails. We only need the next **positive** digit while the strings seen so far are opposite. Make one traversal of the first circuit. Let $`c_j`$ be the incoming producer at its cut $j$. Use the following wires to generate its substitute $`b_j`$, in order from $j=1$ to $k$.

1. Form a $k$-digit word $`B_j`$ consisting of $`b_1,\ldots,b_{j-1}`$, then a one, then zeros. For the opposite rails of those first digits use $`c_1,\ldots,c_{j-1}`$. The remaining rails are constants.
2. Compute the two rails of $`a+B_j`$ in $k+2$ digits. There is no overflow on valid data.
3. Use a fresh copy of (2) for $`[N+q\ge a+B_j]`$. This single bit is $`b_j`$. Wire it into the first circuit in place of its NOT output at position $j$.

**Invariant.** If all earlier produced pairs were opposite, then through those positions they were the true digits of $p,r$. In particular their values give both rails of the earlier digits of $r$, and the first circuit has received its correct earlier complements. Hence $`c_j=p_j`$. Also $`1\le B_j\le N-1`$, so clipping does not affect the comparison $`r\ge B_j`$. Since $`B_j`$ is the midpoint of the interval specified by the true prefix of $r$, step 3 gives exactly $`r_j`$. This proves the invariant by induction up to and including the first equal pair. No subsequent pair needs to be correct.

Now fold $`M(c_j,b_j,\cdot)`$ backwards starting at zero, just as at the midpoint. This gives the second term of (3). Every supply at $j$ uses only **earlier** pairs, the input and the threshold rails. In particular the high digit computation does not require a NOT of the shifted digit or a backwards edge into a circuit already in use. Even an inconsistent adder input after an equal pair is harmless. With reliable rails for $a$ the comparison is exact on the whole cube and costs

```math
 u+(k+1)v+O((k+2)^2)
```

binary gates and zero NOTs.

## One adaptive sequence and the final replay

Find $t=p+q$ as a $(k+1)$-digit integer. At each digit let $a$ have the previously found high digits, then a one, then zeros. These digits have both rails, obtained on earlier queries or supplied by constants. The answer (3) is the next digit of $t$. Negate it once for its opposite rail. This includes the unused upper endpoint $2N-1$, which cannot be reached. There is one circuit per depth, shared across all values of the earlier answers. No branching over prefixes is charged or needed.

Make a final query with $`a=t+1\le2N-1`$ using a ripple increment and **no** NOT of the answer. Now

```math
 N+q-a=N-1-p,\qquad r=N-1-p .
```

There is no clipping error. The strings are opposite at every digit, so the first traversal is exact throughout and supplies its original answer. We now also have both rails $`c_j,b_j`$ of every digit of $p$. Subtract $p$ from $t$ on these rails. Use the exact complementary digits of $q$ so obtained in one traversal of the second circuit for its original answer. No substitution has to serve outside the condition on which it was justified. In fact both transcripts are available in both rails.

To check (1), there are $k+2$ comparisons (3), counting even unused gates on the last pass. In one pass the adders cost at most $22k(k+2)$ gates, the inner folds at most $4(k+1)(k+2)$, the outer fold at most $4k$, and the final OR one. The two extra arithmetic operations cost at most $44(k+2)$ gates in total. The final second traversal uses $v$ gates and there are $k+1$ new NOTs. These costs fit (1), including dummy positions. At $k=0$ one may simply retain both binary circuits and use no negation.
