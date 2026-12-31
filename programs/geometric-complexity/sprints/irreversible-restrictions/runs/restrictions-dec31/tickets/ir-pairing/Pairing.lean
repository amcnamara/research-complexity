import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.LinearAlgebra.Pi
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace IrPair
open Finset

/-- The multiplier for one endpoint determines the other, with one hinge. -/
theorem matchEnds (u l z : ℝ) (hu : 0 ≤ u) (hl : 0 ≤ l)
    (opp : u*l = 0) (gap : u - l = z) :
    max 0 z = u ∧ max 0 z - z = l := by
  subst z
  rcases mul_eq_zero.mp opp with h | h
  · rw [h, max_eq_left (by linarith)]
    exact ⟨rfl, by ring⟩
  · rw [h, sub_zero, max_eq_right hu, sub_self]
    exact ⟨rfl, rfl⟩

variable {I : Type*} [Fintype I]

/-- One price row, one marked column, and one body (or their difference).
u and l are multiplier values, t is a lower slack. H is support less
the translation price. e is the defect in the common gap equations. -/
theorem residual (u l b t v e : I → ℝ) (a : I → I → ℝ) (H : ℝ)
    (gap : ∀ i, e i = u i - l i - v i - ∑ h, a h i * u h)
    (table : (∑ i, (l i * t i + u i * (b i + (∑ j, a i j * t j) - t i))) =
       H - ∑ i, v i * t i) :
    (∑ i, e i * t i) = (∑ i, u i * b i) - H := by
  have swap : (∑ i, ∑ h, a h i * u h * t i) = ∑ h, ∑ i, u h * (a h i * t i) := by
    rw [sum_comm]
    apply sum_congr rfl
    intro h _
    apply sum_congr rfl
    intro i _
    ring
  simp_rw [gap, sub_mul, sum_mul, sum_sub_distrib]
  rw [swap]
  simp only [mul_sub, mul_add, mul_sum, sum_add_distrib, sum_sub_distrib] at table
  linarith

/-- One vector e for all marked directions, taken jointly across sides.
If the within-side differences span the whole coordinate space,
the price row needs no repair. -/
theorem fullSpan (e : I → ℝ) (S : Set (I → ℝ))
    (orth : ∀ t ∈ S, ∑ i, e i * t i = 0)
    (full : Submodule.span ℝ S = ⊤) :
    ∀ i, e i = 0 := by
  classical
  let f : (I → ℝ) →ₗ[ℝ] ℝ :=
    { toFun := fun t => ∑ i, e i * t i
      map_add' := by intro x y; simp [mul_add, sum_add_distrib]
      map_smul' := by
        intro c x
        simp only [Pi.smul_apply, RingHom.id_apply, smul_eq_mul, mul_sum]
        apply sum_congr rfl
        intro i _
        ring }
  have h : Submodule.span ℝ S ≤ LinearMap.ker f := Submodule.span_le.mpr fun t ht => orth t ht
  rw [full] at h
  intro j
  have eq : f (fun i => if j = i then 1 else 0) = 0 :=
    h (Submodule.mem_top)
  simpa [f] using eq

#print axioms matchEnds
#print axioms residual
#print axioms fullSpan
end IrPair
