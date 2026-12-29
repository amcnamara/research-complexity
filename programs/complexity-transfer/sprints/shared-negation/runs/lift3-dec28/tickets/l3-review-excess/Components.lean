import Mathlib.Algebra.BigOperators.GroupWithZero.Action
import Mathlib.Algebra.Module.Pi
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.ZMod.Basic

/-! A binary vector can be legally corrected exactly when each component
outside ground has zero total. We add one dummy ground coordinate and
allow that coordinate to be changed for free. -/
namespace ExcessCheck
open Finset
variable {V : Type*} [DecidableEq V]

abbrev Bit := ZMod 2
def unitAt (i : V) : V → Bit := fun j => if j = i then 1 else 0
def moves (g : V) (E : V → V → Prop) : Submodule Bit (V → Bit) :=
  Submodule.span Bit {x | x = unitAt g ∨ ∃ i j, E i j ∧ x = unitAt i - unitAt j}

theorem route_move (g : V) (E : V → V → Prop) {i j : V}
    (h : Relation.ReflTransGen E i j) : unitAt i - unitAt j ∈ moves g E := by
  induction h with
  | refl => rw [sub_self]; exact Submodule.zero_mem _
  | @tail b c _ e ih =>
    have step : unitAt b - unitAt c ∈ moves g E :=
      Submodule.subset_span (Or.inr ⟨b, c, e, rfl⟩)
    simpa using (moves g E).add_mem ih step

variable [Fintype V]

/-- Send each coordinate to the representative of its component.
Drop the grounded component. -/
def collect (g : V) (r : V → V) : (V → Bit) →ₗ[Bit] (V → Bit) where
  toFun x := ∑ i, x i • (if r i = g then 0 else unitAt (r i))
  map_add' x y := by simp only [Pi.add_apply, add_smul, sum_add_distrib]
  map_smul' a x := by simp only [Pi.smul_apply, RingHom.id_apply, smul_sum, smul_smul, smul_eq_mul]

theorem collect_unit (g : V) (r : V → V) (j : V) :
    collect g r (unitAt j) = if r j = g then 0 else unitAt (r j) := by
  change (∑ i, unitAt j i • (if r i = g then 0 else unitAt (r i))) = _
  rw [sum_eq_single j]
  · simp [unitAt]
  · exact fun i _ ne => by simp [unitAt, ne]
  · simp

omit [DecidableEq V] in
theorem at_sum (f : V → V → Bit) (j : V) : (∑ i, f i) j = ∑ i, f i j :=
  map_sum (Pi.evalAddMonoidHom _ j) f univ

theorem total_at (g : V) (r : V → V) (x : V → Bit) (j : V) (hj : j ≠ g) :
    collect g r x j = ∑ i, if r i = j then x i else 0 := by
  change (∑ i, x i • (if r i = g then 0 else unitAt (r i))) j = _
  rw [at_sum]
  apply sum_congr rfl
  intro i _
  by_cases h : r i = j
  · simp [h, hj, unitAt]
  · by_cases q : r i = g
    · simp [q, Ne.symm hj]
    · simp [q, h, Ne.symm h, unitAt]

/-- Global correction by unit and pair directions, including paths
through sites which also have longer legal directions. -/
theorem correction (g : V) (E : V → V → Prop) (r : V → V)
    (root : r g = g) (ends : ∀ i j, E i j → r i = r j)
    (path : ∀ i, Relation.ReflTransGen E i (r i)) (x : V → Bit) :
    x ∈ moves g E ↔ collect g r x = 0 := by
  constructor
  · have incl : moves g E ≤ LinearMap.ker (collect g r) := by
      apply Submodule.span_le.mpr
      rintro y (rfl|⟨i,j,e,rfl⟩)
      · rw [SetLike.mem_coe, LinearMap.mem_ker, collect_unit, if_pos root]
      · rw [SetLike.mem_coe, LinearMap.mem_ker, map_sub, collect_unit, collect_unit,
            ends i j e, sub_self]
    exact fun h => LinearMap.mem_ker.mp (incl h)
  · intro vanish
    have restore : (∑ i, x i • unitAt i) = x := by
      funext j
      rw [at_sum]
      simp [unitAt, smul_ite]
    have each (i : V) : unitAt i - (if r i = g then 0 else unitAt (r i)) ∈ moves g E := by
      have h := route_move g E (path i)
      split
      next e =>
        rw [e] at h
        have free : unitAt g ∈ moves g E := Submodule.subset_span (Or.inl rfl)
        simpa using (moves g E).add_mem h free
      next => exact h
    have diff : x - collect g r x ∈ moves g E := by
      change x - (∑ i, x i • (if r i = g then 0 else unitAt (r i))) ∈ _
      nth_rw 1 [← restore]
      rw [← sum_sub_distrib]
      exact (moves g E).sum_mem fun i _ => by
        rw [← smul_sub]
        exact (moves g E).smul_mem (x i) (each i)
    simpa [vanish] using diff

/-- A directly testable form with no equation at ground. -/
theorem component_test (g : V) (E : V → V → Prop) (r : V → V)
    (root : r g = g) (ends : ∀ i j, E i j → r i = r j)
    (path : ∀ i, Relation.ReflTransGen E i (r i)) (x : V → Bit) :
    x ∈ moves g E ↔ ∀ j, j ≠ g → (∑ i, if r i = j then x i else 0) = 0 := by
  rw [correction g E r root ends path]
  constructor
  · intro h j hj
    rw [← total_at g r x j hj, h]
    rfl
  · intro h
    funext j
    by_cases hj : j = g
    · subst j
      change (∑ i, x i • (if r i = g then 0 else unitAt (r i))) g = 0
      rw [at_sum]
      apply sum_eq_zero
      intro i _
      by_cases eq : r i = g
      · simp [eq]
      · simp [eq, Ne.symm eq, unitAt]
    · exact (total_at g r x j hj).trans (h j hj)

#print axioms component_test
#print axioms route_move
#print axioms total_at
#print axioms correction
end ExcessCheck
