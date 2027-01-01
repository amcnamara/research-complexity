import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace InteriorMixture

/-- Arbitrarily chosen intermediate states cannot create a diagonal hit. -/
theorem lower (a b r s e : ℝ) (hr : 0 < r) (hs : 0 < s)
    (ha : r ≤ a) (hb : s ≤ b) (hp : a*b ≤ e) (he : e < r*s) : False := by
  exact (not_lt.mpr ((mul_le_mul ha hb hs.le (hr.le.trans ha)).trans hp)) he

theorem upper (a b r s m : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (ha' : a ≤ m) (hb' : b ≤ 1)
    (hm : 0 < m) (he : m*s = r) (h : r ≤ a*b) : r ≤ a ∧ s ≤ b := by
  constructor
  · exact h.trans (by simpa using mul_le_mul_of_nonneg_left hb' ha)
  · apply le_of_mul_le_mul_left _ hm
    rw [he]
    exact h.trans (mul_le_mul_of_nonneg_right ha' hb)

theorem swing (l h x y J : ℝ) (hj : 1 < J) (rel : J*l = h)
    (hx : x ≤ l) (hy : h ≤ y) : J*x ≤ y := by
  have hh := mul_le_mul_of_nonneg_left hx (show 0 ≤ J by linarith)
  linarith

/-- Increment of a product under common positive perturbation. -/
theorem shift (a b ε : ℝ) :
    (a+ε)*(b+ε) = a*b+ε*a+ε*b+ε^2 := by ring

/-- Split the paid margin into two genuine positive terms. -/
theorem repair (f r s t m : ℝ) (hm : 0 < m)
    (hf : m ≤ f) (hr : r+t < m/4) (hs : s < m/4) :
    0 < f-m/2-r-t ∧ 0 < m/2-s ∧
      r+s+t+(f-m/2-r-t)+(m/2-s)=f := by
  constructor
  · linarith
  constructor
  · linarith
  · ring

/-- Uniform additive control of the perturbed table over all scales. -/
theorem scale (g γ D e : ℝ) (hg : 0 ≤ g) (hγ : 1 ≤ γ)
    (he : D+g ≤ e) : D+g/γ ≤ e := by
  have h : g/γ ≤ g := (div_le_iff₀ (by linarith : 0 < γ)).mpr
    (by linarith [mul_le_mul_of_nonneg_left hγ hg])
  linarith

#print axioms lower
#print axioms upper
#print axioms swing
#print axioms shift
#print axioms repair
#print axioms scale
end InteriorMixture
