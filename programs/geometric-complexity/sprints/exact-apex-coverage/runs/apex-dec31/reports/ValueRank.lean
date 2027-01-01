import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace ApexValueRank

/-- A first mismatch cannot choose a slot attaining at both test prices.
    The two columns are evaluated at the two test prices. -/
theorem firstSlot (x y p q u v : ℝ)
    (earlier : x = p ∧ y = q) (miss : ¬(x = u ∧ y = v)) :
    ¬(p = u ∧ q = v) := by
  rintro ⟨r,s⟩
  exact miss ⟨earlier.1.trans r, earlier.2.trans s⟩

/-- At the first mismatch, the comparison slack is a strictly positive
    multiple of the two wall gaps. -/
theorem slot (h k p q u v a : ℝ)
    (hx : 0 ≤ h) (hy : 0 ≤ k) (sx : p ≤ u) (sy : q ≤ v)
    (dx : p - u = a * h) (dy : q - v = a * k)
    (miss : ¬(p = u ∧ q = v)) :
    0 < -a ∧ u - p = -a * h ∧ v - q = -a * k := by
  refine ⟨?_, by linarith, by linarith⟩
  by_contra! ha
  have hn : 0 ≤ a := by linarith
  exact miss ⟨by linarith [mul_nonneg hn hx], by linarith [mul_nonneg hn hy]⟩

theorem collision (a b h k s t : ℝ) (ha : 0 < a)
    (hx : a * h = b * s) (hy : a * k = b * t) :
    h * t - k * s = 0 := by
  apply (mul_eq_zero.mp (show a * (h * t - k * s) = 0 by
    linear_combination t * hx - s * hy)).resolve_left
  exact ha.ne'

/-- Three permutations on a sphere cannot be collinear. D is the
    squared length of one displacement, P its pairing with the base. -/
theorem sphere (D P c : ℝ) (hd : 0 < D)
    (one : D + 2 * P = 0) (two : c^2 * D + 2 * c * P = 0) :
    c = 0 ∨ c = 1 := by
  have h : c * (c - 1) * D = 0 := by linear_combination two - c * one
  have e := (mul_eq_zero.mp h).resolve_right hd.ne'
  exact (mul_eq_zero.mp e).imp_right sub_eq_zero.mp

/-- The quadratic coefficient survives arbitrary contributions of
    all other blocks to both total gaps. -/
theorem separate (a b c d u v x y : ℝ) (hne : a*d-b*c ≠ 0) :
    ¬ ∀ t : ℝ, (a*t+u)*(d*t+y)-(b*t+v)*(c*t+x) = 0 := by
  intro h
  apply hne
  linear_combination (h 1 + h (-1)) / 2 - h 0

/-- The two unconstrained extensions plus the charged triples in the
    row bound. The parameter f is the bound one level earlier. -/
theorem rowStep (a b f q : ℕ) (ha : a ≤ f * q^3)
    (hb : b ≤ f) : 2*a + q^3*b ≤ 3 * (f * q^3) := by
  have h := Nat.add_le_add (Nat.mul_le_mul_left 2 ha) (Nat.mul_le_mul_left (q^3) hb)
  exact h.trans_eq (by ring)

#print axioms rowStep
#print axioms firstSlot
#print axioms slot
#print axioms collision
#print axioms sphere
#print axioms separate
end ApexValueRank
