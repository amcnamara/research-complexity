import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

open Finset
namespace TimingBlocks

/-- A scalar matrix with orthogonal columns acts on vectors
    in any real Hilbert space with the same squared scaling. -/
theorem transform {E ι κ : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [Fintype ι] [Fintype κ] [DecidableEq κ]
    (H : ι → κ → ℝ) (x : κ → E) (N : ℝ)
    (orth : ∀ j k, ∑ i, H i j * H i k = if j = k then N else 0) :
    ∑ i, ‖∑ j, H i j • x j‖ ^ 2 = N * ∑ j, ‖x j‖ ^ 2 := by
  simp_rw [← real_inner_self_eq_norm_sq, sum_inner, inner_sum,
    real_inner_smul_left, real_inner_smul_right, ← mul_assoc]
  rw [sum_comm, mul_sum]
  apply sum_congr rfl
  intro j _
  rw [sum_comm]
  simp_rw [← sum_mul, orth]
  simp

/-- Combining separate outgoing and incoming errors uses no
    dimension factor, even at unequal residual ranks. -/
theorem errors (l r o : ℝ) :
    (l + r + 2 * o)^2 ≤ 6 * (l^2 + r^2 + o^2) := by
  nlinarith [sq_nonneg (l-r), sq_nonneg (2*l-o), sq_nonneg (2*r-o)]

#print axioms transform
#print axioms errors
end TimingBlocks
