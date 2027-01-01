import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace SwitchFaces
open Finset

/-- A zero optimality gap kills each nonnegative term, even at a tie. -/
theorem vanish {d : ℕ} (w x : Fin d → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hx : ∀ i, 0 ≤ x i)
    (hz : ∑ i, w i * x i = 0) (j : Fin d) (hj : 0 < w j) : x j = 0 := by
  have m := single_le_sum (f := fun i => w i * x i)
    (fun i _ => mul_nonneg (hw i) (hx i)) (mem_univ j)
  rw [hz] at m
  exact le_antisymm (nonpos_of_mul_nonpos_right m hj) (hx j)

/-- Transfer the forbidden zeros in both directions. -/
theorem branch (a p M : ℝ) (ha : 0 ≤ a) (hp : 0 ≤ p) :
    (a ≤ M*p → p = 0 → a = 0) ∧ (p ≤ a → a = 0 → p = 0) := by
  constructor
  · intro h z
    rw [z, mul_zero] at h
    exact le_antisymm h ha
  · intro h z
    rw [z] at h
    exact le_antisymm h hp

/-- u is the evaluation at the common point in both scaled bodies.
    Equality of the positive support forces the opposite support too. -/
theorem signal (p a b u v : ℝ) (hp : 0 < p)
    (hu : u ≤ p*b) (hv : v ≤ (1-p)*a)
    (he : u + v = a) (hn : b ≤ a) : a = b := by
  by_contra h
  have h' := mul_lt_mul_of_pos_left (hn.lt_of_ne (Ne.symm h)) hp
  linarith

/-- A live scale makes the relaxed bit integral at a touching face. -/
theorem endpoint (s t p : ℝ) (hs : 0 < s)
    (hp : 0 ≤ p) (hb : p ≤ 1)
    (h₀ : 0 < 1-p → t = 0) (h₁ : 0 < p → s-t = 0) :
    (p = 0 ∧ t = 0) ∨ (p = 1 ∧ t = s) := by
  rcases hp.eq_or_lt with h | h
  · exact Or.inl ⟨h.symm, h₀ (by linarith)⟩
  have he := h₁ h
  refine Or.inr ⟨?_, by linarith⟩
  by_contra ne
  have e := h₀ (by linarith [hb.lt_of_ne ne])
  linarith

/-- Equality of the two pairwise midpoint images is necessary for an
    affine lift rule. Upper and lower inequalities force a ≤ 0. -/
theorem midpoint (a b c u v x y : ℝ)
    (h : u+v=x+y)
    (hu : u ≤ 3/4-a+b+c) (hv : v ≤ 3/4-a-b-c)
    (hx : 3/4-b+c ≤ x) (hy : 3/4+b-c ≤ y) : a ≤ 0 := by
  linarith

#print axioms vanish
#print axioms branch
#print axioms signal
#print axioms endpoint
#print axioms midpoint
end SwitchFaces
