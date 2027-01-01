import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace RadialGerm

/-- Along the initial segment only tied vertices can win.
    Subtracting the minimum on these vertices gives this row formula. -/
theorem initial (M s T T' h loss a : ℝ) :
    ((1-s)*a+s*loss) + M*((1-s)*T+s*T'-s*h) =
       (1-s)*(a+M*T)+s*(loss + M*(T'-h)) := by ring

theorem vanishing (a t m : ℝ) (ha : 0 ≤ a) (ht : 0 ≤ t)
    (hm : 0 < m) (h : a + m*t = 0) : a = 0 ∧ t = 0 := by
  have hmt : 0 ≤ m*t := mul_nonneg hm.le ht
  have hz : m*t = 0 := by linarith
  exact ⟨by linarith, (mul_eq_zero.mp hz).resolve_left hm.ne'⟩

/-- Pay any one signed coordinate using the two nonnegative rows
    arising from the symmetric interval at its base value. -/
theorem interval (a b r s : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hs : |s| ≤ r) :
    0 ≤ a*(r+s) ∧ 0 ≤ b*(r-s) ∧
      a*(r+s)+b*(r-s) = (a+b)*r + (a-b)*s := by
  rcases abs_le.mp hs with ⟨hl, hu⟩
  exact ⟨mul_nonneg ha (by linarith), mul_nonneg hb (by linarith), by ring⟩

#print axioms initial
#print axioms vanishing
#print axioms interval
end RadialGerm
