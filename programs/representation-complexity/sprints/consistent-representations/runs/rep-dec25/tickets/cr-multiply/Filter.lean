import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! Polynomial equalities in the conditional code and walk certificate. -/
namespace CharacterFilter
open Finset

theorem elementary_step (u v w : ℝ) (h : w = u+v-2*u*v) :
    u+v-w = 2*u*v := by rw [h]; ring

theorem mask_loss (y v : ℝ) (hy : y^2 = y) :
    v^2 - (y*v)^2 = (v-y*v)^2 := by
  rw [mul_pow, hy]
  calc
    _ = (1-y)^2*v^2 := by rw [sub_sq, hy]; ring
    _ = _ := by ring

theorem pairwise {I : Type} [Fintype I] (u v : I → ℝ) :
    (∑ i, ∑ j, (u i*v j-u j*v i)^2) =
      2*((∑ i, (u i)^2)*(∑ i, (v i)^2)-(∑ i, u i*v i)^2) := by
  have expand (i j : I) :
      (u i*v j-u j*v i)^2 =
       (u i)^2*(v j)^2 + (v i)^2*(u j)^2 - 2*(u i*v i)*(u j*v j) := by ring
  simp_rw [expand, sum_sub_distrib, sum_add_distrib, ← mul_sum, ← sum_mul, ← mul_sum]
  ring

/-- m is mean mask, q is initial energy, r is masked energy, a is
masked mean, and z the energy after applying the walk operator.
The final bracket is nonnegative by a fixed matrix spectral bound. -/
theorem loss (l beta q r a m z : ℝ) :
    (l+(1-l)*beta)*q-z =
      (l+(1-l)*beta)*(q-r) +
      (1-l)*((beta-m)*r+(m*r-a^2)) +
      (l*r+(1-l)*a^2-z) := by ring

theorem telescope (x : ℕ → ℝ) (r : ℝ) (t : ℕ) :
    r^t*x 0-x t =
    ∑ j ∈ range t, r^(t-1-j)*(r*x j-x (j+1)) := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [sum_range_succ]
    have he : (∑ j ∈ range t, r^(t+1-1-j)*(r*x j-x (j+1))) =
        r * ∑ j ∈ range t, r^(t-1-j)*(r*x j-x (j+1)) := by
      rw [mul_sum]
      apply sum_congr rfl
      intro j hj
      have h := mem_range.mp hj
      rw [show t+1-1-j = (t-1-j)+1 by omega, pow_succ]
      ring
    rw [he, ← ih, pow_succ]
    simp only [Nat.add_sub_cancel, Nat.sub_self, pow_zero]
    ring

#print axioms elementary_step
#print axioms mask_loss
#print axioms pairwise
#print axioms loss
#print axioms telescope
end CharacterFilter
