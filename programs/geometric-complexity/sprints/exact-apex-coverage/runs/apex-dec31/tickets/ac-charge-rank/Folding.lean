import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace RankFold

/-- Quotient by simultaneous complementation. -/
def cut (x b : ℝ) := x + b - 2*x*b

theorem complement (x b : ℝ) : cut (1-x) (1-b) = cut x b := by
  unfold cut
  ring

theorem quadratic (x y b : ℝ) (hb : b=0 ∨ b=1) :
    cut x b * cut y b = x*y + b - x*b - y*b := by
  unfold cut
  rcases hb with rfl|rfl <;> ring

def branch (a b q j : ℝ) := min ((1+j)*a) (b+j*q)

/-- This open union includes every simple price for two different labels. -/
theorem folded (a b j : ℝ) (hj : 0 ≤ j) (region : a ≤ 2*b ∨ b ≥ 0) :
    branch a b (min a (2*b)) j = min a b + j * min a (2*b) := by
  unfold branch
  by_cases h : a ≤ 2*b
  · rw [min_eq_left h, show (1+j)*a = a+j*a by ring, min_add_add_right]
  have hb : 0 ≤ b := region.resolve_left h
  have hab : b ≤ a := by linarith
  rw [min_eq_right (le_of_not_ge h), min_eq_right hab, min_eq_right]
  nlinarith [mul_le_mul_of_nonneg_left (le_of_not_ge h) hj]

/-- No two folded signed input gaps are proportional, even at two prices. -/
theorem distinctGap (i j c : ℝ)
    (u : (1+i)*0 - (1+i*0) = c*((1+j)*0 - (1+j*0)))
    (v : (1+i)*3 - (1+i*2) = c*((1+j)*3 - (1+j*2))) : i=j := by
  have hc : c=1 := by linarith
  rw [hc] at v
  linarith

theorem leftForced (a j : ℝ) (ha : 0 < a) (hj : 0 ≤ j) :
    0 < (1+j)*a := by positivity

theorem rightForced (b q j : ℝ) (hb : 0 < b) (hq : 0 ≤ q) (hj : 0 ≤ j) :
    0 < b+j*q := add_pos_of_pos_of_nonneg hb (mul_nonneg hj hq)

theorem everyIncident {I : Type} (f : I → ℝ) (edges : Finset I)
    (h : ∀ i ∈ edges, 0 ≤ f i) (tie : ∑ i ∈ edges, f i = 0) :
    ∀ i ∈ edges, f i = 0 :=
  (Finset.sum_eq_zero_iff_of_nonneg h).mp tie

/-- Narrow interval of distinct weights, before comparing ratios. -/
theorem separate {w v lo width n m : ℕ}
    (hw : w ≤ lo + width) (hv : lo ≤ v) (hs : width*n < lo)
    (nm : n < m) : w*n < v*m := by
  calc
    w*n ≤ (lo + width)*n := Nat.mul_le_mul_right n hw
    _ < lo*(n+1) := by rw [add_mul, mul_add, mul_one]; omega
    _ ≤ v*m := Nat.mul_le_mul hv nm

/-- At the complement wall the alternate input is zero. -/
theorem onComplement (a b j : ℝ) (hb : 0 ≤ b) :
    branch a b (min 0 (2*b)) j = min ((1+j)*a) b := by
  unfold branch
  rw [min_eq_left (by linarith : 0 ≤ 2*b), mul_zero, add_zero]

theorem bypassRight (a b j : ℝ) :
    branch a b (2*b) j = min ((1+j)*a) ((1+2*j)*b) := by
  unfold branch
  rw [show b+j*(2*b)=(1+2*j)*b by ring]

#print axioms complement
#print axioms quadratic
#print axioms folded
#print axioms distinctGap
#print axioms leftForced
#print axioms rightForced
#print axioms everyIncident
#print axioms separate
#print axioms onComplement
#print axioms bypassRight
end RankFold
