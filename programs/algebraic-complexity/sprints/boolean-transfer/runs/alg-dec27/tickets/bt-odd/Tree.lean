import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.GroupWithZero.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! The row separation step in tree.md. Given the two exterior choices,
    produce a short product which detects a nonzero Walsh coefficient.
    This takes the tree equations on the legal columns as hypotheses. -/
namespace OddTree
open Finset

noncomputable section
open scoped Classical

def isolate (E : Finset ℝ) (a x : ℝ) : ℝ :=
  ∏ z ∈ E, (x - z) / (a - z)

theorem isolate_eq (V : Finset ℝ) (a x : ℝ) (h : x ∈ V) :
    isolate (V.erase a) a x = if x = a then 1 else 0 := by
  unfold isolate
  split
  · rename_i he
    subst x
    apply prod_eq_one
    intro z hz
    exact div_self (sub_ne_zero.mpr (mem_erase.mp hz).1.symm)
  · rename_i he
    apply prod_eq_zero (mem_erase.mpr ⟨he, h⟩)
    simp

variable {I Y : Type*} [Fintype I] [Fintype Y]

/-- Z is the internal count, C is its nonnegative subtotal, R is the
    exterior subtotal when the exterior crossing count is zero or one. -/
theorem detect (y₀ : Y) (p : Y → Bool) (state : Y → I)
    (Z C : Y → ℝ) (R : Bool → I → ℝ) {t : ℝ} (ht : 0 < t)
    (empty : Z y₀ = 0) (hC : 0 ≤ C y₀)
    (hR : ∀ y, 0 ≤ R (p y) (state y))
    (total : ∀ y, C y + R (p y) (state y) = Z y + (if p y then 0 else 1) - t) :
    ∃ E : Finset ℝ, E.card < 2 * Fintype.card I ∧
      0 < ∑ y, isolate E (Z y₀ - C y₀) (Z y - C y) * (if p y then -1 else 1) := by
  let D (y : Y) := Z y - C y
  let price (b : Bool × I) : ℝ := R b.1 b.2 + t - (if b.1 then 0 else 1)
  let V := (univ : Finset (Bool × I)).image price
  have hD (y : Y) : D y ∈ V := by
    refine mem_image.mpr ⟨(p y, state y), mem_univ _, ?_⟩
    change R (p y) (state y) + t - (if p y then 0 else 1) = Z y - C y
    linarith [total y]
  have hV : V.card ≤ 2 * Fintype.card I := by
    have h : V.card ≤ (univ : Finset (Bool × I)).card := card_image_le
    simpa using h
  refine ⟨V.erase (D y₀), lt_of_lt_of_le (card_erase_lt_of_mem (hD y₀)) hV, ?_⟩
  have key (y : Y) :
      isolate (V.erase (D y₀)) (D y₀) (D y) * (if p y then -1 else 1)
       = if D y = D y₀ then (1 : ℝ) else 0 := by
    rw [isolate_eq V _ _ (hD y)]
    split
    · rename_i he
      have hp : p y = false := by
        cases h : p y with
        | false => rfl
        | true =>
          have hm := total y
          rw [if_pos h] at hm
          unfold D at he
          linarith [hR y]
      simp [hp]
    · simp
  change 0 < ∑ y, isolate (V.erase (D y₀)) (D y₀) (D y) * (if p y then -1 else 1)
  simp_rw [key]
  apply sum_pos'
  · intro y _
    split <;> norm_num
  · exact ⟨y₀, mem_univ _, by simp⟩

#print axioms OddTree.isolate_eq
#print axioms OddTree.detect
end
end OddTree
