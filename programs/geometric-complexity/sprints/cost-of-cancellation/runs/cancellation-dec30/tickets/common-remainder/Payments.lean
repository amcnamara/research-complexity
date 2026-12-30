import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CommonRemainder

/-- The two copies hide the old factor at either translated gate input. -/
theorem hide (v₀ v₁ f g p q : ℝ) (mass : p + q = 1) :
    v₀ * (p*(1-g)) + (v₀+f)*(p*g) + v₁*(q*(1-g)) + (v₁+f)*(q*g)
      = v₀*p + v₁*q + f*g := by
  rw [show q = 1-p by linarith]
  ring

/-- Every feasible four-way split projects into the product system. -/
theorem project (a b c d : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hd : 0 ≤ d) (mass : a+b+(c+d) = 1) :
    0 ≤ a+b ∧ 0 ≤ c+d ∧ 0 ≤ b+d ∧ b+d ≤ 1 := by
  constructor
  · exact add_nonneg ha hb
  constructor
  · exact add_nonneg hc hd
  exact ⟨add_nonneg hb hd, by linarith⟩

/-- Every product point has a presentation in the coupled lift. -/
theorem lift (p q g : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (mass : p+q = 1)
    (lo : 0 ≤ g) (hi : g ≤ 1) :
    0 ≤ p*(1-g) ∧ 0 ≤ p*g ∧ 0 ≤ q*(1-g) ∧ 0 ≤ q*g ∧
    p*(1-g)+p*g = p ∧ q*(1-g)+q*g = q ∧ p*g+q*g = g := by
  refine ⟨mul_nonneg hp (sub_nonneg.mpr hi), mul_nonneg hp lo,
          mul_nonneg hq (sub_nonneg.mpr hi), mul_nonneg hq lo,
          by ring, by ring, ?_⟩
  rw [← add_mul, mass, one_mul]

/-- On one true winning input the first variable has positive slack.
At every optimal dual, the shared reduced cost must vanish. -/
theorem forced (p g q f : ℝ) (hp : 1 ≤ p) (hg : g ≤ 1/2)
    (zero : q * (p*(1-g)) = 0) (cost : 0 ≤ q+f) :
    q = 0 ∧ 0 ≤ f := by
  have h : 0 < p*(1-g) := mul_pos (by linarith) (by linarith)
  have hq : q = 0 := (mul_eq_zero.mp zero).resolve_right (ne_of_gt h)
  exact ⟨hq, by linarith⟩

/-- A pairing with the lifted row is controlled even for a signed test. -/
theorem augmented (K B d m a : ℝ) (hK : 0 ≤ K) (hd : 1/32 ≤ d)
    (hn : 0 ≤ m) (ha : |a| ≤ B) :
    2*K*|a| ≤ 64*K*B*d + m := by
  have hb := (abs_nonneg a).trans ha
  linarith [mul_le_mul_of_nonneg_left ha hK, mul_le_mul_of_nonneg_left hd (mul_nonneg hK hb)]

/-- Near either sign, one of the two nonterminal slacks can fund (24). -/
theorem signal (u : ℝ) (hu : u ≤ -49/100 ∨ 149/100 ≤ u) :
    49/100 ≤ max 0 (-u) + max 0 (u-1) := by
  rcases hu with h | h
  · linarith [le_max_right (0:ℝ) (-u), le_max_left (0:ℝ) (u-1)]
  · linarith [le_max_left (0:ℝ) (-u), le_max_right (0:ℝ) (u-1)]

/-- Shifted all-word decomposition after the common amount is reserved. -/
theorem cap (d total reward penalty payments : ℝ) (h : total ≤ d) :
    penalty - reward + payments + d =
    max (d-total) 0 + penalty + (total-reward) + payments := by
  rw [max_eq_left (sub_nonneg.mpr h)]
  ring

#print axioms hide
#print axioms project
#print axioms lift
#print axioms forced
#print axioms augmented
#print axioms signal
#print axioms cap
end CommonRemainder
