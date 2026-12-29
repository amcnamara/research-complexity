import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring

namespace AddressHit
open Finset

variable {I V : Type} [DecidableEq I] [DecidableEq V]

-- If the later field still has the stage maximum after removing an
-- earlier field, they cannot share any previously unassigned digit.
omit [DecidableEq V] in
theorem tied (a b : Finset I) (t : ℕ) (start : b.card ≤ t)
    (later : t ≤ (b \ a).card) : Disjoint b a := by
  have h := card_sdiff_add_card_inter b a
  rw [disjoint_iff_inter_eq_empty, ← card_eq_zero]
  omega

omit [DecidableEq I] in
theorem step (U : Finset V) (ne : U.Nonempty) (rows : Finset I)
    (f : I → Finset V) (d : ℕ) (ok : ∀ i ∈ rows, f i ⊆ U ∧ d ≤ (f i).card) :
    ∃ v ∈ U, rows.card * d ≤ U.card * (rows.filter fun i => v ∈ f i).card := by
  let c := fun v => (rows.filter fun i => v ∈ f i).card
  have mass : rows.card * d ≤ ∑ v ∈ U, c v := by
    calc
      _ = ∑ _i ∈ rows, d := by simp
      _ ≤ ∑ i ∈ rows, ∑ v ∈ U, if v ∈ f i then 1 else 0 := by
        apply sum_le_sum
        intro i hi
        rw [sum_boole, filter_mem_eq_inter, inter_eq_right.mpr (ok i hi).1]
        exact (ok i hi).2
      _ = ∑ v ∈ U, c v := by rw [sum_comm]; simp [c]
  apply exists_le_of_sum_le (f := fun _ => rows.card * d) (g := fun v => U.card * c v) ne
  simpa [← mul_sum] using Nat.mul_le_mul_left U.card mass

-- Perform k choices, retaining a possibly nonempty set of exceptions.
theorem greedy (U : Finset V) (ne : U.Nonempty) (rows : Finset I)
    (f : I → Finset V) (d : ℕ) (ok : ∀ i ∈ rows, f i ⊆ U ∧ d ≤ (f i).card)
    (k : ℕ) :
    ∃ H E, H ⊆ U ∧ H.card ≤ k ∧ E ⊆ rows ∧
      (∀ i ∈ rows, i ∉ E → ∃ v ∈ H, v ∈ f i) ∧
      E.card * (U.card + k*d) ≤ rows.card * U.card := by
  induction k with
  | zero =>
    exact ⟨∅, rows, empty_subset _, by simp, Subset.rfl, by simp, by simp⟩
  | succ k ih =>
    obtain ⟨H,E,hH,hk,hE,hit,cost⟩ := ih
    obtain ⟨v,hv,big⟩ := step U ne E f d (fun i hi => ok i (hE hi))
    let A := E.filter fun i => v ∈ f i
    let R := E \ A
    have sub : R ⊆ E := sdiff_subset
    have partition : R.card + A.card = E.card :=
      card_sdiff_add_card_eq_card (filter_subset _ _)
    refine ⟨insert v H, R, insert_subset hv hH, ?_, sub.trans hE, ?_, ?_⟩
    · exact (card_insert_le _ _).trans (Nat.succ_le_succ hk)
    · intro i hi out
      by_cases e : i ∈ E
      · have a : i ∈ A := by
          by_contra bad
          exact out (mem_sdiff.mpr ⟨e, bad⟩)
        exact ⟨v, mem_insert_self _ _, (mem_filter.mp a).2⟩
      · obtain ⟨u, hu, h⟩ := hit i hi e
        exact ⟨u, mem_insert_of_mem hu, h⟩
    · have small := card_le_card sub
      calc
        _ = R.card * U.card + R.card * (k*d) + R.card * d := by ring
        _ ≤ R.card * U.card + E.card * (k*d) + U.card * A.card := by
          exact Nat.add_le_add (Nat.add_le_add_left (Nat.mul_le_mul_right _ small) _)
            ((Nat.mul_le_mul_right _ small).trans big)
        _ = (R.card + A.card) * U.card + E.card * (k*d) := by ring
        _ = E.card * (U.card + k*d) := by rw [partition, Nat.mul_add]
        _ ≤ _ := cost

#print axioms tied
#print axioms step
#print axioms greedy
end AddressHit
