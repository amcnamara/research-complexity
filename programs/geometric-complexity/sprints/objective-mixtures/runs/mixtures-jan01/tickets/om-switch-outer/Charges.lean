import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Counts for the weighted trace argument. -/
namespace SwitchCharges

open Finset
open scoped Classical

/-- Each positive trace of length m has 1+⌊(m-1)/s⌋ blocks. -/
theorem blocks (m s : ℕ) :
    s * ((m-1)/s) ≤ m := (Nat.mul_div_le _ _).trans (Nat.sub_le _ _)

/-- A rejected ordinary budget gives a strict inequality at every node. -/
theorem strict (s mass misses credit cost T : ℝ) (hs : 0 < s)
    (avail : misses+credit ≤ mass) (used : s*(cost-misses) ≤ T)
    (bad : mass < cost) : s*credit < T := by
  exact lt_of_lt_of_le (mul_lt_mul_of_pos_left (by linarith) hs) used

/-- Load just before deletion, counting any new assignment at this step. -/
theorem cap (old fresh : ℝ) (le : old ≤ 2)
    (step : fresh = 0 ∨ (old < 1 ∧ fresh ≤ 1)) : old+fresh ≤ 2 := by
  rcases step with h | ⟨h, h'⟩ <;> linarith

variable {ι : Type*} {k : ℕ}

/-- P is the sum of the charges never cleared. For each such charge,
    B records all optional labels of its mask at assignment. The load
    at each label's departure includes all the indicated charges. -/
theorem outstanding (s : ℕ) (P : Finset ι) (B : ι → Finset (Fin k)) (c : ι → ℝ)
    (pos : ∀ a ∈ P, 0 ≤ c a)
    (size : ∀ a ∈ P, s+1 ≤ (B a).card)
    (exitBound : ∀ i, (∑ a ∈ P, if i ∈ B a then c a else 0) ≤ 2) :
    ((s : ℝ)+1)*(∑ a ∈ P, c a) ≤ 2*(k : ℝ) := by
  calc
    _ ≤ ∑ a ∈ P, ((B a).card : ℝ)*c a := by
      rw [mul_sum]
      apply sum_le_sum
      intro a ha
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast size a ha) (pos a ha)
    _ = ∑ a ∈ P, ∑ i : Fin k, if i ∈ B a then c a else 0 := by
      apply sum_congr rfl
      intro a _
      rw [← sum_filter]
      simp
    _ = ∑ i : Fin k, ∑ a ∈ P, if i ∈ B a then c a else 0 := sum_comm
    _ ≤ ∑ _i : Fin k, (2 : ℝ) := sum_le_sum fun i _ => exitBound i
    _ = 2*(k : ℝ) := by simp [mul_comm]

/-- Cleared charges compare to final mass using only the last T. -/
theorem cleared (R : Finset ι) (c w L : ι → ℝ) (K T G : ℝ)
    (hk : 0 ≤ K) (weight : ∑ a ∈ R, w a ≤ G)
    (paid : ∀ a ∈ R, c a * L a = w a)
    (norm : ∀ a ∈ R, T ≤ K*L a)
    (pos : ∀ a ∈ R, 0 ≤ c a) :
    (∑ a ∈ R, c a)*T ≤ K*G := by
  rw [sum_mul]
  apply le_trans _ (mul_le_mul_of_nonneg_left weight hk)
  rw [mul_sum]
  apply sum_le_sum
  intro a ha
  rw [← paid a ha, mul_left_comm]
  exact mul_le_mul_of_nonneg_left (norm a ha) (pos a ha)

/-- An outstanding charge on a final one- or two-hit mask can fund
    at most one further hit. Other charges can fund at most two. -/
theorem visits (P R : Finset ι) (c : ι → ℝ) (n : ℕ) (u : Fin n → ι → ℝ)
    (perStep : ∀ i, 1 ≤ (∑ a ∈ P, u i a) + ∑ a ∈ R, u i a)
    (once : ∀ a ∈ P, (∑ i, u i a) ≤ c a)
    (twice : ∀ a ∈ R, (∑ i, u i a) ≤ 2*c a) :
    (n : ℝ) ≤ (∑ a ∈ P, c a) + 2*∑ a ∈ R, c a := by
  have h := sum_le_sum (s := univ) (fun i _ => perStep i)
  rw [sum_add_distrib, sum_comm, sum_comm (t := R)] at h
  simp only [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one] at h
  apply h.trans
  rw [mul_sum]
  exact add_le_add (sum_le_sum once) (sum_le_sum twice)

/-- Count fresh assignments and loaded steps separately.
    The two real parameters P and R are the sums in the previous lemmas. -/
theorem length (P R K s T G fresh hit : ℝ) (hk : 0 < K) (hs : 0 < s)
    (hp : 0 ≤ P) (hg : 0 ≤ G)
    (assigned : fresh = P+R) (visits : hit ≤ P+2*R)
    (left : (s+1)*P ≤ 2*K) (done : R*T ≤ K*G) (reject : s*G < T) :
    s*(fresh+hit) < 7*K := by
  have ht := lt_of_le_of_lt (mul_nonneg hs.le hg) reject
  have small : s*R < K := by
    apply lt_of_mul_lt_mul_right _ ht.le
    calc
      _ = s*(R*T) := mul_assoc _ _ _
      _ ≤ s*(K*G) := mul_le_mul_of_nonneg_left done hs.le
      _ = K*(s*G) := mul_left_comm _ _ _
      _ < _ := mul_lt_mul_of_pos_left reject hk
  nlinarith [mul_le_mul_of_nonneg_left visits hs.le]

#print axioms blocks
#print axioms strict
#print axioms cap
#print axioms outstanding
#print axioms cleared
#print axioms visits
#print axioms length
end SwitchCharges
