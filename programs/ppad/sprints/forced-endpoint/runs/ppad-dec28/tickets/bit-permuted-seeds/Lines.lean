import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace PermutedRim

theorem uniqueLine {K : Type} [Field K] {x y u v a b c d : K}
    (h : (x,y) ≠ (u,v)) (h₁ : a*x+b = y) (h₂ : a*u+b = v)
    (h₃ : c*x+d = y) (h₄ : c*u+d = v) : (a,b) = (c,d) := by
  have hx : x ≠ u := by
    rintro rfl
    exact h (Prod.ext rfl (h₁.symm.trans h₂))
  have he : a*(x-u) = c*(x-u) := by
    calc
      _ = (a*x+b) - (a*u+b) := by ring
      _ = (c*x+d) - (c*u+d) := by rw [h₁, h₂, h₃, h₄]
      _ = _ := by ring
  have hac := mul_right_cancel₀ (sub_ne_zero.mpr hx) he
  subst c
  exact Prod.ext rfl (add_left_cancel (h₁.trans h₃.symm))

variable {P L : Type} [Fintype P] [Fintype L]

/-- Count ordered pairs of successful tests on the same line. -/
theorem second [DecidableEq P] (g : P → L → ℝ) (q : ℝ)
    (pair : ∀ i j, ∑ l, g i l * g j l ≤ (if i = j then q else 0) + 1) :
    ∑ l, (∑ i, g i l)^2 ≤ (Fintype.card P : ℝ) * q + (Fintype.card P : ℝ)^2 := by
  have row (i : P) : ∑ l, ∑ j, g i l * g j l ≤ q + Fintype.card P := by
    rw [Finset.sum_comm]
    have h := Finset.sum_le_sum (s := Finset.univ) (fun j _ => pair i j)
    simpa [Finset.sum_add_distrib] using h
  simp only [pow_two, Fintype.sum_mul_sum]
  rw [Finset.sum_comm]
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => row i)
  simpa [mul_add] using h

/-- A line gets a Boolean hit when it carries at least one successful test.
    Charge that hit just once, even if many tests succeed there. -/
theorem cover (q t : ℝ) (hq : 0 < q) (many : 16*q ≤ t)
    (x hit : L → ℝ) (record : ∀ l, (x l = 0 ∧ hit l = 0) ∨ hit l = 1)
    (first : t * (7*q/8) ≤ ∑ l, x l)
    (secondMoment : ∑ l, x l ^ 2 ≤ t*q + t^2) :
    11*q^2 ≤ 16 * ∑ l, hit l := by
  have ht : 0 < t := by linarith
  have one (l : L) :
      (2*t*q) * x l ≤ q^2 * (x l)^2 + t^2 * hit l := by
    rcases record l with ⟨hz, hh⟩ | hh
    · simp [hz, hh]
    · rw [hh]
      linarith only [sq_nonneg (q*x l-t)]
  have h := Finset.sum_le_sum (s := Finset.univ) (fun l _ => one l)
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, ← Finset.mul_sum] at h
  apply le_of_mul_le_mul_left _ (show 0 < t^2 by positivity)
  linarith only [h, mul_le_mul_of_nonneg_left first (show 0 ≤ 2*t*q by positivity),
    mul_le_mul_of_nonneg_left secondMoment (sq_nonneg q),
    mul_le_mul_of_nonneg_left many (show 0 ≤ t*q^2 by positivity)]

theorem dense [DecidableEq P] (g : P → L → ℝ) (hit : L → ℝ) (q : ℝ)
    (hq : 0 < q) (many : 16*q ≤ Fintype.card P)
    (good : ∀ i, 7*q/8 ≤ ∑ l, g i l)
    (pair : ∀ i j, ∑ l, g i l * g j l ≤ (if i = j then q else 0) + 1)
    (record : ∀ l, ((∑ i, g i l) = 0 ∧ hit l = 0) ∨ hit l = 1) :
    11*q^2 ≤ 16 * ∑ l, hit l := by
  apply cover q (Fintype.card P) hq many (fun l => ∑ i, g i l) hit record _ (second g q pair)
  rw [Finset.sum_comm]
  simpa using Finset.sum_le_sum (s := Finset.univ) (fun i _ => good i)

theorem innerCost : 257^128 < 2*256^128 := by decide +kernel

#print axioms uniqueLine
#print axioms second
#print axioms cover
#print axioms dense
#print axioms innerCost
end PermutedRim
