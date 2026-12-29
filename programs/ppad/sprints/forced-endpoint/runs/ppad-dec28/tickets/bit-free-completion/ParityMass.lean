import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! The mass bound after restriction to free binary names.
    The graph construction and the identification of the printed coordinates
    are separate mathematical premises. -/

namespace ParityMass
open Finset
noncomputable section

variable {d : ℕ}

def sign (b : Bool) : ℝ := if b then -1 else 1

def chi (x : Fin d → Bool) : ℝ := ∏ i, sign (x i)

def atom (f : Fin d → Bool → ℝ) (x : Fin d → Bool) : ℝ := ∏ i, f i (x i)

theorem correlation (f : Fin d → Bool → ℝ) :
    ∑ x, chi x * atom f x = ∏ i, (f i false - f i true) := by
  have e := Fintype.prod_sum (κ := fun _ : Fin d => Bool)
    (fun i b => sign b * f i b)
  simp only [Fintype.sum_bool, sign, Bool.false_eq_true, ↓reduceIte,
    one_mul, neg_mul, ← prod_mul_distrib] at e
  simp only [chi, atom, sign, ← prod_mul_distrib]
  rw [← e]
  apply prod_congr rfl
  intro i _
  ring

theorem normalized (f : Fin d → Bool → ℝ)
    (h : ∀ i, |f i false - f i true| ≤ 1) :
    |∑ x, chi x * atom f x| ≤ 1 := by
  rw [correlation]
  apply Finset.prod_induction _ (fun x : ℝ => |x| ≤ 1)
  · intro a b ha hb
    rw [abs_mul]
    exact (mul_le_of_le_one_right (abs_nonneg _) hb).trans ha
  · simp
  · exact fun i _ => h i

theorem balance (hd : 0 < d) : ∑ x : Fin d → Bool, chi x = 0 := by
  simpa [atom, hd.ne'] using correlation (d := d) (fun _ _ => 1)

theorem self (x : Fin d → Bool) : chi x * chi x = 1 := by
  unfold chi
  rw [← prod_mul_distrib]
  refine prod_eq_one ?_
  intro i _
  cases x i <;> simp [sign]

theorem parityMass {J : Type} [Fintype J] (hd : 0 < d)
    (c : ℝ) (a : J → ℝ) (f : J → Fin d → Bool → ℝ)
    (h : ∀ j i, |f j i false - f j i true| ≤ 1)
    (rep : ∀ x, c + ∑ j, a j * atom (f j) x = (1 - chi x) / 2) :
    (2 : ℝ)^d / 2 ≤ ∑ j, |a j| := by
  have e : ∑ j, a j * ∑ x, chi x * atom (f j) x = - ((2 : ℝ)^d / 2) := by
    simp_rw [mul_sum]
    rw [sum_comm]
    have row : ∀ x, ∑ j, a j * (chi x * atom (f j) x) =
        chi x * (1/2 - c) - 1/2 := by
      intro x
      calc
        _ = chi x * ∑ j, a j * atom (f j) x := by
          rw [mul_sum]
          exact sum_congr rfl (fun _ _ => by ring)
        _ = chi x * (1/2 - c) - 1/2 := by
          rw [show (∑ j, a j * atom (f j) x) = (1 - chi x) / 2 - c
            from by linarith [rep x]]
          linarith [self x]
    simp_rw [row]
    rw [sum_sub_distrib, ← sum_mul, balance hd]
    simp [Fintype.card_fun, nsmul_eq_mul, div_eq_mul_inv]
  calc
    _ = |∑ j, a j * ∑ x, chi x * atom (f j) x| := by
      rw [e, abs_neg, abs_of_nonneg (by positivity)]
    _ ≤ ∑ j, |a j * ∑ x, chi x * atom (f j) x| := abs_sum_le_sum_abs _ _
    _ ≤ _ := by
      apply sum_le_sum
      intro j _
      rw [abs_mul]
      exact mul_le_of_le_one_right (abs_nonneg _) (normalized (f j) (h j))

#print axioms correlation
#print axioms normalized
#print axioms balance
#print axioms parityMass

end
end ParityMass
