import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseCover.Features

theorem constant_four (a b c d : ℝ) (h1 : a+b = c+d)
    (h2 : a+c = b+d) (h3 : a+d = b+c) :
    a = b ∧ a = c ∧ a = d := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem nonnegative_sum_zero (a b c : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (h : a+b+c = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- The trilinear correction to the two skew parts retains their combined reading. -/
theorem correct (gij gji tij tji tv : ℝ)
    (cycle : tij + tji + tv = 0) :
    (gij - tij + (tji-tv)/3) + (gji-tji+(tij-tv)/3) = gij + gji := by
  linarith

theorem skew (fxy fyx g h : ℝ) :
    fxy-(fxy+fyx)/2+(g-h)/3 = -(fyx-(fyx+fxy)/2+(h-g)/3) := by ring

theorem mates (s hi hj fi fj : ℝ) (h : s-hi+fj = 0)
    (k : s+fi-hj = 0) : hi+fi = hj+fj := by linarith

/-- A symmetric table of evaluations respects every linear relation in its generators. -/
theorem descends {I : Type} (s : Finset I) (a : I → ℝ) (B : I → I → ℝ)
    (sym : ∀ i j, B i j = B j i)
    (rel : ∀ j, ∑ i ∈ s, a i * B j i = 0) (j : I) :
    ∑ i ∈ s, a i * B i j = 0 := by
  rw [← rel j]
  exact Finset.sum_congr rfl (fun i _ => by rw [sym i j])

/-- Evaluate one diagonal by a combination of sums of pairs of third-stage labels. -/
theorem diagonal {I : Type} (s : Finset I) (a b : I → ℝ) (c : ℝ)
    (pair : ∀ i ∈ s, b i = c)
    (scale : ∑ i ∈ s, a i * 2 = 1)
    (zero : ∑ i ∈ s, a i * b i = 0) : c = 0 := by
  have h : ∑ i ∈ s, a i * c = 0 :=
    (Finset.sum_congr rfl (fun i hi => by rw [pair i hi])).trans zero
  rw [← Finset.sum_mul] at scale h
  nlinarith

theorem budget (N d : ℕ) (hd : 1 ≤ d) (h : 20*d^3+10 ≤ N) :
    5*d^2+6*d+4*d+2*d*(d+d^2)+3 ≤ N := by
  have h1 : d ≤ d^2 := by nlinarith
  have h2 : d^2 ≤ d^3 := by nlinarith [Nat.mul_le_mul_left (d^2) hd]
  nlinarith

#print axioms constant_four
#print axioms nonnegative_sum_zero
#print axioms correct
#print axioms skew
#print axioms mates
#print axioms descends
#print axioms diagonal
#print axioms budget

end DenseCover.Features
