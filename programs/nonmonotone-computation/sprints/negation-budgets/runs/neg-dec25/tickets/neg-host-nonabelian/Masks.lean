import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card

/-! Decoding large masks from a short list of excluded coordinates. -/

open Finset

namespace Masks

variable {A E : Type} [DecidableEq E] (W : A → Finset E)

/-- All unions reachable by adding at most k changed-edge sets to U. -/
def reach (J : Finset A) : ℕ → Finset E → Finset (Finset E)
  | 0, U => {U}
  | k+1, U => insert U (J.biUnion fun a => reach J k (U ∪ W a))

lemma skip (J : Finset A) (k : ℕ) (U : Finset E) : U ∈ reach W J k U := by
  cases k <;> simp [reach]

lemma reach_card (J : Finset A) (k : ℕ) (U : Finset E) :
    #(reach W J k U) ≤ (#J + 1)^k := by
  induction k generalizing U with
  | zero => simp [reach]
  | succ k ih =>
    rw [reach, pow_succ, Nat.mul_add, Nat.mul_one]
    apply le_trans (card_insert_le _ _)
    apply Nat.add_le_add
    · apply le_trans (card_biUnion_le ..)
      apply le_trans (sum_le_sum fun a _ => ih (U ∪ W a))
      rw [sum_const_nat (m := (#J + 1)^k) (fun _ _ => rfl), mul_comm]
    · exact Nat.one_le_pow _ _ (by omega)

def decode (J : Finset A) (b : ℕ) (U : Finset E) : Finset A :=
  J.filter fun a => b ≤ #(W a \ U)

variable [Fintype E]

lemma grow (U : Finset E) (a : A) : #(U ∪ W a) = #U + #(W a \ U) := by
  rw [← card_union_of_disjoint disjoint_sdiff_self_right]
  congr 1
  ext e
  simp

/-- Each active coordinate has b witnesses which avoid every inactive coordinate.
Other edges of W i can change any number of inactive coordinates. -/
theorem recover (J M : Finset A) (sub : M ⊆ J) (L : A → Finset E) (b : ℕ)
    (large : ∀ i ∈ M, b ≤ #(L i))
    (clean : ∀ i ∈ M, ∀ a ∈ J, a ∉ M → Disjoint (L i) (W a))
    (k : ℕ) (U : Finset E) (room : Fintype.card E < #U + (k+1) * b)
    (good : ∀ i ∈ M, L i ⊆ W i \ U) :
    ∃ V ∈ reach W J k U, decode W J b V = M := by
  induction k generalizing U
  all_goals
    by_cases done : ∀ a ∈ J, a ∉ M → #(W a \ U) < b
    · refine ⟨U, skip W J _ _, ?_⟩
      ext i
      simp only [decode, mem_filter]
      refine ⟨fun hi => ?_, fun h => ⟨sub h, (large i h).trans (card_le_card (good i h))⟩⟩
      by_contra h
      exact (not_lt_of_ge hi.2) (done i hi.1 h)
    push Not at done
    obtain ⟨a, ha, off, enough⟩ := done
    have grows := grow W U a
    have cap := card_le_univ (U ∪ W a)
    simp only [Nat.succ_mul, Nat.zero_mul] at room
    try omega
  rename_i k ih
  have keep (i) (hi : i ∈ M) : L i ⊆ W i \ (U ∪ W a) := by
    intro e he
    obtain ⟨h, hu⟩ := mem_sdiff.mp (good i hi he)
    exact mem_sdiff.mpr ⟨h, fun hmem => (mem_union.mp hmem).elim hu
      (Finset.disjoint_left.mp (clean i hi a ha off) he)⟩
  obtain ⟨V, hv, same⟩ := ih (U ∪ W a) (by rw [Nat.succ_mul]; omega) keep
  exact ⟨V, by rw [reach]; exact mem_insert_of_mem (mem_biUnion.mpr ⟨a, ha, hv⟩), same⟩

/-- Polynomially many masks on J, with exponent independent of the number of axes. -/
theorem mask_bound [DecidableEq A] (J : Finset A) (F : Finset (Finset A))
    (k b : ℕ) (room : Fintype.card E < (k + 1) * b)
    (witness : ∀ M ∈ F, M ⊆ J ∧ ∃ L : A → Finset E,
      (∀ i ∈ M, b ≤ #(L i)) ∧ (∀ i ∈ M, L i ⊆ W i) ∧
      (∀ i ∈ M, ∀ a ∈ J, a ∉ M → Disjoint (L i) (W a))) :
    #F ≤ (#J + 1)^k := by
  have sub : F ⊆ (reach W J k ∅).image (decode W J b) := by
    intro M hM
    obtain ⟨s, L, hL, inc, c⟩ := witness M hM
    exact mem_image.mpr (recover W J M s L b hL c k ∅ (by simpa using room)
      (fun i hi => by simpa using inc i hi))
  exact (card_le_card sub).trans (card_image_le.trans (reach_card W J k ∅))

#print axioms mask_bound

end Masks
