import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! The price certificate, layer alternatives and one-cut obstruction of two.md and one.md. -/
namespace WidthSwitch
open Finset

abbrev Label (q : ℕ) := Fin q × Bool

/-- The cross-entry rules plus the diagonal imply a price for any rank-one sum. -/
theorem price {q : ℕ} {J : Type} [Fintype J]
    (M : Label q → Label q → ℝ) (A : Label q → J → ℝ) (B : J → Label q → ℝ)
    (ha : ∀ i j, 0 ≤ A i j) (hb : ∀ j i, 0 ≤ B j i)
    (hM : ∀ i k, M i k = ∑ j, A i j * B j k)
    (diag : ∀ i, 0 < M i i)
    (later : ∀ i k : Label q, i.1 < k.1 → i.2 = k.2 → M k i = 0)
    (earlier : ∀ i k : Label q, i.1 < k.1 → i.2 ≠ k.2 → M i k = 0)
    (same : ∀ i : Fin q, M (i,true) (i,false) = 0) :
    2*q ≤ Fintype.card J := by
  classical
  have bad (i k : Label q) (ne : i ≠ k) : M i k = 0 ∨ M k i = 0 := by
    rcases lt_trichotomy i.1 k.1 with lt | eq | gt
    · by_cases h : i.2 = k.2
      · exact Or.inr (later i k lt h)
      · exact Or.inl (earlier i k lt h)
    · rcases i with ⟨a, b⟩
      rcases k with ⟨c, d⟩
      change a = c at eq
      subst c
      cases b <;> cases d
      · exact (ne rfl).elim
      · exact Or.inr (same a)
      · exact Or.inl (same a)
      · exact (ne rfl).elim
    · by_cases h : k.2 = i.2
      · exact Or.inl (later k i gt h)
      · exact Or.inr (earlier k i gt h)
  have pos (i : Label q) : ∃ j, 0 < A i j ∧ 0 < B j i := by
    by_contra! h
    have vanish : M i i = 0 := by
      rw [hM]
      refine sum_eq_zero fun j _ => ?_
      rcases (ha i j).eq_or_lt with e | p
      · rw [← e, zero_mul]
      · rw [le_antisymm (h j p) (hb j i), mul_zero]
    exact (diag i).ne vanish.symm
  choose f hf using pos
  have entry (i k : Label q) (he : f i = f k) : 0 < M i k := by
    rw [hM]
    have bound := single_le_sum (f := fun j => A i j * B j k)
      (fun j _ => mul_nonneg (ha i j) (hb j k)) (mem_univ (f i))
    exact lt_of_lt_of_le (mul_pos (hf i).1 (he.symm ▸ (hf k).2)) bound
  have inj : Function.Injective f := by
    intro i k he
    apply Classical.byContradiction
    intro hn
    rcases bad i k hn with e | e
    · exact (entry i k he).ne e.symm
    · exact (entry k i he.symm).ne e.symm
  simpa [Label, Nat.mul_comm] using Fintype.card_le_of_injective f inj

/-- The chosen endpoint table is feasible on each specified half of the facet. -/
theorem halves (p r : ℝ) (hp : 0 ≤ p) (pSmall : p ≤ 1/2)
    (hr : 0 ≤ r) (rMax : r ≤ 1) :
    ∃ t : ℝ, (t = 0 ∨ t = p) ∧ 0 ≤ t ∧ 0 ≤ p-t ∧ 0 ≤ r-t ∧ 0 ≤ 1-p-r+t := by
  rcases le_total r (1/2) with h | h
  · exact ⟨0, Or.inl rfl, le_rfl, by linarith, by linarith, by linarith⟩
  · exact ⟨p, Or.inr rfl, hp, by linarith, by linarith, by linarith⟩

/-- A last table valid for both extreme values of r cannot be selected affinely.
The same affine coefficient b would have to be the difference at both p values. -/
theorem no_affine_choice (a b c : ℝ)
    (atZero : ∀ p : ℝ, 0 ≤ p → p ≤ 1/2 → a*p+c = 0)
    (atOne : ∀ p : ℝ, 0 ≤ p → p ≤ 1/2 → a*p+b+c = p) :
    False := by
  have h : (0:ℝ) ≤ 1/2 := by norm_num
  linarith [atZero 0 le_rfl h, atOne 0 le_rfl h,
    atZero (1/2) h le_rfl, atOne (1/2) h le_rfl]

#print axioms price
#print axioms halves
#print axioms no_affine_choice
end WidthSwitch
