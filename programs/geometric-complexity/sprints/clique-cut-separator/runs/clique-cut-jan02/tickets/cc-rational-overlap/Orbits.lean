import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OverlapOrbits
open Finset

/-- One common mass per placement even for a signed combination of masks.
    The same coefficients work for every coordinate of the template vectors. -/
theorem assemble {ι κ : Type*} (masks : Finset ι) (placements : Finset κ)
    (q : ι → ℝ) (w : ι → κ → ℝ)
    (ok : ∀ j ∈ placements, 0 ≤ ∑ i ∈ masks, q i * w i j) :
    ∃ p : κ → ℝ, (∀ j ∈ placements, 0 ≤ p j) ∧
      ∀ f : κ → ℝ, (∑ i ∈ masks, q i * ∑ j ∈ placements, w i j * f j) =
                   ∑ j ∈ placements, p j * f j := by
  refine ⟨fun j => ∑ i ∈ masks, q i * w i j, ok, fun f => ?_⟩
  simp only [mul_sum, sum_mul, mul_assoc]
  exact sum_comm

/-- The coefficient of a fixed placement is its pattern total divided by
    the number of choices at a pure mask. -/
theorem coefficient {ι : Type*} (masks : Finset ι) (q : ι → ℝ) (p : ι → Prop)
    [DecidablePred p] (n : ℝ) (hn : 0 < n)
    (ok : 0 ≤ ∑ i ∈ masks.filter p, q i) :
    0 ≤ ∑ i ∈ masks, q i * (if p i then 1/n else 0) := by
  have eq : (∑ i ∈ masks, q i * (if p i then 1/n else 0)) =
      (∑ i ∈ masks.filter p, q i) * (1/n) := by
    rw [sum_mul, sum_filter]
    exact sum_congr rfl fun i _ => by split <;> simp
  rw [eq]
  exact mul_nonneg ok (div_nonneg zero_le_one hn.le)

/-- Affine rows survive the signed combination. -/
theorem affine {ι : Type*} (s : Finset ι) (q x : ι → ℝ) (b : ℝ)
    (mass : ∑ i ∈ s, q i = 1) (eq : ∀ i ∈ s, x i = b) :
    (∑ i ∈ s, q i * x i) = b := by
  calc
    _ = ∑ i ∈ s, q i * b := sum_congr rfl fun i hi => by rw [eq i hi]
    _ = b := by rw [← sum_mul, mass, one_mul]

#print axioms assemble
#print axioms coefficient
#print axioms affine
end OverlapOrbits
