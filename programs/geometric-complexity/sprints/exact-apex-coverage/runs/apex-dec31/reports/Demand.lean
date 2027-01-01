import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace Demand
open Finset

/-- Local substitutions, once verified from the earlier demands at
    that patch, hold simultaneously under a topological numbering. -/
theorem transport {P : Type*} (used good : ℕ → P → Prop)
    (step : ∀ i p, used i p →
      (∀ j, j < i → used j p → good j p) → good i p) :
    ∀ i p, used i p → good i p := by
  intro i
  induction i using Nat.strong_induction_on with
  | h i ih =>
    intro p hp
    exact step i p hp (fun j hj => ih j hj p)

/-- A linear reading on a patch can use any earlier column whose
    declared demand includes this patch. -/
theorem substitute {P I : Type*} (s : Finset I) (a : I → ℝ) (onPatch : P → Prop)
    (useAt : I → P → Prop) (old new : I → P → ℝ)
    (admissible : ∀ j ∈ s, ∀ p, onPatch p → useAt j p)
    (same : ∀ j ∈ s, ∀ p, useAt j p → old j p = new j p)
    (p : P) (hp : onPatch p) :
    ∑ j ∈ s, a j * old j p = ∑ j ∈ s, a j * new j p := by
  apply sum_congr rfl
  intro j hj
  rw [same j hj p (admissible j hj p hp)]

/-- At a first slope error a tight input against the replacement
    has value zero but nonzero transverse derivative. -/
theorem mark (u v w x y z t : ℝ) (eq : max u v = w)
    (taken : (u = w ∧ x = t) ∨ (v = w ∧ y = t)) (loss : t ≠ z) :
    max u v = w ∧ ((u - w = 0 ∧ x-z ≠ 0) ∨ (v - w = 0 ∧ y-z ≠ 0)) := by
  refine ⟨eq, ?_⟩
  rcases taken with ⟨hu, hx⟩ | ⟨hv, hy⟩
  · exact Or.inl ⟨sub_eq_zero.mpr hu, sub_ne_zero.mpr (hx ▸ loss)⟩
  · exact Or.inr ⟨sub_eq_zero.mpr hv, sub_ne_zero.mpr (hy ▸ loss)⟩

/-- A single terminal form can supply only one line of gap pairs. -/
theorem oneLine (a b c d x y l m : ℝ) (hl : l ≠ 0)
    (hx : x = l*a) (hy : y = l*b) (hz : x = m*c) (hw : y = m*d) :
    a*d-b*c = 0 := by
  apply (mul_eq_zero.mp (show l*(a*d-b*c) = 0 by
    linear_combination d * hz - d * hx + c * hy - c * hw)).resolve_left hl

/-- Each downstream terminal with a vanishing nonnegative sum has
    zero demand value from every summand. -/
theorem allZero {I : Type*} (s : Finset I) (p : I → ℝ) (a : ℝ)
    (ha : 0 ≤ a) (hn : ∀ j ∈ s, 0 ≤ p j)
    (tie : a + ∑ j ∈ s, p j = 0) (j : I) (hj : j ∈ s) : p j = 0 := by
  have le : p j ≤ ∑ i ∈ s, p i := single_le_sum hn hj
  exact le_antisymm (by linarith) (hn j hj)

/-- At a common zero two different unbypassed ratios cannot both
    have point faces unless both input slopes vanish. -/
theorem twoAtZero {i j a b : ℝ} (ne : i ≠ j)
    (hi : a = i*b) (hj : a = j*b) : a = 0 ∧ b = 0 := by
  have h : (i-j)*b = 0 := by linear_combination hj - hi
  have h0 := (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr ne)
  exact ⟨by rw [hi, h0, mul_zero], h0⟩

/-- The three possibilities when the ratio vanishes and any double
    zero has already been handled. -/
theorem sectors {f g j : ℝ} (hf : 0 ≤ f) (hg : 0 ≤ g) (hj : 0 < j)
    (h : min f (j*g) = 0) :
    (f = 0 ∧ 0 < g) ∨ (g = 0 ∧ 0 < f) ∨ (f = 0 ∧ g = 0) := by
  rcases hf.eq_or_lt with h0|h1
  · rcases hg.eq_or_lt with h2|h3
    · exact Or.inr (Or.inr ⟨h0.symm, h2.symm⟩)
    · exact Or.inl ⟨h0.symm,h3⟩
  · rcases hg.eq_or_lt with h2|h3
    · exact Or.inr (Or.inl ⟨h2.symm,h1⟩)
    · exact ((lt_min h1 (mul_pos hj h3)).ne h.symm).elim

/-- When all choices favor the same side, summing the comparisons
    and comparing the sums agree, even with signed perturbations. -/
theorem combine {I : Type*} (s : Finset I) (j : I → ℝ) (x y : ℝ)
    (same : (∀ i ∈ s, x ≤ j i * y) ∨ (∀ i ∈ s, j i*y ≤ x)) :
    ∑ i ∈ s, min x (j i*y) = min ((s.card:ℝ)*x) ((∑ i ∈ s, j i)*y) := by
  rw [sum_mul]
  have hc : (s.card:ℝ)*x = ∑ _i ∈ s, x := by simp
  rw [hc]
  rcases same with h|h
  · rw [min_eq_left (sum_le_sum h)]
    exact sum_congr rfl (fun i hi => min_eq_left (h i hi))
  · rw [min_eq_right (sum_le_sum h)]
    exact sum_congr rfl (fun i hi => min_eq_right (h i hi))

theorem interpolate (a b p q j : ℝ) :
    (q-p)*(a+j*b) = (q-j)*(a+p*b) + (j-p)*(a+q*b) := by ring

/-- Two independent input directions give at most one ratio
    for a fixed normal line, tested using their two coefficients. -/
theorem oneRatio {j l c : ℝ} (fst : 1 = c * 1) (snd : -j = c*(-l)) :
    j = l := by
  have e : c = 1 := by linarith
  rw [e] at snd
  linarith

/-- A nonzero contact of collinear slopes stays a contact at
    at least one of two different ratios. -/
theorem twoProbes {i j k a b : ℝ} (ne : i ≠ j) (h : a ≠ k*b) :
    a ≠ i*b ∨ a ≠ j*b := by
  by_contra! he
  obtain ⟨ha,hb⟩ := twoAtZero ne he.1 he.2
  exact h (by rw [ha,hb,mul_zero])

#print axioms transport
#print axioms substitute
#print axioms mark
#print axioms oneLine
#print axioms allZero
#print axioms twoAtZero
#print axioms sectors
#print axioms combine
#print axioms interpolate
#print axioms oneRatio
#print axioms twoProbes
end Demand
