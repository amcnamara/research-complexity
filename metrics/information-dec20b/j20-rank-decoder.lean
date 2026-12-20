import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace IntervalDecoder

theorem net_bound (L : ℝ)
    (h : L ≤ 16 + 1/8 + 2 + 1/8 + L/8 + 1/4) : L ≤ 32 := by
  linarith

-- The estimates on the combined parameter hold before expanding the max.
theorem combinations (s e v c t m : ℝ)
    (hs : 0 ≤ s)
    (hc : c ≤ e) (ht : t ≤ s + e)
    (hb : v ≤ 32 * max c t) (hm : m ≤ v + c + e) :
    m ≤ 34 * (s + e) := by
  have h : max c t ≤ s + e := max_le (by linarith) ht
  linarith

theorem merge (err q d b n z : ℝ)
    (herr : 0 ≤ err) (hd : 0 ≤ d) (hb : 0 ≤ b)
    (hq : q ≤ err+b) (hn : n ≤ q+5*d)
    (hz : z ≤ 64*(err+q) + 65*b) :
    z+4096*n ≤ 2^15*(err+d+b) := by
  linarith

theorem payment (normLeft normTotal dA d q : ℝ)
    (hdA : 0 ≤ dA)
    (h : normLeft ≤ normTotal + 6*q)
    (h1 : 4096*dA ≤ d) (h2 : 4096*q ≤ 32*d) :
    normLeft+dA ≤ normTotal+d := by
  linarith

theorem selection (a b : ℝ) (h : a + b ≠ 0) :
    a / (a+b) * ((a+b)/2) = a/2 := by
  calc
    _ = (a / (a+b) * (a+b))/2 := by ring
    _ = a/2 := by rw [div_mul_cancel₀ a h]

theorem particle (mu H Ha candidate : ℝ) (h : 0 ≤ mu)
    (hp : 0 ≤ Ha) (hm : mu ≤ H) (ha : Ha ≤ H)
    (hc : candidate ≤ 4*65^2*Ha^2) :
    (candidate + (2^15-1)*mu^2) / 2^15 ≤ 2*H^2 := by
  have h1 : 0 ≤ (H - mu)*(H + mu) :=
    mul_nonneg (by linarith) (by linarith)
  have h2 : 0 ≤ (H - Ha)*(H + Ha) :=
    mul_nonneg (by linarith) (by linarith)
  linarith [sq_nonneg H]

#print axioms net_bound
#print axioms combinations
#print axioms merge
#print axioms payment
#print axioms selection
#print axioms particle
end IntervalDecoder
