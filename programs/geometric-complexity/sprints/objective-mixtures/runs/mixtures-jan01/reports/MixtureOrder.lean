import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace MixtureOrder

/-- A strictly positive first level leaves room for the next perturbation. -/
theorem firstLevel {x y e m : ℝ} (he : 0 ≤ e) (hm : m ≤ y) (h : x ≤ y) :
    x + e*m ≤ (1+e)*y := by
  linarith [mul_le_mul_of_nonneg_left hm he]

/-- Preservation of the order margin when the two signed increments point
in adverse directions. -/
theorem nextLevel {x y u v q C H e m : ℝ} (he : 0 ≤ e) (hm : 0 ≤ m)
    (hq : 1 ≤ q) (hC : 0 ≤ C) (hu : u ≤ H*q) (hv : -H*q ≤ v)
    (hsize : (2+e)*H + e*m ≤ C*(e*m)) (h : x + e*m ≤ (1+e)*y) :
    C*q*x+u + e*m ≤ (1+e)*(C*q*y+v) := by
  have hq0 : 0 ≤ q := by linarith
  have h1 := mul_le_mul_of_nonneg_left h (mul_nonneg hC hq0)
  have h2 := mul_le_mul_of_nonneg_right hsize hq0
  have h3 := mul_le_mul_of_nonneg_left hv (show 0 ≤ 1+e by linarith)
  have h4 := mul_le_mul_of_nonneg_right hq (mul_nonneg he hm)
  linarith

/-- Dropping small atoms and losing price vertices each costs one margin. -/
theorem crossing {x X y a e : ℝ} (ha : 0 < a) (he : 0 < e)
    (hmiss : a ≤ x) (hhit : y ≤ (1-4*e)*a)
    (hdrop : x ≤ X + 2*e*a) (horder : X ≤ (1+e)*y) : False := by
  have h1 := mul_le_mul_of_nonneg_left hhit (show 0 ≤ 1+e by linarith)
  have h2 := mul_pos he ha
  have h3 := mul_nonneg (sq_nonneg e) ha.le
  linarith

/-- A row of the positive box obtained using a single diluted pair word. -/
theorem diluted {a t z y : ℝ} (ht : 0 < t) :
    (a/t)*((t*z-y)+y) = a*z := by
  rw [sub_add_cancel, ← mul_assoc, div_mul_cancel₀ _ ht.ne']

/-- Common scale for the transposed box with arbitrary positive columns.
Here b is the off-diagonal contribution shared by all rows. -/
theorem shared {z l b e : ℝ} (hz : l ≤ z) (hz' : z ≤ 1)
    (hb : 0 ≤ b) (hb' : b < l) (he : e ≤ 1/2) :
    0 < (z-b)/(1-e) ∧ (z-b)/(1-e) ≤ 2 ∧
      (1-e)*((z-b)/(1-e)) + b = z := by
  have h : 0 < 1-e := by linarith
  refine ⟨div_pos (by linarith) h, (div_le_iff₀ h).mpr (by linarith), ?_⟩
  rw [mul_div_cancel₀ _ h.ne', sub_add_cancel]

#print axioms firstLevel
#print axioms nextLevel
#print axioms crossing
#print axioms diluted
#print axioms shared
end MixtureOrder
