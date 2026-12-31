import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-!
Kernel support condition in ingredients.md.  A is the set of columns,
Y the surviving rows. At a supported position of a surviving row a second
supported position is necessary. We take the union of *all* such small sets.
-/

open Finset
namespace SLQMetric
variable {A Y : Type*}

def Stopping (row : Y → Finset A) (s : Finset A) : Prop :=
  ∀ y, ∀ i ∈ s, i ∈ row y → ∃ j ∈ s, j ∈ row y ∧ j ≠ i

theorem kernelStops [Fintype A] (row : Y → Finset A) {G : Type*} [AddCommMonoid G] [DecidableEq G] (f : A → G)
    (h : ∀ y, ∑ i ∈ row y, f i = 0) :
    Stopping row (univ.filter fun i => f i ≠ 0) := by
  intro y i hi hiy
  by_contra hn
  have rest : ∀ j ∈ row y, j ≠ i → f j = 0 := by
    intro j hj hji
    by_contra nz
    exact hn ⟨j, mem_filter.mpr ⟨mem_univ _, nz⟩, hj, hji⟩
  have eq := h y
  rw [sum_eq_single_of_mem i hiy rest] at eq
  exact (mem_filter.mp hi).2 eq

theorem stoppingUnion [DecidableEq A] (row : Y → Finset A) {s t : Finset A}
    (hs : Stopping row s) (ht : Stopping row t) : Stopping row (s ∪ t) := by
  intro y i hi hiy
  rcases mem_union.mp hi with hi | hi
  · obtain ⟨j,hj,hr⟩ := hs y i hi hiy
    exact ⟨j,mem_union_left _ hj,hr⟩
  · obtain ⟨j,hj,hr⟩ := ht y i hi hiy
    exact ⟨j,mem_union_right _ hj,hr⟩

/-- Up to e missing checks plus at most three halves as many surviving
checks as columns. The expansion assumption uses the undamaged matrix. -/
theorem commonExceptional [DecidableEq A] [Fintype A] (row : Y → Finset A) (touch : Finset A → ℕ)
    (e k : ℕ) (room : 8 * e ≤ k)
    (upper : ∀ s, Stopping row s → 2 * touch s ≤ 3 * s.card + 2 * e)
    (expand : ∀ s : Finset A, s.card ≤ k → 7 * s.card ≤ 4 * touch s) :
    ∃ E : Finset A, E.card ≤ 4 * e ∧
      ∀ s : Finset A, s.card ≤ k → Stopping row s → s ⊆ E := by
  classical
  let candidates := (univ : Finset (Finset A)).filter fun s => s.card ≤ k ∧ Stopping row s
  have emp : ∅ ∈ candidates :=
    mem_filter.mpr ⟨mem_univ _, by simp, fun _ _ h => by simp at h⟩
  have small (s : Finset A) (h : s ∈ candidates) : s.card ≤ 4 * e := by
    obtain ⟨_,hk,hs⟩ := mem_filter.mp h
    have hu := upper s hs
    have hx := expand s hk
    omega
  obtain ⟨E,hE,hmax⟩ := exists_max_image candidates Finset.card ⟨∅, emp⟩
  refine ⟨E, small E hE, ?_⟩
  intro s hk hs
  have sz := small s (mem_filter.mpr ⟨mem_univ _, hk, hs⟩)
  have szE := small E hE
  have hcard : (E ∪ s).card ≤ k := by
    have := card_union_le E s
    omega
  have hstop := stoppingUnion row (mem_filter.mp hE).2.2 hs
  have le := hmax (E ∪ s) (mem_filter.mpr ⟨mem_univ _, hcard, hstop⟩)
  have eq := eq_of_subset_of_card_le (subset_union_left : E ⊆ E ∪ s) le
  exact (show s ⊆ E ∪ s from subset_union_right).trans (le_of_eq eq.symm)

#print axioms kernelStops
#print axioms stoppingUnion
#print axioms commonExceptional
end SLQMetric
