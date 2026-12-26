import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith

/-! Finite estimates used for uniform expansion with a growing generator space. -/

open Finset

namespace Shears

variable {X W R : Type} [Field R] [LinearOrder R] [IsStrictOrderedRing R]

/-- A uniformly random shear need only send most directions into the target
at each source. No factor depending on the number of letters is incurred. -/
theorem escape (source : Finset X) (letters : Finset W) (mass : X → R)
    (hits : W → X → Prop) [∀ w, DecidablePred (hits w)]
    [∀ x, DecidablePred fun w => hits w x] (bound : R)
    (hpos : (0 : R) < #letters)
    (hn : ∀ x ∈ source, 0 ≤ mass x)
    (freq : ∀ x ∈ source, 6 * #letters ≤ 7 * #(letters.filter fun w => hits w x))
    (upper : ∀ w ∈ letters, (∑ x ∈ source, if hits w x then mass x else 0) ≤ bound) :
    6 * (∑ x ∈ source, mass x) ≤ 7 * bound := by
  apply le_of_mul_le_mul_left _ hpos
  calc
    _ = ∑ x ∈ source, (6 * (#letters : R)) * mass x := by
      rw [← mul_sum]
      ac_rfl
    _ ≤ ∑ x ∈ source, 7 * ∑ w ∈ letters, if hits w x then mass x else 0 := by
      apply sum_le_sum
      intro x hx
      rw [← sum_filter, sum_const, nsmul_eq_mul, ← mul_assoc]
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast freq x hx) (hn x hx)
    _ ≤ 7 * ∑ _w ∈ letters, bound := by
      rw [← mul_sum, sum_comm]
      exact mul_le_mul_of_nonneg_left (sum_le_sum upper) (by norm_num)
    _ = _ := by rw [sum_const, nsmul_eq_mul, ← mul_assoc, mul_comm (7 : R), mul_assoc]

/-- Finite valuation partition. The constant shear controls the two strict
orders by the mass of equal valuations. d is the mass detected at depth zero. -/
theorem outside (a b c d ε : R) (hd : 0 ≤ d) (he : 0 ≤ ε)
    (left : 6 * (a + b) ≤ 7 * (c + d + ε))
    (right : 6 * (c + b) ≤ 7 * (a + d + ε))
    (ab : a ≤ b + ε) (_cb : c ≤ b + ε) :
    a + b + c + d ≤ 7 * (d + ε) := by
  linarith

/-- On a positive eigenmode for the sum of three complementary projections,
the three pair inequalities force a gap. bᵢⱼ is the expected square of
the sum of projections i and j. -/
theorem three (a b c u v w eig ε : R) (hp : 0 < eig)
    (first : a + b + c = eig)
    (second : u + v + w = eig * eig + eig)
    (ab : (1 - ε) * (a + b) ≤ u)
    (bc : (1 - ε) * (b + c) ≤ v)
    (ca : (1 - ε) * (c + a) ≤ w) :
    1 - 2 * ε ≤ eig := by
  apply le_of_mul_le_mul_right _ hp
  have hh := congrArg (fun z : R => (1 - ε) * z) first
  linarith

#print axioms escape
#print axioms outside
#print axioms three

end Shears
