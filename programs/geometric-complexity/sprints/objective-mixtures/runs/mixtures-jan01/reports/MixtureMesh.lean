import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureMesh

/-- Any box witness is close to the actual point at a truthful code. -/
theorem box {x c z e : ℝ} (hx : |x - c| ≤ e) (hz : |z - c| ≤ e) :
    |z - x| ≤ 2 * e := by
  rw [abs_le] at hx hz ⊢
  constructor <;> linarith

/-- A violated integral inequality cannot be repaired within the chosen resolution. -/
theorem separate {gap val nearby L e : ℝ} (g : val ≤ -gap)
    (lip : nearby - val ≤ L * (2 * e)) (small : L * (2 * e) < gap) :
    nearby < 0 := by
  linarith

/-- Homothety of the negative sublevel from a negative vertex. -/
theorem homothety {a b t g : ℝ} (ha : a ≤ -g) (hb : b ≤ 0)
    (ht : 0 ≤ t) (hs : t ≤ 1) :
    t * a + (1 - t) * b ≤ -(t * g) := by
  have h := mul_le_mul_of_nonneg_left ha ht
  have j := mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hs) hb
  linarith

/-- Paying only the possible 01 word error at a support contact. -/
theorem contact {realLoss leafLoss L u : ℝ} (ok : 0 ≤ leafLoss)
    (lip : leafLoss - realLoss ≤ L * u) :
    0 ≤ realLoss + L * u := by
  linarith

/-- Any larger common dilation continues to work at a fixed vertex. -/
theorem slack {loss offset h q c γ : ℝ} (high : q ≤ h)
    (localPay : 0 ≤ loss + offset + c * (h - q)) (scale : c ≤ γ) :
    0 ≤ loss + offset + γ * (h - q) := by
  have := mul_nonneg (sub_nonneg.mpr scale) (sub_nonneg.mpr high)
  linarith

/-- At the last dyadic cut, the interpolating half-open ramp is the only ambiguity. -/
theorem ramp {x p w : ℝ}
    (h : p - w < x) (l : x < p) :
    0 < x - p + w ∧ x - p + w < w := by
  constructor <;> linarith

#print axioms box
#print axioms separate
#print axioms homothety
#print axioms contact
#print axioms slack
#print axioms ramp
end MixtureMesh
