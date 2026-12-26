import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Clips

open Finset

/-- A change of transcript gets full weight, so no negative residual
    increment survives. -/
theorem unpaid (b g : ℝ) (cap : b ≤ 1) (stable : b < 1 → 0 ≤ g) :
    0 ≤ (1-b)*g := by
  rcases lt_or_eq_of_le cap with h|h
  · exact mul_nonneg (sub_nonneg.mpr cap) (stable h)
  · simp [h]

/-- Across a D-step path, either a total unit of marking has accumulated
    or all steps have stable transcript. Only the latter case needs the
    ordered provisional responses and the D-step endpoint comparison. -/
theorem path {I : Type} (s : Finset I) (b g : I → ℝ) (h : ℝ)
    (h0 : 0 ≤ h) (low : ∀ i ∈ s, 0 ≤ b i) (cap : ∀ i ∈ s, b i ≤ 1)
    (stable : ∀ i ∈ s, b i < 1 → 0 ≤ g i)
    (ends : (∀ i ∈ s, b i < 1) → h ≤ ∑ i ∈ s, g i) :
    h ≤ (∑ i ∈ s, (1-b i)*g i) + h*(∑ i ∈ s, b i) := by
  by_cases full : 1 ≤ ∑ i ∈ s, b i
  · have z : 0 ≤ ∑ i ∈ s, (1-b i)*g i :=
      sum_nonneg fun i hi => unpaid _ _ (cap i hi) (stable i hi)
    linarith [mul_le_mul_of_nonneg_left full h0]
  · have top := lt_of_not_ge full
    have each : ∀ i ∈ s, b i ≤ ∑ j ∈ s, b j := fun _ hi => single_le_sum low hi
    have small : ∀ i ∈ s, b i < 1 := fun i hi => lt_of_le_of_lt (each i hi) top
    have z := mul_le_mul_of_nonneg_left (ends small) (sub_nonneg.mpr top.le)
    have inc : (1 - ∑ j ∈ s, b j)*(∑ i ∈ s, g i) ≤ ∑ i ∈ s, (1-b i)*g i := by
      rw [mul_sum]
      exact sum_le_sum fun i hi =>
        mul_le_mul_of_nonneg_right (sub_le_sub_left (each i hi) 1) (stable i hi (small i hi))
    linarith only [le_trans z inc]

/-- Absorb the loss proportional to the hit itself. -/
theorem absorb (hit cost loss err : ℝ) (h0 : 0 ≤ hit)
    (small : loss ≤ 1/2) (bound : hit ≤ cost + loss*hit + err) :
    hit ≤ 2*(cost + err) := by
  linarith [mul_le_mul_of_nonneg_right small h0]

/-- A fair baseline, with the two disjoint clip placements chosen
    equiprobably, converts a one-sided cut displacement to signed gain. -/
theorem gain (base plus minus : ℝ) (fair : base = 1/2) :
    2*((base+plus)/2) - 1 = plus-base ∧
    2*(1-(base+minus)/2) - 1 = base-minus := by
  constructor <;> linarith

#print axioms unpaid
#print axioms path
#print axioms absorb
#print axioms gain

end Clips
