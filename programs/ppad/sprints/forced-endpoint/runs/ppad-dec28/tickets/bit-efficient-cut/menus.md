# A linear cost for choosing positions from a menu

In the original two-input model, consider the first guarantee of [the position theorem](cover.md). A procedure may perform arbitrary computations on the full print, with unlimited sharing, before returning its list of at most $B$ indices. Suppose this list must be one of at most $`2^b`$ predetermined lists per width. This includes choosing a schedule from a short seed, using a fixed decision tree of binary test replies, or letting only $b$ returned bits of legal queries reach the position generator. Preparation may see everything. If the generator also sees variable print data directly, count those data in its information or use the more general theorem instead.

**Bound.** For infinitely many widths $m$ there are unique prints with the same specified colour and the same late array such that success on every one of them requires

```math
      b+\log_2 B\ \ge\ r=\Omega(m).
```

In particular no polynomial menu of fixed positions suffices. This conclusion is independent of the availability of ordinary separators. The output on this family can be read locally from one print pin.

## A linear-width counter

Use $`n\ge 2`$ cells and $`q=n`$ terminal pulses. There is one head on a line of $`n+q`$ cells. At positions $`i=0,\ldots,n-1`$ it has type $U$ (up), $W$ (wait) or $R$ (return). Beyond those cells it visits $`E_0,\ldots,E_{q-1}`$. These are macro states. The first vertex bit must equal the chosen colour $c$ during $E$ and zero otherwise. Choose parameters $`a_i\in\{0,1\}`$. At cell $i$ a wait is legal exactly if $`a_i=1`$. Write $`V_i`$ for $W$ when that bit is one and $U$ otherwise, with the head at $i$.

For each cell $`j\lt n`$ store data $`x_j`$ and a flag $`z_j`$. Below the head set both to zero, including all cells during $E$. Starting at the head and above it require

```math
 z_j=x_j\lor z_{j+1},\qquad z_n=0.
```

The head and data uniquely fix the flags. A returning head needs $`z_i=1`$, so a valid return has a nonzero suffix.

The following are all forward transitions.

1. From $`U_i`$ with $`a_i=1`$ wait one step by going to $`W_i`$.
2. From $`V_i`$ with $`x_i=1`$ clear that bit and its flag and go to $`U_{i+1}`$, interpreted as $`E_0`$ just above the last cell. With $`x_i=0`$ set that bit and flag to one and go to $`R_i`$.
3. From $`R_i`$ for $`i\gt0`$ move to $`R_{i-1}`$, exposing a zero data bit and a one flag immediately below. From $`R_0`$ go to $`U_0`$ with the same data.
4. Move through the $E$ positions in order, stopping at the last one.

Every predecessor is forced, including on legal states away from the intended start. A wait comes from the same up position. An up position above zero or $`E_0`$ comes from the preceding $`V`$ position by restoring a one with flag one. At $`U_0`$ there is a predecessor $`R_0`$ precisely for $`z_0=1`$. At $`R_i`$ with $`x_i=1`$, restore a zero and $`z_i=z_{i+1}`$ at $`V_i`$. At $`R_i`$ with $`x_i=0`$, the next higher flag must be one, so remove the newly exposed cell and go to $`R_{i+1}`$. A later pulse comes from the preceding pulse. Thus all enabled moves are inverses. There is exactly one start, $`U_0`$ on zero data, and just one sink, $`E_{q-1}`$.

