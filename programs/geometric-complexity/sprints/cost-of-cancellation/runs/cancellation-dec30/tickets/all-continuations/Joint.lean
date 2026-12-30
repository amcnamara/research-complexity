import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Tactic.Ring

namespace AllContinuations
open Module

/-- A family of affine readings can be linearized by adjoining 1.
    The same statement without homogenizing handles difference columns. -/
theorem active_bound {V : Type} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    (rows : Submodule ℝ (Dual ℝ V)) (hits : Submodule ℝ V)
    (zero : ∀ a ∈ rows, ∀ x ∈ hits, a x = 0) :
    finrank ℝ hits + finrank ℝ rows ≤ finrank ℝ V := by
  have sub : rows ≤ hits.dualAnnihilator := by
    intro a ha
    exact (hits.mem_dualAnnihilator a).mpr (zero a ha)
  have le := Submodule.finrank_mono sub
  rw [← Subspace.finrank_add_finrank_dualAnnihilator_eq hits]
  exact Nat.add_le_add_left le _

/-- The active span contains every tested price. Its readings with
    zero last coordinate kill all lifted comparison columns, hence
    already specify exactly the graph of the tested linear map. -/
theorem extract_graph {X Y Z K : Type} [Zero Z] [Zero K]
    (M : X → Y) (active : X → Y → Z → K → Prop)
    (contains : ∀ x, active x (M x) 0 0)
    (dummy : ∀ x y z, active x y z 0 → z = 0)
    (cells : ∀ x y, active x y 0 0 → y = M x)
    (x : X) (y : Y) (z : Z) : active x y z 0 ↔ y = M x ∧ z = 0 := by
  constructor
  · intro h
    have hz := dummy x y z h
    subst z
    exact ⟨cells _ _ h,rfl⟩
  · rintro ⟨rfl,rfl⟩
    exact contains x

/-- The rows which are zero on every designated vertex and contain
    one exposing slack among their combinations identify the entire face. -/
theorem face {V : Type} (rows : Set (V → ℝ)) (facet : V → Prop)
    (zero : ∀ f ∈ rows, ∀ v, facet v → f v = 0)
    (expose : ∃ f ∈ rows, ∀ v, f v = 0 → facet v) (v : V) :
    facet v ↔ ∀ f ∈ rows, f v = 0 := by
  obtain ⟨a, ha, hex⟩ := expose
  exact ⟨fun h f hf => zero f hf v h, fun h => hex v (h a ha)⟩

/-- Subtracting two true-minus-formal identities removes the common
    affine output, including the incoming output coefficient. -/
theorem active_slot (s h a d e u v : ℝ)
    (pos : 0 < s → d = a + u ∧ e = a + v)
    (neg : s < 0 → d = 0 ∧ e = 0) (value : h = max 0 s) :
    h * ((u-v)-(d-e)) = 0 ∧ (h-s)*(d-e) = 0 := by
  subst h
  rcases lt_trichotomy s 0 with l|rfl|r
  · simp [max_eq_left l.le, (neg l).1, (neg l).2]
  · simp
  · rw [max_eq_right r.le, (pos r).1, (pos r).2]
    constructor
    · exact mul_eq_zero_of_right _ (by ring)
    · simp

#print axioms active_bound
#print axioms extract_graph
#print axioms face
#print axioms active_slot
end AllContinuations
