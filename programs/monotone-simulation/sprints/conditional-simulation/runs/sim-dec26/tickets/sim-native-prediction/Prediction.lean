import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Two numerical ingredients of the prediction counterexample. -/
namespace LocalPrediction
open Finset
variable {ι κ : Type*}

/-- Shift the binomial index in the reciprocal moment of the mask size. -/
theorem mask_shift (n h : ℕ) :
    (n.choose h : ℝ) / (h+1 : ℝ) =
    ((n+1).choose (h+1) : ℝ) / (n+1 : ℝ) := by
  have e := congrArg (fun z : ℕ => (z : ℝ)) (Nat.succ_mul_choose_eq n h)
  simp only [Nat.succ_eq_add_one, Nat.cast_mul, Nat.cast_add, Nat.cast_one] at e
  rw [div_eq_div_iff (by positivity) (by positivity), mul_comm]
  exact e

/-- The posterior after resampling, from a layer bound conditional on the mask.
Here v = (n+1)*t and z is the prior mass of the conditioning event. -/
theorem posterior (s : Finset ι) (w r p : ι → ℝ) {v z : ℝ}
    (nw : ∀ i ∈ s, 0 ≤ w i) (total : ∑ i ∈ s, w i = 1)
    (layer : ∀ i ∈ s, (p i)^2 ≤ 4 * r i)
    (pos : 0 < z) (nv : 0 ≤ v)
    (moment : v * ∑ i ∈ s, w i * r i ≤ 1) :
    v * z^2 * ((∑ i ∈ s, w i * p i) / z)^2 ≤ 4 := by
  let a := ∑ i ∈ s, w i * p i
  have jensen : a^2 ≤ 4 * ∑ i ∈ s, w i * r i := by
    calc
      _ = ∑ i ∈ s, (2*a*(w i*p i) - a^2*w i) := by
        rw [sum_sub_distrib, ← mul_sum, ← mul_sum, total]
        change a^2 = 2*a*a-a^2*1
        ring
      _ ≤ ∑ i ∈ s, 4 * (w i * r i) := by
        refine sum_le_sum fun i hi => ?_
        have h := mul_le_mul_of_nonneg_left (layer i hi) (nw i hi)
        nlinarith [mul_nonneg (nw i hi) (sq_nonneg (a - p i))]
      _ = _ := (mul_sum _ _ _).symm
  change v * z^2 * (a / z)^2 ≤ 4
  rw [show v * z^2 * (a / z)^2 = v * a^2 by field_simp; ring]
  nlinarith [mul_le_mul_of_nonneg_left jensen nv]

/-- Index accepting paths separately. Success is bounded by the sum of masses
of paths covering the target. No independence between tests is assumed. -/
theorem passing (targets : Finset ι) (paths : Finset κ)
    (hit : ι → κ → ℝ) (planted : ι → κ → ℝ) (fair : κ → ℝ)
    {β H cap : ℝ} (nH : 0 ≤ H)
    (nhit : ∀ j ∈ targets, ∀ l ∈ paths, 0 ≤ hit j l)
    (np : ∀ l ∈ paths, 0 ≤ fair l)
    (success : ∀ j ∈ targets, β ≤ ∑ l ∈ paths, hit j l * planted j l)
    (ratio : ∀ j ∈ targets, ∀ l ∈ paths, planted j l ≤ H * fair l)
    (support : ∀ l ∈ paths, ∑ j ∈ targets, hit j l ≤ cap) :
    targets.card * β ≤ cap * H * ∑ l ∈ paths, fair l := by
  calc
    _ = ∑ _j ∈ targets, β := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ j ∈ targets, ∑ l ∈ paths, hit j l * planted j l := sum_le_sum success
    _ ≤ ∑ j ∈ targets, ∑ l ∈ paths, hit j l * (H * fair l) := by
      exact sum_le_sum fun j hj => sum_le_sum fun l hl =>
        mul_le_mul_of_nonneg_left (ratio j hj l hl) (nhit j hj l hl)
    _ ≤ _ := by
      rw [sum_comm, mul_sum]
      refine sum_le_sum fun l hl => ?_
      rw [← sum_mul, mul_assoc]
      exact mul_le_mul_of_nonneg_right (support l hl) (mul_nonneg nH (np l hl))

#print axioms mask_shift
#print axioms posterior
#print axioms passing
end LocalPrediction
