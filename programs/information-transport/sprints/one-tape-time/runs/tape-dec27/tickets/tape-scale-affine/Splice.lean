import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Basic

/-!
One named query on one color of packets. W is the type of full words, I
indexes the selected positions and P includes the fixed pre-cut owner.
Edges are successive selected positions in physical order. The lemma
allows any edge set. No assumption on a test for the hybrid is used.
-/

namespace AffineSplice

open Finset

variable {I P W : Type*} [DecidableEq P] [DecidableEq W]

def jumps {Z : Type*} [DecidableEq Z] (edges : Finset (I × I)) (f : I → Z) : ℕ :=
  #(edges.filter fun ij => f ij.1 ≠ f ij.2)

theorem jumps_comp (edges : Finset (I × I)) (owner : I → P) (pick : P → W) :
    jumps edges (pick ∘ owner) ≤ jumps edges owner := by
  exact card_le_card (monotone_filter_right _ fun _ h e => h (congrArg pick e))

variable [Fintype I] [DecidableEq I]

/-- Differences from the prediction are covered by the original errors,
the residual color slots and a small allowance on each exceptional owner. -/
theorem distance (owner : I → P) (color special : Finset P)
    (t x z : I → Bool) (k e d a : ℕ) (hk : #special ≤ k)
    (he : #{i | t i ≠ x i} ≤ e)
    (hd : #{i | owner i ∈ color ∧ owner i ∉ special} < d)
    (fixed : ∀ i, owner i ∉ color → x i = z i)
    (paid : ∀ p ∈ special, #{i | owner i = p ∧ x i ≠ z i} ≤ a) :
    #{i | t i ≠ z i} < e + d + k * a := by
  let errors := univ.filter fun i => t i ≠ x i
  let rest := univ.filter fun i => owner i ∈ color ∧ owner i ∉ special
  let extra := fun p => univ.filter fun i => owner i = p ∧ x i ≠ z i
  have cover : univ.filter (fun i => t i ≠ z i) ⊆ errors ∪ rest ∪ special.biUnion extra := by
    intro i hi
    have hne := (mem_filter.mp hi).2
    by_cases h : t i = x i
    · have hz : x i ≠ z i := fun h' => hne (h.trans h')
      have hc : owner i ∈ color := Classical.byContradiction fun hn => hz (fixed i hn)
      by_cases hs : owner i ∈ special
      · exact mem_union_right _ (mem_biUnion.mpr
          ⟨owner i, hs, mem_filter.mpr ⟨mem_univ i, rfl, hz⟩⟩)
      · exact mem_union_left _ (mem_union_right _ (mem_filter.mpr ⟨mem_univ i, hc, hs⟩))
    · exact mem_union_left _ (mem_union_left _ (mem_filter.mpr ⟨mem_univ i, h⟩))
  have hb := card_biUnion_le_card_mul special extra a paid
  exact (card_le_card cover).trans_lt ((card_union_le _ _).trans_lt
    (Nat.add_lt_add_of_lt_of_le ((card_union_le _ _).trans_lt
      (Nat.add_lt_add_of_le_of_lt he hd)) (hb.trans (Nat.mul_le_mul_right _ hk))))

/-- A hybrid with preserved flags cannot be positive if the prediction
avoids the pooled patterns. With few jumps every exceptional fragment
can be extended. With many jumps all sufficiently large ones are fixed. -/
theorem negative (B : Set W) (bit : W → I → Bool) (owner : I → P)
    (edges : Finset (I × I)) (color special : Finset P)
    (t x : I → Bool) (y : W) (k e d a s : ℕ)
    (hk : #special ≤ k) (he : #{i | t i ≠ x i} ≤ e)
    (hd : #{i | owner i ∈ color ∧ owner i ∉ special} < d)
    (fixed : ∀ i, owner i ∉ color → x i = bit y i)
    (flags : y ∈ B → ∀ p, ∃ w ∈ B, ∀ i, owner i = p → x i = bit w i)
    (regime : y ∈ B → jumps edges owner ≤ s ∨
      ∀ p ∈ special, #{i | owner i = p ∧ x i ≠ bit y i} ≤ a)
    (avoid : ∀ (pool : Finset W) (source : I → W), #pool ≤ k + 1 →
      (∀ w ∈ pool, w ∈ B) → (∀ i, source i ∈ pool) → jumps edges source ≤ s →
      e + d + k * a ≤ #{i | t i ≠ bit (source i) i}) :
    y ∉ B := by
  intro hy
  rcases regime hy with few | many
  · choose ext hb hm using flags hy
    let pick := fun p => if p ∈ special then ext p else y
    let z := fun i => bit (pick (owner i)) i
    have exactOn : ∀ i, owner i ∈ special → x i = z i := by
      intro i hi
      simp only [z, pick, if_pos hi]
      exact hm _ i rfl
    have frozen : ∀ i, owner i ∉ color → x i = z i := by
      intro i hi
      by_cases hs : owner i ∈ special
      · exact exactOn i hs
      · simpa only [z, pick, if_neg hs] using fixed i hi
    have small : ∀ p ∈ special, #{i | owner i = p ∧ x i ≠ z i} ≤ a := by
      intro p hp
      have empty : (univ.filter fun i => owner i = p ∧ x i ≠ z i) = ∅ := by
        ext i
        constructor
        · intro hi
          obtain ⟨_, heq, hne⟩ := mem_filter.mp hi
          exact (hne (exactOn i (heq.symm ▸ hp))).elim
        · simp
      simp [empty]
    apply (not_le_of_gt (distance owner color special t x z k e d a hk he hd frozen small))
    apply avoid (insert y (special.image ext)) (pick ∘ owner)
    · exact (card_insert_le _ _).trans (Nat.succ_le_succ (card_image_le.trans hk))
    · intro w hw
      rcases mem_insert.mp hw with rfl | hw
      · exact hy
      · obtain ⟨p, _, rfl⟩ := mem_image.mp hw
        exact hb p
    · intro i
      by_cases hs : owner i ∈ special
      · apply mem_insert_of_mem
        simp only [Function.comp_apply, pick, if_pos hs]
        exact mem_image_of_mem ext hs
      · simp [pick, hs]
    · exact (jumps_comp edges owner pick).trans few
  · apply (not_le_of_gt (distance owner color special t x (bit y) k e d a hk he hd fixed many))
    apply avoid {y} (fun _ => y)
    · simp
    · simpa using hy
    · simp
    · simp [jumps]

#print axioms jumps_comp
#print axioms distance
#print axioms negative

end AffineSplice
