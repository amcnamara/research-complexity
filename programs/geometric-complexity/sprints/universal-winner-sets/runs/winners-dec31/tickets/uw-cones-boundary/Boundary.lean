import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Boundary
open Finset

/-- The vertex graph of a tied face has the stated cut property.
A marked vertex has a positive-height move inside this face. -/
theorem cut {V : Type} (F : Finset V) (m : V → Prop) (h : V → ℝ)
    (E : V → V → Prop)
    (connected : ∀ s : V → Prop, (∃ q ∈ F, s q) → (∃ p ∈ F, ¬s p) →
      ∃ q ∈ F, ∃ p ∈ F, s q ∧ ¬s p ∧ E q p)
    (seed : ∃ q ∈ F, m q)
    (step : ∀ q ∈ F, m q → ∃ p ∈ F, h q < h p) :
    ∃ q ∈ F, ∃ p ∈ F, m q ∧ ¬m p ∧ E q p := by
  apply connected m seed
  obtain ⟨q,hq,_⟩ := seed
  obtain ⟨p,hp,best⟩ := exists_max_image F h ⟨q,hq⟩
  refine ⟨p,hp,?_⟩
  intro hm
  obtain ⟨v,hv,hgt⟩ := step p hp hm
  exact (not_lt_of_ge (best v hv)) hgt

/-- At an edge, a feasible positive movement in the active ray must
give the oriented normalized edge itself. The first coordinate is 1. -/
theorem orient {I : Type} (o : I) (b q p : I → ℝ) (first : b o = 1)
    (δ t : ℝ) (pos : 0 < δ) (ht : 0 ≤ t)
    (move : ∀ i, q i + δ * b i = q i + t * (p i - q i)) :
    0 < p o - q o ∧ ∀ i, p i - q i = (p o - q o) * b i := by
  have head := move o
  rw [first, mul_one] at head
  have gap : δ = t * (p o - q o) := add_left_cancel head
  have tp : 0 < t * (p o - q o) := gap ▸ pos
  have hp : 0 < p o - q o := by
    by_contra! bad
    exact (not_lt_of_ge (mul_nonpos_of_nonneg_of_nonpos ht bad)) tp
  have ht' : t ≠ 0 := by
    intro he
    rw [he,zero_mul] at tp
    exact (lt_irrefl _ tp)
  refine ⟨hp,fun i => mul_left_cancel₀ ht' ?_⟩
  rw [← mul_assoc, ← gap]
  exact (add_left_cancel (move i)).symm

/-- The shared excess of the two layers cancels on the marked boundary. -/
theorem layers (c q a : ℝ) :
    max q (a + (c+q)) = max 0 (a+c) + q := by
  rw [← max_add_add_right]
  simp [add_assoc]

#print axioms cut
#print axioms orient
#print axioms layers
end Boundary
