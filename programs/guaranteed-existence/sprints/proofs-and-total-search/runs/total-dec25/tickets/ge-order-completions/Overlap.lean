import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace OrderingCompletions
open Finset

/-- The strict predecessors of the surviving candidates can go first.
They miss S and include every vertex required to precede the first
two parts in the three-part restriction. -/
theorem candidateCut {V : Type*} (P : V → V → Prop)
    (trans : ∀ a b c, P a b → P b c → P a c)
    (S K D : Finset V)
    (cand : ∀ x, x ∈ K ↔ x ∈ S ∧ ∀ a ∈ S, ¬P a x)
    (preds : ∀ x, x ∈ D ↔ ∃ a ∈ K, P x a) :
    Disjoint D S ∧
    (∀ x y, P x y → y ∈ D ∨ y ∈ K → x ∈ D) ∧
    (∀ x ∈ K, ∀ y ∈ K, ¬P x y) := by
  refine ⟨disjoint_left.mpr ?_, ?_, ?_⟩
  · intro x hd hs
    obtain ⟨z, hz, h⟩ := (preds x).mp hd
    exact ((cand z).mp hz).2 x hs h
  · intro x y h hy
    apply (preds x).mpr
    rcases hy with hdy | hky
    · obtain ⟨z, hz, hyz⟩ := (preds y).mp hdy
      exact ⟨z, hz, trans x y z h hyz⟩
    · exact ⟨y, hky, h⟩
  · intro x hx y hy
    exact ((cand y).mp hy).2 x ((cand x).mp hx).1

/-- Even when the required outside attackers J and the internal
candidate sample H overlap, both prices can be paid by their union. -/
theorem payOverlap {V : Type*} [DecidableEq V] (H J : Finset V)
    (u : ℕ) (p : ℝ) (hp : 0 ≤ p) (small : 2*p ≤ 1) :
    2^J.card * p^(u+(H ∪ J).card) ≤ p^u * (2*p)^H.card := by
  have hJ : J.card ≤ (H ∪ J).card := card_le_card subset_union_right
  have hH : H.card ≤ (H ∪ J).card := card_le_card subset_union_left
  rw [pow_add, mul_left_comm]
  apply mul_le_mul_of_nonneg_left _ (pow_nonneg hp _)
  calc
    _ ≤ (2:ℝ)^(H ∪ J).card * p^(H ∪ J).card :=
      mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) hJ) (pow_nonneg hp _)
    _ = (2*p)^(H ∪ J).card := (mul_pow _ _ _).symm
    _ ≤ _ := pow_le_pow_of_le_one (by linarith) small hH

/-- Bound a signed observable expanded in actual triangle columns.
This includes nonpositive terms and allows a price charged before merging. -/
theorem price {I : Type*} (s : Finset I) (weights responses : I → ℝ)
    (A δ value : ℝ) (hd : 0 ≤ δ)
    (exactValue : value = ∑ i ∈ s, weights i * responses i)
    (priceBound : ∑ i ∈ s, |weights i| ≤ A)
    (peak : ∀ i ∈ s, |responses i| ≤ δ) :
    |value| ≤ A * δ := by
  rw [exactValue]
  apply (abs_sum_le_sum_abs _ _).trans
  apply le_trans _ (mul_le_mul_of_nonneg_right priceBound hd)
  rw [sum_mul]
  apply sum_le_sum
  intro i hi
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (peak i hi) (abs_nonneg _)

#print axioms candidateCut
#print axioms payOverlap
#print axioms price
end OrderingCompletions
