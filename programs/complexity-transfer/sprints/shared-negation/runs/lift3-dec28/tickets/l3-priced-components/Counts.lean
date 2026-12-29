import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic

namespace PricedComponents

/-- An additive residue on the small deficits separates the dominated profiles. -/
theorem decode {G : Type} [AddCommGroup G] {a b c d e : G}
    (hx : a + d = c) (hy : b + e = c) (he : a = b) : d = e := by
  subst b
  exact add_left_cancel (hx.trans hy.symm)

theorem omitted (n k r x : ℕ) (full : r + x = k) (bound : k ≤ n) :
    n ≤ r + (n-k) ↔ x = 0 := by
  omega

theorem hit {P v h t ρ D : ℝ}
    (hv : 0 < v) (hh : 0 ≤ h) (stars : v*t ≤ D)
    (cuts : h*ρ ≤ D+h*t) (hosts : P = 16*v) :
    h*ρ/(1+16*h/P) ≤ D := by
  have hp : 0 < P := by linarith
  have den : 0 < 1+16*h/P :=
    add_pos_of_pos_of_nonneg one_pos (div_nonneg (by linarith) hp.le)
  apply (div_le_iff₀ den).mpr
  rw [mul_add, mul_one, ← mul_div_assoc]
  have q : h*t ≤ D*(16*h)/P := by
    apply (le_div_iff₀ hp).mpr
    rw [hosts]
    linarith [mul_le_mul_of_nonneg_right stars hh]
  linarith

#print axioms decode
#print axioms omitted
#print axioms hit

end PricedComponents
