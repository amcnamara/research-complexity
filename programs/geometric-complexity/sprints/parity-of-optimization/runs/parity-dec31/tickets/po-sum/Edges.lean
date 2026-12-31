import Mathlib.Algebra.Group.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Sum
import Mathlib.Data.Fintype.Card

namespace SharedEdges
open Finset

/-- A mark ranges over the chosen vertices whose derivations reach this wire.
    A cross lies on the exposed edge. Two edges out of a vertex meet only there. -/
theorem constantOrInjective {I G : Type} [AddCancelCommMonoid G]
    (a c : I → G) (edge : I → I → G → Prop)
    (cross : ∀ i j, i ≠ j → edge i j (a i + c j))
    (meet : ∀ i j k z, i ≠ j → i ≠ k → j ≠ k →
      edge i k z → edge j k z → z = a k + c k) :
    (∀ i j, a i = a j) ∨ Function.Injective a := by
  classical
  by_cases h : ∃ i j, i ≠ j ∧ a i = a j
  · obtain ⟨i,j,hij,same⟩ := h
    have const (k : I) : a i = a k := by
      by_cases hi : i = k
      · rw [hi]
      by_cases hj : j = k
      · rw [← hj, same]
      have other : edge j k (a i + c k) := by rw [same]; exact cross j k hj
      exact add_right_cancel (meet i j k _ hij hi hj (cross i k hi) other)
    exact Or.inl fun u v => (const u).symm.trans (const v)
  exact Or.inr fun i j e => by_contra fun ne => h ⟨i,j,ne,e⟩

/-- Nodes are the *physical* varying gates retained by the descent.
    Each non-root node needs some edge pointing to it. A destination
    may also be a terminal output label. Only a maximum can have two. -/
theorem budget {V I : Type} [Fintype V] [Fintype I]
    (root : V) (rank : V → ℕ) (cost : V → ℕ) (active : V → I → Prop)
    (dest : V → Finset (V ⊕ I))
    (pred : ∀ v, v ≠ root → ∃ u, Sum.inl v ∈ dest u)
    (start : ∀ i, active root i)
    (step : ∀ v i, active v i → Sum.inr i ∈ dest v ∨
      ∃ u, Sum.inl u ∈ dest v ∧ rank u < rank v ∧ active u i)
    (cap : ∀ v, (dest v).card ≤ 1 + cost v) :
    Fintype.card I ≤ 1 + ∑ v, cost v := by
  classical
  have terminal (i : I) : ∃ u, Sum.inr i ∈ dest u := by
    suffices h : ∀ n v, rank v = n → active v i → ∃ u, Sum.inr i ∈ dest u from
      h _ root rfl (start i)
    intro n
    induction n using Nat.strong_induction_on with
    | h n ih =>
      intro v hv ha
      rcases step v i ha with stop | ⟨u,_,lt,hu⟩
      · exact ⟨v,stop⟩
      · exact ih _ (lt.trans_eq hv) u rfl hu
  have cover : ((univ.erase root).disjSum (univ : Finset I)) ⊆ univ.biUnion dest := by
    rintro (v|i) h
    · have hn := (mem_erase.mp (inl_mem_disjSum.mp h)).1
      obtain ⟨u,hu⟩ := pred v hn
      exact mem_biUnion.mpr ⟨u,mem_univ _,hu⟩
    · obtain ⟨u,hu⟩ := terminal i
      exact mem_biUnion.mpr ⟨u,mem_univ _,hu⟩
  have hc := (card_le_card cover).trans (card_biUnion_le.trans
    (sum_le_sum (s := univ) fun v _ => cap v))
  rw [card_disjSum, card_erase_of_mem (mem_univ root), card_univ, card_univ,
    sum_add_distrib, sum_const, Nat.nsmul_eq_mul, mul_one, card_univ] at hc
  omega

#print axioms constantOrInjective
#print axioms budget
end SharedEdges
