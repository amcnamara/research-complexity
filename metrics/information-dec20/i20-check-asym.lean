import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace AsymReview

/-- Let u,v be the probabilities of the partially and fully charged
classes. Their weighted charges are 1 and 6. On the latter class
the uniform 64-outcome comparison earns a reward log2 63 for S=1. -/
theorem price (u v entropy f r g : ℝ)
    (cost : 24*u + 144*v ≤ f)
    (post : entropy ≤ u + 6*v - (3/8)*g)
    (rev : 1-entropy ≤ r) :
    1+(3/8)*g ≤ r+f/24 := by linarith

theorem gap (g : ℝ) (hg : 119/20 < g) :
    61/24 + 5/8 + 31/480 < 1+(3/8)*g := by linarith

/-- Ceil the short block size. The at most one extra short
payload above its fractional budget costs at most 96 bits. -/
theorem capped (n k h j u : ℝ) (hs : h ≤ 5*k/4+1)
    (hl : j ≤ 3/4*(n/2-k)+u) :
    n+96*h+160*j ≤ 61*n+96+160*u := by linarith

theorem power : (2:ℕ)^119 < 63^20 := by decide

#print axioms price
#print axioms gap
#print axioms capped
#print axioms power
end AsymReview
