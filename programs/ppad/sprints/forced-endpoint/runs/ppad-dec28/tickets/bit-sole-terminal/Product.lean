import Mathlib.Data.Fintype.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/- Each completed row has one marked cell. On a partial table the
   distinguished reply applies unless a probed blank cell becomes marked. -/
namespace SoleProduct

open Finset
open scoped Classical
noncomputable section

variable {I A Label : Type} [Fintype A] {b d : ℕ}

structure Test (I A Label : Type) [Fintype A] (b d : ℕ) where
  tag : A → Label
  cap : ∀ t, (univ.filter fun a => tag a = t).card ≤ b
  good : (I → A) → I → Prop
  reply : (I → Option A) → I → Label
  seen : (I → Option A) → I → Finset (I × A)
  budget : ∀ z i, (seen z i).card ≤ d
  replay : ∀ z i x, (∀ j a, z j = some a → x j = a) → good x i →
    tag (x i) = reply z i ∨ ∃ p ∈ seen z i, z p.1 = none ∧ x p.1 = p.2

theorem bound (C : Test I A Label b d) (n : ℕ) (s : Finset I) (sn : s.card = n)
    (xs : Finset (I → A))
    (fixed : ∀ x ∈ xs, ∀ y ∈ xs, ∀ j, j ∉ s → x j = y j)
    (correct : ∀ x ∈ xs, ∀ i ∈ s, C.good x i) :
    xs.card ≤ (b+d)^n := by
  induction n generalizing s xs with
  | zero =>
    rw [pow_zero]
    apply card_le_one.mpr
    intro x hx y hy
    funext j
    exact fixed x hx y hy j (by simp [card_eq_zero.mp sn])
  | succ n ih =>
    obtain ⟨i, hi⟩ := card_pos.mp (show 0 < s.card by omega)
    rcases xs.eq_empty_or_nonempty with h | ⟨a, ha⟩
    · simp [h]
    let z : I → Option A := fun j => if j ∈ s then none else some (a j)
    let labels := univ.filter fun w => C.tag w = C.reply z i
    let cover := labels.image (fun w => (i,w)) ∪
      ((C.seen z i).filter fun p => p.1 ∈ s)
    have small : cover.card ≤ b+d :=
      (card_union_le _ _).trans (Nat.add_le_add
        (card_image_le.trans (C.cap _))
        ((card_filter_le _ _).trans (C.budget z i)))
    let part := fun p : I × A => xs.filter fun x => x p.1 = p.2
    have coverAll : xs ⊆ cover.biUnion part := by
      intro x hx
      have agrees : ∀ j u, z j = some u → x j = u := by
        intro j u eq
        by_cases hj : j ∈ s
        · simp [z,hj] at eq
        · have he : a j = u := by simpa [z,hj] using eq
          exact (fixed x hx a ha j hj).trans he
      rcases C.replay z i x agrees (correct x hx i hi) with ok | ⟨p, hp, blank, hit⟩
      · apply mem_biUnion.mpr
        refine ⟨(i,x i), mem_union_left _ ?_, mem_filter.mpr ⟨hx,rfl⟩⟩
        exact mem_image.mpr ⟨x i, mem_filter.mpr ⟨mem_univ _,ok⟩,rfl⟩
      · have ps : p.1 ∈ s := by simpa [z] using blank
        exact mem_biUnion.mpr ⟨p, mem_union_right _ (mem_filter.mpr ⟨hp,ps⟩),
          mem_filter.mpr ⟨hx,hit⟩⟩
    have price (p : I × A) (hp : p ∈ cover) : (part p).card ≤ (b+d)^n := by
      have ps : p.1 ∈ s := by
        rcases mem_union.mp hp with h | h
        · obtain ⟨u,_,rfl⟩ := mem_image.mp h
          exact hi
        · exact (mem_filter.mp h).2
      apply ih (s.erase p.1) (by rw [card_erase_of_mem ps, sn]; omega)
      · intro x hx y hy j hj
        obtain ⟨hx',ex⟩ := mem_filter.mp hx
        obtain ⟨hy',ey⟩ := mem_filter.mp hy
        by_cases e : j = p.1
        · subst j
          exact ex.trans ey.symm
        · exact fixed x hx' y hy' j (fun h => hj (mem_erase.mpr ⟨e,h⟩))
      · intro x hx j hj
        exact correct x (mem_filter.mp hx).1 j (mem_erase.mp hj).2
    calc
      xs.card ≤ (cover.biUnion part).card := card_le_card coverAll
      _ ≤ ∑ p ∈ cover, (part p).card := card_biUnion_le
      _ ≤ ∑ _p ∈ cover, (b+d)^n := sum_le_sum price
      _ = cover.card * (b+d)^n := by simp
      _ ≤ (b+d)^(n+1) := by rw [pow_succ']; exact Nat.mul_le_mul_right _ small

#print axioms bound
end
end SoleProduct
