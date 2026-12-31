import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local steps used in the one-way single-hit estimate and the physical test. -/
namespace OrderedHits

theorem oneBit (u v : ℝ) :
    (2*((u+v)/2)^4 + u^4)/3 ≤ ((2*u^2+v^2)/3)^2 := by
  have h : 0 ≤ (u-v)^2 * ((u-v)^2 + 4*(u^2+v^2)) :=
    mul_nonneg (sq_nonneg _) (by nlinarith [sq_nonneg (u-v), sq_nonneg u, sq_nonneg v])
  linarith only [h]

/-- The tensor step uses the two fourth moments and their mixed second moment. -/
theorem tensor (a b c x y : ℝ) (ha : a ≤ x^2) (hb : b ≤ y^2) (hc : c ≤ x*y) :
    (4*a + 4*c + b)/9 ≤ ((2*x + y)/3)^2 := by
  linarith

/-- Large blocks cannot occur when each letter weighs at most one unit. -/
theorem blockMass (before letter : ℝ) (h : before < 1) (hl : letter ≤ 1) :
    before + letter < 2 := by linarith

theorem window (prior current pay z : ℝ)
    (h : prior + pay ≤ current) (hs : current - pay < z) :
    prior < z := by linarith

theorem crossed (endPrice startPrice slack loss : ℝ)
    (hs : 0 ≤ slack) (h : endPrice ≤ startPrice) (hx : startPrice * slack ≤ loss) :
    endPrice * slack ≤ loss :=
  le_trans (mul_le_mul_of_nonneg_right h hs) hx

theorem surplus (rival targetLoss negLoss : ℝ)
    (h : targetLoss + negLoss ≤ rival) (hunit : targetLoss = 1) :
    1 + negLoss ≤ rival := by linarith

theorem fewerPredecessors (size cutoff sample : ℝ)
    (hs : size < cutoff) (hp : 2*cutoff*sample = 1)
    (hn : 0 ≤ sample) :
    sample / 2 ≤ sample * (1 - size * sample) := by
  have h : size * sample ≤ cutoff * sample := mul_le_mul_of_nonneg_right hs.le hn
  apply le_trans (le_of_eq (by ring : sample / 2 = sample * (1/2)))
  exact mul_le_mul_of_nonneg_left (by linarith) hn

#print axioms oneBit
#print axioms tensor
#print axioms blockMass
#print axioms window
#print axioms crossed
#print axioms surplus
#print axioms fewerPredecessors
end OrderedHits
