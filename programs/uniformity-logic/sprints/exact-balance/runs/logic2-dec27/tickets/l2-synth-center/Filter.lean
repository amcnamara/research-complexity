import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.List
import Mathlib.Algebra.Order.Ring.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Scalar estimates for conditioning on a common tuple of reference lengths. -/
namespace Center

theorem retention (t : ℝ) (lo : 0 ≤ t) (hi : t ≤ 1) (m : ℕ) :
    1 - m*t ≤ (1-t)^m := by
  induction m with
  | zero => simp
  | succ m ih =>
    have mt : 0 ≤ (m : ℝ)*t*t := mul_nonneg (mul_nonneg (Nat.cast_nonneg _) lo) lo
    have s := mul_le_mul_of_nonneg_left ih (sub_nonneg.mpr hi)
    rw [Nat.cast_succ, pow_succ']
    linarith

theorem overflow (t : ℝ) (lo : 0 ≤ t) (hi : t ≤ 1) (m : ℕ) :
    (m+1 : ℝ) * (1-t)^m * t ≤ 1 := by
  have h : ((m : ℝ)+1) * (1-t)^m * t + (1-t)^(m+1) ≤ 1 := by
    induction m with
    | zero => simp
    | succ m ih =>
      have pos : 0 ≤ ((m:ℝ)+1) * (1-t)^m * t * t :=
        mul_nonneg (mul_nonneg (mul_nonneg (by positivity)
          (pow_nonneg (sub_nonneg.mpr hi) _)) lo) lo
      rw [Nat.cast_succ, pow_succ _ (m+1), pow_succ _ m]
      rw [pow_succ] at ih
      linarith
  linarith [pow_nonneg (sub_nonneg.mpr hi) (m+1)]

theorem productLoss (u : ℝ) (lo : 0 ≤ u) (hi : u ≤ 1) (xs : List ℝ)
    (ok : ∀ x ∈ xs, 0 ≤ x ∧ x ≤ 1) :
    u ^ xs.length ≤ xs.prod + (xs.map (fun x => max (u-x) 0)).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have h := ok x (by simp)
    have tail := ih (fun y hy => ok y (by simp [hy]))
    have e : 0 ≤ (xs.map (fun x => max (u-x) 0)).sum :=
      List.sum_nonneg (fun y hy => by
        obtain ⟨z, _, rfl⟩ := List.mem_map.mp hy
        exact le_max_right _ _)
    have d := mul_le_mul_of_nonneg_right (le_max_left (u-x) 0)
      (pow_nonneg lo xs.length)
    have d' := mul_le_of_le_one_right (le_max_right (u-x) 0)
      (pow_le_one₀ lo hi (n := xs.length))
    simp only [List.length_cons, List.prod_cons, List.map_cons, List.sum_cons, pow_succ]
    linarith [mul_le_mul_of_nonneg_left tail h.1, mul_le_of_le_one_left e h.2]

theorem excess (p b a : ℝ) (cal : a = (1+p-b)/2) :
    2*a-1 = p-b := by linarith

#print axioms retention
#print axioms overflow
#print axioms productLoss
#print axioms excess
end Center
