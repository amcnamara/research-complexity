import Mathlib.Data.Complex.ExponentialBounds
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace MaskCost
open Finset
variable {β : Type*}

/-- Only unions of at most t buckets are queried after combining duplicates. -/
theorem count (all : Finset β) (a t : ℕ) (ha : 0 < a) (hc : all.card = a * t) :
    (all.powerset.filter fun u => u.card ≤ t).card ≤ (3*a)^t := by
  let x := (a : ℝ)⁻¹
  have ha' : (1 : ℝ) ≤ a := by exact_mod_cast ha
  have hx : 0 < x := inv_pos.mpr (by linarith)
  have hsmall : x ≤ 1 := inv_le_one_of_one_le₀ ha'
  have hunit : (a : ℝ) * x = 1 :=
    mul_inv_cancel₀ (by exact_mod_cast ha.ne')
  have he : (x+1)^a ≤ 3 := by
    calc
      _ ≤ (Real.exp x)^a := pow_le_pow_left₀ (by linarith) (Real.add_one_le_exp _) _
      _ = Real.exp 1 := by rw [← Real.exp_nat_mul, hunit]
      _ ≤ _ := by linarith [Real.exp_one_lt_d9]
  let kept := all.powerset.filter (fun u => u.card ≤ t)
  have h : (kept.card : ℝ) * x^t ≤ (3 : ℝ)^t := by
    calc
      _ = ∑ _u ∈ kept, x^t := by rw [sum_const, nsmul_eq_mul]
      _ ≤ ∑ u ∈ kept, x^u.card := sum_le_sum fun _ hu =>
        pow_le_pow_of_le_one hx.le hsmall (mem_filter.mp hu).2
      _ ≤ ∑ u ∈ all.powerset, x^u.card :=
        sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun _ _ _ => pow_nonneg hx.le _
      _ = (x+1)^all.card := by simpa using sum_pow_mul_eq_add_pow x 1 all
      _ ≤ _ := by rw [hc, pow_mul]; exact pow_le_pow_left₀ (by positivity) he _
  have hfinal : (kept.card : ℝ) ≤ (3 * (a : ℝ))^t := by
    calc
      _ = (kept.card : ℝ) * x^t * (a : ℝ)^t := by
        rw [mul_assoc, ← mul_pow, mul_comm x, hunit, one_pow, mul_one]
      _ ≤ (3 : ℝ)^t * (a : ℝ)^t := mul_le_mul_of_nonneg_right h (by positivity)
      _ = _ := (mul_pow _ _ _).symm
  exact_mod_cast hfinal

#print axioms MaskCost.count
end MaskCost
