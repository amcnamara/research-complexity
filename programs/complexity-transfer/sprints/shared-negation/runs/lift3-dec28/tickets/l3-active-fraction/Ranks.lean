import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ActiveBank
open Finset

theorem legalShift (n p b t c : ℤ) (lag : 0 ≤ t) (left : b+t ≤ p)
    (right : p+(b+t) ≤ n) (neg : -b ≤ c) (pos : c ≤ b) :
    0 ≤ p+t-c ∧ p-(b+t) ≤ p+t-c ∧ p+t-c ≤ p+(b+t) ∧ p+t-c ≤ n := by
  omega

/-- For a single coordinate of all directions together. No independence premise. -/
theorem adjust {I : Type} (T : Finset I) (a c : I → ℤ) (p t : ℤ) :
    (∑ i ∈ T, c i * a i) + (∑ i ∈ T, (p+t-c i) * a i) =
      (∑ i ∈ T, p * a i) + t * ∑ i ∈ T, a i := by
  rw [← sum_add_distrib, mul_sum, ← sum_add_distrib]
  refine sum_congr rfl ?_
  intro i _
  ring

theorem chainRise (p q lag V x : ℤ) (hlag : 0 ≤ lag) (step : p+2*lag ≤ q)
    (presence : 1 ≤ V) :
    x+p*V+lag ≤ x+(p+lag)*V ∧ x+(p+lag)*V+lag ≤ x+q*V := by
  have hv := mul_nonneg hlag (sub_nonneg.mpr presence)
  have hh := mul_le_mul_of_nonneg_right step (show 0 ≤ V by omega)
  constructor <;> nlinarith

theorem prune (n r s e σ Δ : ℕ)
    (boundary : σ*n ≤ 4*(Δ*e+r))
    (removed : 4*r ≤ σ*s) (first : 8*s ≤ 5*n)
    (few : 32*Δ*e < 3*σ*n) : False := by
  nlinarith [Nat.mul_le_mul_left σ first]

#print axioms legalShift
#print axioms adjust
#print axioms chainRise
#print axioms prune
end ActiveBank
