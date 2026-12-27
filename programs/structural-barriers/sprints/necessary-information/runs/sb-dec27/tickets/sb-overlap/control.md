# Finite test of the order decision

[Forecast](prediction.md) · [Exact replay](check.py)

Write $`(u,v,w)`$ for the physical word minus the physical reconstruction, with binary addition. Put $`s=(u\oplus w,v)`$. The three answer errors are $`(w\oplus s_1,w\oplus s_1\oplus s_2,w\oplus s_2)`$. For independent answer errors of probability $1/3$, the mass on $`(s,w)`$ is $`f_w(s)/27`$. The integer $`f_w(s)`$ is two raised to the number of correct answers.

| $s$ | $`f_0`$ | $`f_1`$ | Smallest changes in the first two bits affecting total loss |
|---|---|---|---|
| $00$ | 8 | 1 | either singleton |
| $10$ | 2 | 4 | $a$ only |
| $01$ | 2 | 4 | $b$ only |
| $11$ | 2 | 4 | both together |

Changing $c$ always changes loss. The mean maximum count of disjoint changes is $7/3$. Call the choice wrong if $a$ goes first on $`s=01`$ or $b$ goes first on $`s=10`$. In either case the first bit lies outside the displayed packing. A fixed order is wrong with probability $2/9$. A choice that sees $s$ can always avoid this event. The latter calculation ignores the timing of the choice.

## A coupling that tries to hide the wrong choices

Center a pair of preliminary estimates at $00$. Write $x$ for the actual pair relative to this center, with product probabilities $`r(x)`$ of independent flips of probability $`\delta=1/(1+3^d)`$. The reconstruction specifies the location $j$ of the exceptional corner, so $`s=x\oplus j`$. Require the law of $x$ given the order, $j$ and $w$ to be proportional to $`r(x)f_w(x\oplus j)`$. This is the local conditional law under the backward channel tested here.

Take joint masses $`\lambda_{o,w,j}r(x)f_w(x\oplus j)`$ where $o$ denotes the first bit. For $j$ in the order $`00,01,10,11`$, use $`t=(2,0,4,2)`$ for $a$ first and $`t=(2,4,0,2)`$ for $b$ first. Set

```math
\lambda_{o,1,j}=t_j/108,\qquad
\lambda_{o,0,j}=(2+t_j)/216 .
```

Each order has marginal $`r(x)/2`$ jointly with $x$. The total law of $`(s,w)`$ agrees with the table. Thus an order independent of the residual $x$ can still correlate with the eventual errors. The probability of a wrong choice is $`(1+10\delta)/27`$. Yet weighting the wrong event by $3$ for $`w=0`$ and $`-3/4`$ for $`w=1`$ gives exactly $1/9$ at every depth tested.

| Depth $d$ | $`\delta`$ | Wrong choices |
|---|---|---|
| 1 | $1/4$ | $7/54$ |
| 2 | $1/10$ | $2/27$ |
| 4 | $1/82$ | $46/1107$ |
| 8 | $1/6562$ | $3286/88587$ |
| 14 | $1/4782970$ | $478298/12914019$ |

The signed statistic detects a limiting fraction $1/27$ even though it allows the two values of $w$ to offset one another. The coupling approaches that fraction. This tests what the local constraints can force. It gives no coding protocol. The remaining proof must justify this conditional law approximately under the single report cap and charge the reads actually made.

## One even column

For $`(a,a\oplus b,c)`$, the physical errors give answer errors $`(u,u\oplus v,w)`$. The last two physical bits always change loss. A flip of $a$ changes loss exactly when $`v=0`$. Learning $b,c$ first and choosing their reconstruction suffices to know whether to omit $a$ in the [parent construction](../sb-groups/construction.md). Either way the initial pair is charged in full by the count itself. The mean count is $23/9$, so both coefficients are $46/27$. This case has no two opposing singleton requirements.

Run the following from the root.

```sh
python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-overlap/check.py
```

The script uses exact fractions. It tests the two error tables, the marginals of this coupling and the signed difference between the two one-flip neighbors for each pilot mode, exceptional location and third error at the displayed depths.
