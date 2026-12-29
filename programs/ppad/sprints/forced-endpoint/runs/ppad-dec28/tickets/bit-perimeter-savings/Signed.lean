import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
From approximate probabilities of single observed values to a bound on all
physical answers. Probabilities, including the truncated law, are rational.
This file takes the likelihood and geometric hypotheses as premises.
-/
namespace Perimeter
open Finset
noncomputable section

/-- f and g are the one-site likelihoods averaged over leaves.
    d bounds the scaled errors at this particular transcript. -/
structure Local (k J P R d : ℚ) where
  pp : ℚ
  pn : ℚ
  pt : ℚ
  rp : ℚ
  rn : ℚ
  rt : ℚ
  f : ℚ
  g : ℚ
  left : P = pp + pn + pt
  right : R = rp + rn + rt
  posSmall : |k * (J * pp - f)| ≤ d
  negSmall : |k * (J * pn - g)| ≤ d
  posLarge : |J * rp - k * f| ≤ d
  negLarge : |J * rn - (k + 1) * g| ≤ d
  extra : |g| ≤ d
  tail : |J * (k * pt - rt)| ≤ d

theorem cancel {k J P R d : ℚ} (h : Local k J P R d) :
    |J * (k * P - R)| ≤ 6 * d := by
  simp only [h.left, h.right]
  obtain ⟨a,b⟩ := abs_le.mp h.posSmall
  obtain ⟨c,e⟩ := abs_le.mp h.negSmall
  obtain ⟨f,g⟩ := abs_le.mp h.posLarge
  obtain ⟨i,j⟩ := abs_le.mp h.negLarge
  obtain ⟨l,m⟩ := abs_le.mp h.extra
  obtain ⟨u,v⟩ := abs_le.mp h.tail
  exact abs_le.mpr ⟨by linarith only [a,c,g,j,m,u], by linarith only [b,e,f,i,l,v]⟩

variable {B T : Type} [Fintype B] [Fintype T]

def mass (w : B → ℚ) (hit : B → T → ℚ) (t : T) : ℚ :=
  ∑ b, w b * hit b t

/-- A control can have many answers of either sign. -/
theorem signed (w : B → ℚ) (hit : B → T → ℚ) (s : T → ℚ)
    (norm : ∑ b, w b = 1) (total : ∀ b, ∑ t, s t * hit b t = 1) :
    ∑ t, s t * mass w hit t = 1 := by
  simp only [mass, mul_sum]
  rw [sum_comm]
  refine Eq.trans ?_ norm
  apply sum_congr rfl
  intro b _
  calc
    _ = ∑ t, w b * (s t * hit b t) := by
      apply sum_congr rfl
      intro t _
      ring
    _ = w b := by rw [← mul_sum, total b, mul_one]

/-- The cap on the reference expectation may include losses from switching
    and from restriction to short circuits. No coupling of answer names
    between the two control laws is assumed. -/
theorem population (s P R Q : T → ℚ) {k J A cap : ℚ}
    (unit : ∀ t, |s t| ≤ 1) (nonneg : 0 ≤ A)
    (p : ∑ t, s t * P t = 1) (r : ∑ t, s t * R t = 1)
    (localData : ∀ t, Local k J (P t) (R t) (A * Q t))
    (reference : ∑ t, Q t ≤ cap) :
    J * (k - 1) ≤ 6 * A * cap := by
  calc
    J * (k - 1) = J * (k * (∑ t, s t * P t) - ∑ t, s t * R t) := by
      rw [p,r,mul_one]
    _ = ∑ t, s t * (J * (k * P t - R t)) := by
      rw [mul_sum, ← sum_sub_distrib, mul_sum]
      apply sum_congr rfl
      intro t _
      ring
    _ ≤ ∑ t, 6 * A * Q t := by
      apply sum_le_sum
      intro t _
      apply (le_abs_self _).trans
      rw [abs_mul]
      apply (mul_le_mul_of_nonneg_right (unit t) (abs_nonneg _)).trans
      rw [one_mul, mul_assoc]
      exact cancel (localData t)
    _ ≤ 6 * A * cap := by
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left reference (mul_nonneg (by decide) nonneg)

#print axioms cancel
#print axioms signed
#print axioms population
end
end Perimeter
