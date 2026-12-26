import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Unit price of the extra reward. eps denotes 1/N. -/
namespace ResidualPrice
noncomputable section

theorem largeMass (A B e eps z : ℝ)
    (Aeq : A = B+e) (e1 : e ≤ 1)
    (size : 1 ≤ B) (p : 0 ≤ eps) (small : eps ≤ z)
    (paired : e^2 + 2*e*B ≤ 1 + 2*A*eps) :
    e*B ≤ 1/2 + 2*z*B := by
  have upper : A*eps ≤ 2*B*eps :=
    mul_le_mul_of_nonneg_right (by linarith) p
  have b0 : 0 ≤ B := by linarith
  nlinarith only [paired, sq_nonneg e, upper, mul_le_mul_of_nonneg_left small b0]

/-- r is the light mass outside the dominant partner.
The max in the conditional premise is the negative part of e. -/
theorem unit (A B e eps z J : ℝ)
    (Aeq : A = B+e) (B0 : 0 ≤ B) (e1 : e ≤ 1)
    (pos : 0 ≤ eps) (small : eps ≤ z) (tiny : z ≤ 1/64)
    (paired : e^2 + 2*e*B ≤ 1 + 2*A*eps)
    (reward0 : 0 ≤ J) (reward : J ≤ 2*z*B)
    (partner : 1 ≤ B → 1 ≤ 8*z*B → ∃ r : ℝ,
        r*B ≤ 2*B*max (-e) 0 + 1 + 2*A*eps ∧
        J ≤ 1 + z*(3*r + max (-e) 0)) :
    e + (1-8*z)*J ≤ 1+2*eps := by
  have z0 : 0 ≤ z := pos.trans small
  have damp : (1-8*z)*J ≤ J := by nlinarith
  rcases le_total B 1 with b | b
  · have rb : J ≤ B/2 := by nlinarith
    rcases le_total e (1/2) with em | em
    · linarith
    have a : A ≤ 2 := by linarith
    have low : 1 - e^2 ≥ B-4*eps := by
      nlinarith only [paired, mul_le_mul_of_nonneg_right a pos,
        mul_le_mul_of_nonneg_right em B0]
    nlinarith only [low, rb, damp, sq_nonneg (1-e)]
  have eb := largeMass A B e eps z Aeq e1 b pos small paired
  have bp : 0 < B := by linarith
  rcases le_total (8*z*B) 1 with hz | hz
  · have eh : e ≤ 1/2 + 2*z := by
      apply le_of_mul_le_mul_right _ bp
      nlinarith only [eb, b]
    linarith
  obtain ⟨r, budget, pay⟩ := partner b hz
  have ebound : e ≤ 6*z := by
    apply le_of_mul_le_mul_right _ bp
    linarith only [eb,hz]
  have upper : A*eps ≤ 2*B*eps := mul_le_mul_of_nonneg_right (by linarith) pos
  have rest : r ≤ 2*max (-e) 0 + 12*z := by
    apply le_of_mul_le_mul_right _ bp
    nlinarith only [budget, hz, upper, mul_le_mul_of_nonneg_left small B0]
  have adj : e + max (-e) 0 ≤ 6*z := by
    rcases le_total (-e) 0 with h|h
    · rw [max_eq_right h]; linarith
    rw [max_eq_left h]; linarith
  have j : J ≤ 1+7*z*max (-e) 0 + 36*z^2 := by
    nlinarith only [pay, mul_le_mul_of_nonneg_left rest z0]
  have a : 0 ≤ 1-8*z := by linarith
  have v : 0 ≤ 7*z*max (-e) 0 + 36*z^2 := by
    have := mul_nonneg z0 (le_max_right (-e) 0)
    nlinarith
  have v1 : 7*z*max (-e) 0 ≤ max (-e) 0 := by
    nlinarith only [mul_le_mul_of_nonneg_right (show 7*z ≤ 1 by linarith)
      (le_max_right (-e) 0)]
  nlinarith only [mul_le_mul_of_nonneg_left j a, mul_nonneg z0 v, v1, adj, pos,
    mul_le_mul_of_nonneg_left tiny z0]

/-- Loss from light deficits and reduced additions cannot cancel the
strict gain at the original heavy cap. All values scaled by D. -/
theorem target (s v z J G L : ℝ)
    (s0 : 0 ≤ s) (v0 : 0 ≤ v) (small : z ≤ 1/64) (z0 : 0 ≤ z)
    (reward : G - z*(3*s+v) ≤ J) :
    L+(1-8*z)*G ≤ (L+2*s+v)+(1-8*z)*J := by
  have a : 0 ≤ 1-8*z := by linarith
  have b : 0 ≤ z*(3*s+v) := mul_nonneg z0 (by linarith)
  nlinarith only [mul_le_mul_of_nonneg_left reward a, mul_nonneg z0 b, s0,v0,
    mul_le_mul_of_nonneg_right small (by linarith : 0 ≤ 3*s+v)]

end
end ResidualPrice
#print axioms ResidualPrice.largeMass
#print axioms ResidualPrice.unit
#print axioms ResidualPrice.target
