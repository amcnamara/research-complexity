import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! Bound the rare placements and separately charge the number of columns
and their real mass. The event bound concerns each fixed column. -/

namespace RowCosts
open Finset

theorem tail {V : Type*} (P : Finset V) (q m : ℕ) (p : ℝ)
    (hp : 0 ≤ p) (h5 : 5*p ≤ 1) (ends : P.card = 2*q)
    (v : Finset V → ℝ)
    (small : ∀ S ∈ P.powerset, S.card < m → v S = 0)
    (localCost : ∀ S ∈ P.powerset, v S ≤ (1/2)^q * (2*p)^S.card) :
    ∑ S ∈ P.powerset, v S ≤ (5*p)^m := by
  have step : ∀ S ∈ P.powerset,
      v S ≤ (5*p)^m * ((1/2)^q * (2/5)^S.card) := by
    intro S h
    rcases lt_or_ge S.card m with hs | hs
    · rw [small S h hs]
      positivity
    · refine (localCost S h).trans ?_
      rw [show 2*p = (5*p)*(2/5) by ring, mul_pow, mul_left_comm]
      exact mul_le_mul_of_nonneg_right
        (pow_le_pow_of_le_one (by positivity) h5 hs) (by positivity)
  refine (sum_le_sum step).trans ?_
  have he := prod_one_add (f := fun _ : V => (2/5 : ℝ)) P
  simp only [prod_const] at he
  rw [← mul_sum, ← mul_sum, ← he, ends, pow_mul, ← mul_pow]
  exact mul_le_of_le_one_right (by positivity) (pow_le_one₀ (by norm_num) (by norm_num))

variable {J Ω : Type*} [Fintype J] [Fintype Ω]

theorem charge (w : Ω → ℝ) (event : J → Ω → ℝ) (u : J → ℝ) (p : ℝ)
    (hw : ∀ x, 0 ≤ w x) (norm : ∑ x, w x = 1)
    (hu : ∀ j, 0 ≤ u j) (localCost : ∀ j, ∑ x, w x * event j x ≤ p)
    (cover : ∀ x, 1 ≤ ∑ j, u j * event j x) :
    1 ≤ (∑ j, u j) * p := by
  calc
    1 = ∑ x, w x := norm.symm
    _ ≤ ∑ x, w x * ∑ j, u j * event j x :=
      sum_le_sum fun x _ => le_mul_of_one_le_right (hw x) (cover x)
    _ = ∑ j, u j * ∑ x, w x * event j x := by
      simp only [mul_sum]
      rw [sum_comm]
      exact sum_congr rfl fun j _ => sum_congr rfl fun x _ => by ring
    _ ≤ _ := by
      rw [sum_mul]
      exact sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (localCost j) (hu j)

theorem twoCosts (w : Ω → ℝ) (c : J → ℝ) (v event : J → Ω → ℝ) (p L : ℝ)
    (hw : ∀ x, 0 ≤ w x) (norm : ∑ x, w x = 1) (hL : 0 ≤ L)
    (eval : ∀ x, ∑ j, c j * v j x = 1)
    (eventPos : ∀ j x, 0 ≤ event j x)
    (hit : ∀ j x, v j x ≠ 0 → event j x = 1)
    (size : ∀ j x, |v j x| ≤ L)
    (freq : ∀ j, ∑ x, w x * event j x ≤ p) :
    1 ≤ (Fintype.card J : ℝ) * p ∧
    1 ≤ (∑ j, |c j|) * (L*p) := by
  constructor
  · have h : ∀ x, 1 ≤ ∑ j, (1:ℝ) * event j x := by
      intro x
      have hj : ∃ j, v j x ≠ 0 := by
        by_contra! bad
        simpa [bad] using eval x
      obtain ⟨j, hn⟩ := hj
      simpa [hit j x hn] using
        (single_le_sum (f := fun i => event i x) (fun i _ => eventPos i x) (mem_univ j))
    simpa using charge w event (fun _ => 1) p hw norm (fun _ => zero_le_one) freq h
  · rw [← mul_assoc, sum_mul]
    apply charge w event (fun j => |c j| * L) p hw norm (fun _ => by positivity) freq
    intro x
    calc
      1 = |∑ j, c j * v j x| := by rw [eval, abs_one]
      _ ≤ ∑ j, |c j * v j x| := abs_sum_le_sum_abs _ _
      _ ≤ _ := by
        refine sum_le_sum fun j _ => ?_
        by_cases h : v j x = 0
        · rw [h, mul_zero, abs_zero]
          exact mul_nonneg (mul_nonneg (abs_nonneg _) hL) (eventPos j x)
        · rw [hit j x h, mul_one, abs_mul]
          exact mul_le_mul_of_nonneg_left (size j x) (abs_nonneg _)

theorem constants (n m X Y : ℝ) (t : ℕ) (hn : 0 < n) (hm : 0 < m)
    (support : 1 ≤ X * (5*(m/n))^t)
    (mass : 1 ≤ Y * (16^t * (5*(m/n))^t)) :
    (n/(5*m))^t ≤ X ∧ (n/(80*m))^t ≤ Y := by
  rw [← mul_pow] at mass
  constructor
  · rw [div_pow, div_le_iff₀ (by positivity)]
    rw [← mul_div_assoc, div_pow, ← mul_div_assoc, le_div_iff₀ (by positivity), one_mul]
      at support
    exact support
  · rw [div_pow, div_le_iff₀ (by positivity)]
    rw [show 16 * (5*(m/n)) = (80*m)/n by ring, div_pow, ← mul_div_assoc,
      le_div_iff₀ (by positivity), one_mul] at mass
    exact mass

#print axioms tail
#print axioms charge
#print axioms twoCosts
#print axioms constants

end RowCosts
