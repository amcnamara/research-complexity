import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace TransitiveSeed

/-- Repeated use of an outer word. The second moment of a cloud
average has diagonal bound J/N and off-diagonal bound K. -/
theorem cloud (N J K diag cross : ℝ) (hn : 1 ≤ N)
    (hk : 0 ≤ K) (hd : diag ≤ J) (hc : cross ≤ K) :
    (N*diag + N*(N-1)*cross)/(N*N) ≤ J/N + K := by
  have hp : 0 < N := by linarith
  rw [div_le_iff₀ (mul_pos hp hp)]
  have h : (J/N+K)*(N*N) = N*J+N*N*K := by field_simp; ring
  rw [h]
  have g := mul_le_mul_of_nonneg_left hc
    (mul_nonneg hp.le (sub_nonneg.mpr hn))
  linarith [mul_le_mul_of_nonneg_left hd hp.le, mul_nonneg hp.le hk]

/-- Independent cloud averaging cancels the square of the mean. -/
theorem groups (M mean second bound : ℝ) (hm : 0 < M) (h : second ≤ bound) :
    (M*second + M*(M-1)*mean^2)/(M*M) - mean^2 ≤ bound/M := by
  have he : (M*second + M*(M-1)*mean^2)/(M*M) - mean^2 =
      (second-mean^2)/M := by field_simp; ring
  rw [he]
  exact div_le_div_of_nonneg_right (by linarith [sq_nonneg mean]) hm.le

/-- Conditional entropy sum at one sampled coordinate. -/
theorem pairPrice (hX hS hZ hx hs hz : ℝ) :
    (hX+hS+hZ)-(hx+hs+hz) =
      (hX-hx)+(hS-hs)+(hZ-hz) := by ring

/-- Separate preliminary label constraint from total rate. -/
theorem outer (F R C joint first orient : ℝ)
    (h : joint = F+R+C) (chain : joint = first + orient)
    (data : F ≤ orient) : first ≤ R+C := by linarith

#print axioms cloud
#print axioms groups
#print axioms pairPrice
#print axioms outer
end TransitiveSeed
