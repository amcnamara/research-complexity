import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! The largest present level, without a nesting or disjointness assumption.
The only vote needed at level zero is that of an actual supplied face. -/
namespace GridAudit
open Finset

def level (b : Bool) : ℕ → Bool
  | 0 => b
  | a+1 => !(level b a)

variable {α ι : Type} [DecidableEq α]

def Hit (I : Finset ι) (block : ι → Finset α) (shade : ι → Bool)
    (q : ℕ) (b : Bool) (a : ℕ) : Prop :=
  a = 0 ∨ ∃ i ∈ I, shade i = level b a ∧ q ^ a ≤ (block i).card

/-- F is the set of full faces. G is the subset voting for the right answer.
Balance is imposed on the complement of the union, once per physical face. -/
theorem lastHit (F G : Finset α) (vote : α → Bool) (win : Bool)
    (classify : ∀ x, x ∈ G ↔ x ∈ F ∧ vote x = win)
    (x₀ : α) (supplied : x₀ ∈ F)
    (I : Finset ι) (block : ι → Finset α) (shade : ι → Bool)
    (valid : ∀ i ∈ I, ∀ x ∈ block i, x ∈ F ∧ vote x = shade i)
    (balance : (G \ I.biUnion block).card = ((F \ G) \ I.biUnion block).card)
    (M q k a : ℕ) (mpos : 0 < M) (qpos : 2 ≤ q) (budget : I.card ≤ M)
    (rate : 2 * (M*q) * (F \ G).card ≤ F.card)
    (ceiling : F.card < q^(k+1))
    (within : a ≤ k) (present : Hit I block shade q (vote x₀) a)
    (last : ∀ l ≤ k, Hit I block shade q (vote x₀) l → l ≤ a) :
    level (vote x₀) a = win := by
  by_contra wrong
  have lower : q^a ≤ (F \ G).card := by
    rcases present with rfl | ⟨i, hi, colour, many⟩
    · rw [pow_zero]
      exact card_pos.mpr ⟨x₀, mem_sdiff.mpr
        ⟨supplied, fun h => wrong ((classify x₀).mp h).2⟩⟩
    · apply many.trans
      apply card_le_card
      intro x hx
      obtain ⟨mem, v⟩ := valid i hi x hx
      exact mem_sdiff.mpr ⟨mem, fun good =>
        wrong (colour.symm.trans (v.symm.trans ((classify x).mp good).2))⟩
  have next : ¬ Hit I block shade q (vote x₀) (a+1) := by
    intro h
    by_cases lt : a < k
    · exact (Nat.not_succ_le_self a) (last _ lt h)
    · have eq : a = k := by omega
      subst k
      rcases h with no | ⟨i, hi, _, many⟩
      · omega
      · have sub : block i ⊆ F := fun x hx => (valid i hi x hx).1
        exact (Nat.not_le_of_lt ceiling) (many.trans (card_le_card sub))
  have colourNext : win = level (vote x₀) (a+1) := Bool.eq_not_of_ne (Ne.symm wrong)
  let C := fun i => block i ∩ G
  have less (i) (hi : i ∈ I) : (C i).card ≤ q^(a+1)-1 := by
    by_cases empty : (C i).card = 0
    · omega
    obtain ⟨x, hx⟩ := card_pos.mp (Nat.pos_of_ne_zero empty)
    obtain ⟨hb, hg⟩ := mem_inter.mp hx
    have col := (valid i hi x hb).2.symm.trans ((classify x).mp hg).2
    have tiny : (block i).card < q^(a+1) := by
      by_contra big
      exact next (.inr ⟨i, hi, col.trans colourNext, Nat.le_of_not_gt big⟩)
    have sub : C i ⊆ block i := inter_subset_left
    have := card_le_card sub
    omega
  have cover : G ⊆ (G \ I.biUnion block) ∪ I.biUnion C := by
    intro x hx
    by_cases mem : x ∈ I.biUnion block
    · obtain ⟨i, hi, hb⟩ := mem_biUnion.mp mem
      exact mem_union_right _ (mem_biUnion.mpr ⟨i, hi, mem_inter.mpr ⟨hb, hx⟩⟩)
    · exact mem_union_left _ (mem_sdiff.mpr ⟨hx, mem⟩)
  have bound := (card_le_card cover).trans (card_union_le _ _)
  rw [balance] at bound
  have lost : ((F \ G) \ I.biUnion block).card ≤ (F \ G).card := card_le_card sdiff_subset
  have strict : (I.biUnion C).card < (M*q)*(F \ G).card := by
    calc
      _ ≤ I.card * (q^(a+1)-1) := card_biUnion_le_card_mul I C _ less
      _ ≤ M * (q^(a+1)-1) := Nat.mul_le_mul_right _ budget
      _ < M * q^(a+1) := Nat.mul_lt_mul_of_pos_left
        (Nat.sub_lt (Nat.pow_pos (by omega)) (by decide)) mpos
      _ = M*q*q^a := by rw [pow_succ', mul_assoc]
      _ ≤ _ := Nat.mul_le_mul_left _ lower
  have half := Nat.mul_le_mul_right (F \ G).card
    (show 2 ≤ M*q from qpos.trans (Nat.le_mul_of_pos_left q mpos))
  have add := card_sdiff_add_card_eq_card (show G ⊆ F from fun x hx => ((classify x).mp hx).1)
  rw [mul_assoc] at rate
  omega

#print axioms lastHit
end GridAudit
