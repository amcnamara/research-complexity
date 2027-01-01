import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MovingSpaces
open Finset
variable {I Ω : Type*} [DecidableEq I]

/-- Ordered products on distinct indices, with no factorial denominators. -/
noncomputable def distinctSum (p : I → ℝ) (s : Finset I) : ℕ → ℝ
  | 0 => 1
  | k+1 => ∑ i ∈ s, p i * distinctSum p (s.erase i) k

theorem nonneg (p : I → ℝ) (hp : ∀ i, 0 ≤ p i) (s : Finset I) (t : ℕ) :
    0 ≤ distinctSum p s t := by
  induction t generalizing s with
  | zero => simp [distinctSum]
  | succ t ih =>
    rw [distinctSum]
    exact sum_nonneg fun i _ => mul_nonneg (hp i) (ih _)

theorem upper (p : I → ℝ) (hp : ∀ i, 0 ≤ p i) (s : Finset I) (t : ℕ) :
    distinctSum p s t ≤ (∑ i ∈ s, p i)^t := by
  induction t generalizing s with
  | zero => simp [distinctSum]
  | succ t ih =>
    rw [distinctSum, pow_succ', sum_mul]
    apply sum_le_sum
    intro i hi
    apply mul_le_mul_of_nonneg_left _ (hp i)
    refine (ih _).trans (pow_le_pow_left₀ (sum_nonneg fun j _ => hp j) ?_ _)
    exact sum_le_sum_of_subset_of_nonneg (erase_subset i s) fun j _ _ => hp j

theorem lower (p : I → ℝ) (hp : ∀ i, 0 ≤ p i ∧ p i ≤ 1)
    (a : ℝ) (ha : 0 ≤ a) (s : Finset I) (t : ℕ)
    (large : a + t ≤ ∑ i ∈ s, p i) : a^t ≤ distinctSum p s t := by
  induction t generalizing s with
  | zero => simp [distinctSum]
  | succ t ih =>
    rw [distinctSum, pow_succ']
    have h : a ≤ ∑ i ∈ s, p i := by
      have h0 : (0:ℝ) ≤ (t.succ:ℝ) := Nat.cast_nonneg _
      linarith
    refine (mul_le_mul_of_nonneg_right h (pow_nonneg ha t)).trans ?_
    rw [sum_mul]
    apply sum_le_sum
    intro i hi
    apply mul_le_mul_of_nonneg_left _ (hp i).1
    apply ih
    rw [Nat.cast_succ] at large
    linarith [sum_erase_add _ p hi, (hp i).2]

/-- Carry an arbitrary disjoint monomial through the moment expansion. -/
theorem moment (samp : Finset Ω) (p : I → ℝ) (X : Ω → I → ℝ) (T : ℕ)
    (ind : ∀ A : Finset I, A.card ≤ T →
      (∑ w ∈ samp, ∏ i ∈ A, X w i) = samp.card * ∏ i ∈ A, p i)
    (s A : Finset I) (d : Disjoint A s) (t : ℕ) (ht : A.card + t ≤ T) :
    (∑ w ∈ samp, (∏ i ∈ A, X w i) * distinctSum (X w) s t) =
      (samp.card * ∏ i ∈ A, p i) * distinctSum p s t := by
  induction t generalizing s A with
  | zero => simpa [distinctSum] using ind A (by omega)
  | succ t ih =>
    simp only [distinctSum, mul_sum]
    rw [sum_comm]
    apply sum_congr rfl
    intro i hi
    have ni : i ∉ A := fun h => disjoint_left.mp d h hi
    have hdis : Disjoint (insert i A) (s.erase i) := by
      rw [disjoint_left]
      intro j hj hj'
      rcases mem_insert.mp hj with rfl | h
      · exact (mem_erase.mp hj').1 rfl
      · exact disjoint_left.mp d h (mem_erase.mp hj').2
    have rec := ih (s.erase i) (insert i A) hdis
      (by rw [card_insert_of_not_mem ni]; omega)
    simp only [prod_insert ni] at rec
    convert rec using 1
    · apply sum_congr rfl
      intro w _
      ring
    · ring

/-- A uniform finite sample tail estimate using only T-wise moments. -/
theorem tail (samp bad : Finset Ω) (sub : bad ⊆ samp)
    (p : I → ℝ) (hp : ∀ i, 0 ≤ p i) (X : Ω → I → ℝ)
    (hx : ∀ w i, 0 ≤ X w i ∧ X w i ≤ 1) (T : ℕ)
    (ind : ∀ A : Finset I, A.card ≤ T →
      (∑ w ∈ samp, ∏ i ∈ A, X w i) = samp.card * ∏ i ∈ A, p i)
    (s : Finset I) (a : ℝ) (ha : 0 ≤ a)
    (large : ∀ w ∈ bad, a + T ≤ ∑ i ∈ s, X w i) :
    bad.card * a^T ≤ samp.card * (∑ i ∈ s, p i)^T := by
  have e := moment samp p X T ind s ∅ (by simp) T (by simp)
  simp only [prod_empty, one_mul, mul_one] at e
  calc
    _ = ∑ _w ∈ bad, a^T := by simp
    _ ≤ ∑ w ∈ bad, distinctSum (X w) s T :=
      sum_le_sum fun w hw => lower _ (hx w) a ha s T (large w hw)
    _ ≤ ∑ w ∈ samp, distinctSum (X w) s T :=
      sum_le_sum_of_subset_of_nonneg sub fun w _ _ => nonneg _ (fun i => (hx w i).1) s T
    _ = _ := e
    _ ≤ _ := mul_le_mul_of_nonneg_left (upper _ hp s T) (Nat.cast_nonneg _)

#print axioms nonneg
#print axioms upper
#print axioms lower
#print axioms moment
#print axioms tail
end MovingSpaces
