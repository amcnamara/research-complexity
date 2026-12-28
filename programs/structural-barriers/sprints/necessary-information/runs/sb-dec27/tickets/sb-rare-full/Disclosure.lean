import Mathlib.Data.Complex.ExponentialBounds
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Finite parts of the disclosure construction. Log comparisons use the
small residual method of the earlier three-strip calculation in Strip.lean.
All search and probability hypotheses are proved in the written argument. -/

namespace Disclosure
open Finset Real
noncomputable section

/-- The two alternatives in (7). A full row can rely on C alone. -/
theorem serve {I : Type*} (y : I) (C P A₀ A₁ : Set I)
    (full selected : Prop) [Decidable selected]
    (nest : A₀ ⊆ A₁) (hit : full → selected)
    (small : ¬full → y ∈ A₀)
    (large : full → y ∉ C → y ∈ A₁)
    (permit : selected → (¬full ∨ y ∉ C) → y ∈ P) :
    y ∈ (if selected then C ∪ (P ∩ A₁) else A₀) := by
  split
  next sel =>
    by_cases f : full
    · by_cases yc : y ∈ C
      · exact Or.inl yc
      · exact Or.inr ⟨permit sel (Or.inr yc), large f yc⟩
    · exact Or.inr ⟨permit sel (Or.inl f), nest (small f)⟩
  next miss => exact small fun f => miss (hit f)

/-- Use the same alternative for every selected strip through a full point. -/
theorem vertical {I : Type*} (y : I) (C P Q R : Set I)
    (permit : y ∉ C → y ∈ P ∧ y ∈ Q ∧ y ∈ R) :
    y ∈ C ∪ (P ∩ Q ∩ R) := by
  by_cases h : y ∈ C
  · exact Or.inl h
  · obtain ⟨hp,hq,hr⟩ := permit h
    exact Or.inr ⟨⟨hp,hq⟩,hr⟩

def d : ℝ := 55193 / 100000
def p : ℝ := 584 / 10000
def x : ℝ := 40032 / 100000
def b : ℝ := 16624 / 100000
def c : ℝ := 24 / 10000
def a : ℝ := 3*p*(1-p)+c
def g : ℝ := 2 / 9
def s : ℝ := 3 / 4
def L : ℝ := -log d / log 2
def J : ℝ := log (4/3) / log 2
def K : ℝ := log (81/56) / (2*log 2)

lemma pos : 0 < log 2 := by linarith [log_two_gt_d9]

