import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OneVertex
open Finset

/-- Within a fixed group and fixed exceptional rows, the difference
    between any two chosen scores is independent of the other rows. -/
theorem common {Menu P : Type} (winner : Menu → P)
    (score : Menu → P → ℝ) (best : ∀ i x, score i x ≤ score i (winner i))
    (same : ∀ i j, score i (winner i) - score i (winner j) =
      score j (winner i) - score j (winner j)) :
    ∀ i j, score i (winner j) = score i (winner i) := by
  intro i j
  linarith [best i (winner j), best j (winner i), same i j]

variable {T V J : Type} [DecidableEq T]

/-- Discard all traces incident to any label of low degree.
    Apply once to vertices, once to vertex and marked-set pairs. -/
def discarded (tr : Finset T) (keys : Finset J) (over : J → Finset T) : Finset T :=
  keys.biUnion fun j =>
    if 4 * keys.card * (over j).card < tr.card then over j else ∅

theorem discard_bound (tr : Finset T) (keys : Finset J) (pos : 0 < keys.card)
    (over : J → Finset T) :
    4 * (discarded tr keys over).card ≤ tr.card := by
  let low := fun j =>
    if 4 * keys.card * (over j).card < tr.card then over j else ∅
  have b (j) : 4 * keys.card * (low j).card ≤ tr.card := by
    unfold low
    split
    · exact Nat.le_of_lt ‹_›
    · simp
  apply Nat.le_of_mul_le_mul_left _ pos
  calc
    _ = (4 * keys.card) * (keys.biUnion low).card := by
      change keys.card * (4 * (keys.biUnion low).card) = _
      ring
    _ ≤ (4 * keys.card) * ∑ j ∈ keys, (low j).card :=
      Nat.mul_le_mul_left _ card_biUnion_le
    _ = ∑ j ∈ keys, (4 * keys.card) * (low j).card := mul_sum _ _ _
    _ ≤ ∑ _j ∈ keys, tr.card := sum_le_sum fun j _ => b j
    _ = _ := by simp

theorem good_degree (tr : Finset T) (keys : Finset J) (over : J → Finset T)
    (t : T) (ok : t ∉ discarded tr keys over) (j : J)
    (key : j ∈ keys) (incident : t ∈ over j) :
    tr.card ≤ 4 * keys.card * (over j).card := by
  by_contra! h
  apply ok
  exact mem_biUnion.mpr ⟨j, key, by simpa only [if_pos h] using incident⟩

/-- A trace is determined by its containing row patterns, on a fixed
    list after restricting by the common marked patterns. -/
theorem patterns [DecidableEq J] [DecidableEq V]
    (tr : Finset (Finset V)) (rows : Finset J) (zero : J → Finset V)
    (separate : ∀ X ∈ tr, ∀ Y ∈ tr, X ≠ Y →
      ∃ j ∈ rows, ¬ (X ⊆ zero j ↔ Y ⊆ zero j)) :
    tr.card ≤ 2 ^ rows.card := by
  let code := fun X : Finset V => rows.filter (fun j => X ⊆ zero j)
  have inj : Set.InjOn code ↑tr := by
    intro X hx Y hy e
    by_contra ne
    obtain ⟨j, hj, diff⟩ := separate X hx Y hy ne
    apply diff
    have h : j ∈ code X ↔ j ∈ code Y := by rw [e]
    simpa [code, hj] using h
  rw [← card_powerset, ← card_image_of_injOn inj]
  apply card_le_card
  intro s hs
  obtain ⟨X, _, rfl⟩ := mem_image.mp hs
  exact mem_powerset.mpr (filter_subset _ _)

end OneVertex

#print axioms OneVertex.common
#print axioms OneVertex.discard_bound
#print axioms OneVertex.good_degree
#print axioms OneVertex.patterns
