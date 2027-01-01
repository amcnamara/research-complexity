import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/- Linear steps in the two-bank test. The partial-rank proof uses the
   restriction argument of HiddenCuts.lean at 236ffc57. The separate
   error space and its application are described in directions.md. -/

namespace DenseMixtures
open Module LinearMap

variable {M E V W : Type*} [AddCommGroup M] [Module ℝ M]
  [AddCommGroup E] [Module ℝ E] [AddCommGroup V] [Module ℝ V]
  [AddCommGroup W] [Module ℝ W]

/-- A row killing both invisible changes and the changes on the exposed
    columns also kills any section agreeing with one such column change. -/
theorem vanishing (P : M →ₗ[ℝ] E) (B : V →ₗ[ℝ] M) (row : M →ₗ[ℝ] ℝ)
    (F : Submodule ℝ M) (hf : F ≤ ker row) (hk : ker P ≤ ker row)
    (x : V) (z : M) (hz : z ∈ F) (hs : P (B x) = P z) : row (B x) = 0 := by
  have h : B x - z ∈ ker P := mem_ker.mpr (by rw [map_sub, hs, sub_self])
  have he := mem_ker.mp (hk h)
  rwa [map_sub, mem_ker.mp (hf hz), sub_zero] at he

variable [FiniteDimensional ℝ V] [FiniteDimensional ℝ E]

/-- Enlarging the test annihilator can increase each intersection by
    at most the number of missing dimensions. -/
theorem enlarged (U S T : Submodule ℝ V) (h : S ≤ T) :
    finrank ℝ ↥(U ⊓ T) + finrank ℝ S ≤ finrank ℝ T + finrank ℝ ↥(U ⊓ S) := by
  have h1 := Submodule.finrank_mono (show (U ⊓ T) ⊔ S ≤ T from sup_le inf_le_right h)
  have h2 := Submodule.finrank_mono (show (U ⊓ T) ⊓ S ≤ U ⊓ S from
    inf_le_inf_right _ inf_le_left)
  have hd := (U ⊓ T).finrank_sup_add_finrank_inf_eq S
  omega

/-- The per-component estimate (6), with T the larger annihilator. -/
theorem component (f : E →ₗ[ℝ] V) (g : E →ₗ[ℝ] W) (U S T : Submodule ℝ V)
    (δ : ℕ) (h : S ≤ T) (gap : finrank ℝ T ≤ finrank ℝ S + δ)
    (hu : ∀ x, f x ∈ U) (hz : ∀ x, g x = 0 → f x ∈ T) :
    finrank ℝ (range f) ≤ finrank ℝ (range g) + finrank ℝ ↥(U ⊓ S) + δ := by
  let p := f.domRestrict (ker g)
  have sub : range p ≤ U ⊓ T := by
    rintro _ ⟨x, rfl⟩
    exact ⟨hu x, hz x (mem_ker.mp x.property)⟩
  have ksub : (ker p).map (ker g).subtype ≤ ker f := by
    rintro _ ⟨x, hx, rfl⟩
    exact mem_ker.mpr (mem_ker.mp hx)
  have h1 := Submodule.finrank_mono ksub
  rw [Submodule.finrank_map_subtype_eq] at h1
  have h2 := Submodule.finrank_mono sub
  have h3 := enlarged U S T h
  have a := f.finrank_range_add_finrank_ker
  have b := g.finrank_range_add_finrank_ker
  have c := p.finrank_range_add_finrank_ker
  omega

/-- Linearizing a target loss and taking one variation per bank. -/
noncomputable def hit (x : ℝ) : ℝ := (x-1)*(x-2)/2

theorem four (c x x' y y' : ℝ) :
    hit (c+x+y) - hit (c+x'+y) - hit (c+x+y') + hit (c+x'+y') =
      (x-x')*(y-y') := by
  unfold hit
  ring

/-- A complementary pair on one side permits zero or one on the other. -/
theorem tight (x y : ℝ) (hy : y*y = y) : hit (x + (1-x) + y) = 0 := by
  unfold hit
  nlinarith

/-- The scalar form of the charge with twice the intersection sum
    bounded by the dimension of the tested normals. -/
theorem bookkeeping (dim global total pieces restrictions cuts parts w error : ℕ)
    (hl : dim ≤ total + global) (hu : total ≤ pieces)
    (hp : pieces ≤ cuts + restrictions + parts * error)
    (hc : cuts ≤ 2 * parts * w) (hr : 2 * restrictions ≤ dim) :
    dim ≤ 2 * (global + parts * (error + 2 * w)) := by
  rw [Nat.mul_add parts, ← Nat.mul_assoc parts, Nat.mul_comm parts 2]
  omega

#print axioms vanishing
#print axioms enlarged
#print axioms component
#print axioms four
#print axioms tight
#print axioms bookkeeping
end DenseMixtures
