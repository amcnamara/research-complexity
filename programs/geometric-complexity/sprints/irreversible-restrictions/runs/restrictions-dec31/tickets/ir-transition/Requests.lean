import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring

namespace Requests

variable {I L R : Type*} [DecidableEq L] [DecidableEq R]

/-- Union of the required right computations, once each. -/
noncomputable def neighbors (ix : Finset I) (left : I → Finset L)
    (right : I → Finset R) (skipped : Finset L) : Finset R := by
  classical
  exact (ix.filter fun i => ∃ x ∈ left i, x ∈ skipped).biUnion right

/-- A selection supports at least one whole recipe for each request. -/
def supports (ix : Finset I) (left : I → Finset L)
    (right : I → Finset R) (paid : Finset L) (repairs : Finset R) : Prop :=
  ∀ i ∈ ix, left i ⊆ paid ∨ right i ⊆ repairs

theorem mem_neighbors (ix : Finset I) (left : I → Finset L)
    (right : I → Finset R) (skipped : Finset L) (y : R) :
    y ∈ neighbors ix left right skipped ↔
    ∃ i ∈ ix, (∃ x ∈ left i, x ∈ skipped) ∧ y ∈ right i := by
  classical
  simp only [neighbors, Finset.mem_biUnion, Finset.mem_filter, and_assoc]

theorem cover (ix : Finset I) (left : I → Finset L) (right : I → Finset R)
    (allLeft skipped : Finset L) (inside : ∀ i ∈ ix, left i ⊆ allLeft) :
    supports ix left right (allLeft \ skipped) (neighbors ix left right skipped) := by
  classical
  intro i hi
  by_cases h : ∃ x ∈ left i, x ∈ skipped
  · right
    intro y hy
    exact (mem_neighbors _ _ _ _ _).mpr ⟨i, hi, h, hy⟩
  · left
    intro x hx
    exact Finset.mem_sdiff.mpr ⟨inside i hi hx, fun ho => h ⟨x, hx, ho⟩⟩

theorem necessity (ix : Finset I) (left : I → Finset L)
    (right : I → Finset R) (allLeft paid : Finset L) (repairs : Finset R)
    (ok : supports ix left right paid repairs) :
    neighbors ix left right (allLeft \ paid) ⊆ repairs := by
  intro y hy
  obtain ⟨i, hi, ⟨x, hx, hx'⟩, hy'⟩ := (mem_neighbors _ _ _ _ _).mp hy
  rcases ok i hi with hl|hr
  · exact ((Finset.mem_sdiff.mp hx').2 (hl hx)).elim
  · exact hr hy'

omit [DecidableEq R] in theorem charge (allLeft skipped : Finset L) (repairs : Finset R)
    (inside : skipped ⊆ allLeft) :
    (allLeft \ skipped).card + repairs.card + skipped.card =
    allLeft.card + repairs.card := by
  rw [Nat.add_right_comm, Finset.card_sdiff_add_card_eq_card inside]

#print axioms cover
#print axioms necessity
#print axioms charge

omit [DecidableEq L] [DecidableEq R] in
/-- Recover a chosen row from mixed readings with one linear correction.
The selector may be zero or one. The identity holds even with signed weights. -/
theorem correctRow (s : Finset I) (a y change pick : I → ℝ) (t : ℝ) :
    (∑ i ∈ s, a i * (y i + pick i * change i)) +
    (∑ i ∈ s, a i * ((t - pick i) * change i)) =
    ∑ i ∈ s, a i * (y i + t * change i) := by
  rw [← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => by ring

omit [DecidableEq L] [DecidableEq R] in
/-- At a row with common scalar value both complementary repairs coincide. -/
theorem complementary (s : Finset I) (a change pick : I → ℝ)
    (agree : (∑ i ∈ s, a i * change i) = 0) :
    (∑ i ∈ s, a i * ((1 - pick i) * change i)) =
    ∑ i ∈ s, a i * ((0 - pick i) * change i) := by
  apply sub_eq_zero.mp
  rw [← Finset.sum_sub_distrib]
  refine Eq.trans ?_ agree
  exact Finset.sum_congr rfl fun i _ => by ring

#print axioms correctRow
#print axioms complementary
end Requests
