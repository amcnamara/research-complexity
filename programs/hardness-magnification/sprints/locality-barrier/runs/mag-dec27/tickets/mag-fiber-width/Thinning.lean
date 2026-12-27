import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

open Finset

namespace FiberThinning

/-- If C is closed, any short projected support of a row in the
smaller space keeps the deletion set inside C. -/
theorem deleteStep {ι : Type*} [DecidableEq ι] {b : ℕ}
    (C X : Finset ι) (rows : Set (Finset ι)) (U : Finset ι)
    (closed : ∀ V ∈ rows, (V \ C).card ≤ b → V ⊆ C)
    (hu : U ∈ rows) (hx : X ⊆ C) (short : (U \ X).card ≤ b) :
    X ∪ (U \ X) ⊆ C := by
  have h : U \ C ⊆ U \ X := by
    intro i hi
    obtain ⟨hu', hc⟩ := mem_sdiff.mp hi
    exact mem_sdiff.mpr ⟨hu', fun h => hc (hx h)⟩
  have huc := closed U hu ((card_le_card h).trans short)
  intro i hi
  rcases mem_union.mp hi with hxi | hui
  · exact hx hxi
  · exact huc (mem_sdiff.mp hui).1

/-- A decreasing statistic f cannot have a larger weighted mean after
tilting by an oppositely ordered factor g. Cross-multiplied form. -/
theorem tilt {ι : Type*} (s : Finset ι) (a f g : ι → ℝ)
    (ha : ∀ i ∈ s, 0 ≤ a i)
    (opposite : ∀ i ∈ s, ∀ j ∈ s, (f i - f j) * (g i - g j) ≤ 0) :
    (∑ i ∈ s, a i * f i * g i) * (∑ i ∈ s, a i) ≤
      (∑ i ∈ s, a i * f i) * (∑ i ∈ s, a i * g i) := by
  have pair : (∑ i ∈ s, ∑ j ∈ s,
        (a i * f i * g i * a j + a i * (a j * f j * g j))) ≤
      ∑ i ∈ s, ∑ j ∈ s,
        (a i * f i * (a j * g j) + a i * g i * (a j * f j)) := by
    apply sum_le_sum
    intro i hi
    apply sum_le_sum
    intro j hj
    linarith [mul_nonpos_of_nonneg_of_nonpos
      (mul_nonneg (ha i hi) (ha j hj)) (opposite i hi j hj)]
  simp only [sum_add_distrib, ← mul_sum, ← sum_mul] at pair
  linarith

#print axioms deleteStep
#print axioms tilt
end FiberThinning
