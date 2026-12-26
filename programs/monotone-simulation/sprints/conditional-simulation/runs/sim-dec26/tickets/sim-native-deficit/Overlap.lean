import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Likelihood comparison used after fixing all the outside noise. -/
namespace Overlap

theorem flips {p q : ℝ} {l b : ℕ} (np : 0 ≤ p) (pq : p ≤ q) (hi : q ≤ 1)
    (pos : 1 ≤ l) (small : (b:ℝ)*q ≤ 1/2) :
    q * (p^l*(1-p)^b) ≤ 2*p*(q^l*(1-q)^b) := by
  have nq : 0 ≤ q := np.trans pq
  have pow1 : q*p^l ≤ p*q^l := by
    obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le pos
    rw [pow_add, pow_add, pow_one, pow_one, ← mul_assoc, ← mul_assoc, mul_comm q p]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ np pq n) (by positivity)
  have pow2 : (1-p)^b ≤ 2*(1-q)^b := by
    have low := one_add_mul_le_pow (a := -q) (by linarith) b
    rw [← sub_eq_add_neg] at low
    have h : (1-p)^b ≤ 1 := pow_le_one₀ (by linarith) (by linarith)
    linarith
  have m := mul_le_mul pow1 pow2 (pow_nonneg (by linarith) _) (by positivity)
  linarith

/-- All pair events use the same comparison law, even when their supports differ. -/
theorem bad_mass {ι : Type*} (s : Finset ι) (f g : ι → ℝ) {p q : ℝ} (np : 0 ≤ p)
    (local_bound : ∀ i ∈ s, q * f i ≤ 2*p*g i) (disjoint : ∑ i ∈ s, g i ≤ 1) :
    q * ∑ i ∈ s, f i ≤ 2*p := by
  have h := Finset.sum_le_sum local_bound
  rw [← Finset.mul_sum, ← Finset.mul_sum] at h
  exact h.trans (by nlinarith)

#print axioms flips
#print axioms bad_mass
end Overlap
