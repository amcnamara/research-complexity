import Mathlib.LinearAlgebra.LinearIndependent.Defs
import Mathlib.Algebra.Module.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CenteredCoordinates
open Finset

theorem direct_loss (s t j : ℤ) (hs : s = 0 ∨ s = 1) (ht : t = 0 ∨ t = 1) :
    2*(t*(1-s)+(s-t)*j)+j*(j-1) = (s-t+j)*(s-1-t+j) := by
  rcases hs with rfl|rfl <;> rcases ht with rfl|rfl <;> ring

/-- A strictly exposed auxiliary label stays strict when the centered
    direction is rescaled inside the uniform neighborhood. -/
theorem centered (a b r s t : ℝ) (lt : b < a) (ht : 0 < t) :
    r+t*(b-s) < r+t*(a-s) := by
  exact add_lt_add_left (mul_lt_mul_of_pos_left (sub_lt_sub_right lt s) ht) _

/-- Cross multiplication for a pair of nonzero word forms.
    The translation along the uniform ray cancels. -/
theorem order_test (x z X Z r t : ℝ) (hX : 0 < X) (hZ : 0 < Z) (ht : 0 < t)
    (least : (r*Z+t*z)/Z ≤ (r*X+t*x)/X) :
    0 ≤ Z*x-X*z := by
  apply nonneg_of_mul_nonneg_right _ ht
  linarith [(div_le_div_iff₀ hZ hX).mp least]

theorem projected_sign (x z X Z : ℝ) (hz : 0 < Z)
    (test : 0 ≤ Z*x-X*z) : 0 ≤ x-z/Z*X := by
  rw [div_mul_eq_mul_div]
  exact sub_nonneg.mpr ((div_le_iff₀ hz).mpr (by linarith))

/-- A zero coordinate in the padded part remains zero in every
    successful integer update. -/
theorem zero_padding (v : ℤ) (a : ℝ) (ha : 0 < a)
    (bound : |a*(v : ℝ)| < a) : v = 0 := by
  rw [abs_mul, abs_of_pos ha] at bound
  have small : |(v : ℝ)| < 1 := by
    apply lt_of_mul_lt_mul_left _ ha.le
    simpa using bound
  have h : |v| < 1 := by exact_mod_cast small
  have h0 := abs_lt.mp h
  omega

section Basis
variable {E Y I : Type*} [AddCommGroup E] [Module ℝ E]
  [AddCommGroup Y] [Module ℝ Y] [Fintype I]

/-- Formal lifting of a chart direction onto the chosen word plane. -/
theorem lift_direction (A : E →ₗ[ℝ] Y) (c : E →ₗ[ℝ] ℝ) (e v : E)
    (ae : A e = 0) (ce : c e = 1) :
    A (v - c v • e) = A v ∧ c (v - c v • e) = 0 := by
  simp [map_sub, map_smul, ae, ce]

/-- The center and the lifted rays are linearly independent. -/
theorem uniqueness (A : E →ₗ[ℝ] Y) (c : E →ₗ[ℝ] ℝ) (e : E) (u : I → E)
    (ae : A e = 0) (ce : c e = 1)
    (ind : LinearIndependent ℝ (fun i => A (u i)))
    (b : ℝ) (a : I → ℝ) (zero : b • e + ∑ i, a i • u i = 0) :
    b = 0 ∧ ∀ i, a i = 0 := by
  have eq := congrArg A zero
  simp only [map_add, map_smul, map_sum, ae, smul_zero, zero_add, map_zero] at eq
  have az := Fintype.linearIndependent_iff.mp ind a eq
  refine ⟨?_, az⟩
  have eq' := congrArg c zero
  simpa [az, ce] using eq'

/-- The same coordinates represent every row in the span. -/
theorem expansion (A : E →ₗ[ℝ] Y) (c : E →ₗ[ℝ] ℝ) (e w : E) (u : I → E)
    (ae : A e = 0) (ce : c e = 1)
    (ker : ∀ v, A v = 0 → ∃ t : ℝ, v = t • e)
    (cu : ∀ i, c (u i) = 0)
    (a : I → ℝ) (coord : A w = ∑ i, a i • A (u i)) :
    w = c w • e + ∑ i, a i • u i := by
  let v := w - (c w • e + ∑ i, a i • u i)
  have av : A v = 0 := by
    simp only [v, map_sub, map_add, map_smul, ae, map_sum, smul_zero, zero_add]
    exact sub_eq_zero.mpr coord
  have cv : c v = 0 := by simp [v, ce, cu, map_sum]
  obtain ⟨t,ht⟩ := ker v av
  have hz : t = 0 := by simpa [ht, ce] using cv
  apply sub_eq_zero.mp
  exact ht.trans (by rw [hz, zero_smul])
end Basis

/-- The first shifted coordinate uses a scaled old word, the old zero
    column and the auxiliary lift. -/
theorem radial (G u t α M : ℝ) (cap : α ≤ M) :
    0 ≤ M-α ∧ α*G + M*(u+t) = α*(G+u)+(M-α)*u+M*t :=
  ⟨sub_nonneg.mpr cap, by ring⟩

/-- Every other coordinate uses just the two sets of deficits. -/
theorem comparison {I : Type*} [Fintype I] (β T : I → ℝ) (c u t M : ℝ)
    (coord : c = ∑ i, β i*(T i-t)) (cap : ∑ i, β i ≤ M) :
    0 ≤ M-∑ i, β i ∧
    c + M*(u+t) = M*u + (∑ i, β i*T i) + (M-∑ i, β i)*t := by
  refine ⟨sub_nonneg.mpr cap, ?_⟩
  simp only [coord, mul_sub, sum_sub_distrib, ← sum_mul]
  ring

/-- A common normalized minimum applies on the closed chamber, since
    all nonradial word entries there have nonnegative payments. -/
theorem chamber_min {I : Type*} [Fintype I] (c value ref : ℝ) (u f : I → ℝ)
    (pos : 0 < ref) (hu : ∀ i, 0 ≤ u i) (hf : ∀ i, 0 ≤ f i)
    (pay : value = c*ref + ∑ i, u i*f i) :
    c ≤ value / ref := by
  apply (le_div_iff₀ pos).mpr
  rw [pay]
  exact le_add_of_nonneg_right (sum_nonneg fun i _ => mul_nonneg (hu i) (hf i))

theorem incompatible (m outside ρ : ℝ) (tiny : ρ < 1/2)
    (hm : 1-ρ ≤ m) (ho : outside ≤ ρ) : ¬ m ≤ outside := by
  linarith

#print axioms chamber_min
#print axioms incompatible
#print axioms direct_loss
#print axioms centered
#print axioms order_test
#print axioms projected_sign
#print axioms zero_padding
#print axioms lift_direction
#print axioms uniqueness
#print axioms expansion
#print axioms radial
#print axioms comparison
end CenteredCoordinates
