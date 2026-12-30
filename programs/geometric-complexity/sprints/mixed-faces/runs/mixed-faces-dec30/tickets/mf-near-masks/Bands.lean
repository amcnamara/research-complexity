import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace NearMasks.Bands
open Finset

/-- Square roots of the two child densities. A 4-to-1 density split
contracts the average even after charging a factor 21/20. -/
theorem split (x y : ℝ) (hy : 0 ≤ y) (h : 2*y ≤ x) :
    ((21/20)*((x+y)/2))^2 ≤ (x^2+y^2)/2 := by
  have h1 : 0 ≤ 2*x-y := by linarith
  have h2 := mul_nonneg h1 (sub_nonneg.mpr h)
  nlinarith only [h2, sq_nonneg x, sq_nonneg y]

/-- An unmarked split has no extra cost. -/
theorem neutral (x y : ℝ) : ((x+y)/2)^2 ≤ (x^2+y^2)/2 := by
  nlinarith [sq_nonneg (x-y)]

/-- A strictly positive unscaled reading on one band implies a
small aggregate miss mass. Here W is density, Q is clipped density
and D counts clipped mass of badly aligned labels. -/
theorem rare (s τ W Q D M H : ℝ)
    (hs : 0 < s) (ht : 0 < τ) (hw : W ≤ Q)
    (hd : τ*D ≤ 2*M) (hh : H ≤ W)
    (score : 64*s*M < τ*(s*H)) : D ≤ Q/32 := by
  have pos : 64*M < τ*H := by
    apply lt_of_mul_lt_mul_left _ hs.le
    nlinarith only [score]
  apply le_of_mul_le_mul_left _ ht
  nlinarith only [hd, pos, mul_le_mul_of_nonneg_left (hh.trans hw) ht.le]

/-- Conditional expected product at one independent mask bit. -/
theorem product (q c : ℝ) (hq : 0 ≤ q) (h : 1/2 ≤ c) :
    (1+q/8)*(1-c*q/2) ≤ 1-q/8 := by
  have t := mul_le_mul_of_nonneg_right h hq
  have hh := mul_le_mul_of_nonneg_left t (show 0 ≤ 1+q/8 by linarith)
  nlinarith only [hh, sq_nonneg q]

/-- On a positive score the total hit density is at most twice the
mass of hits with both predictive splits. -/
theorem both (τ H M J : ℝ) (ht : τ ≤ 1)
    (hm : 0 ≤ M) (hh : 0 ≤ H) (bad : H-J ≤ 8*M)
    (score : 64*M ≤ τ*H) : H ≤ 2*J := by
  linarith only [hm, bad, score, mul_le_mul_of_nonneg_right ht hh]

/-- Summing the score after discarding all tiny readings.
The retained hits and misses have conditional probabilities 1/4, 3/4. -/
theorem signal (hit miss pen δ : ℝ) (hl : 0 ≤ pen) (h : 15/16 ≤ hit)
    (m : miss ≤ δ) (d : pen*δ ≤ 1/8) :
    1/8 ≤ (hit-3*pen*miss)/4 := by
  linarith only [h, d, mul_le_mul_of_nonneg_left m hl]

#print axioms split
#print axioms neutral
#print axioms rare
#print axioms product
#print axioms both
#print axioms signal
end NearMasks.Bands
