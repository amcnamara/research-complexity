import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Ring.Nat
import Mathlib.Tactic.Ring

/- Arithmetic for the printed signed-vote comparison. The geometry and
   construction of the classes are hypotheses of these finite lemmas. -/
namespace Hour06Votes
open Finset

/-- A class of dissenting votes of size at least a forces a class of
    correct votes of size at least a*q. The indexed set lists only
    correct classes. M bounds its size, M*q is the inverse deficit. -/
theorem next_class {ι : Type} (C : Finset ι) (count : ι → ℕ)
    (M q a e : ℕ) (hc : C.card ≤ M) (ha : a ≤ e)
    (hm : 2 * (M * q) * e ≤ e + ∑ i ∈ C, count i)
    (hwin : e < ∑ i ∈ C, count i) :
    ∃ i ∈ C, a * q ≤ count i := by
  have hn : C.Nonempty := by
    by_contra hh
    rw [not_nonempty_iff_eq_empty.mp hh, sum_empty] at hwin
    omega
  by_contra! h
  have H : ∑ i ∈ C, count i < ∑ _i ∈ C, a * q :=
    sum_lt_sum_of_nonempty hn h
  simp only [sum_const, nsmul_eq_mul, Nat.cast_id] at H
  have hh : C.card * (a*q) ≤ M*q*e := by
    calc
      _ ≤ M * (e*q) := Nat.mul_le_mul hc (Nat.mul_le_mul_right q ha)
      _ = _ := by ring
  rw [mul_assoc 2] at hm
  omega

/-- Query zero is free from the supplied vote. A hit at any wrong level
    has a successor, while level k+1 is impossible. -/
theorem last_hit (hit : ℕ → Prop) (tag : ℕ → Bool) (answer : Bool) (k j : ℕ)
    (hj : j ≤ k) (h : hit j) (endp : ¬hit (k+1))
    (last : ∀ i, j < i → i ≤ k → ¬hit i)
    (step : ∀ i, hit i → tag i ≠ answer → hit (i+1)) :
    tag j = answer := by
  by_contra ne
  have sn := step j h ne
  by_cases eq : j = k
  · exact endp (eq ▸ sn)
  · exact last (j+1) (by omega) (by omega) sn

/-- The previous bands plus the fixed vote fit below four times
    the previous scale. -/
theorem bands (b : ℕ) (hb : 4 ≤ b) (m : ℕ → ℕ)
    (h : ∀ i, m i ≤ b^(i+1)) (n : ℕ) :
    1 + 2 * ∑ i ∈ range n, m i ≤ 4 * b^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ]
    have bd : 4 * b^n ≤ b^(n+1) := by
      rw [pow_succ, mul_comm 4]
      exact Nat.mul_le_mul_left _ hb
    have := h n
    omega

/-- Both new faces of each copy agree. Earlier votes may all be wrong. -/
theorem margin (old copies wrong scale factor : ℕ) (hf : 1 ≤ factor)
    (hp : 1 ≤ scale) (ho : old ≤ 4 * scale)
    (hc : factor * (4 * scale) ≤ copies) (he : wrong ≤ old) :
    2 * wrong < old + 2 * copies ∧
    2 * factor * wrong ≤ old + 2 * copies ∧
    1 < copies := by
  have h1 := Nat.mul_le_mul_right (4 * scale) hf
  have h2 := Nat.mul_le_mul_left factor (he.trans ho)
  rw [mul_assoc 2]
  omega

#print axioms next_class
#print axioms last_hit
#print axioms bands
#print axioms margin

end Hour06Votes
