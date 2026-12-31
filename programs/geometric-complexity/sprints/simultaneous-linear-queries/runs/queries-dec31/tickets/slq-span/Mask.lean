import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

open Matrix
namespace SpanMask
variable {ι : Type} [Fintype ι]

/-- G sums projections on the assigned graph readings after T.
    S projects onto the image of the fixed tails. P projects onto
    the active vertex span orthogonalized against those tails. -/
theorem graphOverlap (G S P : Matrix ι ι ℝ) (n overlap : ℝ)
    (g : G.transpose = G) (p : P.transpose = P) (pp : P * P = P)
    (contains : (S + P) * G = G) (active : trace P ≤ n)
    (upper : trace (G * G) ≤ 16 * n + overlap) :
    10 * trace G - 10 * trace (S * G) - 41 * n ≤ overlap := by
  let D := G - (5 : ℝ) • P
  have symm : D.transpose = D := by
    unfold D
    rw [transpose_sub, transpose_smul, g, p]
  have h : 0 ≤ trace (D.transpose * D) := by
    unfold Matrix.trace
    apply Finset.sum_nonneg
    intro i _
    simp only [diag_apply, Matrix.mul_apply, transpose_apply]
    exact Finset.sum_nonneg fun j _ => mul_self_nonneg (D j i)
  rw [symm] at h
  unfold D at h
  simp only [sub_mul, mul_sub, smul_mul_assoc, mul_smul_comm, trace_sub,
    trace_smul, smul_eq_mul, pp] at h
  rw [trace_mul_comm G P] at h
  have h' := congrArg Matrix.trace contains
  rw [add_mul, trace_add] at h'
  linarith only [h, h', upper, active]

#print axioms graphOverlap
end SpanMask

namespace SpanMask

/-- At a vertex all contributions of one sign must use the same color
    as the unique incident term of opposite sign. -/
theorem agree {E K : Type} [Fintype E] [DecidableEq K] (c : E → K)
    (w : E → ℝ) (pos : ∀ e, 0 < w e) (opposite : K)
    (bal : ∀ x, x ≠ opposite → (∑ e, if c e = x then w e else 0) = 0) :
    ∀ e, c e = opposite := by
  intro e
  by_contra h
  have hb := bal (c e) h
  have hn (i : E) (_ : i ∈ Finset.univ) :
      0 ≤ if c i = c e then w i else 0 := by
    split
    · exact (pos i).le
    · exact le_rfl
  have ht := Finset.single_le_sum hn (Finset.mem_univ e)
  rw [hb, if_pos rfl] at ht
  exact (not_le_of_gt (pos e)) ht

#print axioms agree
end SpanMask
