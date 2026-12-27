import Mathlib.Tactic.Linarith

/-! Integer implications for the two templates. -/
namespace JointTemplates

theorem deficit (d : ℕ) :
    129*(70+366*d) = 61*(148+774*d)+2 ∧
    (4*(70+366*d))%3 = 1 ∧
    7*(148+774*d) ≤ 15*(70+366*d) ∧
    39*(70+366*d) < 19*(148+774*d) := by omega

/-- Four of the six equal pair loads suffice. Four exceptions exhaust the price
budget and their total has to be one modulo three. -/
theorem stars {a b c d s k n : ℕ}
    (ab : s+a+b = k) (ac : s+a+c = k) (ad : s+a+d = k)
    (bc : s+b+c = k)
    (res : 3*n+(a+b+c+d) = 4*k) (modulus : (4*k)%3 = 1)
    (budget : a+b+c+d ≤ 4) :
    a = 1 ∧ b = 1 ∧ c = 1 ∧ d = 1 ∧ s+2 = k := by
  omega

/-- A common row cannot avoid the weighted penalty even if up to two
members of the balanced subcollection are removed. -/
theorem common {a x : ℕ} (size : 15 ≤ a+x)
    (joint : 73*7 ≤ 73*a + 24*x) : 19 ≤ x+2*a := by omega

#print axioms deficit
#print axioms stars
#print axioms common
end JointTemplates
