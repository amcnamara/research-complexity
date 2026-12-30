import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel

namespace IncidentPairs

/-- On either separated open branch, the switch reproduces the
    selected value. Both positive parts have the same strict choice. -/
theorem switch (x g : ℝ) (h : |x| < |g|) :
    (0 < g ∧ 0 < x + g ∧ max 0 (x + g) - max 0 g = x) ∨
    (g < 0 ∧ x + g < 0 ∧ max 0 (x + g) - max 0 g = 0) := by
  rcases le_total 0 g with a|a
  · rw [abs_of_nonneg a] at h
    have b := lt_of_le_of_lt (abs_nonneg x) h
    have c : 0 < x + g := by linarith [(abs_lt.mp h).1]
    exact Or.inl ⟨b, c, by rw [max_eq_right c.le, max_eq_right a, add_sub_cancel_right]⟩
  · rw [abs_of_nonpos a] at h
    have b : g < 0 := by linarith [abs_nonneg x]
    have c : x + g < 0 := by linarith [(abs_lt.mp h).2]
    exact Or.inr ⟨b, c, by rw [max_eq_left c.le, max_eq_left a, sub_self]⟩

/-- The two hinge coefficients, and the net coefficient reaching
    the sign test, when an oriented switch carries amplitude A. -/
theorem adjoints (A c bit : ℝ) (h : c = A * (2*bit-1)) :
    2*A*bit = A+c ∧ -2*A*bit = -(A+c) ∧ 2*A*bit + -2*A*bit = 0 := by
  constructor
  · linarith
  constructor <;> linarith

/-- A last nonconstant coefficient on a set of vertices gives a
    nonconstant reading taking only zero and a fixed nonzero value. -/
theorem last {ι : Type} (d : ι → ℝ) (c : ℝ)
    (branch : ∀ i, d i = 0 ∨ d i = c) (i j : ι) (neq : d i ≠ d j) :
    c ≠ 0 ∧ ∀ k, d k / c = 0 ∨ d k / c = 1 := by
  have nz : c ≠ 0 := by
    intro z
    have a : d i = 0 := (branch i).elim id (fun h => h.trans z)
    have b : d j = 0 := (branch j).elim id (fun h => h.trans z)
    exact neq (a.trans b.symm)
  refine ⟨nz, fun k => ?_⟩
  rcases branch k with a|a
  · left; rw [a, zero_div]
  · right; rw [a, div_self nz]

/-- Every single coefficient of an affine two-value reading is even.
    The three equations come from fractional triples with zero pairs. -/
theorem parity (a b c d p q r : ℤ) (small : -1 ≤ a ∧ a ≤ 1)
    (u : a+b+c = 2*p) (v : a+b+d = 2*q)
    (w : a+c+d = 2*r) : a = 0 := by
  omega

/-- With zero singles, even pair sums on each incident pair and the
    ordinary binary triangle force all three coefficients to vanish. -/
theorem pairs (a b c p q : ℤ) (x : 0 ≤ a) (y : 0 ≤ b) (z : 0 ≤ c)
    (xy : a+b = 2*p) (yz : b+c = 2*q) (total : a+b+c ≤ 1) :
    a = 0 ∧ b = 0 ∧ c = 0 := by
  omega

/-- The column corrections on a common list lie in the image of
    a fixed map from the node flags. -/
theorem flag_bound {U V W : Type} [AddCommGroup U] [AddCommGroup V]
    [AddCommGroup W] [Module ℝ U] [Module ℝ V] [Module ℝ W]
    [FiniteDimensional ℝ U] [FiniteDimensional ℝ W]
    (R : V →ₗ[ℝ] U) (T : W →ₗ[ℝ] U) (cols : Set U)
    (h : ∀ v ∈ cols, ∃ x y : V, ∃ a b : W, v = (R x + T a) - (R y + T b) - R (x-y)) :
    Module.finrank ℝ (Submodule.span ℝ cols) ≤ Module.finrank ℝ W := by
  apply le_trans _ (LinearMap.finrank_range_le T)
  apply Submodule.finrank_mono
  apply Submodule.span_le.mpr
  intro v hv
  obtain ⟨x, y, a, b, rfl⟩ := h v hv
  exact ⟨a-b, by rw [map_sub, map_sub]; abel⟩

#print axioms switch
#print axioms adjoints
#print axioms last
#print axioms parity
#print axioms pairs
#print axioms flag_bound

end IncidentPairs
