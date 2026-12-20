import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

open Finset

namespace PrivatePowerSums
variable {ι : Type*} [Fintype ι] (x w : ι → ℝ)

theorem spare (hx : ∀ i, 1 ≤ x i) (hw : ∀ i, 0 ≤ w i)
    (hm : ∑ i, w i = 1) : 0 ≤ 1 - ∑ i, w i / x i := by
  apply sub_nonneg.mpr
  calc
    _ ≤ ∑ i, w i := sum_le_sum fun i _ => div_le_self (hw i) (hx i)
    _ = 1 := hm

theorem naturalMoment (hx : ∀ i, 1 ≤ x i) (j : ℕ) :
    ∑ i, (w i / x i) * (x i) ^ (j+1) = ∑ i, w i * x i ^ j := by
  refine sum_congr rfl fun i _ => ?_
  have hi : 0 < x i := lt_of_lt_of_le zero_lt_one (hx i)
  rw [pow_succ]
  field_simp
  exact (mul_assoc _ _ _).symm

theorem powerMoment (hx : ∀ i, 1 ≤ x i) (g : ℝ) :
    ∑ i, (w i / x i) * (x i) ^ g = ∑ i, w i * (x i) ^ (g-1) := by
  refine sum_congr rfl fun i _ => ?_
  have hi : 0 < x i := lt_of_lt_of_le zero_lt_one (hx i)
  rw [Real.rpow_sub hi, Real.rpow_one]
  field_simp

theorem withinRange (hx : ∀ i, 1 ≤ x i) (hw : ∀ i, 0 ≤ w i)
    (hm : ∑ i, w i = 1) (D : ℝ) (hD : ∀ i, x i ≤ D) :
    ∑ i, (w i / x i) * x i ^ (1+1 : ℕ) ≤ D := by
  rw [naturalMoment x w hx]
  calc
    _ ≤ ∑ i, w i * D := sum_le_sum fun i _ =>
        mul_le_mul_of_nonneg_left (by simpa using hD i) (hw i)
    _ = D := by rw [← sum_mul, hm, one_mul]

#print axioms spare
#print axioms naturalMoment
#print axioms powerMoment
#print axioms withinRange
end PrivatePowerSums
