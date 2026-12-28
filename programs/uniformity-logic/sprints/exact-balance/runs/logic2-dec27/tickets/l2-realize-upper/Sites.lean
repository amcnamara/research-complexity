import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Defs
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring

namespace RealizeSites

/-- For a division output t/u, write r for the numerator of the
fractional part of i times that output. The next digit is two.
These inequalities identify the two original floor contributions. -/
theorem lift {t u r : ℤ} (hu : 0 < u) (top : 3*t ≤ 4*u)
    (frac : r < u) (two : 2*u ≤ r+t) :
    (2*u ≤ 3*r ∧ 3*r < 3*u) ∧ (u ≤ 2*r ∧ 2*r < 2*u) ∧
      (2:ℤ)-3 = -1 ∧ (-1:ℤ)+2 = 1 := by omega

/-- Constants ensuring that the payload cannot become a new anchor
or be read by a different one, even with independent displacements. -/
theorem spacing {x a b a' : ℤ} (ha : x ≤ a ∧ a ≤ x+7)
    (hb : x+9 ≤ b ∧ b ≤ x+16) (ha' : x+33 ≤ a' ∧ a' ≤ x+40) :
    2 ≤ b-a ∧ b-a ≤ 16 ∧ 17 ≤ a'-b ∧ 26 ≤ a'-a ∧ a'-a ≤ 40 := by omega

/-- Long gaps (true) toggle the first column of a stack. -/
def finishBit : Bool → List Bool → Bool
  | b, [] => b
  | b, true :: gs => finishBit (!b) gs
  | b, false :: gs => finishBit b gs

def longs : List Bool → ℕ
  | [] => 0
  | true :: gs => longs gs + 1
  | false :: gs => longs gs

private theorem parity (b : Bool) (gs : List Bool) :
    (finishBit b gs).toNat = (b.toNat + longs gs) % 2 := by
  induction gs generalizing b with
  | nil => cases b <;> decide
  | cons g gs ih =>
    cases g <;> cases b <;> simp only [finishBit, longs, ih, Bool.not_true,
      Bool.not_false, Bool.toNat_true, Bool.toNat_false] <;> omega

/-- Each nonfirst active column contributes once per long gap. -/
theorem evenStack (gs : List Bool) (active : ℕ) (closed : finishBit false gs = false) :
    ∃ k, active * longs gs = 2*k := by
  have p := parity false gs
  rw [closed, Bool.toNat_false] at p
  have eq : longs gs = 2 * (longs gs / 2) := by omega
  exact ⟨active * (longs gs / 2), by rw [← mul_assoc, mul_comm 2 active,
    mul_assoc, ← eq]⟩

/-- Twice the expected increment of one type from M/2 copies per word.
The order of the responses is 000, 011, 101, 110. -/
theorem integralResponse (M a b c d : ℤ) :
    M * (a + (a+c+d) + (a+b+d) + (a+b+c)) =
      2 * (M * (2*a+b+c+d)) := by ring

/-- The same operation on the statistic is incompatible with evenness. -/
theorem violatesParity (r k : ℤ) :
    (2*r+1) * (0+2+2+2) ≠ 2 * (2*k) := by omega

section Conditional
variable {K : Type} [Field K]

theorem conditionalCount (w M a b : K) (nz : M-a-b ≠ 0) :
    a + (M-a-b) * ((w-a)/(M-a-b)) = w := by
  rw [mul_div_cancel₀ _ nz]
  ring

/-- A joint law with the empty and singleton conditional identities is
supported on exact counts. Use one type indicator per name, or the
observable bits at the penultimate vertices in the exchange example. -/
theorem exactCount [LinearOrder K] [IsStrictOrderedRing K]
    {I U : Type} [Fintype I] [Fintype U] (p : U → K) (X : I → U → K)
    (Y : U → K) (h : K) (positive : ∀ u, 0 < p u)
    (total : ∀ u, ∑ i, X i u = Y u)
    (empty : ∑ u, p u * (Y u - h) = 0)
    (single : ∀ i, ∑ u, X i u * (p u * (Y u - h)) = 0) :
    ∀ u, Y u = h := by
  have eq : ∑ u, Y u * (p u * (Y u - h)) = 0 := by
    simp only [← total, Finset.sum_mul]
    rw [Finset.sum_comm]
    simp only [total, single, Finset.sum_const_zero]
  have zero : ∑ u, p u * (Y u - h)^2 = 0 := by
    calc
      _ = ∑ u, (Y u * (p u * (Y u - h)) - h * (p u * (Y u - h))) := by
        apply Finset.sum_congr rfl
        intro u _
        ring
      _ = 0 := by rw [Finset.sum_sub_distrib, ← Finset.mul_sum, eq, empty, mul_zero, sub_zero]
  intro u
  have z := (Finset.sum_eq_zero_iff_of_nonneg
    (s := Finset.univ) (fun v _ => mul_nonneg (positive v).le (sq_nonneg (Y v - h)))).mp zero u
    (Finset.mem_univ u)
  have t := (mul_eq_zero.mp z).resolve_left (positive u).ne'
  exact sub_eq_zero.mp (sq_eq_zero_iff.mp t)

end Conditional

#print axioms lift
#print axioms spacing
#print axioms evenStack
#print axioms integralResponse
#print axioms violatesParity
#print axioms conditionalCount
#print axioms exactCount

end RealizeSites
