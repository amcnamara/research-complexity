import Mathlib.Data.Real.Basic
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Clearing the scales after rounding. E = exp(sqrt(log N)),
F = E to the progression constant. -/
namespace PackingReview

/-- Enough blocks to exceed the assumed cost after losing half. -/
theorem volume (N E F u k B : ℝ) (hn : 0 ≤ N) (he : 0 < E) (hf : 0 < F)
    (hk : 0 ≤ k) (size : N ≤ u * E^5)
    (width : F * E^16 ≤ k) (count : u^2 ≤ 36 * B * k^2 * F) :
    N^2 * E^6 ≤ 36 * B * k^3 := by
  apply le_of_mul_le_mul_right _ hf
  calc
    _ ≤ (u*E^5)^2 * E^6 * F := by gcongr
    _ = u^2 * (F*E^16) := by ring
    _ ≤ u^2 * k := by gcongr
    _ ≤ (36*B*k^2*F)*k := by gcongr
    _ = _ := by ring

/-- The same count works for the smaller banks after projection.
The cover and contact constants affect how large N must be. -/
theorem quartic (N E F u k B T : ℝ) (hn : 0 ≤ N) (he : 0 < E) (hf : 0 < F)
    (hk : 0 ≤ k) (ht : 0 ≤ T)
    (size : N ≤ u * E^5) (width : k ≤ 2*F*E^16)
    (count : u^2 ≤ 36*B*k^2*F) (deleted : B*u^2 ≤ T*(4*k^2)) :
    N^4 ≤ 2304*T*F^5*E^84 := by
  calc
    _ ≤ (u*E^5)^4 := by gcongr
    _ = u^2*u^2*E^20 := by ring
    _ ≤ (36*B*k^2*F)*u^2*E^20 := by gcongr
    _ = 36*(B*u^2)*k^2*F*E^20 := by ring
    _ ≤ 36*(T*(4*k^2))*k^2*F*E^20 := by gcongr
    _ = 144*T*k^4*F*E^20 := by ring
    _ ≤ 144*T*(2*F*E^16)^4*F*E^20 := by gcongr
    _ = _ := by ring

/-- The +1 in the last pivot estimate is retained. L includes the
ceiling allowance. D may be rounded upwards independently. -/
theorem cover_room (N E m L D : ℝ) (hn : 1 ≤ N) (he : 6 ≤ E)
    (small : E^3 ≤ N) (bank : m*E^4 ≤ 3*N)
    (len : L ≤ 4*m*E+1) (codim : N^2 ≤ D*E) :
    2*N*L+1 ≤ D := by
  have ep : 0 < E := by linarith
  have np : 0 < N := by linarith
  have a : L*E^3 ≤ 13*N := by
    linarith only [mul_le_mul_of_nonneg_right len (show 0 ≤ E^3 by positivity),bank,small]
  apply le_of_mul_le_mul_right _ (show 0 < E^3 by positivity)
  have b : 27 ≤ E^2 := by nlinarith
  linarith only [mul_le_mul_of_nonneg_left a np.le, small,
    mul_le_mul_of_nonneg_left hn np.le,
    mul_le_mul_of_nonneg_left b (sq_nonneg N),
    mul_le_mul_of_nonneg_right codim (sq_nonneg E)]

#print axioms volume
#print axioms quartic
#print axioms cover_room

end PackingReview
