import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Local real identities for the bounded-pattern mixture review. -/
namespace PatternCheck
open Finset

/-- S is the sum of the hits so far and P their unordered pair sum. -/
def Good (S P : ℝ) : Prop := 0 ≤ S ∧ 0 ≤ P ∧ 0 ≤ 1 - S + P

theorem start : Good 0 0 := by simp [Good]

theorem appendHit {S P y : ℝ} (h : Good S P) (lo : 0 ≤ y) (hi : y ≤ 1) :
    Good (S + y) (P + y * S) := by
  obtain ⟨hs, hp, hd⟩ := h
  refine ⟨add_nonneg hs lo, add_nonneg hp (mul_nonneg lo hs), ?_⟩
  have aux := add_nonneg (mul_nonneg (sub_nonneg.mpr hi) hd) (mul_nonneg lo hp)
  linarith only [aux]

theorem modes {S P s t : ℝ} (h : Good S P) (hs : s = 0 ∨ s = 1)
    (ht : t = 0 ∨ t = 1) : 0 ≤ t * (1 - s) + (s - t) * S + P := by
  obtain ⟨h₁,h₂,h₃⟩ := h
  rcases hs with rfl | rfl <;> rcases ht with rfl | rfl <;> linarith

variable {E A : Type*} [Fintype E] [Fintype A]

/-- A true binary bit may be compared to any distribution of provisional bits. -/
theorem binaryAverage (p v : E → ℝ) (hp : ∀ e, 0 ≤ p e) (mass : ∑ e, p e = 1)
    (hv : ∀ e, 0 ≤ v e ∧ v e ≤ 1) (x : ℝ) (hx : x = 0 ∨ x = 1) :
    (0 ≤ ∑ e, p e * v e) ∧ (∑ e, p e * v e) ≤ 1 ∧
    |x - ∑ e, p e * v e| = ∑ e, p e * |x - v e| := by
  have lo : 0 ≤ ∑ e, p e * v e :=
    sum_nonneg fun e _ => mul_nonneg (hp e) (hv e).1
  have hi : (∑ e, p e * v e) ≤ 1 :=
    (sum_le_sum fun e _ => mul_le_of_le_one_right (hp e) (hv e).2).trans mass.le
  refine ⟨lo, hi, ?_⟩
  rcases hx with rfl | rfl
  · rw [zero_sub, abs_neg, abs_of_nonneg lo]
    exact sum_congr rfl (fun e _ => by rw [zero_sub, abs_neg, abs_of_nonneg (hv e).1])
  · rw [abs_of_nonneg (sub_nonneg.mpr hi)]
    calc
      _ = ∑ e, (p e - p e * v e) := by rw [sum_sub_distrib, mass]
      _ = _ := sum_congr rfl fun e _ => by
        rw [abs_of_nonneg (sub_nonneg.mpr (hv e).2)]
        ring

/-- For one label, split its terminal contribution into nonnegative
    residuals and the expected cost of mismatching the original mask. -/
theorem terminal (p : E → ℝ) (hp : ∀ e, 0 ≤ p e) (mass : ∑ e, p e = 1)
    (w x : A → ℝ) (v : A → E → ℝ) (hx : ∀ a, x a = 0 ∨ x a = 1)
    (hv : ∀ a e, 0 ≤ v a e ∧ v a e ≤ 1)
    (d pen : E → ℝ) (K k : ℝ)
    (hd : ∀ e, d e = ∑ a, w a * |x a - v a e|)
    (margin : ∀ e, k * d e ≤ K * pen e) :
    (∀ e, 0 ≤ K * pen e - k * d e) ∧
    ∑ e, p e * (K * pen e) = (∑ e, p e * (K * pen e - k * d e)) +
      k * ∑ a, w a * |x a - ∑ e, p e * v a e| := by
  refine ⟨fun e => sub_nonneg.mpr (margin e), ?_⟩
  have swap : (∑ a, w a * |x a - ∑ e, p e * v a e|) =
      ∑ e, p e * d e := by
    calc
      _ = ∑ a, ∑ e, w a * (p e * |x a - v a e|) := by
        apply sum_congr rfl
        intro a _
        rw [(binaryAverage p (v a) hp mass (hv a) (x a) (hx a)).2.2, mul_sum]
      _ = _ := by
        rw [sum_comm]
        apply sum_congr rfl
        intro e _
        rw [hd e, mul_sum]
        exact sum_congr rfl fun a _ => by ring
  rw [swap, mul_sum, ← sum_add_distrib]
  exact sum_congr rfl fun e _ => by ring

/-- Regroup by incoming mass. Coefficients for absent dependencies are zero.
    Alternative types can differ from node to node. -/
theorem slack {I : Type*} [Fintype I] {J : I → Type*} [∀ i, Fintype (J i)]
    (W B : I → ℝ) (z φ : ∀ i, J i → ℝ) (c : ∀ j, J j → I → ℝ)
    (balance : ∀ i, ∑ h, z i h = B i + ∑ j, ∑ h, c j h i * z j h) :
    ∑ j, ∑ h, z j h * (W j - φ j h - ∑ i, c j h i * W i) =
      (∑ i, B i * W i) - ∑ j, ∑ h, z j h * φ j h := by
  have swap :
      (∑ j, ∑ h, z j h * ∑ i, c j h i * W i) =
      ∑ i, (∑ j, ∑ h, c j h i * z j h) * W i := by
    calc
      _ = ∑ j, ∑ i, ∑ h, z j h * (c j h i * W i) := by
        apply sum_congr rfl
        intro j _
        simp only [mul_sum]
        rw [sum_comm]
      _ = _ := by
        rw [sum_comm]
        simp only [sum_mul]
        exact sum_congr rfl fun i _ => sum_congr rfl fun j _ =>
          sum_congr rfl fun h _ => by ring
  simp only [mul_sub, sum_sub_distrib]
  rw [swap]
  have base : (∑ j, ∑ h, z j h * W j) =
      (∑ j, B j * W j) + ∑ i, (∑ j, ∑ h, c j h i * z j h) * W i := by
    rw [← sum_add_distrib]
    apply sum_congr rfl
    intro j _
    rw [← sum_mul, balance j, add_mul]
  rw [base]
  ring

#print axioms start
#print axioms appendHit
#print axioms modes
#print axioms binaryAverage
#print axioms terminal
#print axioms slack
end PatternCheck
