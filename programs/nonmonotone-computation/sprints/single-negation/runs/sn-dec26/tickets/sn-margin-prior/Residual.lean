import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Real law, integral multiplicities. Arbitrary real observations include gate
costs as well as correctness counts. -/
noncomputable section
open Finset
namespace Residual
variable {ι : Type} [Fintype ι]

def left (p : ι → ℝ) (J : ℕ) (i : ι) : ℝ :=
  (J:ℝ)*p i - ↑⌊(J:ℝ)*p i⌋₊

theorem budget (p : ι → ℝ) (J : ℕ) (hp : ∀ i, 0 ≤ p i)
    (total : ∑ i, p i = 1) :
    ∃ R : ℕ, (∑ i, ⌊(J:ℝ)*p i⌋₊) + R = J ∧ (R:ℝ) = ∑ i, left p J i := by
  have s : ∑ i, (J:ℝ)*p i = (J:ℝ) := by rw [← mul_sum, total, mul_one]
  have h := sum_le_sum (s := univ)
    (fun i _ => Nat.floor_le (mul_nonneg (Nat.cast_nonneg J) (hp i)))
  rw [s, ← Nat.cast_sum] at h
  have he : ∑ i, ⌊(J:ℝ)*p i⌋₊ ≤ J := by exact_mod_cast h
  refine ⟨_, Nat.add_sub_of_le he, ?_⟩
  unfold left
  rw [sum_sub_distrib, s, Nat.cast_sub he, Nat.cast_sum]

theorem price (p f : ι → ℝ) (J : ℕ) :
    (∑ i, (↑⌊(J:ℝ)*p i⌋₊ : ℝ)*f i) + (∑ i, left p J i * f i) =
    (J:ℝ) * ∑ i, p i * f i := by
  rw [← sum_add_distrib, mul_sum]
  refine sum_congr rfl ?_
  intro i _
  unfold left
  ring

theorem tail [DecidableEq ι] (p : ι → ℝ) (J : ℕ) (S : Finset ι) :
    ∑ i, left p J i ≤ (S.card:ℝ) + (J:ℝ) * ∑ i ∈ univ \ S, p i := by
  have h : ∑ i ∈ S, left p J i ≤ ∑ _i ∈ S, (1:ℝ) := by
    refine sum_le_sum fun i _ => ?_
    unfold left
    linarith [Nat.lt_floor_add_one ((J:ℝ)*p i)]
  simp only [sum_const, nsmul_eq_mul, mul_one] at h
  have t : ∑ i ∈ univ \ S, left p J i ≤ ∑ i ∈ univ \ S, (J:ℝ)*p i := by
    exact sum_le_sum fun i _ => sub_le_self _ (Nat.cast_nonneg _)
  rw [← sum_sdiff (subset_univ S), add_comm (∑ i ∈ univ \ S, left p J i) _, mul_sum]
  exact add_le_add h t

theorem enough (u e j t η : ℝ) (hj : 0 ≤ j)
    (ht : 2*u*t ≤ (j*e)^2) (hz : 2*u*η ≤ j*e^2) :
    u*(t+η*j) ≤ (j*e)^2 := by
  nlinarith [mul_le_mul_of_nonneg_right hz hj]

#print axioms budget
#print axioms price
#print axioms tail
#print axioms enough
end Residual
