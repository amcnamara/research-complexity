import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite weighted projection and the loss from adding permissions.
The conditional means and the independence identities are supplied by the application. -/
namespace Hidden
open Finset

variable {Ω ι : Type*} [Fintype Ω] [Fintype ι]

/-- First-level projections of a centered test spend at most its variance. -/
theorem variance (p g : Ω → ℝ) (f : ι → Ω → ℝ)
    (mass : ∀ x, 0 ≤ p x)
    (cross : ∀ i j, i ≠ j → ∑ x, p x * f i x * f j x = 0)
    (proj : ∀ i, ∑ x, p x * f i x * g x = ∑ x, p x * (f i x)^2) :
    ∑ i, ∑ x, p x * (f i x)^2 ≤ ∑ x, p x * (g x)^2 := by
  classical
  let u (x : Ω) := ∑ i, f i x
  have inner : ∀ i, ∑ x, p x * f i x * u x = ∑ x, p x * (f i x)^2 := by
    intro i
    simp only [u, mul_sum]
    rw [sum_comm, sum_eq_single i]
    · exact sum_congr rfl fun x _ => by ring
    · exact fun j _ h => cross i j (Ne.symm h)
    · simp
  have swap (a : Ω → ℝ) :
      ∑ x, p x * u x * a x = ∑ i, ∑ x, p x * f i x * a x := by
    simp only [u, mul_sum, sum_mul]
    exact sum_comm
  have h := calc
    0 ≤ ∑ x, p x * (g x - u x)^2 := sum_nonneg fun x _ =>
      mul_nonneg (mass x) (sq_nonneg _)
    _ = ∑ x, (p x * (g x)^2 - p x * u x * g x -
        p x * u x * g x + p x * u x * u x) := sum_congr rfl fun x _ => by ring
    _ = _ := by rw [sum_add_distrib, sum_sub_distrib, sum_sub_distrib, swap g, swap u]
  simp only [proj, inner] at h
  linarith

omit [Fintype ι] in
/-- Any choice of the worst edit is bounded by the sum over all edits. -/
theorem edit_cost (A : Finset ι) (p : Ω → ℝ) (h : ι → Ω → ℝ)
    (m : Ω → ι) (hm : ∀ x, m x ∈ A) (mass : ∀ x, 0 ≤ p x) (b : ℝ) :
    ∑ x, p x * (h (m x) x - b)^2 ≤ ∑ i ∈ A, ∑ x, p x * (h i x - b)^2 := by
  rw [sum_comm]
  exact sum_le_sum fun x _ =>
    single_le_sum (f := fun i => p x * (h i x - b)^2)
      (fun _ _ => mul_nonneg (mass x) (sq_nonneg _)) (hm x)

/-- The edit bound after summing the positive cuts. -/
theorem charge {alpha beta miss reject n w eps d : ℝ}
    (pos : 0 < w) (lo : w * (1 - miss) ≤ alpha)
    (hi : beta ≤ w * (1 - reject)) (cuts : alpha - beta ≤ d + (n+w)*eps) :
    reject ≤ miss + (d + (n+w)*eps)/w := by
  rw [← sub_le_iff_le_add', le_div_iff₀ pos]
  linarith

#print axioms variance
#print axioms edit_cost
#print axioms charge
end Hidden
