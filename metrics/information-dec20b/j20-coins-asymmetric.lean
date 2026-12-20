import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AsymmetricReveal

/-- The squared gap between the two display phases, before rounding. -/
theorem scatter (u a b c d m : ℝ)
    (re : u*a+(1-u)*c=m) (im : u*b+(1-u)*d=0) :
    u*(a^2+b^2)+(1-u)*(c^2+d^2)-m^2 =
    u*(1-u)*((a-c)^2+(b-d)^2) := by
  rw [← re]
  have h := congrArg (fun z : ℝ => z^2) im
  dsimp only at h
  linarith

/-- Projecting onto the common vector can be charged at smaller mass. -/
theorem reduce (e₀ e₁ e₂ p q ε : ℝ) :
    -(e₀-ε*(1-p))+(e₁-ε*p*q)+(e₂-ε*p*(1-q)) =
    -e₀+e₁+e₂-ε*(2*p-1) := by ring

theorem keep (a b c p q ε e₀ e₁ e₂ : ℝ)
    (row : (1-p)*a+p*q*b+p*(1-q)*c=0) :
    (e₀-ε*(1-p))*a+(e₁-ε*p*q)*b+(e₂-ε*p*(1-q))*c =
    e₀*a+e₁*b+e₂*c := by
  linarith [congrArg (fun t : ℝ => ε*t) row]

theorem weight (γ d : ℝ) :
    γ+(1-γ)*(1-d)^2 = 1-(1-γ)*d*(2-d) := by ring

/-- In the second moment under a forced display, the quotient
of the label weight by the status weight is 1/(1-p). -/
theorem display (p r t : ℝ) (odds : r*(1-p)=p) (lab : t*p=1) :
    t*r*(1-p)=1 := by rw [mul_assoc,odds,lab]

#print axioms scatter
#print axioms reduce
#print axioms keep
#print axioms weight
#print axioms display
end AsymmetricReveal
