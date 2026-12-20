import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.FieldSimp

namespace SupportHull
open Finset

/-- Translate each pair of opposite letter contributions in a cycle.
Only the net displacement is prescribed. -/
theorem telescope {A : Type} [AddCommGroup A] (f : A → ℂ)
    (z pos neg : ℕ → A) (d : A) (m : ℕ)
    (step : ∀ k, z (k+1) = z k - neg k + pos k)
    (last : z m = z 0 + d) :
    ∑ k ∈ range m, (f (z k - neg k + pos k) - f (z k - neg k + neg k)) =
      f (z 0 + d) - f (z 0) := by
  simp_rw [sub_add_cancel, ← step]
  rw [sum_range_sub (fun k => f (z k)), last]

/-- The primitive of an arbitrary lattice test differentiates in the
one required direction even if it varies wildly on other axes. -/
theorem axis {A : Type} [AddCommGroup A] (f : A → ℝ)
    (x d : A) (m : ℕ) :
    (∑ k ∈ range m, f (x + d + k • d)) - (∑ k ∈ range m, f (x + k • d)) =
      f (x + m • d) - f x := by
  have h : ∀ k : ℕ, x + d + k • d = x + (k+1) • d := by
    intro k
    rw [add_nsmul, one_nsmul]
    abel
  simp_rw [h]
  rw [← sum_sub_distrib, sum_range_sub (fun k => f (x + k • d))]
  simp

variable {E J : Type} [Fintype E] [Fintype J] [DecidableEq J]

noncomputable def score (p : E → ℝ) (C : E → J → ℝ) (V : J → J → ℝ) (i : J) (s : E) :=
  ∑ j, V i j * (C s j / p s)

/-- The score extracts exactly the requested count coordinate. -/
theorem dual (p : E → ℝ) (C : E → J → ℝ) (V : J → J → ℝ)
    (h : ∀ i j, ∑ k, V i k * (∑ s, C s k / p s * C s j) = if i = j then 1 else 0)
    (i j : J) :
    ∑ s, score p C V i s * C s j = if i = j then 1 else 0 := by
  unfold score
  simp_rw [sum_mul, mul_assoc]
  rw [sum_comm]
  simp_rw [← mul_sum]
  exact h i j

/-- The inverse Gram matrix is also the joint innovation covariance,
including its off-diagonal entries. -/
theorem covariance (p : E → ℝ) (C : E → J → ℝ) (V : J → J → ℝ)
    (hp : ∀ s, p s ≠ 0)
    (h : ∀ i j, ∑ k, V i k * (∑ s, C s k / p s * C s j) = if i = j then 1 else 0)
    (i j : J) :
    ∑ s, p s * score p C V j s * score p C V i s = V i j := by
  have g : ∀ s, p s * score p C V j s * score p C V i s =
      ∑ k, V i k * (score p C V j s * C s k) := by
    intro s
    conv => lhs; arg 2; unfold score
    rw [mul_sum]
    apply sum_congr rfl
    intro k _
    have := hp s
    field_simp
    ring
  simp_rw [g]
  rw [sum_comm]
  simp_rw [← mul_sum, dual p C V h]
  simp

#print axioms telescope
#print axioms axis
#print axioms dual
#print axioms covariance
end SupportHull
