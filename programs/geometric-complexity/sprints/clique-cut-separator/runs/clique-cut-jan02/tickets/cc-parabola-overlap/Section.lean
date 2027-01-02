import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TransversalSection

noncomputable def g (u : ℝ) : ℝ := (u - 1) * (u - 2) / 2

/-- Append a true literal of multiplicity b. u counts previous hits with
multiplicity and v counts the same hits with unit weights. -/
theorem appendGroup (u v b : ℝ) (hv : 0 ≤ v) (hu : v ≤ u)
    (hb : b = 1 ∨ 2 ≤ b) :
    g (u + b) - g (v + 1) = g u - g v + g b + (u * b - v) ∧
      0 ≤ g b ∧ 0 ≤ u * b - v := by
  constructor
  · unfold g
    ring
  rcases hb with e | l
  · rw [e]
    constructor
    · unfold g
      linarith
    · linarith
  · constructor
    · exact div_nonneg (mul_nonneg (by linarith) (by linarith)) (by linarith)
    · nlinarith [mul_nonneg (hv.trans hu) (show 0 ≤ b - 1 by linarith)]

/-- With a positive baseline the new linear contribution is nonnegative. -/
theorem appendPositive (a b u : ℝ) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    g (a + u + b) = g (a + u) + b * (a - 1) + b * (b - 1) / 2 + b * u ∧
      0 ≤ b * (a - 1) + b * (b - 1) / 2 := by
  constructor
  · unfold g
    ring
  · have h : 0 ≤ b := by linarith
    exact add_nonneg (mul_nonneg h (by linarith))
      (div_nonneg (mul_nonneg h (by linarith)) (by linarith))

/-- Read any scalar moment on empty, singleton, pair and triple patterns.
The two triples consist of a matched pair (i,k) with marker a or endpoint j.
The identities express both changes of endpoint using only tight patterns. -/
theorem trades (o i k a j ik ai ak ij kj aik ikj : ℝ)
    (ha : aik = ai + ak + ik - a - i - k + o)
    (hj : ikj = ik + ij + kj - i - k - j + o) :
    i + k - o = ai + ak + ik - a - aik ∧
    ij + kj - j = ikj + ai + ak - a - aik := by
  constructor <;> linarith

#print axioms appendGroup
#print axioms appendPositive
#print axioms trades
end TransversalSection
