# Long gaps on both signs with the required distribution

Test the [necessary distribution](https://github.com/amcnamara/research-complexity/blob/ccdb5df8f5ca645fbac0707a81541b4c6223580f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-quarter-start/combined.md#a-necessary-distribution-inside-a-profile). It is possible to satisfy **both** inequalities for every fixed pair of exponents, with a nonempty set of changed rows and the full number of columns. Even at that witness the [four-start transfer](transfer.md) works.

Use $`m=2^a`$, $`w=a^2`$, $`c=a+1+w`$ and $`k=\lfloor a/2-\sqrt{a\log_2 a}\rfloor`$ for sufficiently large $a$. Write the row as two high digits followed by a string $y$ of length $`a-2`$. Call the row red if its high digits are both zero. The other three classes are blue.

* The first data bit of $A$ is the parity of $y$ on red, and the parity of the first $`k-3`$ digits of $y$ on blue. For $B$ flip this bit just on red.
* The remaining $`w-1`$ data columns are any distinct indicators of the possible assignments to two different digits of $y$, the same in both tables. There are $`4\binom{a-2}{2}\ge w-1`$ choices.
* Include the prescribed digit and zero columns, signs and reversed mirrors.

## Full profile and forced entries

Each pair indicator has density one quarter and its two essential arguments and the required assignment are unique. On red the first data column or its complement depends on all of $y$. This distinguishes it up to complement from every other column. Distinct rows agree on zero and disagree on a digit. Thus the [fixed comparisons](https://github.com/amcnamara/research-complexity/blob/f430184e6a5a7bd199f9913a4eda499990e6c178/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals/marginals.md#exact-comparison) give the cut, residual, payload, labelled count and recovery agreements. In particular the address-dependent choice of pivot toggle is permitted and stays hidden.

For named tests through $k$ only patterns involving the first data bit can change. The other columns involved together use at most $`2(k-1)\lt a-2`$ digits of $y$. Flip one unused digit on red. This pairs each changed pattern with the required pattern on the other side while preserving every other observation in the test. On blue use identity. Complements merely relabel the counted bits and doubling by flipped rows adds the complementary counts. This proves full agreement.

Take **any** table $U$ of this profile. On blue, specifying the high two digits and the first $`k-3`$ digits of $y$ fixes the first data bit of $A$. Together with that output these are $k$ named tests. The inconsistent output has count zero, so it must have count zero for $U$ too. For each pair indicator the two high digits, the two arguments and the result use only five tests. Thus $`U(x)=A(x)`$ on **every** blue row, simultaneously for the entire data word. This implication only uses ordinary named counts with the row digits distinguished.

## Layout and costs

Use signed lists with both signs consecutive, in the same order in each copy. Split the base columns into two nonempty sets of sizes $`\lfloor c/2\rfloor`$ and $`\lceil c/2\rceil`$. A list below includes both signs for every named entry. The source order is

1. first columns, then $`m/8`$ payload slots,
2. first rows, then $`m/8`$ payload slots,
3. the second column copy for the first set, then $`m/4`$ payload slots,
4. second rows, then $`m/4`$ payload slots,
5. the second column copy for the other set, then the last $`m/4`$ payload slots.

Assign the designated mirrors by their names. This is one permutation of all slots. For a selected column of the first set both sign choices require a later column event **inside** the row pair. For a selected column of the second set both choices place it **after** the row pair. Even the gaps to the nearest row list and to the end on the relevant side contain at least $`m/8`$ intervening positions. In particular the example tests the clock for a fixed internal column and the choice to use the real marker for a late column and the clock for the virtual marker. The event procedure itself could also supply that late column on the intended trajectory.

For the exact source keep stationary countdowns for each field. Require the indicated signed hits in the correct copies. The count remaining at a hit gives the exact name and sign in ordinary binary after local subtraction. For an absent expected hit or an extra hit reject immediately at the first detectable failure. Compare row and column identities, evaluate the selected bit from the stored digits and check payload parity and the exact marker. The constantly many countdowns cost $`O(m)`$ moves by the trailing-zero sum, including tests for exhaustion using a marked high bit. Long arithmetic and switching between registers occur only a constant number of times and cost $`\mathrm{poly}(a)`$ moves. A prepared local directory of polynomial length can specify the tests. This yields a fixed exact linear source even on rejected inputs. A forced work excursion of length $`m/8`$ out and back while paused after the first row list would preserve the same bound. Nothing about the example requires that excursion.

For either circuit, a binary tree for the one-hot row list and ORs at each level of the appropriate child indicators give the selected row digits in linear size. Mirror, sign, selection and payload checks are linear too. Evaluating all the displayed tests on the selected digits and selecting a bit costs polynomially many additional gates in $a$. All payload bits are essential. With bounded fan-in both paid costs are $`\Theta(m)`$.

## The distribution test

For any fixed positive integers $D,h$ take $`W=2^{\lceil(\log_2 a)^D\rceil}`$ and $`b=\lceil(\log_2 a)^h\rceil`$. Eventually $`W\lt m/8`$ and $`c\gt b`$. Every blue row is long on both signs. Every column is split on both signs and both later slots are outside the terminal width. Even the **later** of the two early row positions precedes the **earlier** of the two late column positions. Thus the incidence count at this source witness is $`F=(3m/4)c`$.

Take $`\mu`$ uniform on the $`3m/4`$ blue rows. Then
```math
 \begin{aligned}
 \Pr_{x\sim\mu}[A(x)\ne U(x)]&=0\lt 1/b &&\text{for every profile member }U,\\[0pt]
 \mu(E)&\le\frac{4}{3a^2}\lt 1/b &&\text{if }\lvert E\rvert\le\lfloor m/a^2\rfloor .
 \end{aligned}
```
Consequently neither inequality rules this witness out. The test concerns this layout. No lower bound on the best layout follows. In fact the simple tables here also permit a direct linear target.

[profile.py](profile.py) counts conditional cells on a reduced alphabet and checks the numerical layout and scale inequalities on powers of two. The uniform argument above addresses the full profile and all fixed exponents.
