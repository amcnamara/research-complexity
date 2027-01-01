import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace CenteredBands

theorem reversal (K a b gap : ℝ) (h : 0 ≤ K) (wrong : a ≤ b)
    (positive : 0 < gap) : K*(a-b)-gap < 0 := by
  linarith [mul_nonpos_of_nonneg_of_nonpos h (sub_nonpos.mpr wrong)]

theorem count {n : ℕ} (b B : Fin n → ℝ) (m : ℝ)
    (left : ∑ i, b i = m) (right : ∑ i, B i = m-1) :
    ∑ i, (b i*(1-B i) - (1-b i)*B i) = 1 := by
  have swap (i : Fin n) : b i*(1-B i) - (1-b i)*B i = b i-B i := by ring
  simp_rw [swap]
  rw [Finset.sum_sub_distrib, left, right]
  ring

theorem restoration (r x μ : ℝ) (hr : 0 < r) :
    (2-μ)*(x+(1-μ)/r)+(μ-1)*(x+(2-μ)/r) = x ∧
    (2-μ)*(x+(μ-1)/(2*r))+(μ-1)*(x+(μ-2)/(2*r)) = x := by
  constructor <;> field_simp <;> ring

theorem layer (r μ j : ℝ) (hr : 0 < r) :
    μ+r*((j-μ)/r) = j ∧ r-μ+2*r*((μ-j)/(2*r)) = r-j := by
  constructor <;> field_simp

theorem crossed (x y z : ℝ) (hy : y = 1 ∨ y = 2) (hz : z = 1 ∨ z = 2) :
    let g := fun j : ℝ => (j-1)*(j-2)/2
    15/16*g x+1/32*(g y+g z) = 15/16*g x := by
  rcases hy with h|h <;> rcases hz with h'|h' <;> rw [h,h'] <;> ring

#print axioms reversal
#print axioms count
#print axioms restoration
#print axioms layer
#print axioms crossed
end CenteredBands
