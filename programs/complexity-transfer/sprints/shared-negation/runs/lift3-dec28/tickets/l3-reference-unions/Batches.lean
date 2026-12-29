import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace ChannelCount
open Finset Classical

variable {I J : Type}

/-- Only the exceptional bits can distinguish members of a channel. -/
theorem oneClass (s : Finset (I → Bool)) (free : Finset I)
    (same : ∀ x ∈ s, ∀ y ∈ s, ∀ i ∉ free, x i = y i) :
    s.card ≤ 2 ^ free.card := by
  let f : (I → Bool) → (↥free → Bool) := fun x i => x i
  have h : s.card ≤ (univ : Finset (↥free → Bool)).card := by
    apply card_le_card_of_injOn f (fun _ _ => mem_univ _)
    intro x hx y hy eq
    funext i
    by_cases hi : i ∈ free
    · exact congrFun eq ⟨i, hi⟩
    · exact same x hx y hy i hi
  simpa [Fintype.card_fun] using h

/-- Without a transcript drop the exceptional-set hypothesis would
cover the entire cube by too few channels. -/
theorem drop [Fintype I] [Fintype J] (p : ℕ) (score : (I → Bool) → ℕ) (mono : ∀ x, score x ≤ p)
    (channel : (I → Bool) → J) (free : J → Finset I)
    (same : ∀ j x y, channel x = j → channel y = j →
      score x = p → score y = p → ∀ i ∉ free j, x i = y i)
    (d : ℕ) (width : ∀ j, (free j).card ≤ d)
    (budget : Fintype.card J * 2^d < 2 ^ Fintype.card I) :
    ∃ x, score x < p := by
  by_contra fail
  have ties : ∀ x, score x = p := fun x =>
    le_antisymm (mono x) (le_of_not_gt (fun lt => fail ⟨x, lt⟩))
  let s := fun j => (univ : Finset (I → Bool)).filter fun x => channel x = j
  have size (j : J) : (s j).card ≤ 2^d := by
    refine (oneClass (s j) (free j) ?_).trans (Nat.pow_le_pow_right (by decide) (width j))
    intro x hx y hy
    exact same j x y (mem_filter.mp hx).2 (mem_filter.mp hy).2 (ties x) (ties y)
  have cover : (univ : Finset (I → Bool)) ⊆ univ.biUnion s := by
    intro x _
    exact mem_biUnion.mpr ⟨channel x, mem_univ _, mem_filter.mpr ⟨mem_univ _, rfl⟩⟩
  have h := (card_le_card cover).trans ((card_biUnion_le).trans
      (sum_le_sum (fun j _ => size j)))
  apply Nat.not_le.mpr budget
  simpa [Fintype.card_fun] using h

theorem chain {b k : ℕ} (p : ℕ → ℕ) (upper : p 0 < 2^k)
    (drops : ∀ i < b, p (i+1) < p i) : 1+b ≤ 2^k := by
  have h : ∀ i ≤ b, p i + i ≤ p 0 := by
    intro i
    induction i with
    | zero => simp
    | succ i ih =>
      intro hi
      have := ih (by omega)
      have := drops i hi
      omega
  have := h b le_rfl
  omega

#print axioms oneClass
#print axioms drop
#print axioms chain
end ChannelCount
