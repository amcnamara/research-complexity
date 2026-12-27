import Gaps

/-! Adapt sb-layer-slack/Endpoints.lean at
8c61a8bf3b4c2cc637095175e7dee7a7086d6813 to union ranks.
Scale losses depend on the allowed frequency of intervening addresses. -/

namespace PartialRead
open Finset

def viable (n k c δ : ℕ) :=
  (levels n k).filter (fun e => 2^e ≤ 2^(6+c)*δ ∧ δ ≤ 4*2^e)

theorem few (n k c δ : ℕ) : (viable n k c δ).card ≤ 9+c := by
  let E := viable n k c δ
  by_cases h : E.Nonempty
  · let m := E.min' h
    have hm := (mem_filter.mp (E.min'_mem h)).2.2
    have sub : E ⊆ Icc m (m+(8+c)) := by
      intro e he
      have hi := (mem_filter.mp he).2.1
      have : 2^e ≤ 2^(m+(8+c)) := by
        change δ ≤ 4*2^m at hm
        refine hi.trans ((Nat.mul_le_mul_left _ hm).trans (le_of_eq ?_))
        rw [pow_add, pow_add, pow_add]
        ring
      exact mem_Icc.mpr ⟨E.min'_le e he, (Nat.pow_le_pow_iff_right (by decide)).mp this⟩
    exact (card_le_card sub).trans (by rw [Nat.card_Icc]; omega)
  change E.card ≤ _
  simp [not_nonempty_iff_eq_empty.mp h]

variable {V : Type}

def uses (n k c : ℕ) (r δ : V → ℕ) (v : V) :=
  insert (r v) ((viable n k c (δ v)).image (fun e => r v + 5*2^e))

lemma uses_bound (n k c : ℕ) (r δ : V → ℕ) (v : V) : (uses n k c r δ v).card ≤ 9+c+1 :=
  (card_insert_le _ _).trans (Nat.add_le_add_right (card_image_le.trans (few n k c (δ v))) 1)

variable [Fintype V] [DecidableEq V]

def endpoints (n k c : ℕ) (r δ : V → ℕ) (root stop : V) (t : ℕ) :=
  insert root (insert stop (univ.filter fun v => t ∈ uses n k c r δ v))

theorem budget (n k c T : ℕ) (r δ : V → ℕ) (root stop : V)
    (len : T+1 ≤ 6 * Fintype.card V) :
    ∑ t ∈ range (T+1), (endpoints n k c r δ root stop t).card ≤ (22+c) * Fintype.card V := by
  let U := fun t => univ.filter (fun v => t ∈ uses n k c r δ v)
  have h : ∑ t ∈ range (T+1), (U t).card ≤ Fintype.card V * (9+c+1) := by
    simp only [U, card_filter]
    rw [sum_comm]
    calc
      _ ≤ ∑ _v : V, (9+c+1) := by
        refine sum_le_sum fun v _ => ?_
        rw [← card_filter]
        exact (card_le_card (show ((range (T+1)).filter
          fun t => t ∈ uses n k c r δ v) ⊆ uses n k c r δ v from
          fun _ ht => (mem_filter.mp ht).2)).trans (uses_bound _ _ _ _ _ _)
      _ = _ := by simp
  have pay : ∀ t, (endpoints n k c r δ root stop t).card ≤ (U t).card + 2 := fun t =>
    (card_insert_le root (insert stop (U t))).trans
      (Nat.add_le_add_right (card_insert_le stop (U t)) 1)
  refine (sum_le_sum fun t _ => pay t).trans ?_
  rw [sum_add_distrib, sum_const, nsmul_eq_mul, Nat.cast_id, card_range]
  linarith

#print axioms budget
end PartialRead
