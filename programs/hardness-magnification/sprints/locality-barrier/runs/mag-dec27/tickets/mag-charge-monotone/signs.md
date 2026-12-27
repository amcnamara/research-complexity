# How the order assumption enters

Use the [exact model and notation](proof.md). An enabled block can always send the local projection index among words of $Y$, with one extra failure symbol. This has width $`O(H+1)`$ per block. It meets fixed-exterior sufficiency because absent patterns reject and all other patterns are identified. If a selector certifies that the exterior has no accepted extension, the block can instead send a reserved disabled symbol there. This still permits a joint decoder if all blocks report. All controls below concern finite maps realizable as actual signals, with no small gate count assumed.

## One increasing bit

Negating a selector's output merely interchanges the two messages. Thus uniform reversal of **all** input signs at a block is harmless, including different choices of reversal at different blocks.

The cylinder in (5) is important. For instance take the OR of the exterior. On its zero branch one can simply send $`1_Y(x,0)`$, and otherwise the projection index. The zero branch collapses every $t$-sparse word since the suffix construction gated by equality to one prefix fits the inner budget. This does not contradict (5).

The side information in (6) has the right order in general. Fix $t$ free positions in each of an even number $l$ of retained blocks, choose one special position per block and pair the blocks. Let the selector of each block be its partner's special bit. Report its own special bit XOR this selector, its other free bits and the projection index or failure of the remaining local positions. Other blocks can use the full local projection code with constant selector. This still uses $`o(N)`$ total width. At fixed exterior each nonfailure identifies the local word. For every filling outside this $`P=lt`$ position set the two XORs in each pair coincide, and the other free bits are unconstrained. Thus the log image on this face is exactly $`P-l/2`$. One can take $`l=(1-o(1))L`$.

In the last example set all rows to zero and then toggle arbitrary pairs of special bits together. All messages agree with those on the zero table. At least one of the $`2^{l/2}`$ tables rejects when $`l/2\gt H`$, even though zero accepts. This directly distinguishes (1) from decision by $C$.

## Private input polarities

Allow one unate exterior bit at each block, with its own choice of signs on the exterior coordinates. There are sufficient messages with a joint decision decoder satisfying

```math
\log_2|C(\{0,1\}^N)|=O(n(H+n)).
\qquad (11)
```

This is a bound on the **whole input space**, simultaneously obstructing near-full recovery on every sufficiently large face.

For every block $p$ choose a private bit mask $`s_p`$ on the exterior. Use bitwise XOR to define

```math
z_p(y)=1
\quad\Longleftrightarrow\quad
\exists F\in Y,\quad F_{-p}\oplus s_p\le y\oplus s_p .
```

This is increasing in the signed order. Enable when it holds. An actual accepted table witnesses its own enablement, so disabling certifies rejection. Use the projection code as above.

Choose the mask bits independently and fairly. Fix $`J=2n`$ distinct blocks and a reference $`F\in Y`$ for each. Consider a single row. At least $`J-1`$ of the comparisons involve that row, since it belongs to at most one selected block. Whenever a signed reference there is one, the actual raw bit must equal that reference. The probability that the row escapes all forcing is at most $`2^{1-J}`$, independently across rows. Inconsistent requirements only eliminate tables.

Put $`V=\lceil4(H+n+1)\rceil`$. The probability of some such tuple leaving at least $V$ rows unforced is at most

```math
(L|Y|)^J N^V 2^{(1-J)V}
\le 2^{J(H+n)-(J-1-n)V}\lt1
```

for large $n$. Fix masks with no such tuple. Inputs with at least $J$ enabled blocks number at most $`(L|Y|)^J 2^V`$, by choosing any $J$ witnesses and the remaining entries. Inputs with fewer than $J$ enabled blocks give at most $`(1+L(|Y|+1))^J`$ messages, by listing positions and codes and padding with blanks. This proves (11).

Even one private sign per **whole exterior block** suffices for a polynomial log image. In each of $V$ different blocks allow an arbitrary row to witness lack of forcing. There are still at most $`N^V`$ choices of rows, and signs on these different blocks are independent. Thus fewer than $V$ blocks contain any unforced row, giving (11) with the additional term $BV$.

## Even a common, irregular sign pattern can matter

Give all selectors one common mask restricted to their exterior. For any prescribed capped $I$ with $`P/L\to\infty`$, choose the mask so every $`F\in Y`$ has at least $`P/2-P/n`$ signed ones on $I$. Such a mask exists by independent fair bits, Hoeffding's inequality and $`|Y|\exp(-2P/n^2)\lt1`$. With the same enablement rule one enabled witness fixes at least $`P/2-P/n-t`$ positions of $I$ to their reference values. For any fixed filling off $I$, there are at most

```math
1+L|Y|\,2^{P/2+P/n+t}
```

messages including the all-disabled one. Thus even a common unstructured change of order can prevent (6). It need not preserve the inner size class.

For completely unrestricted selectors the [earlier exterior extendibility example](../mag-charge-weight/limits.md#one-unrestricted-exterior-bit-can-defeat-every-large-capped-face) at `a41a6cc458a42897779bd5652ada834bae574ec4` enables precisely at exteriors of accepted tables. One enabled block leaves at most $B$ unknown bits, so the global range is at most $`1+L|Y|2^B`$. In all these controls, certifying enablement could itself be expensive. Neither (11) nor [the two-bit image theorem](two.md) supplies an ordinary gate upper bound.
