import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Group.Equiv.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! One threshold stage, working with full counts and a uniform base. -/
namespace AffinePanels
open Finset

theorem permute {U F : Type*} [AddCommGroup U] [Fintype U] [Field F]
    (embed : U →+ F) (slope y : F) (t : U) (f : F → ℕ) :
    ∑ u : U, f (slope * (y + embed t) + slope * embed u)
      = ∑ u : U, f (slope * (y + embed u)) := by
  apply Fintype.sum_equiv (Equiv.addLeft t)
  intro u
  simp only [Equiv.coe_addLeft, map_add, mul_add, add_assoc]

-- At zero slope, the whole multiset consists of D copies of a single address.
theorem repeated {V : Type*} [AddCommGroup V] [Fintype V]
    (a b : V) (test : V → ℕ) :
    ∑ z : V, test (z + a) = ∑ z : V, test (z + b) := by
  apply Fintype.sum_equiv (Equiv.addRight (a-b))
  intro z
  simp only [Equiv.coe_addRight, add_assoc, sub_add_cancel]

theorem price (j l s : ℕ) (hs : s = (j+1)/2 + l + 1) :
    j + 4*l + 4 ≤ 4*s - j ∧ 4*s - j ≤ j + 4*l + 6 := by omega

-- For each ordered pair, the joint hit probability is bounded by
-- p^2 + p/(4D). Here t = D*p.
theorem rare (D p t c : ℚ) (hd : 1 ≤ D) (hp : 0 ≤ p)
    (ht : t = D*p) (small : t ≤ 1/4)
    (cap : c ≤ D*(D-1)*p^2 + (D-1)*p/4) :
    c ≤ t/2 := by
  have hprod : 0 ≤ D * p^2 := mul_nonneg (by linarith) (sq_nonneg p)
  have ht0 : 0 ≤ t := ht.symm ▸ mul_nonneg (by linarith) hp
  have h1 : c ≤ t^2 + t/4 := by rw [ht]; nlinarith
  nlinarith

-- Success probability is measured among seeds, one field value per index.
-- H is the number of old base strings. Clear denominators in
-- 1/K ≤ 1/H + (1-1/H)/(4D).
theorem necessary (D H K : ℚ) (dpos : 0 < D) (wide : 4*D-1 < H)
    (cap : 4*D*H ≤ K*(4*D+H-1)) (hpos : 1 ≤ H) :
    2*D < K := by
  by_contra! h
  have t := mul_le_mul_of_nonneg_right h (show 0 ≤ 4*D+H-1 by linarith)
  nlinarith [mul_pos dpos (sub_pos.mpr wide)]

theorem rates (j : ℚ) (hj : 0 ≤ j) :
    (5/2)*(7+2*j+1/128) < 18+5*j ∧
    9+2*j < 18+5*j ∧ 6+2*j < 18+5*j := by
  constructor
  · linarith
  constructor <;> linarith

#print axioms permute
#print axioms repeated
#print axioms price
#print axioms rare
#print axioms necessary
#print axioms rates

end AffinePanels
