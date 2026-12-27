import Offsets

/-! Budget all possible endpoints before selecting witnesses. A gate
knows its logical rank and, once the table has been fixed, its distance
to the next address query if there is one. -/

namespace Slack
open Finset

def viable (n δ : ℕ) :=
  (levels n).filter (fun e => 2^e ≤ 16*δ ∧ δ ≤ 4*2^e)

theorem few (n δ : ℕ) : (viable n δ).card ≤ 7 := by
  let E := viable n δ
  by_cases h : E.Nonempty
  · let m := E.min' h
    have hm := (mem_filter.mp (E.min'_mem h)).2.2
    have sub : E ⊆ Icc m (m+6) := by
      intro e he
      have hi := (mem_filter.mp he).2.1
      have : 2^e ≤ 2^(m+6) := by
        change δ ≤ 4*2^m at hm
        rw [pow_add]
        norm_num
        omega
      exact mem_Icc.mpr ⟨E.min'_le e he, (Nat.pow_le_pow_iff_right (by decide)).mp this⟩
    exact (card_le_card sub).trans (by rw [Nat.card_Icc]; omega)
  change E.card ≤ _
  simp [not_nonempty_iff_eq_empty.mp h]

variable {V : Type}

def uses (n : ℕ) (r δ : V → ℕ) (v : V) :=
  insert (r v) ((viable n (δ v)).image (fun e => r v + 5*2^e))

lemma uses_bound (n : ℕ) (r δ : V → ℕ) (v : V) : (uses n r δ v).card ≤ 8 :=
  (card_insert_le _ _).trans (Nat.add_le_add_right (card_image_le.trans (few n (δ v))) 1)

variable [Fintype V] [DecidableEq V]

def endpoints (n : ℕ) (r δ : V → ℕ) (root stop : V) (t : ℕ) :=
  insert root (insert stop (univ.filter fun v => t ∈ uses n r δ v))

theorem budget (n T : ℕ) (r δ : V → ℕ) (root stop : V)
    (len : T+1 ≤ 3 * Fintype.card V) :
    ∑ t ∈ range (T+1), (endpoints n r δ root stop t).card ≤ 14 * Fintype.card V := by
  let U := fun t => univ.filter (fun v => t ∈ uses n r δ v)
  have h : ∑ t ∈ range (T+1), (U t).card ≤ Fintype.card V * 8 := by
    simp only [U, card_filter]
    rw [sum_comm]
    calc
      _ ≤ ∑ _v : V, 8 := by
        refine sum_le_sum fun v _ => ?_
        rw [← card_filter]
        exact (card_le_card (show ((range (T+1)).filter
          fun t => t ∈ uses n r δ v) ⊆ uses n r δ v from
          fun _ ht => (mem_filter.mp ht).2)).trans (uses_bound _ _ _ _)
      _ = _ := by simp
  have pay : ∀ t, (endpoints n r δ root stop t).card ≤ (U t).card + 2 := fun t =>
    (card_insert_le root (insert stop (U t))).trans
      (Nat.add_le_add_right (card_insert_le stop (U t)) 1)
  refine (sum_le_sum fun t _ => pay t).trans ?_
  rw [sum_add_distrib, sum_const, nsmul_eq_mul, Nat.cast_id, card_range]
  omega

#print axioms budget
end Slack
