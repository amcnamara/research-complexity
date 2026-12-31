import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Scalar checks for exact subtraction of all active groups. -/
namespace ApexCollapse

def width (z k E : ℝ) := max 0 (z-16*k*E)
def mask (u z k E : ℝ) :=
  min (width z k E) (max 0 (2*z - 8*|u-z|))

theorem in_band {u z k E : ℝ} (hk : 2 ≤ k) (hE : 0 ≤ E)
    (hs : 16*k*E < z) (hu : |u-z| ≤ E) :
    mask u z k E = width z k E := by
  have hv := mul_le_mul_of_nonneg_right hk hE
  unfold mask width
  rw [max_eq_right (by linarith : 0 ≤ z-16*k*E)]
  exact min_eq_left (le_trans (by linarith : z - 16*k*E ≤ 2*z - 8*|u-z|)
    (le_max_right _ _))

theorem outside {u z k E : ℝ} (hu : z/4 ≤ |u-z|) :
    mask u z k E = 0 := by
  have hz : 2*z - 8*|u-z| ≤ 0 := by linarith
  rw [mask, max_eq_left hz, width, min_eq_right (le_max_left _ _)]

theorem near_pair {z k E f : ℝ} (hk : 2 ≤ k) (hE : 0 ≤ E)
    (hs : 16*k*E < z) (hf : 2*z-8*E ≤ f) :
    min (width z k E) (max 0 (f-E)) = width z k E := by
  have := mul_le_mul_of_nonneg_right hk hE
  rw [width, max_eq_right (by linarith : 0 ≤ z-16*k*E)]
  exact min_eq_left (le_trans (by linarith : z-16*k*E ≤ f-E) (le_max_right _ _))

theorem leading {z v k E : ℝ} (hk : 2 ≤ k) (hE : 0 ≤ E)
    (hs : 16*k*E < z) (hd : 2*z - 2*(v-z) ≤ E) :
    min (width z k E) (max 0 (4*(v-z)-z)) = width z k E := by
  have := mul_le_mul_of_nonneg_right hk hE
  rw [width, max_eq_right (by linarith : 0 ≤ z-16*k*E)]
  exact min_eq_left (le_trans (by linarith : z-16*k*E ≤ 4*(v-z)-z)
    (le_max_right _ _))

theorem nonleading {z v k E : ℝ} (hk : 2 ≤ k) (hE : 0 ≤ E)
    (hs : 16*k*E < z) (hd : v-z ≤ E) :
    min (width z k E) (max 0 (4*(v-z)-z)) = 0 := by
  have := mul_le_mul_of_nonneg_right hk hE
  rw [max_eq_left (by linarith : 4*(v-z)-z ≤ 0), width, min_eq_right (le_max_left _ _)]

/-- Removing all but one of r members pays a full squared coefficient. -/
theorem removal {k r z E : ℝ} (hr : 2 ≤ r) (hk : r ≤ k) (hE : 0 ≤ E) :
    (1-r)^2*(z-16*k*E) ≤
    (r-1)*(-(z+E) + r/2*(2*z-9*E) - 2*k*E) := by
  have h₁ : 0 ≤ (16*k*(r-1) - (1+9*r/2+2*k)) := by
    linarith [mul_nonneg (by linarith : 0 ≤ k) (by linarith : 0 ≤ r-2)]
  have h₂ := mul_nonneg (mul_nonneg (by linarith : 0 ≤ r-1) hE) h₁
  linarith

theorem empty {k z E : ℝ} (hk : 2 ≤ k) (hE : 0 ≤ E) :
    (1-(0:ℝ))^2*(z-16*k*E) ≤ z-2*k*E := by
  linarith [mul_nonneg (by linarith : 0 ≤ k) hE]

/-- An earlier smaller block disables the later moves on ordered probes. -/
def cap (c b : ℝ) := min c (2*max 0 (c-8*b))

theorem weak_cap {c b : ℝ} (hc : 0 ≤ c) (hb : 0 ≤ b) (hl : c ≤ 2*b) :
    cap c b = 0 ∧ max 0 (c-4*b) = 0 := by
  rw [cap, max_eq_left (by linarith : c-8*b ≤ 0), mul_zero,
      min_eq_right hc, max_eq_left (by linarith : c-4*b ≤ 0)]
  exact ⟨rfl, rfl⟩

theorem strong_cap {c b : ℝ} (hb : 0 ≤ b) (hl : 16*b ≤ c) :
    cap c b = c ∧ 2*b ≤ (c-4*b)-2*b := by
  rw [cap, max_eq_right (by linarith : 0 ≤ c-8*b), min_eq_left (by linarith)]
  exact ⟨rfl, by linarith⟩

#print axioms in_band
#print axioms outside
#print axioms near_pair
#print axioms leading
#print axioms nonleading
#print axioms removal
#print axioms empty
#print axioms weak_cap
#print axioms strong_cap
end ApexCollapse
