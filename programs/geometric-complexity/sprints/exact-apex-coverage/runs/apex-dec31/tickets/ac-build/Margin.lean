import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Fiber coordinates are (sum of both coordinates, first coordinate).
   Moving down one unit in the second entry subtracts the gap direction. -/
namespace ApexMargin

def Mix (u v t : ℝ) := (1-t)*u + t*v

theorem unitFiber (mem : ℝ → ℝ → Prop)
    (convex : ∀ s p z q t, mem s p → mem z q → 0 ≤ t → t ≤ 1 →
      mem (Mix s z t) (Mix p q t))
    (s z l r t p : ℝ)
    (left : mem s l) (left' : mem s (l+1))
    (right : mem z r) (right' : mem z (r+1))
    (lo : 0 ≤ t) (hi : t ≤ 1)
    (top : ∀ q, mem (Mix s z t) q → q ≤ p)
    (pt : mem (Mix s z t) p) : mem (Mix s z t) (p-1) := by
  have low := convex _ _ _ _ t left right lo hi
  have high := convex _ _ _ _ t left' right' lo hi
  rw [show Mix (l+1) (r+1) t = Mix l r t + 1 by unfold Mix; ring] at high
  have large := top _ high
  have gap : 0 < p - Mix l r t := by linarith
  have bot : 0 ≤ 1 / (p - Mix l r t) := div_nonneg (by norm_num) gap.le
  have cap : 1 / (p - Mix l r t) ≤ 1 := (div_le_iff₀ gap).mpr (by linarith)
  have m := convex _ _ _ _ _ pt low bot cap
  have proj : ∀ w t, Mix w w t = w := by intros; unfold Mix; ring
  rw [proj] at m
  have last : Mix p (Mix l r t) (1 / (p - Mix l r t)) = p - 1 := by
    have d := div_mul_cancel₀ (1:ℝ) (ne_of_gt gap)
    unfold Mix at *
    linarith
  rwa [last] at m

theorem strictOrder (u t : ℝ) (pos : 0 < u) (l : -1 < t) (h : t < 1) :
    0 < (1+t)*u/2 ∧ (1+t)*u/2 < u ∧ u < (2-t)*u := by
  constructor
  · nlinarith
  constructor <;> nlinarith

/-- A feasible unit step gives the upper estimate. Affinity of P and
    the two endpoint support caps give the matching lower estimate. -/
theorem exactLoss (p₀ p₁ p₂ q₀ q₁ q₂ u : ℝ)
    (step : p₀ - u ≤ q₀)
    (affine : p₁ + p₂ = 2*p₀)
    (low : q₁ ≤ p₁) (high : q₂ ≤ p₂ - 2*u)
    (convex : 2*q₀ ≤ q₁ + q₂) :
    p₀ - q₀ = u := by linarith

#print axioms unitFiber
#print axioms strictOrder
#print axioms exactLoss

end ApexMargin
