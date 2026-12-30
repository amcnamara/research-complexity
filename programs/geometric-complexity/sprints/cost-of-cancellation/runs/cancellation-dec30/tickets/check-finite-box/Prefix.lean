import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The order and thresholds need not be correct everywhere.
One recovered prefix and one allowable maximizer suffice. -/
namespace BoxPrefix
open Finset

theorem strictOrder (x y r δ : ℝ) (hδ : δ ≤ 1/128) (hi : x ≤ r+1/16)
    (ho : r+(1-δ)/4-1/16 ≤ y) : x < y := by linarith

theorem allowedInside (z r k : ℝ) (hi : z ≤ r+1/16)
    (near : |k-z| ≤ |z-r|) (discrete : k ≤ r ∨ r+1 ≤ k) : k ≤ r := by
  rcases discrete with h | h
  · exact h
  · have a := (abs_le.mp near).2
    rcases le_total z r with h' | h'
    · rw [abs_of_nonpos (sub_nonpos.mpr h')] at a
      linarith
    · rw [abs_of_nonneg (sub_nonneg.mpr h')] at a
      linarith

theorem allowedOutside (z r k : ℝ) (ho : r-1/16 ≤ z)
    (near : |k-z| ≤ |z-r|) (discrete : r ≤ k ∨ k+1 ≤ r) : r ≤ k := by
  have h := allowedInside (-z) (-r) (-k) (by linarith)
    (by rw [neg_sub_neg, neg_sub_neg, abs_sub_comm z k, abs_sub_comm r z]; exact near)
    (by rcases discrete with h | h
        · left; linarith
        · right; linarith)
  linarith

variable {J : Type*} [Fintype J]

noncomputable def arm (ρ : J → ℕ) (x : J → ℝ) (b : ℝ) (l : ℕ) :=
  (∑ j, if ρ j ≤ l then x j else 0) - b

noncomputable def tail (ρ : J → ℕ) (x : J → ℝ) (h l : ℕ) :=
  ∑ j, if h < ρ j ∧ ρ j ≤ l then x j else 0

noncomputable def charge (h l : ℕ) (d : ℝ) :=
  if h < l then d else if h = l then max d 0 else 0

def allowed (h l : ℕ) (s : Bool) : Prop :=
  (h < l → s = true) ∧ (l < h → s = false)

noncomputable def pick (h l : ℕ) (d : ℝ) : Bool :=
  decide (h < l ∨ (h = l ∧ 0 ≤ d))

theorem late (ρ : J → ℕ) (x : J → ℝ) (b : ℝ) (h l : ℕ) (lt : h < l) :
    tail ρ x h l + arm ρ x b h = arm ρ x b l := by
  unfold tail arm
  rw [← add_sub_assoc, ← sum_add_distrib]
  congr 1
  apply sum_congr rfl
  intro j _
  by_cases m : ρ j ≤ h
  · simp [not_lt.mpr m, m, m.trans lt.le]
  · simp [m, lt_of_not_ge m]

theorem early (ρ : J → ℕ) (x : J → ℝ) (h l : ℕ) (hle : l ≤ h) :
    tail ρ x h l = 0 := by
  unfold tail
  apply sum_eq_zero
  intro j _
  exact if_neg fun a => (not_lt.mpr (a.2.trans hle)) a.1

/-- The row charge plus its later increments is an attainable upper
bound for exactly the forced/free/forbidden choices on this row. -/
theorem best (ρ : J → ℕ) (x : J → ℝ) (b : ℝ) (h l : ℕ) :
    let d := arm ρ x b h
    let u := tail ρ x h l + charge h l d
    allowed h l (pick h l d) ∧
    (if pick h l d then arm ρ x b l else 0) = u ∧
    ∀ s : Bool, allowed h l s → (if s then arm ρ x b l else 0) ≤ u := by
  dsimp only
  rcases lt_trichotomy h l with hl|hl|hl
  · rw [charge, if_pos hl, late ρ x b h l hl]
    simp [allowed, pick, hl, not_lt.mpr hl.le]
  · subst l
    rw [early ρ x h h le_rfl]
    by_cases v : 0 ≤ arm ρ x b h
    · simp [allowed, pick, charge, v, max_eq_left v]
    · simp [allowed, pick, charge, v, max_eq_right (not_le.mp v).le, (not_le.mp v).le]
  · rw [early ρ x h l hl.le]
    simp [allowed, pick, charge, hl, hl.ne', not_lt.mpr hl.le]

#print axioms strictOrder
#print axioms allowedInside
#print axioms allowedOutside
#print axioms late
#print axioms early
#print axioms best

end BoxPrefix
