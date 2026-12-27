import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LetterTransport
open Finset
variable {I : Type} [Fintype I]

def digit (x : Bool) : ℤ := if x then 1 else 0

/-- Half of a signed character count, with a common parity adjustment.
The projection mask is z. Signs are shared among the four characters. -/
theorem trace (s : I → ℤ) (x z : I → Bool) (p : ℤ)
    (signs : ∀ i, s i = 1 ∨ s i = -1) :
    (((∑ i, s i * digit (x i) * (1 - 2 * digit (z i))) - p) / 2) % 2 =
      ((((∑ i, s i * digit (x i)) - p) / 2) + ∑ i, digit (x i && z i)) % 2 := by
  classical
  let c (i : I) := if s i = -1 then digit (x i && z i) else 0
  have localEq (i : I) :
      s i * digit (x i) * (1 - 2 * digit (z i)) =
      s i * digit (x i) - 2 * digit (x i && z i) + 4 * c i := by
    unfold c
    rcases signs i with h | h <;> cases x i <;> cases z i <;> norm_num [h, digit]
  simp_rw [localEq]
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
  omega

def bit (a : Bool) : ℝ := if a then 1 else 0

/-- A common offset flip incurs a charge only on equal two-bit labels. -/
theorem four (a b f : Bool) :
    bit f + bit (f ^^ a) + bit (f ^^ b) + bit (f ^^ (a ^^ b)) =
    2 * bit (a || b) + 4 * bit f * (1 - bit (a || b)) := by
  cases a <;> cases b <;> cases f <;> norm_num [bit]

/-- Twice the price for a difference in the eight-element group. -/
def cost (p a b : Bool) : ℕ := if p then 2 else if a || b then 3 else 0

theorem merge (p a b q c d : Bool) :
    cost (p ^^ q) (a ^^ c) (b ^^ d) ≤ cost p a b + cost q c d := by
  cases p <;> cases a <;> cases b <;> cases q <;> cases c <;> cases d <;> decide

/-- The mixed branch restores the missing parity contribution exactly. -/
theorem evenPrice (w e f d : ℝ) (a b u : Bool) (h : e = bit (a || b))
    (hf : f = bit u)
    (hd : d = bit u + bit (u ^^ a) + bit (u ^^ b) + bit (u ^^ (a ^^ b))) :
    3/4*w*d = 3/2*w*e + 3*w*f*(1-e) := by
  rw [hd, h, hf, four]
  ring

/-- If enough projections detect each unequal pair, the aggregate
additional charge is nonnegative for both parity branches. -/
theorem excess (mass hits mismatch : ℝ)
    (s : 0 ≤ mass) (m : mismatch ≤ 1)
    (cover : 2 * mismatch ≤ 3 * hits) :
    0 ≤ mass * (1-mismatch) ∧ 0 ≤ mass * (3/2*hits - mismatch) := by
  exact ⟨mul_nonneg s (by linarith), mul_nonneg s (by linarith)⟩

/-- All character and rounded rows are evaluated on one difference vector. -/
theorem collect {J : Type} [Fintype J] (x : I → ℝ) (b : J → I → ℝ) (w : J → ℝ)
    (z : J → ℝ) (hz : ∀ j, z j = ∑ i, b j i * x i) :
    (∑ i, x i * (x i - ∑ j, w j * b j i * z j)) =
      (∑ i, x i^2) - ∑ j, w j * (z j)^2 := by
  simp only [mul_sub, Finset.sum_sub_distrib, Finset.mul_sum]
  congr 1
  · simp [pow_two]
  · rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro j _
    rw [pow_two, ← mul_assoc, hz j, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    ring

#print axioms trace
#print axioms four
#print axioms merge
#print axioms evenPrice
#print axioms excess
#print axioms collect
end LetterTransport
