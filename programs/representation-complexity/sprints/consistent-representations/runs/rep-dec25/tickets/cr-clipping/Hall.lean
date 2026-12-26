import Mathlib.Combinatorics.Hall.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! A grid meeting each row, column and permutation has at least 2m−1 entries.
The entries may be multiplicities. Application to threshold errors in triples.md. -/
namespace GridErrors
open Finset

variable {α : Type*} [Fintype α] [DecidableEq α]

private theorem rows (e : α → α → ℕ) (r s : Finset α)
    (h : ∀ i, 1 ≤ ∑ j, e i j)
    (fill : ∀ i ∈ r, ∀ j ∈ s, 1 ≤ e i j) :
    r.card * s.card + (Fintype.card α - r.card) ≤ ∑ i, ∑ j, e i j := by
  have h₁ : ∑ _i ∈ r, s.card ≤ ∑ i ∈ r, ∑ j, e i j := by
    refine sum_le_sum fun i hi => ?_
    calc
      s.card = ∑ _j ∈ s, (1 : ℕ) := by simp
      _ ≤ ∑ j ∈ s, e i j := sum_le_sum (fill i hi)
      _ ≤ ∑ j, e i j := sum_le_sum_of_subset (subset_univ _)
  have h₂ : ∑ _i ∈ rᶜ, (1 : ℕ) ≤ ∑ i ∈ rᶜ, ∑ j, e i j :=
    sum_le_sum (fun i _ => h i)
  have H := add_le_add h₁ h₂
  rw [sum_add_sum_compl] at H
  simpa [card_compl] using H

private theorem side (a b n c : ℕ) (h : n < a + b)
    (ha : a ≤ n) (hb : b ≤ n) (hab : a ≤ b)
    (h₁ : a*b + (n-a) ≤ c) : 2*n ≤ c+1 := by
  have h' : a + (n-a) = n := Nat.add_sub_of_le ha
  by_cases hsmall : a ≤ 1
  · have he : a = 1 := by omega
    subst a
    simp at h₁
    omega
  have ha' : 0 ≤ (a : ℤ) - 1 := by omega
  have hb' : 0 ≤ (b : ℤ) - 2 := by omega
  have hp := mul_nonneg ha' hb'
  zify at h h₁ h'
  nlinarith

private theorem charge (a b n c : ℕ) (h : n < a + b)
    (ha : a ≤ n) (hb : b ≤ n)
    (h₁ : a*b + (n-a) ≤ c) (h₂ : b*a + (n-b) ≤ c) :
    2*n ≤ c+1 := by
  rcases le_total a b with hab | hab
  · exact side a b n c h ha hb hab h₁
  · exact side b a n c (by omega) hb ha hab h₂

theorem grid (e : α → α → ℕ)
    (hr : ∀ i, 1 ≤ ∑ j, e i j) (hc : ∀ j, 1 ≤ ∑ i, e i j)
    (hp : ∀ f : α → α, Function.Injective f → ∃ i, 1 ≤ e i (f i)) :
    2 * Fintype.card α ≤ (∑ i, ∑ j, e i j) + 1 := by
  have no : ¬∃ f : α → α, Function.Injective f ∧ ∀ i, e i (f i) = 0 := by
    rintro ⟨f, hf, h⟩
    obtain ⟨i, hi⟩ := hp f hf
    simp [h] at hi
  rw [← Fintype.all_card_le_filter_rel_iff_exists_injective (fun i j => e i j = 0)] at no
  push_neg at no
  obtain ⟨r, hr'⟩ := no
  let s := ({j | ∃ i ∈ r, e i j = 0} : Finset α)ᶜ
  have hs : Fintype.card α < r.card + s.card := by
    unfold s
    rw [card_compl]
    omega
  have fill : ∀ i ∈ r, ∀ j ∈ s, 1 ≤ e i j := by
    intro i hi j hj
    apply Nat.pos_of_ne_zero
    exact fun h => (mem_compl.mp hj) (mem_filter.mpr ⟨mem_univ _, i, hi, h⟩)
  apply charge _ _ _ _ hs (card_le_univ _) (card_le_univ _) (rows e r s hr fill)
  rw [sum_comm]
  exact rows (fun j i => e i j) s r hc (fun j hj i hi => fill i hi j hj)

#print axioms grid
end GridErrors
