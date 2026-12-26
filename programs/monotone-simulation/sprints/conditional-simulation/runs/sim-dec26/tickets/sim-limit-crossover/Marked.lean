import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Marked

open Finset

/-- Suffix selection can depend on a bit. On adding all prefix pivots,
    membership of this particular position is unchanged by its value. -/
theorem stable {T : Type} (lo hi : T) (q₀ q₁ : T → Prop)
    (same : ∀ t, q₀ t ↔ q₁ t) :
    (lo ≠ hi ∨ q₀ lo) ↔ (lo ≠ hi ∨ q₁ hi) := by
  by_cases h : lo = hi
  · subst hi
    simp [same]
  · simp [h]

/-- Exact suffix evaluation at each prefix implies mandatory marking
    whenever the composite transcript changes. -/
theorem forced {T U : Type} (lo hi : T) (v₀ v₁ : T → U) (read : T → Prop)
    (exact : ∀ t, ¬ read t → v₀ t = v₁ t)
    (change : (lo, v₀ lo) ≠ (hi, v₁ hi)) :
    lo ≠ hi ∨ read lo := by
  by_cases h : lo = hi
  · subst hi
    right
    by_contra hn
    exact change (by rw [exact lo hn])
  · exact Or.inl h

/-- Charged at most once for adding any one prefix pivotal bit. -/
theorem added (z x p : ℝ) (px : |x-p| ≤ 1) :
    |z + (x-p)| ≤ |z| + 1 :=
  (abs_add_le _ _).trans (add_le_add_left px _)

/-- Dominate the selected second moment before conditioning on
    the selected index. Only a fixed-index estimate is assumed. -/
theorem selected {X T : Type} (s : Finset X) (u : Finset T)
    (μ : X → ℝ) (w : ∀ x ∈ s, 0 ≤ μ x)
    (a : X → T) (inRange : ∀ x ∈ s, a x ∈ u)
    (Z : X → T → ℝ) (H : ℝ)
    (each : ∀ t ∈ u, ∑ x ∈ s, μ x * (Z x t)^2 ≤ H) :
    ∑ x ∈ s, μ x * (Z x (a x))^2 ≤ (u.card : ℝ) * H := by
  calc
    _ ≤ ∑ x ∈ s, ∑ t ∈ u, μ x * (Z x t)^2 := by
      refine sum_le_sum ?_
      intro x hx
      exact single_le_sum (fun t _ => mul_nonneg (w x hx) (sq_nonneg (Z x t))) (inRange x hx)
    _ = ∑ t ∈ u, ∑ x ∈ s, μ x * (Z x t)^2 := sum_comm
    _ ≤ ∑ _t ∈ u, H := sum_le_sum each
    _ = _ := by simp

/-- Young's inequality at a constant scale b times the local range
    length K. The result needs only the separate means of K and H. -/
theorem average {X : Type} (s : Finset X) (μ Z : X → ℝ)
    (w : ∀ x ∈ s, 0 ≤ μ x) (mass : ∑ x ∈ s, μ x = 1)
    (K H b : ℝ) (pos : 0 < K)
    (moment : ∑ x ∈ s, μ x * (Z x)^2 ≤ K*H) :
    2*b*(∑ x ∈ s, μ x * |Z x|) ≤ H + b^2*K := by
  have aux : ∑ x ∈ s, μ x * (2*(b*K)*|Z x|-(b*K)^2) ≤ K*H := by
    refine le_trans (sum_le_sum ?_) moment
    intro x hx
    apply mul_le_mul_of_nonneg_left _ (w x hx)
    linarith only [sq_nonneg (|Z x| - b*K), sq_abs (Z x)]
  have decomp (x : X) :
      μ x * (2*(b*K)*|Z x|-(b*K)^2) =
      2*(b*K)*(μ x*|Z x|) - μ x*(b*K)^2 := by linarith only
  simp_rw [decomp] at aux
  rw [sum_sub_distrib, ← mul_sum, ← sum_mul, mass] at aux
  apply le_of_mul_le_mul_left _ pos
  linarith only [aux]

#print axioms stable
#print axioms forced
#print axioms added
#print axioms selected
#print axioms average

end Marked
