import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Module.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module

/-! Local implications for the adverse vertex test. The finite price family,
its coefficient expansion and the geometry of the common summand are inputs. -/
namespace WitnessVertices
open Finset

/-- Difference in twice the price from the selected earlier endpoint. -/
theorem polygon_gap (i h : ℤ) :
    (2*h*h - h*(h-1)) - (2*h*i - i*(i-1)) = (i-h)*(i-h-1) ∧
    0 ≤ (i-h)*(i-h-1) ∧ ((i-h)*(i-h-1) = 0 ↔ i = h ∨ i = h+1) := by
  refine ⟨by ring, ?_, ?_⟩
  · by_cases cmp : i ≤ h
    · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    · exact mul_nonneg (by omega) (by omega)
  · rw [mul_eq_zero]
    omega

/-- The second endpoint in a reflection extension stays on the parabola. -/
theorem reflection (j u : ℝ) : j^2 + u*((u-j)-j) = (u-j)^2 := by ring

variable {I V : Type*} [Fintype I] [AddCommGroup V] [Module ℝ V]

/-- The component of the displacement invisible to every tested price is
independent of the varying coefficients. -/
theorem fixed_remainder (x v : V) (d : I → V) (c l : I → ℝ) (s a : ℝ)
    (score : s = a + ∑ i, l i * c i) :
    x - s • v - (∑ i, l i • (d i - c i • v)) =
       x - a • v - ∑ i, l i • d i := by
  simp_rw [smul_sub, smul_smul]
  rw [sum_sub_distrib, ← sum_smul, score, add_smul]
  module

/-- The actual positive column after independently moving along the tied
edges and the interval has the prescribed sum. -/
theorem column (x y v q z k : V) (d : I → V) (c l : I → ℝ) (s : ℝ)
    (h : k = x - y - s • v - ∑ i, l i • (d i - c i • v)) :
    y + q + (z + k + ∑ i, l i • (d i - c i • v)) + s • v = x + (q + z) := by
  rw [h]
  module

/-- If the interval alone spends the full deficit, every other paying
inequality vanishes at the chosen column. -/
theorem zero_other (w slack : I → ℝ) (s : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hs : ∀ i, 0 ≤ slack i)
    (paid : s + (∑ i, w i * slack i) = s) (j : I) (active : 0 < w j) :
    slack j = 0 := by
  have hz : ∑ i, w i * slack i = 0 := by linarith only [paid]
  have h : w j * slack j ≤ ∑ i, w i * slack i :=
    single_le_sum (f := fun i => w i * slack i)
      (fun i _ => mul_nonneg (hw i) (hs i)) (mem_univ j)
  exact le_antisymm (nonpos_of_mul_nonpos_right (hz ▸ h) active) (hs j)

#print axioms polygon_gap
#print axioms reflection
#print axioms fixed_remainder
#print axioms column
#print axioms zero_other
end WitnessVertices
