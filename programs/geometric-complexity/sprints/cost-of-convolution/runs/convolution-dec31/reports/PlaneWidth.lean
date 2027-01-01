import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! The determinant basis, bounded representative and counting are hand proofs.
These statements verify the margin and transfer inequalities. -/
namespace PlaneWidth
open Finset

theorem radial (s h : ℝ) (hs : 0 < s) (small : s ≤ 1)
    (inside : 1 < (1+s/3)*h) :
    1 - (1+2*s/3)*h < -(s/4) := by
  have high : 3/4 < h := by
    have hp : 0 < 1+s/3 := by linarith
    by_contra! hh
    nlinarith [mul_le_mul_of_nonneg_left hh hp.le]
  nlinarith [mul_lt_mul_of_pos_left high hs]

theorem centroid (e N value center : ℝ) (he : 0 ≤ e) (hn : 0 < N)
    (hv : -N*e ≤ value) (hc : 1 ≤ N*center) :
    0 ≤ (value + (N^2*e)*center) / (1+N^2*e) := by
  apply div_nonneg _ (by positivity)
  nlinarith only [hv, mul_le_mul_of_nonneg_left hc (mul_nonneg hn.le he)]

theorem drift (w c h : ℝ) (hw : |w| ≤ 1) (hc : |c| ≤ 1) (hh : 0 ≤ h) :
    |(w+h*c)/(1+h)-w| ≤ 2*h := by
  have hd : 0 < 1+h := by linarith
  obtain ⟨h₁,h₂⟩ := abs_le.mp hw
  obtain ⟨h₃,h₄⟩ := abs_le.mp hc
  rw [abs_le, le_sub_iff_add_le, sub_le_iff_le_add, le_div_iff₀ hd, div_le_iff₀ hd]
  constructor <;> nlinarith

theorem basis_loss {ι : Type*} (S : Finset ι) (a x : ι → ℝ) (e : ℝ)
    (ha : ∀ i ∈ S, |a i| ≤ 1) (hx : ∀ i ∈ S, |x i| ≤ e) :
    |∑ i ∈ S, a i * x i| ≤ S.card * e := by
  refine (abs_sum_le_sum_abs _ _).trans ?_
  calc
    ∑ i ∈ S, |a i * x i| ≤ ∑ _i ∈ S, e := by
      apply sum_le_sum
      intro i hi
      rw [abs_mul]
      exact (mul_le_of_le_one_left (abs_nonneg _) (ha i hi)).trans (hx i hi)
    _ = _ := by simp

#print axioms radial
#print axioms centroid
#print axioms drift
#print axioms basis_loss
end PlaneWidth
