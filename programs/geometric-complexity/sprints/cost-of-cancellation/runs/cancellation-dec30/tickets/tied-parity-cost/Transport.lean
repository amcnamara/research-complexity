import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TiedParity

open Finset

/-- The edge relabelling leaves the two free bits.  Reading the new
affine parity after applying it gives the old parity plus the tree flip. -/
theorem shear (x y z p q flip : Bool) :
    (((((x ^^ flip) ^^ (p && y)) ^^ (q && z)) ^^ (p && y)) ^^ (q && z)) =
      (x ^^ flip) := by
  cases x <;> cases y <;> cases z <;> cases p <;> cases q <;> cases flip <;> rfl

/-- Distance to a fixed bit pair controls the output error of XOR.
This is the corner inequality averaged in the XOR hull. -/
theorem xorCorner (x y a b : Bool) :
    ((x ^^ y) != (a ^^ b)).toNat ≤ (x != a).toNat + (y != b).toNat := by
  cases x <;> cases y <;> cases a <;> cases b <;> decide

/-- Coordinatewise conversion of a fixed negative witness into a positive
one after rounding.  No price enters the correction. -/
theorem repair (x y target u v A m : ℝ)
    (exact : v = u + target) (e₁ : |x-u| ≤ A*m) (e₂ : |y-v| ≤ A*m) :
    |x + target - y| ≤ 2*A*m := by
  rcases abs_le.mp e₁ with ⟨h₁,h₂⟩
  rcases abs_le.mp e₂ with ⟨h₃,h₄⟩
  exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- A wrong switch cannot tie even with the full fractional allowance. -/
theorem select {I : Type} [Fintype I]
    (r loss out : I → ℝ) (d A E : ℝ)
    (hd : 0 ≤ d) (ha : 0 < A) (he : 0 < E)
    (margin : E / 4 ≤ ∑ j, r j * loss j)
    (norm : ∑ j, |r j| ≤ d+1)
    (close : ∀ j, |out j| ≤ 3*A*E) :
    0 < ∑ j, r j * (16*A*(d+1)*loss j + out j) := by
  have h : ∑ j, -(3*A*E)*|r j| ≤ ∑ j, r j * out j := by
    apply sum_le_sum
    intro j _
    have h₀ : |r j*out j| ≤ |r j| *(3*A*E) := by
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (close j) (abs_nonneg _)
    linarith [(abs_le.mp h₀).1]
  rw [← mul_sum] at h
  have haE : 0 < 3*A*E := by
    exact mul_pos (mul_pos (by norm_num) ha) he
  have haD : 0 < A*(d+1) := mul_pos ha (by linarith)
  simp_rw [show ∀ j, r j * (16*A*(d+1)*loss j + out j) =
    16*A*(d+1)*(r j*loss j) + r j*out j from fun j => by ring]
  rw [sum_add_distrib, ← mul_sum]
  linarith [mul_le_mul_of_nonneg_left norm haE.le,
    mul_le_mul_of_nonneg_left margin haD.le, mul_pos haD he]

/-- At the right switch the homogeneous box in (8) must disappear. -/
theorem penalty (h d L t s ρ a z : ℝ)
    (hl : d < L) (ht : 0 ≤ t) (hs : 0 ≤ s) (hr : ρ < 1)
    (cap : a ≤ (h-1)*t + d*s)
    (perturb : z ≤ t*ρ)
    (ties : 0 ≤ a - h*t + z - L*s) : t = 0 ∧ s = 0 := by
  have hp := mul_nonneg ht (sub_nonneg.mpr hr.le)
  have hq := mul_nonneg hs (sub_nonneg.mpr hl.le)
  constructor
  · by_contra hn
    linarith [mul_pos (lt_of_le_of_ne ht (Ne.symm hn)) (sub_pos.mpr hr)]
  · by_contra hn
    linarith [mul_pos (lt_of_le_of_ne hs (Ne.symm hn)) (sub_pos.mpr hl)]

#print axioms shear
#print axioms xorCorner
#print axioms repair
#print axioms select
#print axioms penalty

end TiedParity
