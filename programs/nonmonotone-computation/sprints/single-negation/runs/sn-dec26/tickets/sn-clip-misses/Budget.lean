import Mathlib.Data.Finset.Card

/-! A positive budget can overcount on arbitrary splices but has to
reproduce exact costs on the proofs used to choose the records. -/
namespace ClipBudget
open Finset
variable {I : Type} [DecidableEq I]

theorem safe (x y u v t : Finset I) :
    ((x ∪ y) \ t).card ≤ (x \ u).card + (y \ v).card + ((u ∪ v) \ t).card := by
  have sub : (x ∪ y) \ t ⊆ ((x \ u) ∪ (y \ v)) ∪ ((u ∪ v) \ t) := by
    intro i hi
    simp only [mem_sdiff, mem_union] at hi ⊢
    tauto
  have step := card_le_card sub
  have first := card_union_le (x \ u) (y \ v)
  have second := card_union_le ((x \ u) ∪ (y \ v)) ((u ∪ v) \ t)
  omega

/-- T is the exterior of this product. The exterior of the first
child includes the second child and conversely. -/
theorem exactCost (x y T : Finset I) :
    let t := (x ∪ y) ∩ T
    let u := x ∩ (y ∪ T)
    let v := y ∩ (x ∪ T)
    ((x ∪ y) \ t).card = (x \ u).card + (y \ v).card + ((u ∪ v) \ t).card := by
  intro t u v
  have eq : (x ∪ y) \ t = ((x \ u) ∪ (y \ v)) ∪ ((u ∪ v) \ t) := by
    ext i
    simp only [u, v, t, mem_union, mem_inter, mem_sdiff]
    tauto
  have separate : Disjoint (x \ u) (y \ v) := by
    rw [disjoint_left]
    intro i
    simp only [u, v, mem_union, mem_inter, mem_sdiff]
    tauto
  have both : Disjoint ((x \ u) ∪ (y \ v)) ((u ∪ v) \ t) := by
    rw [disjoint_left]
    intro i
    simp only [u, v, t, mem_union, mem_inter, mem_sdiff]
    tauto
  rw [eq, card_union_of_disjoint both, card_union_of_disjoint separate]

/-- Finite form of the simultaneous price comparison. Rational exponent
A/B expressed with powers. K j is the clipped maximum with a floor. -/
theorem selectLevel (K : ℕ → ℕ) (A B n : ℕ)
    (growth : K 0 ^ (A^n) < K n ^ (B^n)) :
    ∃ j < n, K j ^ A < K (j+1) ^ B := by
  by_contra! flat
  have bound : ∀ j ≤ n, K j ^ (B^j) ≤ K 0 ^ (A^j) := by
    intro j
    induction j with
    | zero => intro; exact le_rfl
    | succ j ih =>
      intro hj
      have le := Nat.pow_le_pow_left (flat j hj) (B^j)
      have prev := Nat.pow_le_pow_left (ih (by omega)) A
      rw [← Nat.pow_mul, ← Nat.pow_mul, Nat.mul_comm B, Nat.mul_comm A] at le
      rw [← Nat.pow_mul, ← Nat.pow_mul] at prev
      rw [Nat.pow_succ B, Nat.pow_succ A]
      exact le.trans prev
  exact (Nat.not_le_of_lt growth) (bound n le_rfl)

#print axioms safe
#print axioms exactCost
#print axioms selectLevel
end ClipBudget
