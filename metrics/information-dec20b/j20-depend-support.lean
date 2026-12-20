import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace SparseMenu
open Finset

/-- Transposition makes the entire ordered cross matrix vanish,
including elements with two distinct bit indices. -/
theorem orthogonal {ι : Type} (s : Finset ι) (a b c d e f : ι → ℝ)
    (h : ∑ i ∈ s, ((a i+b i+c i)*(d i+e i+f i) + a i*d i -
      (a i+b i)*(d i+e i) - (a i+c i)*(d i+f i)) = 0) :
    ∑ i ∈ s, (b i*f i+c i*e i) = 0 := by
  calc
    _ = ∑ i ∈ s, ((a i+b i+c i)*(d i+e i+f i) + a i*d i -
       (a i+b i)*(d i+e i) - (a i+c i)*(d i+f i)) := by
        apply sum_congr rfl
        intro i _
        ring
    _ = 0 := h

/-- Two different active positions can use arbitrary labels.
The mixed coefficient still cancels. -/
theorem factor {ι : Type} (s : Finset ι) (a b c d e f : ι → ℝ)
    (x y z w : ℝ) (h₁ : ∑ i ∈ s, b i*f i = 0)
    (h₂ : ∑ i ∈ s, c i*e i = 0) :
    ∑ i ∈ s, (a i+x*b i+y*c i)*(d i+z*e i+w*f i) =
      (∑ i ∈ s, (a i+x*b i)*(d i+z*e i)) +
      (∑ i ∈ s, (a i+y*c i)*(d i+w*f i)) - ∑ i ∈ s, a i*d i := by
  calc
    _ = ∑ i ∈ s, ((a i+x*b i)*(d i+z*e i) + (a i+y*c i)*(d i+w*f i)
        - a i*d i + (x*w)*(b i*f i) + (y*z)*(c i*e i)) := by
          apply sum_congr rfl
          intro i _
          ring
    _ = _ := by simp only [sum_add_distrib, sum_sub_distrib, ← mul_sum, h₁, h₂,
        mul_zero, add_zero]

/-- The three hub rectangles sum to the six-cycle move. -/
theorem hub (a b c d e f x y z : ℤ) :
    (a-b+y-x)+(c-d+z-y)+(e-f+x-z) = a-b+c-d+e-f := by ring

#print axioms orthogonal
#print axioms factor
#print axioms hub
end SparseMenu
