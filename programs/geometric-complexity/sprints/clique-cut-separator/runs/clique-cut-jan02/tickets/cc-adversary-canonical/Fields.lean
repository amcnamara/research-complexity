import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace CanonicalFields

/-- The bit product penalty is a sum of three actual hit readings.
    Replacing one pair monomial by the designated coordinate gives
    a second nonnegative expansion. -/
theorem gate (x y z : ℝ) (hx : x = 0 ∨ x = 1)
    (hy : y = 0 ∨ y = 1) (hz : z = 0 ∨ z = 1) :
    let q := x*y+3*z-2*x*z-2*y*z
    q = (x+y-z)*(x+y-z-1)/2 + z*(1-x) + z*(1-y) ∧
    q+z-x*y = 2*z*(1-x)+2*z*(1-y) ∧ 0 ≤ q ∧ (q = 0 ↔ z = x*y) := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;>
    rcases hz with rfl | rfl <;> norm_num

/-- In coordinates vanishing at one fixed transversal, the coefficient
    contributed by each comparison lies between minus one and one. -/
theorem budget {ι : Type*} (I : Finset ι) (g : ι → ℝ)
    (a : ℝ) (ha : -1 ≤ a) (hg : ∀ i ∈ I, g i ≤ 1) :
    0 ≤ (I.card : ℝ) + 1 - ∑ i ∈ I, g i + a := by
  have h : ∑ i ∈ I, g i ≤ (I.card : ℝ) := by simpa using sum_le_sum hg
  linarith

/-- One dominating comparison per inequality suffices, even when
    the maximizing comparisons differ at every inequality. -/
theorem slacks {ι : Type*} (I : Finset ι) (f : ι → ℝ)
    (i : ι) (hi : i ∈ I) (hf : ∀ j ∈ I, 0 ≤ f j)
    (base touched w z a t : ℝ)
    (hbase : 0 ≤ base) (ht : 0 ≤ t) (ht' : t * ((I.card : ℝ)+1) ≤ 1)
    (hdom : touched ≤ f i) (hw : 0 ≤ w) (hz : 0 ≤ z)
    (heq : a = (1 - t * ((I.card : ℝ)+1))*base +
        t*((∑ j ∈ I, f j)-touched+w+z)) : 0 ≤ a := by
  have h := hdom.trans (single_le_sum hf hi)
  rw [heq]
  exact add_nonneg (mul_nonneg (by linarith) hbase)
    (mul_nonneg ht (by linarith))

/-- Decoding the affine combination coordinate by coordinate. -/
theorem decode (t s b q dH g gs a : ℝ) :
    (1-t*(s+1))*(q+b*dH) +
      t*((s*q+b*gs)-(q+b*g)+(q+b*((s+1)*dH-a-gs+g))+q) =
      q+b*dH-t*b*a := by ring

/-- A reader with no correction on this entire block cannot separate. -/
theorem obstruction (base raised bound t : ℝ)
    (hb : 0 ≤ base) (hr : raised < 0)
    (ht : t ≤ 1) (h : (1-t)*base ≤ bound) (he : bound = raised) :
    False := by
  have h0 := mul_nonneg (sub_nonneg.mpr ht) hb
  linarith

#print axioms gate
#print axioms budget
#print axioms slacks
#print axioms decode
#print axioms obstruction
end CanonicalFields
