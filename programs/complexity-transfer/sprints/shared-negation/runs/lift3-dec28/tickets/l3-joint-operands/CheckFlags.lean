import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Nat.Basic
import Mathlib.Algebra.Module.Pi

/-! The signed flag decoder. Incidence counts are at checks touched
by the union of the old and selected new positions. -/
namespace JointCheck
open Finset

/-- Each exposed position accounts for at least 32 incidences on
multiply touched checks. Only their aggregate contribution is used. -/
theorem collisions {I : Type*} (checks : Finset I) (hits : I → ℕ)
    (u r : ℕ) (touched : ∀ i ∈ checks, 0 < hits i)
    (total : ∑ i ∈ checks, hits i = 64*u)
    (expand : 60*u ≤ checks.card)
    (exposed : 32*r ≤ ∑ i ∈ checks, if 2 ≤ hits i then hits i else 0) :
    32*r ≤ 8*u := by
  have term : ∀ i ∈ checks, (if 2 ≤ hits i then hits i else 0) + 2 ≤ 2*hits i := by
    intro i hi
    have := touched i hi
    split_ifs <;> omega
  have bound := Finset.sum_le_sum term
  rw [Finset.sum_add_distrib, Finset.sum_const, smul_eq_mul,
    ← Finset.mul_sum, total] at bound
  omega

/-- The expansion need only cover sets of at most 2s positions. -/
theorem shrink {I : Type*} [DecidableEq I] (E B : Finset I) (s : ℕ)
    (small : E.card ≤ s) (none : E.card = 0 → B.card = 0)
    (bound : ∀ R ⊆ B, (E ∪ R).card ≤ 2*s → 32*R.card ≤ 8*(E ∪ R).card) :
    3*B.card ≤ E.card := by
  obtain ⟨R,sub,count⟩ :=
    Finset.exists_subset_card_eq (s := B) (min_le_right E.card B.card)
  have := Finset.card_union_le E R
  have h := bound R sub (by omega)
  have h₀ := none
  omega

/-- At one unexposed position, there is no false majority
even if the reliable votes are silent. -/
theorem predict {I : Type*} [DecidableEq I] (checks good claims : Finset I) (b : Prop)
    (degree : checks.card = 64) (enough : 33 ≤ good.card)
    (inside : good ⊆ checks) (votes : claims ⊆ checks)
    (valid : ∀ i ∈ good, i ∈ claims → b) :
    (33 ≤ claims.card → b) ∧ ((b → good ⊆ claims) → (33 ≤ claims.card ↔ b)) := by
  have pass : 33 ≤ claims.card → b := by
    intro h
    by_contra hn
    have dis : Disjoint good claims := disjoint_left.mpr (fun i hi hc ↦ hn (valid i hi hc))
    have h' := card_le_card (union_subset inside votes)
    rw [card_union_of_disjoint dis] at h'
    omega
  exact ⟨pass,fun full ↦ ⟨pass,fun hb ↦ enough.trans (card_le_card (full hb))⟩⟩

/-- Includes the all-positive (no NOT) case. -/
theorem leaves (P k : ℕ) :
    1 + P / (1 + P / (2^k)) ≤ 2^k := by
  have hk : 0 < 2^k := Nat.pow_pos (by decide)
  have div := Nat.mod_add_div P (2^k)
  have rem := Nat.mod_lt P hk
  have lt : P / (1 + P / (2^k)) < 2^k := by
    apply (Nat.div_lt_iff_lt_mul (Nat.add_pos_left Nat.zero_lt_one (P / (2^k)))).mpr
    rw [Nat.mul_add, Nat.mul_one]
    omega
  omega

#print axioms collisions
#print axioms shrink
#print axioms predict
#print axioms leaves
end JointCheck