/-- Equation (6) in nats, under the cardinality part of (5).
m is the number of distinct full letters and e the allowed deviation. -/
theorem likelihood (k m e : ℝ) (he : 0 ≤ e) (hk : k ≤ m/2+e) :
    k*log (9/4) + (m-k)*log (9/14) ≤ (m*K+2*e)*log 2 := by
  have sum : log (81/56) = log (9/4) + log (9/14) := by
    rw [← log_mul (by norm_num) (by norm_num)]
    norm_num
  have dif : log (7/2) = log (9/4) - log (9/14) := by
    rw [← log_div (by norm_num) (by norm_num)]
    norm_num
  have nonneg : 0 ≤ log (7/2) := log_nonneg (by norm_num)
  have small : log (7/2) ≤ 2*log 2 := by
    have h := log_le_log (by norm_num : (0:ℝ) < 7/2) (by norm_num : (7:ℝ)/2 ≤ 2^2)
    rw [log_pow] at h
    norm_num at h
    exact h
  have gain := (mul_le_mul_of_nonneg_right (show k-m/2 ≤ e by linarith) nonneg).trans
    (mul_le_mul_of_nonneg_left small he)
  have id : K*log 2 = (log (9/4)+log (9/14))/2 := by
    unfold K
    rw [← sum, div_mul_eq_div_div, div_mul_cancel₀ _ pos.ne']
  rw [add_mul, mul_assoc m, id]
  rw [dif] at gain
  linarith only [gain]

/-- On an accepted set, an upper likelihood ratio and at least half
the tilted mass give a lower bound on the original acceptance probability. -/
theorem change_measure {I : Type*} (E : Finset I) (μ ν : I → ℝ) (r : ℝ)
    (hr : 0 < r) (good : 1/2 ≤ ∑ i ∈ E, ν i)
    (bound : ∀ i ∈ E, ν i ≤ r * μ i) :
    (1/2)/r ≤ ∑ i ∈ E, μ i := by
  apply (div_le_iff₀ hr).mpr
  rw [mul_comm, mul_sum]
  exact good.trans (sum_le_sum bound)

lemma half {I : Type*} [Fintype I] (f : I → ℝ) :
    (∑ i, f i / 2) = (∑ i, f i) / 2 := by
  simp_rw [div_eq_mul_inv, sum_mul]

/-- Equation (11) in total bits, given the finite incidence counts.
F and A count all full and all served rows respectively. T indexes short
served verticals, S selected strips and Z layers. -/
theorem cost {S T Z : Type*} [Fintype S] [Fintype T] [Fintype Z]
    (D F A H : ℝ) (ms : S → ℝ) (mz : Z → ℝ) (k : T → ℝ)
    (strips : ∑ i, (D^2-ms i) = D * ∑ v, k v) (full : ∑ i, ms i = 3*F)
    (layers : ∑ z, (D^2-mz z) = H-F) (count : ∑ z, mz z = F)
    (short : ∑ _v : T, D = A-F) :
    F*K + (∑ i, J*(D^2-ms i/2)) +
      (∑ z, (L*(D^2-mz z)+2*J*(mz z/2))) +
      (∑ v, D*(L-k v*J)) = (H+A-2*F)*L+F*(K+5*J/2) := by
  have split : ∑ i, J*(D^2-ms i/2) = J*(D*(∑ v, k v)+3*F/2) := by
    rw [← strips, ← full, ← half ms, ← sum_add_distrib, mul_sum]
    exact sum_congr rfl fun i _ => by ring
  have height : ∑ z, (L*(D^2-mz z)+2*J*(mz z/2)) = L*(H-F)+J*F := by
    rw [sum_add_distrib, ← mul_sum, layers, ← mul_sum, half mz, count]
    ring
  have residual : ∑ v, D*(L-k v*J) = (A-F)*L-D*(∑ v, k v)*J := by
    rw [← short, sum_mul, mul_sum, sum_mul, ← sum_sub_distrib]
    exact sum_congr rfl fun v _ => by ring
  rw [split, height, residual]
  ring

theorem coverage :
    c < 3*p^2/4 ∧ c < 1/400 ∧ x*c < 1/1000 ∧
    x*(1-a) < 1/3 ∧ (1-x)*(1-b)*2/3 < 1/3 := by
  norm_num [a,c,p,x,b]

theorem density :
    0 < d ∧ d < s^2 ∧ g+(1-g)*s^3 = 317/576 ∧
    g+(1-g)*s^3+(1-(g+(1-g)*s^3))/400 < d := by
  norm_num [s,d,g]

theorem log_rate : 8574/10000 < L ∧ L < 85745/100000 := by
  let y := (2:ℝ)^6*d^7
  have hy : 0 < y := by norm_num [y,d]
  have rel : log y = 6*log 2 + 7*log d := by
    unfold y
    rw [log_mul (by norm_num) (pow_ne_zero _ density.1.ne'), log_pow, log_pow]
    norm_num
  have lo : 145/100000 < 1-y := by norm_num [y,d]
  have hi : y⁻¹-1 < 146/100000 := by norm_num [y,d]
  unfold L
  rw [lt_div_iff₀ pos, div_lt_iff₀ pos]
  constructor
  · linarith only [lo, rel, log_le_sub_one_of_pos hy, log_two_lt_d9]
  · linarith only [hi, rel, one_sub_inv_le_log_of_pos hy, log_two_gt_d9]

theorem log_fields : J < 5/12 ∧ K < 4/15 := by
  have hj := log_lt_log (by norm_num : (0:ℝ) < (4/3)^12) (by norm_num :
    ((4:ℝ)/3)^12 < 2^5)
  have hk := log_lt_log (by norm_num : (0:ℝ) < (81/56)^15) (by norm_num :
    ((81:ℝ)/56)^15 < 2^8)
  rw [log_pow, log_pow] at hj hk
  norm_num at hj hk
  unfold J K
  rw [div_lt_iff₀ pos, div_lt_iff₀ (show 0 < 2*log 2 by linarith [pos])]
  constructor <;> linarith only [hj, hk]

theorem both_budgets :
    (1+a-2*c)*L+c*(K+5*J/2) < 999985/1000000 ∧
    (1+b)*L < 999993/1000000 := by
  unfold a c p b
  constructor <;> linarith only [log_rate.2, log_fields.1, log_fields.2]

theorem beat : d < (2 : ℝ)^(-(3000/3499 : ℝ)) := by
  have lo := log_rate.1
  unfold L at lo
  rw [lt_div_iff₀ pos] at lo
  rw [← log_lt_log_iff density.1 (rpow_pos_of_pos (by norm_num) _),
    log_rpow (by norm_num)]
  linarith only [lo, pos]

#print axioms log_rate
#print axioms log_fields
#print axioms both_budgets
#print axioms beat
#print axioms serve
#print axioms vertical
#print axioms likelihood
#print axioms change_measure
#print axioms cost
#print axioms coverage
#print axioms density
end
end Disclosure