**Cost of local validity.** Encode the head by a run of ones followed by zeros, the number of ones equal to its position, with fixed outside values one on the left and zero on the right. Use a separate type indicator at each possible boundary. Check monotonicity and require exactly the appropriate one of the constant number of types at the unique boundary, none elsewhere. Each separate violation, including the data and flag tests and the wait and colour rules, depends on constantly many bits. The colour rule reads the run bit saying that the head has passed the last counter cell. Each output coordinate of a move consults only a fixed neighbourhood, including the boundary where the head enters or leaves $E$. For instance the head moves by at most one, and a newly exposed suffix flag on return is always one. Flags enabling the two directions test the last pulse and the zero start respectively. The latter test needs just $`U_0`$ and $`z_0`$. Encode the start by all zeros by complementing fixed coordinates. Include optional unary parameter pins as for $J$ in [the trace construction](paths.md#locality-two-with-exact-stretch).

Take a joint circuit of constant depth and linear size. Keep every violation output separate. Use the same two-input trace construction with **one additional triple per violation per full trace** in a principal or intermediate slot, testing that violation wire. As the encoded origin is legal, each violation has zero shift. Invalid encodings cannot participate in any mutual pair since each full trace is forced by bidirectional re-evaluation and all its violations must vanish. The remaining graph proof carries over unchanged. This is the local validity device of [the earlier transfer, ``2–3](https://github.com/amcnamara/research-complexity/blob/ac81f0bd320c741d73f37078f42ad467de25d822/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-map-cost/transfer.md#3-two-input-records). Flattening all violations into one global test could lose constant depth. The resulting core width $`K=\Theta(n)`$ includes all traces and guards. Write $\rho$ for its constant edge stretch. Use $`M=K`$ pulse copies as in [the late array](paths.md#copying-the-late-symbols), so $`m=2K`$ and $`M\log_2 q=\Theta(N)`$.

## Many disjoint windows with one common array

At $`U_0`$ the data form a binary integer with least significant bit first. One upward scan clears its initial ones, sets the first zero and returns, incrementing the integer. Overflow enters $`E_0`$. Thus $`U_i`$ is visited $`2^{n-i}`$ times, once for each integer with the first $i$ bits one. A return at $i$ occurs $`2^{n-i}-1`$ times, excluding overflow. There are $`a_i2^{n-i}`$ waits there. The first principal pulse index is therefore

```math
 s(a)=1+\rho\left(4(2^n-1)-n+\sum_{i=0}^{n-1} a_i2^{n-i}\right).
```

For $`r=n-\lceil\log_2 n\rceil`$ vary the first $r$ parameters freely, setting the others zero. Distinct first pulse indices differ by at least $`\rho 2^{n-r+1}\ge 2\rho q`$. All layouts and the stretch are fixed across the choices. The intervals $`[s(a),s(a)+\rho(q-1)]`$ are disjoint.

Fix the procedure and its continuation sets. Draw the array once for all parameters. For each choice the chance that **any** index before its first principal pulse has an allowed continuation is at most $`2^{m+b_m}/q^M`$, where $`b_m=o(N)`$ is the log allowance for those sets. Union over all $`2^r`$ choices. Since $`r\le m=o(N)`$, for large $n$ there exists a **single** array on which none admits an early good index. All varying parameters may even be supplied to the continuation sets except the array itself. No efficiency in finding this common array is required.

Every successful list must now meet its parameter's interval, so $`2^bB\ge2^r`$. A uniformly random parameter gives success at most $`2^bB/2^r`$ even if the selection within a fixed menu is randomized. For random menus independent of the input the same average bound holds on this array when the continuation sets are shared. If the sets depend on public coins, first average the early-index estimate over the array and coins and add that exceptional probability.

## Tightness on these instances

For $`B=2^k`$ with $`0\le k\le r`$, use $`r-k`$ parameter bits to select a list, and output the $B$ sink indices for all completions of the remaining bits. At the genuine sink the required continuation is empty. This satisfies the first guarantee by including the empty word for $`i=t`$. For polynomial $B$ the arithmetic, routing and all outputs have polynomial cost. The selected parameter bits can simply be read from the added prints. If only legal query replies may reach the generator, ask one query per selected bit. On two vertex bits let $S$ be constant $`01`$ or $`10`$ according to that bit and let $P$ be constant $`00`$. The only mutual edge runs from zero to the chosen word, so there is exactly one answer and its first bit is correct. Preparing these constant-size pairs costs $`O(r-k)`$ gates, plus the actual reply implementations. Even those implementations can just read a table pin on this family.

This result charges the number of different lists a generator can produce. A generator inspecting the full local print can generate exponentially many different positions with a polynomial circuit on this example. The bound excludes trying to replace that dependence by very few answer bits alone. It gives no additive lower bound on crossing producers.
