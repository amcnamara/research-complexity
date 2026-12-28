import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card

/- A labels configurations, F labels nonzero forms and V directions.
   A batch must detect every form of a configuration, possibly using
   different directions. The same batch can serve many configurations. -/
namespace DirectionCover
open Finset

variable {A F V : Type} (dirs : Finset V) (zero : F → V → Bool)

def mass (s : Finset A) (forms : A → Finset F) := ∑ a ∈ s, (forms a).card

def keep (zero : F → V → Bool) (forms : A → Finset F) (v : V) (a : A) :=
  (forms a).filter fun f => zero f v

variable (ne : dirs.Nonempty)
  (balanced : ∀ f, 2 * (dirs.filter fun v => zero f v).card ≤ dirs.card)
include ne balanced

theorem halve (s : Finset A) (forms : A → Finset F) :
    ∃ v ∈ dirs, 2 * mass s (keep zero forms v) ≤ mass s forms := by
  apply exists_le_of_sum_le ne
  simp only [mass, keep, mul_sum]
  rw [sum_comm, sum_comm (s := dirs) (t := s) (f := fun _ a => (forms a).card)]
  apply sum_le_sum
  intro a _
  simp only [card_filter, mul_sum]
  rw [sum_comm]
  calc
    _ ≤ ∑ _f ∈ forms a, dirs.card := by
      apply sum_le_sum
      intro f _
      rw [← mul_sum, ← card_filter]
      exact balanced f
    _ = _ := by simp [mul_comm]

theorem prune (s : Finset A) (forms : A → Finset F) (n : ℕ) :
    ∃ (vs : List V) (left : A → Finset F),
      vs.length = n ∧ (∀ v ∈ vs, v ∈ dirs) ∧
      (∀ a f, f ∈ left a ↔ f ∈ forms a ∧ ∀ v ∈ vs, zero f v = true) ∧
      2^n * mass s left ≤ mass s forms := by
  induction n generalizing forms with
  | zero => exact ⟨[], forms, by simp⟩
  | succ n ih =>
    obtain ⟨v,hv,h⟩ := halve dirs zero ne balanced s forms
    obtain ⟨vs,left,len,hvs,desc,lim⟩ := ih (keep zero forms v)
    refine ⟨v :: vs, left, by simp [len], ?_, ?_, ?_⟩
    · simpa [hv] using hvs
    · intro a f
      simp [desc, keep, and_assoc]
    · rw [pow_succ', mul_assoc]
      exact (Nat.mul_le_mul_left 2 lim).trans h

theorem cover (s : Finset A) (forms : A → Finset F) (d r : ℕ)
    (small : ∀ a ∈ s, (forms a).card ≤ 2^d) (few : s.card < 2^r) :
    ∃ batches : List (List V), batches.length = r ∧
      (∀ vs ∈ batches, vs.length = d+1 ∧ ∀ v ∈ vs, v ∈ dirs) ∧
      ∀ a ∈ s, ∃ vs ∈ batches, ∀ f ∈ forms a, ∃ v ∈ vs, zero f v = false := by
  induction r generalizing s with
  | zero =>
    have hs : s = ∅ := card_eq_zero.mp (by simpa using few)
    exact ⟨[], by simp [hs]⟩
  | succ r ih =>
    obtain ⟨vs,left,len,hvs,desc,lim⟩ := prune dirs zero ne balanced s forms (d+1)
    let rest := s.filter fun a => 0 < (left a).card
    have survivors : rest.card ≤ mass s left := by
      unfold rest mass
      rw [card_filter]
      apply sum_le_sum
      intro a _
      split <;> omega
    have initial : mass s forms ≤ 2^d * s.card := by
      exact (sum_le_sum small).trans (by simp [mul_comm])
    have hr : rest.card < 2^r := by
      rw [pow_succ, mul_assoc] at lim
      have h := Nat.le_of_mul_le_mul_left (lim.trans initial) (Nat.pow_pos (by decide))
      rw [pow_succ] at few
      omega
    obtain ⟨more,lm,valid,hits⟩ := ih rest
      (fun a ha => small a (mem_filter.mp ha).1) hr
    refine ⟨vs :: more, by simp [lm], ?_, ?_⟩
    · simp only [List.forall_mem_cons]
      exact ⟨⟨len,hvs⟩,valid⟩
    · intro a ha
      by_cases rem : a ∈ rest
      · obtain ⟨batch,hb,ok⟩ := hits a rem
        exact ⟨batch, List.mem_cons_of_mem _ hb, ok⟩
      · refine ⟨vs, by simp, ?_⟩
        intro f hf
        by_contra missing
        apply rem
        refine mem_filter.mpr ⟨ha, card_pos.mpr ⟨f,(desc a f).mpr ⟨hf,?_⟩⟩⟩
        intro v hv
        exact Bool.eq_true_of_not_eq_false (fun h => missing ⟨v,hv,h⟩)

#print axioms cover
end DirectionCover
