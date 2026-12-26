import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! Average over exact intersections with a matching cover. The estimate
uses one sum for all matching sizes. -/

namespace MatchingCover
open Finset
variable {I U V : Type*}

/-- Joint inclusion for a fixed set of r labels in a uniform m-subset.
This inequality remains valid when there are too many labels to include. -/
theorem inclusion {n m : ℕ} (hmn : m ≤ n) (r : ℕ) :
    (m.descFactorial r : ℝ) / n.descFactorial r ≤ ((m : ℝ) / n)^r := by
  induction r with
  | zero => simp [Nat.descFactorial]
  | succ r ih =>
    by_cases h : r < m
    · have hn : 0 < (n : ℝ) := by exact_mod_cast (show 0 < n by omega)
      have hr : 0 < (n : ℝ) - r := sub_pos.mpr (by exact_mod_cast h.trans_le hmn)
      have ratio : ((m : ℝ)-r)/(n-r) ≤ (m : ℝ)/n := by
        rw [div_le_div_iff₀ hr hn]
        have h' : (m : ℝ) ≤ n := by exact_mod_cast hmn
        nlinarith only [mul_le_mul_of_nonneg_left h' (Nat.cast_nonneg (α := ℝ) r)]
      rw [Nat.descFactorial_succ, Nat.descFactorial_succ, Nat.cast_mul, Nat.cast_mul,
        Nat.cast_sub h.le, Nat.cast_sub (h.le.trans hmn), ← div_mul_div_comm, pow_succ']
      exact mul_le_mul ratio ih (by positivity) (by positivity)
    · rw [Nat.descFactorial_of_lt (by omega : m < r+1), Nat.cast_zero, zero_div]
      positivity

/-- S has a labels. Its j forced additional labels must also be selected.
Keep the tail comparison factor. No lower bound on the pool is needed. -/
theorem group (s : Finset U) (p : U → ℝ) (val : U → ℝ)
    (a j q : ℕ) {b r M : ℝ} (hb : 0 ≤ b) (hr : 0 ≤ r) (small : b*r ≤ 1)
    (hM : 0 ≤ M) (hp : ∀ u ∈ s, 0 ≤ p u) (sel : ∑ u ∈ s, p u ≤ r^(a+j))
    (cap : ∀ u ∈ s, |val u| ≤ M*b^(a+j)*2^a / 2^q) :
    |∑ u ∈ s, p u * val u| ≤ M*(2*(b*r))^a / 2^q := by
  calc
    _ ≤ ∑ u ∈ s, p u * (M*b^(a+j)*2^a / 2^q) := by
      refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun u hu => ?_)
      rw [abs_mul, abs_of_nonneg (hp u hu)]
      exact mul_le_mul_of_nonneg_left (cap u hu) (hp u hu)
    _ ≤ r^(a+j) * (M*b^(a+j)*2^a / 2^q) := by
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right sel (by positivity)
    _ = M*(2*(b*r))^a / 2^q * (b*r)^j := by simp only [pow_add, mul_pow]; ring
    _ ≤ _ := mul_le_of_le_one_right (by positivity) (pow_le_one₀ (by positivity) small)

theorem peak (P : Finset I) (k q : ℕ) (Y : Finset I → ℝ)
    (card : P.card = 2*q) {M x : ℝ} (hM : 0 ≤ M) (hx : 0 ≤ x) (small : 8*x ≤ 1)
    (cancel : ∀ S ∈ P.powerset, S.card < k → Y S = 0)
    (cap : ∀ S ∈ P.powerset, k ≤ S.card → |Y S| ≤ M*(2*x)^S.card / 2^q) :
    |∑ S ∈ P.powerset, Y S| ≤ M*(8*x)^k := by
  have hg : (∑ S ∈ P.powerset, (1/4 : ℝ)^S.card) ≤ 2^q := by
    calc
      _ = ((1/4 : ℝ)+1)^P.card := by simpa using sum_pow_mul_eq_add_pow (1/4 : ℝ) 1 P
      _ ≤ _ := by rw [card, pow_mul]; exact pow_le_pow_left₀ (by norm_num) (by norm_num) q
  calc
    _ ≤ ∑ S ∈ P.powerset, M*(8*x)^k / 2^q * (1/4 : ℝ)^S.card := by
      refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun S hS => ?_)
      rcases lt_or_ge S.card k with h | h
      · rw [cancel S hS h, abs_zero]; positivity
      refine (cap S hS h).trans ?_
      have hp : (8*x)^S.card ≤ (8*x)^k :=
        pow_le_pow_of_le_one (by positivity) small h
      rw [show 2*x = (8*x)*(1/4) by ring, mul_pow, ← mul_assoc, mul_div_right_comm]
      gcongr
    _ ≤ M*(8*x)^k / 2^q * 2^q := by
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left hg (by positivity)
    _ = _ := div_mul_cancel₀ _ (by positivity)

/-- Applies to an arbitrary finite real decomposition after evaluating
the same mass-one linear functional on each term. -/
theorem price (s : Finset V) (c y : V → ℝ) {peakMass : ℝ}
    (one : ∑ i ∈ s, c i * y i = 1) (cap : ∀ i ∈ s, |y i| ≤ peakMass) :
    1 ≤ (∑ i ∈ s, |c i|) * peakMass := by
  calc
    _ = |∑ i ∈ s, c i * y i| := by simp [one]
    _ ≤ _ := by
      rw [sum_mul]
      refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i hi => ?_)
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (cap i hi) (abs_nonneg _)

#print axioms inclusion
#print axioms group
#print axioms peak
#print axioms price

end MatchingCover
