import Mathlib.Algebra.Module.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AggregateOrder

variable {G : Type} [AddCommGroup G]

/-- Reduction of the three global relations in the lifted presentation.
This works in every abelian group, including the presented quotient. -/
theorem threeRows (k u : ℤ) (h : 2*k + 5*u = 1) (a b c : G) :
    (k • a + u • (a+b+c) = 0 ∧ k • b + u • (a+b+c) = 0 ∧
      (2*k) • c + u • (a+b+c) = 0) ↔
    (a+b+c = 0 ∧ k • a = 0 ∧ k • b = 0) := by
  have rearrange (d : G) :
      (2*k + 5*u) • (a+b+c) = (2 : ℤ) • (k • a + u • d) +
        (2 : ℤ) • (k • b + u • d) + ((2*k) • c + u • d) +
        (5*u) • ((a+b+c) - d) := by
    simp only [add_smul, smul_sub, smul_add, mul_smul]
    abel
  constructor
  · rintro ⟨ha, hb, hc⟩
    have z := rearrange (a+b+c)
    rw [h, one_smul, ha, hb, hc, sub_self] at z
    simp only [smul_zero, add_zero] at z
    rw [z, smul_zero, add_zero] at ha hb
    exact ⟨z, ha, hb⟩
  · rintro ⟨hz, ha, hb⟩
    have hc : k • c = 0 := by
      have h' := congrArg (fun x : G => k • x) hz
      simpa only [smul_add, ha, hb, zero_add, smul_zero] using h'
    simp only [hz, ha, hb, mul_smul, hc, smul_zero, add_zero, and_self]

/-- A supplied integer product sum is recovered using old singles
and the maximum of the lifted XOR orders. -/
theorem recover (x y t d : ℤ) (h : d = 1 + 120*(x+y-2*t)) :
    120*(x+y) + 1 - d = 240*t := by omega

#print axioms threeRows
#print axioms recover
end AggregateOrder
