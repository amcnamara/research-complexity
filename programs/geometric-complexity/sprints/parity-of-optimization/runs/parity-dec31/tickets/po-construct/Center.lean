import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/- The common center and the modular accounting of one exposed segment.
   Counts z, m, h are interpreted as integers with nonnegative constraints. -/
namespace BankCenter

def score (m z : ℤ) := (2*m-1)*z - z*(z-1)

theorem common (m z : ℤ) :
    score m z = m^2 - (z-m)^2 ∧
    score m z + m^2 - 2*m*z = m^2 - z^2 := by
  unfold score
  constructor <;> ring

theorem priceGap (m : ℤ) (hm : 0 < m) :
    m^2 < (2*m)*(2*m-1) := by
  have h : 1 ≤ m := by omega
  nlinarith

/-- At integer scale b greater than one, perturb selected singles by one and all
    other nonanchor singles by minus one. Their overlap with the target is h. -/
theorem isolated (m z h b : ℤ) (hb : 1 < b) (hz : 0 ≤ z) (hx : h ≤ m) (hy : h ≤ z) :
    (b * score m z + 2*h - z ≤ b*m^2 + m) ∧
    (b * score m z + 2*h - z = b*m^2 + m ↔ z = m ∧ h = m) ∧
    (b * (score m z + m^2 - 2*m*z) + m + 2*h - z ≤ b*m^2 + m) ∧
    (b * (score m z + m^2 - 2*m*z) + m + 2*h - z = b*m^2 + m → z = 0) := by
  have t : 0 ≤ b*(z-m)^2 := mul_nonneg (by omega) (sq_nonneg _)
  have u : b*z^2 ≥ 2*z := by
    have nonneg : 0 ≤ z*(z-1) := by
      by_cases he : z = 0
      · simp [he]
      exact mul_nonneg hz (by omega)
    nlinarith [mul_nonneg (show 0 ≤ b-2 by omega) (sq_nonneg z)]
  rw [(common m z).2, (common m z).1]
  refine ⟨by linarith, ⟨fun eq => ?_, ?_⟩, by linarith, fun eq => ?_⟩
  · constructor <;> linarith
  · rintro ⟨rfl,rfl⟩
    ring
  · linarith

/-- With point or even-length children a hull of odd length must take
    its extremes from opposite children. Positions are primitive lattice units. -/
theorem opposite (a b c d : ℤ)
    (first : (b-a)%2 = 0) (second : (d-c)%2 = 0)
    (odd : (max b d - min a c)%2 = 1) :
    (a < c ∧ b < d) ∨ (c < a ∧ d < b) := by
  omega

theorem jump (lo hi axis base : ℤ) (odd : (hi-lo)%2 = 1) :
    ((base + hi*axis) - (base + lo*axis))%2 = axis%2 := by
  rw [show (base + hi*axis) - (base + lo*axis) = (hi-lo)*axis by ring]
  rw [Int.mul_emod, odd, one_mul, Int.emod_emod]

#print axioms common
#print axioms priceGap
#print axioms isolated
#print axioms opposite
#print axioms jump
end BankCenter
