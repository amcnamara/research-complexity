import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic.Linarith

namespace BothBanks
open Finset Module
variable {I J : Type} [Fintype I] [Fintype J]

/-- Every column with a visible entry forces many occupied rows.
    Each of these rows independently has large support. -/
theorem weight (seen : I → J → Prop) [∀ i j, Decidable (seen i j)] (d : ℕ)
    (rows : ∀ i j, seen i j → d ≤ (univ.filter (seen i)).card)
    (cols : ∀ i j, seen i j → d ≤ (univ.filter fun k => seen k j).card)
    (i : I) (j : J) (nz : seen i j) :
    d*d ≤ ∑ k, (univ.filter (seen k)).card := by
  let t := univ.filter fun k => seen k j
  calc
    _ ≤ t.card * d := Nat.mul_le_mul_right _ (cols i j nz)
    _ = ∑ _k ∈ t, d := by simp
    _ ≤ ∑ k ∈ t, (univ.filter (seen k)).card :=
      sum_le_sum fun k hk => rows k j (mem_filter.mp hk).2
    _ ≤ _ := sum_le_sum_of_subset (subset_univ _)

section Transfer
variable {K X Y U : Type} [Field K] [AddCommGroup X] [Module K X]
  [AddCommGroup Y] [Module K Y] [AddCommGroup U] [Module K U]
  [FiniteDimensional K U]

/-- Any combination killed at the incoming wires is supported
    on the directly read coordinates. -/
theorem importRank (record direct : X →ₗ[K] Y) (reach : X →ₗ[K] U)
    (values : U →ₗ[K] Y) (visible : Submodule K Y)
    (ind : Function.Injective record)
    (apart : ∀ x, record x ∈ visible → record x = 0)
    (loc : ∀ x, direct x ∈ visible)
    (decomp : ∀ x, record x = direct x + values (reach x)) :
    Function.Injective reach ∧ finrank K X ≤ finrank K U := by
  have h : Function.Injective reach := by
    intro a b e
    have eq : record (a-b) = direct (a-b) := by
      rw [decomp, map_sub reach, e, sub_self, map_zero,add_zero]
    have vanish := apart (a-b) (eq.symm ▸ loc (a-b))
    apply ind
    exact sub_eq_zero.mp (by rw [← map_sub]; exact vanish)
  exact ⟨h, LinearMap.finrank_le_finrank_of_injective h⟩

end Transfer

/-- With a half-open interval of gates [i,i+b), every selected
    zero-based gate j at least b from the start occurs b times. -/
theorem windows (s b : ℕ) (T : Finset ℕ) (width : ℕ → ℕ)
    (late : ∀ j ∈ T, b ≤ j ∧ j < s)
    (cut : ∀ i < s, (T.filter (fun j => i ≤ j ∧ j < i+b)).card ≤ width i) :
    T.card * b ≤ ∑ i ∈ range s, width i := by
  classical
  have hits (j : ℕ) (hj : j ∈ T) :
      (∑ i ∈ range s, if i ≤ j ∧ j < i+b then 1 else 0 : ℕ) = b := by
    rw [← sum_filter]
    have eq : (range s).filter (fun i => i ≤ j ∧ j < i+b) =
        Ico (j+1-b) (j+1) := by
      ext i
      simp only [mem_filter,mem_range,mem_Ico]
      have := late j hj
      omega
    rw [eq,sum_const,smul_eq_mul,mul_one,Nat.card_Ico]
    have := late j hj
    omega
  calc
    _ = ∑ _j ∈ T, b := by simp
    _ = ∑ j ∈ T, ∑ i ∈ range s, if i ≤ j ∧ j < i+b then 1 else 0 :=
      sum_congr rfl fun j hj => (hits j hj).symm
    _ = ∑ i ∈ range s, ∑ j ∈ T, if i ≤ j ∧ j < i+b then 1 else 0 := sum_comm
    _ ≤ _ := by
      apply sum_le_sum
      intro i hi
      rw [← sum_filter]
      simpa using cut i (mem_range.mp hi)

theorem prices (p q a b : ℤ) (hp : p = -a ∨ p = -a-1)
    (hq : q = -b ∨ q = -b-1) :
    (0 < (8*p+(2*a+1)*4) + (8*q+(2*b+1)*4) - 4 ↔ p = -a ∧ q = -b) ∧
    (8*p+(2*a+1)*4) + (8*q+(2*b+1)*4) - 4 ≠ 0 := by omega

#print axioms weight
#print axioms importRank
#print axioms windows
#print axioms prices
end BothBanks
