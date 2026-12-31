import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar implications for the test of actual switching. -/
namespace Cooccurrence

theorem uphill (d a b y q w e : ℝ) :
    (d - (b + e*y)) + (3/4:ℝ)*((b - e*y) - a) +
    (1/4:ℝ)*((b - e*y) - b) + (q-w*e*y) +
    (1/4-(2+w)*e)*(0-y) =
    d - (3/4:ℝ)*a - (1/4:ℝ)*b + q - (1/4:ℝ)*y := by
  ring

theorem remainder (w e : ℝ) (h : (2+w)*e ≤ 1/128) :
    0 ≤ 1/4-(2+w)*e := by linarith

theorem convex_budget (w n k : ℝ) (hn : 1 ≤ n) (hw : w+2 ≤ n)
    (hk : k = 16*n) : 4 * (2+w+1/4) ≤ k := by linarith

theorem mixed_column (q c p : ℝ) :
    (3/4:ℝ)*(q+p) + (1/4:ℝ)*(q+4*(c-p)+p) = q+c := by ring

theorem common_share (a b : ℝ) (hb : 0 ≤ b) :
    (3/4:ℝ)*a ≤ (3/4:ℝ)*a + (1/4:ℝ)*b := by linarith

theorem retention (total discarded : ℝ) (ht : total = (3/4)*(3/4))
    (hd : discarded ≤ 1/2) : 1/16 ≤ total-discarded := by linarith

theorem crossed (w s u v d : ℝ) (hw : w = v*s) (hs : 0 ≤ s)
    (hr : v ≤ u) (hd : u*s ≤ d) : w ≤ d := by
  rw [hw]
  exact le_trans (mul_le_mul_of_nonneg_right hr hs) hd

theorem heavy_total (g low high n m : ℝ) (h : g = low + high)
    (hg : n*m/32 ≤ g) (hl : low ≤ n*m/64) : n*m/64 ≤ high := by
  linarith

theorem heavy_count (n m h : ℝ) (hn : 0 < n) (hh : n*m/64 ≤ n*h) :
    m/64 ≤ h := by
  apply le_of_mul_le_mul_left _ hn
  linarith

#print axioms uphill
#print axioms remainder
#print axioms convex_budget
#print axioms mixed_column
#print axioms common_share
#print axioms retention
#print axioms crossed
#print axioms heavy_total
#print axioms heavy_count
end Cooccurrence
