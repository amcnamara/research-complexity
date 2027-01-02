import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CommonPaths
open Finset

/-- Four oriented products for each tap. A row or column count is
used together with just one bit on its own side. -/
theorem oriented (B X Y u v : ℝ) (hx : 0 ≤ X ∧ X ≤ B) (hy : 0 ≤ Y ∧ Y ≤ B)
    (hu : u = 0 ∨ u = 1) (hv : v = 0 ∨ v = 1) :
    let a := u*(B-X)*(1-v)
    let b := u*((1-v)*Y)
    let c := (1-u)*X*v
    let d := (1-u)*(v*(B-Y))
    0 ≤ a ∧ 0 ≤ b ∧ 0 ≤ c ∧ 0 ≤ d ∧
    a+b+c+d = B*(u-v)^2 - (X-Y)*(u-v) := by
  obtain ⟨hx, hX⟩ := hx
  obtain ⟨hy, hY⟩ := hy
  rcases hu with rfl | rfl <;> rcases hv with rfl | rfl <;>
    dsimp <;> refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> linarith

theorem residual {I : Type*} (s : Finset I) (u v : I → ℝ) (B X Y : ℝ)
    (hx : ∑ i ∈ s, u i = X) (hy : ∑ i ∈ s, v i = Y) :
    (∑ i ∈ s, (B*(u i-v i)^2 - (X-Y)*(u i-v i))) + ((X-Y)^2-16) =
      B*(∑ i ∈ s, (u i-v i)^2) - 16 := by
  rw [sum_sub_distrib, ← mul_sum, ← mul_sum, sum_sub_distrib, hx, hy]
  ring

/-- The column picks one of a common list of centers. -/
theorem layer (a b : ℤ) :
    0 ≤ ((8*a+4)-(8*b))^2 - 16 := by
  rcases le_or_gt b a with h | h
  · nlinarith
  · have h' : a+1 ≤ b := h
    nlinarith

/-- Test for horizontal edges from the two endpoint degrees.
D here is the doubled fixed degree of the observing vertex. -/
theorem degree (q D E : ℤ) :
    2*(q-3)+D+E-2*(q-3)-D ≠ D ↔ E ≠ D := by
  have hz : 2*(q-3)+D+E-2*(q-3)-D = E := by ring
  rw [hz]

#print axioms oriented
#print axioms residual
#print axioms layer
#print axioms degree
end CommonPaths
