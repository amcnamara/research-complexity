import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ProbePacking
open Finset

/-- Expand the squared norm of the sum of the selected images. -/
theorem gram {I J : Type*} (s : Finset I) (t : Finset J) (u : I → J → ℝ) :
    (∑ j ∈ t, (∑ i ∈ s, u i j)^2) =
      ∑ i ∈ s, ∑ k ∈ s, ∑ j ∈ t, u i j * u k j := by
  simp_rw [sq, sum_mul, mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  exact sum_comm

theorem gram_upper {I : Type*} [DecidableEq I] (s : Finset I)
    (A : I → I → ℝ) (D δ : ℝ) (hδ : 0 ≤ δ)
    (on : ∀ i ∈ s, A i i ≤ D)
    (off : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → A i j ≤ δ) :
    (∑ i ∈ s, ∑ j ∈ s, A i j) ≤ s.card * D + δ * (s.card:ℝ)^2 := by
  calc
    _ ≤ ∑ i ∈ s, ∑ j ∈ s, (δ + if i = j then D else 0) := by
      refine sum_le_sum (fun i hi => sum_le_sum (fun j hj => ?_))
      by_cases he : i = j
      · subst j
        simp only [if_true]
        linarith [on i hi]
      · simpa [he] using off i hi j hj he
    _ = _ := by
      simp only [sum_add_distrib, sum_ite_eq, sum_const, nsmul_eq_mul]
      rw [sum_congr rfl (g := fun _ => D) (s₁ := s) (f := fun i => if i ∈ s then D else 0)
        (fun i hi => if_pos hi)]
      simp only [sum_const, nsmul_eq_mul]
      ring

/-- The cap size bound needs no ambient dimension once the Gram bound holds. -/
theorem cap (m D B e δ : ℝ) (hm : 0 < m)
    (small : B^2*δ ≤ e^2/2)
    (cs : (m*e)^2 ≤ B^2*(m*D+δ*m^2)) :
    m*e^2 ≤ 2*B^2*D := by
  apply le_of_mul_le_mul_left _ hm
  nlinarith [mul_le_mul_of_nonneg_right small (sq_nonneg m)]

/-- Simultaneous projection of all three legs in the two-site error. -/
theorem flags (k : ℕ) (r : ℝ) (hr : 0 ≤ r) (hu : r ≤ 1/2) :
    (k+3:ℝ)*(k+2:ℝ)*r^(k+1) ≤ 6*r := by
  induction k with
  | zero => norm_num
  | succ k h =>
    rw [Nat.cast_succ, pow_succ _ (k+1)]
    have ht : ((k:ℝ)+1+3)*r ≤ k+2 := by nlinarith [Nat.cast_nonneg (α:=ℝ) k]
    have hj : ((k:ℝ)+3)*r^(k+1) ≥ 0 := mul_nonneg
      (by linarith [Nat.cast_nonneg (α:=ℝ) k]) (pow_nonneg hr _)
    nlinarith [mul_le_mul_of_nonneg_left ht hj]

#print axioms gram
#print axioms gram_upper
#print axioms cap
#print axioms flags
end ProbePacking
