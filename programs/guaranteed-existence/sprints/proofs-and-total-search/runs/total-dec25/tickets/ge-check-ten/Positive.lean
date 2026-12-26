import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic

/-! Positive cut queries on the two matching blocks. The comparison measure
on the optional block is from a genuine injection with one extra target.
An entire row or column query costs at most one in comparison mass. -/

namespace PositiveCuts
open Finset

noncomputable def fall (n : ℕ) : ℕ → ℝ
  | 0 => 1
  | s+1 => fall n s * ((n:ℝ)-s)

theorem positive {n s : ℕ} (h : s ≤ n) : 0 < fall n s := by
  induction s with
  | zero => simp [fall]
  | succ s ih =>
    rw [fall]
    exact mul_pos (ih (by omega)) (sub_pos.mpr (by exact_mod_cast (show s < n by omega)))

theorem telescope (n s : ℕ) :
    ((n:ℝ)+1-s) * fall (n+1) s = ((n:ℝ)+1) * fall n s := by
  induction s with
  | zero => simp [fall]
  | succ s ih =>
    rw [fall, fall]
    push_cast
    linear_combination ((n:ℝ)-s) * ih

/-- One comparison for the entire witness, even when several tests observe
the same edge from opposite ends. -/
theorem density {n s : ℕ} (hs : s ≤ 2*n/3) :
    1 / fall n s ≤ 3 * (1 / fall (n+1) s) := by
  have sn : s ≤ n := by omega
  have f := positive sn
  have g := positive (n := n+1) (s := s) (by omega)
  have hh : 3 * (s:ℝ) ≤ 2 * n := by exact_mod_cast (show 3*s ≤ 2*n by omega)
  have t : fall (n+1) s ≤ 3 * fall n s := by
    apply le_of_mul_le_mul_left _ (show (0:ℝ) < n+1 by positivity)
    nlinarith [telescope n s, mul_nonneg (sub_nonneg.mpr hh) g.le]
  rw [← mul_div_assoc, div_le_div_iff₀ f g, one_mul, mul_one]
  exact t

/-- f is the tested moment, w the comparison mass. P is the factor
from a fixed positive pebbling monomial. -/
theorem leaf {n s : ℕ} (hs : s ≤ 2*n/3) (D f w P : ℝ)
    (hw : 0 ≤ w) (hD : 0 ≤ D) (hf : |f| ≤ D*w) (hp : |P| ≤ 1) :
    |f * (1 / fall n s) * P| ≤ (3*D) * (w * (1 / fall (n+1) s)) := by
  have h := positive (n := n) (s := s) (by omega)
  have h' := positive (n := n+1) (s := s) (by omega)
  rw [abs_mul, abs_mul, abs_of_pos (show 0 < 1 / fall n s by positivity)]
  calc
    _ ≤ D*w * (3 * (1 / fall (n+1) s)) * 1 :=
      mul_le_mul (mul_le_mul hf (density hs) (by positivity) (by positivity))
        hp (abs_nonneg _) (by positivity)
    _ = _ := by ring

variable {E : Type*} [DecidableEq E]

/-- Each raw activity test has one option. Each positive cut has as
options its allowed partners. Conflicting edge sets have zero value. -/
noncomputable def expand (f : Finset E → ℝ) : List (Finset E) → Finset E → ℝ
  | [], M => f M
  | C::Q, M => ∑ e ∈ C, expand f Q (insert e M)

/-- No independence of different cuts or of activities is needed.
The comparison only asks for an extension inequality on each current set. -/
theorem explore (q : ℕ) (f w : Finset E → ℝ) (D : ℝ) (hd : 0 ≤ D)
    (hf : ∀ M : Finset E, M.card ≤ q → |f M| ≤ D*w M)
    (Q : List (Finset E)) (M : Finset E) (hq : M.card + Q.length ≤ q)
    (step : ∀ C ∈ Q, ∀ U : Finset E, U.card < q → (∑ e ∈ C, w (insert e U)) ≤ w U) :
    |expand f Q M| ≤ D*w M := by
  induction Q generalizing M with
  | nil => exact hf M (by simpa using hq)
  | cons C Q ih =>
    rw [expand]
    simp only [List.length_cons] at hq
    calc
      _ ≤ ∑ e ∈ C, |expand f Q (insert e M)| := abs_sum_le_sum_abs _ _
      _ ≤ ∑ e ∈ C, D*w (insert e M) := by
        apply sum_le_sum
        intro e _
        have hh := card_insert_le e M
        exact ih _ (by omega) (fun C' h => step C' (List.mem_cons_of_mem _ h))
      _ ≤ D*w M := by
        rw [← mul_sum]
        exact mul_le_mul_of_nonneg_left
          (step C List.mem_cons_self M (by omega)) hd

/-- Inclusion-exclusion is applied only after summing the positive tests.
Each subset of the negative coordinates contributes at most D. -/
theorem signed {J : Type*} (N : Finset J) (q : ℕ) (h : N.card ≤ q)
    (g : Finset J → ℝ) (D : ℝ) (hd : 0 ≤ D)
    (hg : ∀ T ∈ N.powerset, |g T| ≤ D) :
    |∑ T ∈ N.powerset, (-1:ℝ)^T.card * g T| ≤ 2^q * D := by
  calc
    _ ≤ ∑ T ∈ N.powerset, |(-1:ℝ)^T.card * g T| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _T ∈ N.powerset, D := by
      apply sum_le_sum
      intro T ht
      simpa [abs_mul, abs_pow] using hg T ht
    _ ≤ _ := by
      rw [sum_const, nsmul_eq_mul, card_powerset]
      push_cast
      exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) h) hd

#print axioms telescope
#print axioms density
#print axioms leaf
#print axioms explore
#print axioms signed

end PositiveCuts
