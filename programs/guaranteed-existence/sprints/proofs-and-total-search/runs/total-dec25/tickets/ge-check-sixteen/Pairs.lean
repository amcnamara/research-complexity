import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! A second way of averaging one sign layer. A random pairing
contributes zero unless every pair has matching signs. -/

namespace Agreements
open Finset

/-- Here a is the smaller class size. Expose the partner of one
element there. At most a-1 out of a+d-1 partners allow survival. -/
theorem allSame (P : ℕ → ℕ → ℝ)
    (base : ∀ d, P 0 d ≤ 1)
    (single : ∀ d, 1 ≤ d → P 1 d = 0)
    (step : ∀ a d : ℕ, 2 ≤ a → a ≤ d →
      ((a:ℝ)+d-1) * P a d = ((a:ℝ)-1) * P (a-2) d)
    (a d : ℕ) (small : a ≤ d) :
    P a d ≤ (3/4:ℝ)^a := by
  induction a using Nat.strong_induction_on with
  | h a ih =>
    rcases a with _ | _ | a
    · simpa using base d
    · rw [single d small]
      norm_num
    · have prev := ih a (by omega) (by omega)
      have eq := step (a+2) d (by omega) small
      have le : (a:ℝ) + 2 ≤ d := by exact_mod_cast small
      simp only [Nat.add_sub_cancel, Nat.cast_add, Nat.cast_ofNat] at eq
      have pos : 0 < (a:ℝ)+2+d-1 := by linarith
      apply le_of_mul_le_mul_left _ pos
      rw [eq, pow_add (3/4:ℝ) a 2]
      have hp : 0 ≤ (a:ℝ)+2-1 := by linarith
      have c : (a:ℝ)+2-1 ≤ ((a:ℝ)+2+d-1) * (3/4)^2 := by linarith
      calc
        _ ≤ ((a:ℝ)+2-1)*(3/4)^a := mul_le_mul_of_nonneg_left prev hp
        _ ≤ _ := by
          simpa only [mul_assoc, mul_comm, mul_left_comm] using
            mul_le_mul_of_nonneg_right c (show (0:ℝ) ≤ (3/4:ℝ)^a by positivity)

theorem twoSigns (a d : ℕ) :
    (3/4:ℝ)^(min a d) ≤ (3/4:ℝ)^a + (3/4:ℝ)^d := by
  rcases le_total a d with h | h
  · rw [min_eq_left h]
    exact le_add_of_nonneg_right (by positivity)
  · rw [min_eq_right h]
    exact le_add_of_nonneg_left (by positivity)

theorem packedCoins {I : Type*} (S : Finset I) (p : I → ℝ)
    (lower : ∀ i ∈ S, 1/4 ≤ p i) (upper : ∀ i ∈ S, p i ≤ 3/4) :
    ∏ i ∈ S, (1-p i + p i*(3/4)) ≤ (15/16:ℝ)^S.card := by
  rw [← prod_const]
  exact prod_le_prod (fun i h => by linarith [upper i h])
    (fun i h => by linarith [lower i h])

theorem discount (s h R : ℕ) (hr : 1 ≤ R) (pack : s ≤ R*h) :
    (15/16:ℝ)^h ≤ (1-1/(16*(R:ℝ)))^s := by
  have hr' : 1 ≤ (R:ℝ) := by exact_mod_cast hr
  have hi : (1:ℝ)/(16*R) ≤ 1 := by
    rw [div_le_iff₀ (by linarith : (0:ℝ) < 16*R)]
    linarith
  have h0 : 0 ≤ (1:ℝ)/(16*R) := by positivity
  have hb := one_add_mul_le_pow (show (-2:ℝ) ≤ -(1/(16*(R:ℝ))) by linarith) R
  rw [← sub_eq_add_neg] at hb
  have hh : (15/16:ℝ) ≤ (1-1/(16*(R:ℝ)))^R := by
    refine le_trans ?_ hb
    have hn : (R:ℝ) ≠ 0 := by linarith
    apply le_of_eq
    field_simp
    ring
  calc
    _ ≤ ((1-1/(16*(R:ℝ)))^R)^h := pow_le_pow_left₀ (by norm_num) hh h
    _ ≤ _ := by
      rw [← pow_mul]
      exact pow_le_pow_of_le_one (by linarith) (by linarith) pack

#print axioms allSame
#print axioms twoSigns
#print axioms packedCoins
#print axioms discount

end Agreements
