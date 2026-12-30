import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedSpread
open Finset

/-- After removing the large projections, count the expected number of
remaining positive coordinates on an independent pair of words. -/
theorem small {I : Type*} (s : Finset I) (a b : I → ℝ) (u T : ℝ)
    (hu : 0 ≤ u) (ha : ∀ i ∈ s, 0 ≤ a i) (hb : ∀ i ∈ s, 0 ≤ b i)
    (low : ∀ i ∈ s, a i + b i ≤ u)
    (total : ∑ i ∈ s, (a i + b i) ≤ T) :
    4 * ∑ i ∈ s, a i * b i ≤ u * T := by
  rw [mul_sum]
  refine le_trans ?_ (mul_le_mul_of_nonneg_left total hu)
  rw [mul_sum]
  refine sum_le_sum fun i hi => ?_
  have h := mul_le_mul_of_nonneg_right (low i hi) (add_nonneg (ha i hi) (hb i hi))
  linarith only [h, sq_nonneg (a i - b i)]

theorem tail (m e T avg : ℝ) (hm : 0 < m) (he : 0 < e)
    (smallCost : 25*T^2*e ≤ m^3)
    (expectation : 4*avg*m^2 ≤ 8*T^2) :
    25*avg*(4*e) ≤ 8*m := by
  have bound := mul_le_mul_of_nonneg_right expectation (le_of_lt he)
  apply le_of_mul_le_mul_right _ (show 0 < m^2 from pow_pos hm 2)
  linarith only [bound, smallCost]

theorem dims (m s w h : ℝ) (hm : 128 ≤ m)
    (hs : 8*s ≤ m^2) (hw : 16*w ≤ m^2) (hh : 4*h ≤ m) :
    2*m + s + w + h ≤ m^2/4 := by
  nlinarith

/-- A common list of available supports with bounded projection mass
cannot explain many labels requiring large mass. -/
theorem few (p T b r k : ℝ) (hT : 0 < T)
    (budget : 16*b*r ≤ p*T) (use : k*T ≤ b*(2*r)) :
    8*k ≤ p := by
  apply le_of_mul_le_mul_right _ hT
  linarith

theorem shift (cost share theta zpos zneg : ℝ) :
    cost - share*(zpos+zneg) + (share+theta)*zpos + (share-theta)*zneg =
    cost + theta*(zpos-zneg) := by ring

#print axioms small
#print axioms tail
#print axioms dims
#print axioms few
#print axioms shift
end MixedSpread
