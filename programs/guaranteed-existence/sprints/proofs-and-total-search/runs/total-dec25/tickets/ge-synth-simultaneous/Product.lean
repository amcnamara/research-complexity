import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The scalar extension estimate, choice of one restriction, and all three
    source cases in the tensor estimate. The hypotheses about the signed
    measures and the restriction distribution are derived in product.md. -/

namespace Simultaneous
open Finset

/-- d = H - s, k = K - s. The optional side permits k = d + 1.
    Charge the constant of a complementary literal too. -/
theorem extend (n d k x w edges : ℝ) (hn : 0 < n) (hd : n ≤ 3*d)
    (hk : k ≤ d+1) (hx : 0 ≤ x) (hw : x ≤ w) (hs : d * edges = k * x) :
    w + edges ≤ (2 + 3/n) * w := by
  have hpos : 0 < d := by linarith
  have h : d * (edges-w) ≤ w := by
    rw [mul_sub, hs]
    nlinarith [mul_le_mul_of_nonneg_right hk hx,
               mul_le_mul_of_nonneg_left hw hpos.le]
  have h' : n * (edges-w) ≤ 3*w := by
    by_cases e : 0 ≤ edges-w
    · nlinarith [mul_le_mul_of_nonneg_right hd e]
    · nlinarith [mul_nonpos_of_nonneg_of_nonpos hn.le (le_of_not_ge e)]
  field_simp
  rw [le_div_iff₀ hn]
  linarith

variable {I R : Type} [Fintype I] [Fintype R]

/-- Each entry of hit is the indicator for a wide term surviving a restriction.
    No independence between terms is assumed. -/
theorem avoid (hit : I → R → ℝ) (p : ℝ)
    (h : ∀ i, ∑ r, hit i r ≤ p * (Fintype.card R : ℝ))
    (hR : 0 < (Fintype.card R : ℝ)) (small : (Fintype.card I : ℝ) * p < 1) :
    ∃ r, ∑ i, hit i r < 1 := by
  by_contra bad
  have hbad : ∀ r, (1 : ℝ) ≤ ∑ i, hit i r :=
    fun r => le_of_not_gt fun hr => bad ⟨r, hr⟩
  have t : (Fintype.card R : ℝ) ≤
      (Fintype.card I : ℝ) * (p * (Fintype.card R : ℝ)) := by
    calc
      _ = ∑ _r : R, (1 : ℝ) := by simp
      _ ≤ ∑ r, ∑ i, hit i r := sum_le_sum fun r _ => hbad r
      _ = ∑ i, ∑ r, hit i r := sum_comm
      _ ≤ ∑ _i : I, p * (Fintype.card R : ℝ) := sum_le_sum fun i _ => h i
      _ = _ := by simp
  rw [← mul_assoc] at t
  exact (not_lt_of_ge t) (by simpa using mul_lt_mul_of_pos_right small hR)

/-- A surviving term either tests a count violation, or has a zero optional
    or pebbling factor. Killed terms can be represented by zero factors. -/
theorem charge (w a b c : I → ℝ) (D B : ℝ) (hD : 0 ≤ D) (hB : 0 ≤ B)
    (sources : ∀ i, |a i| ≤ D ∨ b i = 0 ∨ c i = 0)
    (tests : ∀ i, |b i| * |c i| ≤ B)
    (identity : ∑ i, w i * a i * b i * c i = 1) :
    1 ≤ (∑ i, |w i|) * (D * B) := by
  calc
    1 = |∑ i, w i * a i * b i * c i| := by rw [identity, abs_one]
    _ ≤ ∑ i, |w i * a i * b i * c i| := abs_sum_le_sum_abs _ _
    _ ≤ _ := by
      rw [sum_mul]
      refine sum_le_sum fun i _ => ?_
      simp only [abs_mul]
      rw [mul_assoc (|w i| * |a i|), mul_assoc]
      apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
      rcases sources i with ha | hb | hc
      · exact mul_le_mul ha (tests i) (mul_nonneg (abs_nonneg _) (abs_nonneg _)) hD
      · simpa [hb] using mul_nonneg hD hB
      · simpa [hc] using mul_nonneg hD hB

#print axioms extend
#print axioms avoid
#print axioms charge
end Simultaneous
