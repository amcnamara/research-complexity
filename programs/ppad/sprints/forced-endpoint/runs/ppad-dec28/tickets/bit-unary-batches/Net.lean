import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
/-! Deterministic finite version of the sample used in cells.md. -/
namespace UnaryNet
open Finset
noncomputable section

variable {I Z : Type} [Fintype I] [Nonempty I] [Fintype Z]

def total (xs : List (Z → ℝ)) (z : Z) := (xs.map (fun p => p z)).sum

def energy (m : Z → ℝ) (xs : List (Z → ℝ)) :=
  ∑ z, (total xs z - (xs.length : ℝ) * m z)^2

theorem choose (p : I → Z → ℝ) (m w : Z → ℝ)
    (mean : ∀ z, ∑ i, p i z = (Fintype.card I : ℝ) * m z) :
    ∃ i, ∑ z, w z * (p i z - m z) ≤ 0 := by
  have h : (∑ i, ∑ z, w z * (p i z - m z)) ≤ ∑ _i : I, (0 : ℝ) := by
    rw [sum_comm]
    simp only [← mul_sum, sum_sub_distrib, mean, sum_const, card_univ, nsmul_eq_mul,
      sub_self, mul_zero, sum_const_zero, le_refl]
  obtain ⟨i, _, hi⟩ := exists_le_of_sum_le univ_nonempty h
  exact ⟨i, hi⟩

private theorem step (m p : Z → ℝ) (xs : List (Z → ℝ))
    (h : ∑ z, (total xs z - (xs.length : ℝ) * m z - m z) * (p z - m z) ≤ 0) :
    energy m (p :: xs) ≤ energy m xs + ∑ z, p z ^ 2 := by
  have eq : energy m (p :: xs) = energy m xs + (∑ z, p z ^ 2) +
      2 * (∑ z, (total xs z - (xs.length : ℝ) * m z - m z) * (p z - m z)) -
      ∑ z, m z ^ 2 := by
    unfold energy
    rw [mul_sum, ← sum_add_distrib, ← sum_add_distrib, ← sum_sub_distrib]
    apply sum_congr rfl
    intro z _
    simp [total]
    ring
  have e : 0 ≤ ∑ z, m z ^ 2 := sum_nonneg fun z _ => sq_nonneg _
  linarith

theorem sample (p : I → Z → ℝ) (m : Z → ℝ) (R : ℝ)
    (mean : ∀ z, ∑ i, p i z = (Fintype.card I : ℝ) * m z)
    (size : ∀ i, ∑ z, p i z ^ 2 ≤ R) (k : ℕ) :
    ∃ xs : List (Z → ℝ), xs.length = k ∧
      (∀ q ∈ xs, ∃ i, q = p i) ∧ energy m xs ≤ (k : ℝ) * R := by
  induction k with
  | zero => exact ⟨[], by simp [energy, total]⟩
  | succ k ih =>
    obtain ⟨xs, hk, hv, he⟩ := ih
    obtain ⟨i, hi⟩ := choose p m (fun z => total xs z - xs.length * m z - m z) mean
    refine ⟨p i :: xs, by simp [hk], ?_, ?_⟩
    · intro q h
      rcases List.mem_cons.mp h with rfl|hx
      · exact ⟨i, rfl⟩
      · exact hv q hx
    · rw [Nat.cast_succ, add_mul, one_mul]
      exact le_trans (step m (p i) xs hi) (add_le_add he (size i))

theorem discrepancy (m : Z → ℝ) (xs : List (Z → ℝ)) (D : Finset Z) :
    ((∑ z ∈ D, total xs z) - (xs.length : ℝ) * (∑ z ∈ D, m z))^2 ≤
      (D.card : ℝ) * energy m xs := by
  rw [mul_sum, ← sum_sub_distrib]
  exact le_trans sq_sum_le_card_mul_sum_sq
    (mul_le_mul_of_nonneg_left (sum_le_univ_sum_of_nonneg fun z => sq_nonneg _) (by positivity))

theorem catchHeavy (p : I → Z → ℝ) (m : Z → ℝ) (R ε : ℝ) (d k : ℕ)
    (mean : ∀ z, ∑ i, p i z = (Fintype.card I : ℝ) * m z)
    (size : ∀ i, ∑ z, p i z ^ 2 ≤ R) (pos : 0 < k) (ne : 0 ≤ ε) (nn : 0 ≤ R)
    (budget : (d : ℝ) * (k * R) ≤ (k * ε)^2) :
    ∃ xs : List (Z → ℝ), xs.length = k ∧ (∀ q ∈ xs, ∃ i, q = p i) ∧
      ∀ D E : Finset Z, D.card ≤ d → E.card ≤ d →
        (∑ z ∈ D, total xs z) ≤ (∑ z ∈ E, total xs z) →
        (∑ z ∈ D, m z) ≤ (∑ z ∈ E, m z) + 2*ε := by
  obtain ⟨xs, hk, hv, he⟩ := sample p m R mean size k
  refine ⟨xs, hk, hv, ?_⟩
  have kpos : (0 : ℝ) < k := by exact_mod_cast pos
  have bound (U : Finset Z) (hu : U.card ≤ d) :
      |(∑ z ∈ U, total xs z) - (k : ℝ) * (∑ z ∈ U, m z)| ≤ k * ε := by
    have sq := discrepancy m xs U
    rw [hk] at sq
    have le : (U.card : ℝ) ≤ d := by exact_mod_cast hu
    have h := sq.trans ((mul_le_mul_of_nonneg_left he (by positivity)).trans
      ((mul_le_mul_of_nonneg_right le (by positivity)).trans budget))
    exact le_of_sq_le_sq (by rwa [sq_abs]) (by positivity)
  intro D E hd hE comp
  have h1 := (abs_le.mp (bound D hd)).1
  have h2 := (abs_le.mp (bound E hE)).2
  apply le_of_mul_le_mul_left _ kpos
  linarith

#print axioms sample
#print axioms discrepancy
#print axioms catchHeavy
end
end UnaryNet
