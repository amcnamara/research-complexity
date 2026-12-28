# Forecast for hidden partners

Starting at `685558f9f1265721a25f2ae2574cf9103f21e98e`, before testing. I wrote the open and circular ladder, independent hint and known pair comparisons. I have not tested random hidden partners. The receiving supervisor asks whether making the matching secret until commitment destroys the saving, keeping hint marginals and exact parity timing fixed. They name both comparison prices at `15b4630b3f43ce363f7a0a2f74e4962d93e08242` and give no preference between them.

## Experiment

Take even $n$, $`0\lt\eta\le1/20`$, $`B=\lceil1/\eta\rceil`$, $`m=2nB`$ and $`L=\log_3(1/\eta)`$. The word assigns arbitrary bits to $n$ disjoint open two-row ladders of width $B$. Each paid read of an adjacent parity or an upper left bit is freshly correct with probability $`3/4`$, repeats allowed. Each public tape fixes the first list and a menu of at most $`2^{\lfloor m\sqrt\eta\rfloor}`$ second lists including stops.

With the first replies the observer gets every top endpoint XOR with error $`\epsilon=\eta^{1/10}/2`$. An independent uniform perfect matching of the ladders assigns one common flip to each pair, independently across pairs and of read noise and coins. Only after choosing a second list does the observer learn this matching, both exact row endpoint parities for every ladder and the second replies. Hints, matching, exact parities, descriptions and work are free.

All observations are private to the observer. The reader gets public coins, a single fixed report of at most $`\lfloor m(1-H_2(1/3)+\eta)\rfloor`$ bits including control, then a site. Error must be at most $`1/3`$ per word and site fixed before coins, matching and noise. Price optimal maximum total reads over paths divided by $`mL`$, as even $n$ grows first and then $`\eta\downarrow0`$.

## Predictions and test

I predict **loss of the saving** to the [independent price](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-early-parity/return.md) $`4.17245577\ldots`$ at leading scale. Score against $`[4.17245,4.17246]`$. My candidate invariant is the cost of a misleading local hint *at selection*, averaging over unavailable schedule information. Combine the common report's interval majority constraint with this local cost, adding read mass across ladders. The rival predicts the [known pair price](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/return.md) $`4.09965377\ldots`$ because the pair constraints still hold.

Test whether global flip counts let the selector identify an otherwise misleading local hint. Check the smallest adverse case and the order of limits. Justify every conditioning on the eventually disclosed matching. Check concentration, menu size and the worst path budget separately. Any cheaper leading policy than the forecast interval or converse above it falsifies my numerical prediction. An intermediate value could defeat both.
