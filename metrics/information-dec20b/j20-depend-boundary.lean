import Mathlib.Data.Real.Basic
import Mathlib.Data.Matrix.Rank
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Boundary
open Finset

section
variable {α : Type} [Fintype α] [DecidableEq α] (a : α)
abbrev Slots := {x : α // x ≠ a}

def v (x : α) (j : Slots a) : ℚ := if x = j.val then 1 else 0
def w (y : α) (j : Slots a) : ℚ :=
  (if j.val = y then 1 else 0) - (if a = y then 1 else 0)

theorem factor (x y : α) :
    ∑ j, v a x j * w a y j =
      (if x = y then (1:ℚ) else 0) - (if a = y then 1 else 0) := by
  by_cases hx : x = a
  · subst x
    have h : ∀ j : Slots a, v a a j = 0 := fun j => if_neg (Ne.symm j.property)
    simp [h]
  · let p : Slots a := ⟨x, hx⟩
    rw [sum_eq_single p]
    · simp [v, w, p]
    · intro j _ hj
      have ne : x ≠ j.val := fun h => hj (Subtype.ext h.symm)
      simp [v, ne]
    · simp

theorem entry (x t y : α) :
    ∑ j, (v a x j - v a t j) * w a y j =
      (if x = y then (1:ℚ) else 0) - (if t = y then 1 else 0) := by
  simp_rw [sub_mul, sum_sub_distrib, factor]
  abel

include a in
/-- An ordered pair can move independently at each coordinate by staying
or following a prescribed successor. If there is no distinct such pair,
the code has at most (alphabet size - 1) ^ length words. -/
theorem directed {ι β : Type} [Fintype ι] [Fintype β]
    (next : α → α) (hn : ∀ x, x ≠ next x) (code : β → ι → α)
    (sep : ∀ x y, x ≠ y → ∃ i, code x i ≠ code y i ∧ next (code x i) ≠ code y i) :
    Fintype.card β ≤ (Fintype.card α - 1) ^ Fintype.card ι := by
  classical
  let L : Matrix β (ι → Slots a) ℚ := fun x k =>
    ∏ i, (v a (code x i) (k i) - v a (next (code x i)) (k i))
  let R : Matrix (ι → Slots a) β ℚ := fun k y => ∏ i, w a (code y i) (k i)
  have heq : L * R = 1 := by
    ext x y
    simp only [Matrix.mul_apply, L, R, ← prod_mul_distrib]
    rw [← Fintype.prod_sum (fun (i : ι) (j : Slots a) =>
      (v a (code x i) j - v a (next (code x i)) j)*w a (code y i) j)]
    simp_rw [entry]
    rw [Matrix.one_apply]
    by_cases h : x = y
    · subst y
      simp [fun i => Ne.symm (hn (code x i))]
    · obtain ⟨i, hi, hs⟩ := sep x y h
      rw [if_neg h]
      apply prod_eq_zero (mem_univ i)
      simp [hi, hs]
  have h := (Matrix.rank_mul_le_left L R).trans (Matrix.rank_le_card_width L)
  have hslot : Fintype.card (Slots a) = Fintype.card α - 1 := by
    simp [Slots]
  rw [heq, Matrix.rank_one, Fintype.card_fun, hslot] at h
  exact h

end

/-- A successor-only change preserves a class by losing its moved
members and gaining those of its predecessor. -/
theorem transfer {α ι : Type} [DecidableEq α] [Fintype ι]
    (next : α ≃ α) (x y : ι → α) (a : α) (f : ι → ℝ)
    (step : ∀ i, y i = x i ∨ y i = next (x i)) :
    (∑ i, if y i = a then f i else 0) - (∑ i, if x i = a then f i else 0) =
    (∑ i, if y i ≠ x i ∧ x i = next.symm a then f i else 0)
      - (∑ i, if y i ≠ x i ∧ x i = a then f i else 0) := by
  rw [← sum_sub_distrib, ← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  by_cases he : y i = x i
  · simp [he]
  · have hh : y i = a ↔ x i = next.symm a := by
      rw [(step i).resolve_left he, Equiv.apply_eq_iff_eq_symm_apply]
    simp [he, hh]

/-- The common, possibly very large measurement center cancels
before any norm estimate is needed. -/
theorem center {ι : Type} [Fintype ι] (x d : ι → ℝ) (c : ℝ)
    (hd : ∑ i, d i = 0) :
    ∑ i, ((x i + d i)^2 - (x i)^2) =
    ∑ i, (2*(x i-c)*d i + (d i)^2) := by
  have aux : ∀ i, (x i + d i)^2 - (x i)^2 =
      2*(x i-c)*d i + (d i)^2 + (2*c)*d i := by intro i; ring
  simp_rw [aux]
  rw [sum_add_distrib, ← mul_sum, hd, mul_zero, add_zero]

#print axioms transfer
#print axioms center
#print axioms factor
#print axioms entry
#print axioms directed
end Boundary
