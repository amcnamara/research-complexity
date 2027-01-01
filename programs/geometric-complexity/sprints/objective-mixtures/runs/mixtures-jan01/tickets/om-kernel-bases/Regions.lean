import Mathlib.Topology.Order.Compact
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace BasisRegions

/-- Enforcing the mask condition uses only a quadratic expectation.
    Here x and y are the two hidden bits and u and v the event bits. -/
theorem hidden (x y u v : ℤ) (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1)
    (hu : u = 0 ∨ u = 1) (hv : v = 0 ∨ v = 1) :
    0 ≤ 3*y*(1-x)+(x-y)*(1-u+v) ∧
    (3*y*(1-x)+(x-y)*(1-u+v) = 0 →
      (x-y = 0 ∨ (x-y = 1 ∧ u = 1 ∧ v = 0))) := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;>
    rcases hu with rfl | rfl <;> rcases hv with rfl | rfl <;> decide

theorem pair_term (l x y : ℝ) (hl : 0 ≤ l) (hx : x = -1 ∨ x = 1)
    (hy : y = -1 ∨ y = 1) : |l*x+l*y|-l = l*(x*y) := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl
  · rw [abs_of_nonpos (by linarith)]
    ring
  · rw [abs_of_nonneg (by linarith)]
    ring
  · rw [abs_of_nonneg (by linarith)]
    ring
  · rw [abs_of_nonneg (by linarith)]
    ring

/-- Removing the marker preserves the exact total mass of all the
    stated parts, including the rare signal event. -/
theorem parts (t p h δ β η θ m : ℝ)
    (total : t+p+h=1) (mark : m=p+(1-δ)*(β-η)*t) :
    1-m = t*(1-δ)*(1-(β-η)) + δ*t + θ*h + (1-θ)*h := by
  rw [mark]
  linarith

/-- At the one extra tight word of the limiting simplex, the actual
    residual is strictly inside for either source of positive mass. -/
theorem strict_word (t h δ β η θ g signal : ℝ)
    (ht : 0 ≤ t) (hh : 0 ≤ h) (both : 0 < t+h)
    (hd : δ < 1) (he : 0 < η) (hb : 0 < β) (hg : 0 < g)
    (hs : 0 ≤ signal) (hθ : 0 ≤ θ) (hθ' : θ < 1) :
    0 < (t*(1-δ)*β*g + signal + θ*h*g + (1-θ)*h*β*g) -
          (1-δ)*(β-η)*t*g := by
  have hd' : 0 < 1-δ := sub_pos.mpr hd
  have ht' : 0 < 1-θ := sub_pos.mpr hθ'
  rw [show t*(1-δ)*β*g + signal + θ*h*g + (1-θ)*h*β*g -
          (1-δ)*(β-η)*t*g = t*(1-δ)*η*g + signal + θ*h*g + (1-θ)*h*β*g by ring]
  rcases ht.eq_or_lt with h0 | h0
  · have : 0 < h := by linarith
    positivity
  · positivity

/-- Exact tests give a uniform margin on the complement of an open
    property in each fixed closed sign chamber. -/
theorem margin {X : Type*} [TopologicalSpace X] {S B : Set X}
    (s : IsCompact S) (b : IsClosed B) (sub : B ⊆ S) (f : X → ℝ)
    (cont : ContinuousOn f B) (sep : ∀ x ∈ B, 0 < f x) :
    ∃ ε : ℝ, 0 < ε ∧ ∀ x ∈ B, ε ≤ f x := by
  by_cases h : B.Nonempty
  · obtain ⟨x, hx, hmin⟩ := (s.of_isClosed_subset b sub).exists_isMinOn h cont
    exact ⟨f x, sep x hx, fun _ hy => hmin hy⟩
  · exact ⟨1, zero_lt_one, fun x hx => (h ⟨x,hx⟩).elim⟩

/-- A common old support is shifted strictly below zero in every guard.
    The winning point cannot violate the margin bound. -/
theorem guard (base gap old top eps bound μ : ℝ)
    (he : 0 < eps) (hi : top-old ≤ bound) (tiny : eps*bound < μ)
    (win : base + gap + eps*(old-top) ≤ base) : gap < μ := by
  linarith [mul_le_mul_of_nonneg_left hi he.le]

/-- Intervals of different lengths can share the same position in
    a convex combination. -/
theorem common_position (w l r pos : ℝ) :
    (w*l+(1-w)*r)*pos = w*(l*pos)+(1-w)*(r*pos) := by ring

#print axioms hidden
#print axioms pair_term
#print axioms parts
#print axioms strict_word
#print axioms margin
#print axioms guard
#print axioms common_position
end BasisRegions
