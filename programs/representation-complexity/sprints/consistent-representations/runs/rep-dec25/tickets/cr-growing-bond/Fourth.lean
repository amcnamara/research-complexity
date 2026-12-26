import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Fixed fourth powers keep an inherited list at the same length. -/

namespace GrowingFourth
open Finset

variable {α β γ : Type} [Fintype α] [Fintype β] [Fintype γ]

def energy (x : α → ℝ) : ℝ := ∑ i, x i ^ 2

theorem scale (a : ℝ) (x : α → ℝ) :
    energy (fun i => a * x i) = a^2 * energy x := by
  simp only [energy, mul_pow, mul_sum]

theorem pairs (x : α → ℝ) (y : β → ℝ) :
    (∑ i, ∑ j, (x i * y j)^2) = energy x * energy y := by
  simp only [energy, mul_pow, sum_mul, mul_sum]
  rw [sum_comm]

/-- a,b are the child energies. u is the concatenation of the tensor
    product vector and the parent vector. w is the local linear loss. -/
theorem propagate (a b p : ℝ) (x : α → ℝ) (y : β → ℝ)
    (w : γ → ℝ) {δ : Type} [Fintype δ] (u : δ → ℝ)
    (hx : energy x = 1-a^2) (hy : energy y = 1-b^2)
    (hw : energy w = a*b-p) (hu : energy u = a*b+p) :
    energy x + energy (fun j => a * y j) + (∑ i, ∑ j, (w i * u j)^2) =
    1-p^2 := by
  rw [pairs, scale, hx, hy, hw, hu]
  ring

/-- Final affine probability, with denominators cleared. -/
theorem readout (s : ℝ) (x : α → ℝ) (hx : energy x = 1-(s^2)^2) :
    2*(1+s)^2 + (1-s^2)^2 + energy x = 4*(1+s) := by
  rw [hx]
  ring

/-- Saturation of the norm bound forces both vectors to agree, up to sign. -/
theorem saturation (a b : α → ℝ) (ha : energy a ≤ 1) (hb : energy b ≤ 1)
    (dot : ∑ i, a i * b i = -1) (i : α) : a i = -b i := by
  have e : energy (fun j => a j+b j) = energy a + 2*(∑ j, a j*b j) + energy b := by
    simp only [energy, mul_sum, ← sum_add_distrib]
    apply sum_congr rfl
    intro j _
    ring
  have le : (a i+b i)^2 ≤ energy (fun j => a j+b j) :=
    single_le_sum (f := fun j => (a j+b j)^2) (fun j _ => sq_nonneg _) (mem_univ i)
  have he : (a i+b i)^2 = 0 := le_antisymm (by linarith) (sq_nonneg _)
  exact eq_neg_of_add_eq_zero_left (sq_eq_zero_iff.mp he)

#print axioms scale
#print axioms pairs
#print axioms propagate
#print axioms readout
#print axioms saturation

end GrowingFourth
