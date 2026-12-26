import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Algebraic parts of (2), (3), (5) and (6) in core.md.
The moment law, degree accounting and restriction are supplied by the hand proof. -/
namespace UnaryDiagonal

theorem shrink (n : ℚ) (C : ℕ → ℚ) (start : C 0 = n+1) (t : ℕ) :
    ∑ i ∈ Finset.range t, 2^i*(C i+n-2*C (i+1)) =
      1 - 2^t*(C t-n) := by
  induction t with
  | zero => simp [start]
  | succ i ih =>
    rw [Finset.sum_range_succ, pow_succ]
    linarith

theorem grow (n : ℚ) (D : ℕ → ℚ) (start : D 0 = n+1) (t : ℕ) :
    ∑ i ∈ Finset.range t, (1/2 : ℚ)^(i+1)*(2*D i-D (i+1)-n) =
      1 - (1/2 : ℚ)^t*(D t-n) := by
  induction t with
  | zero => simp [start]
  | succ i ih =>
    rw [Finset.sum_range_succ, ih, pow_succ _ i]
    ring

def slice (z N : ℚ) : ℕ → ℚ
  | 0 => 1
  | r+1 => slice z N r * (z-r) / (N-r)

-- z may be larger than N, and the previous moment may be zero.
theorem nextBit (z N : ℚ) (r : ℕ) (h : N - r ≠ 0) :
    r*slice z N r + (N-r)*slice z N (r+1) = z*slice z N r := by
  rw [slice]
  field_simp
  ring

variable {ι α : Type}

-- For a fixed activity assignment, used ports have F * X = F.
-- P indexes PORTS. Different ports need not use different bits.
theorem incident (P : Finset ι) (used : ι → ℚ) (x edge : ι → ℚ)
    (H s f : ℚ) (count : ∑ i ∈ P, used i = s)
    (step : ∀ i ∈ P, (H-s)*edge i = f*(x i-used i)) :
    (H-s)*(∑ i ∈ P, edge i) = f*((∑ i ∈ P, x i)-s) := by
  rw [Finset.mul_sum]
  calc
    _ = ∑ i ∈ P, f*(x i-used i) := Finset.sum_congr rfl step
    _ = _ := by rw [← Finset.mul_sum, Finset.sum_sub_distrib, count]

-- f is X_p times the conditional moment. g is the conditional moment
-- with the sum of incident edges inserted. w is an arbitrary signed law.
theorem defect (A : Finset α) (w f g a : α → ℚ) (H K s : ℚ)
    (den : H-s ≠ 0)
    (localStep : ∀ x ∈ A, (H-s)*g x = f x*(a x-s))
    (count : ∑ x ∈ A, w x*f x*a x = K*(∑ x ∈ A, w x*f x)) :
    ∑ x ∈ A, w x*(f x-g x) = (H-K)/(H-s)*(∑ x ∈ A, w x*f x) := by
  have all : (H-s)*(∑ x ∈ A, w x*g x) =
      (∑ x ∈ A, w x*f x*a x) - s*(∑ x ∈ A, w x*f x) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro x hx
    rw [mul_left_comm, localStep x hx]
    ring
  rw [count] at all
  simp only [mul_sub, Finset.sum_sub_distrib]
  rw [div_mul_eq_mul_div, eq_div_iff den]
  linarith

theorem exponent (n q : ℚ) (hn : 128 ≤ n) (hq : 32*q ≤ n) :
    1+n*q+(n+2)*(2*q+1) ≤ n^2/2 := by
  nlinarith [mul_nonneg (show 0 ≤ n by linarith) (sub_nonneg.mpr hq),
             mul_nonneg (show 0 ≤ n by linarith) (sub_nonneg.mpr hn)]

theorem mass (S : Finset ι) (w value : ι → ℚ) (b : ℚ)
    (refute : ∑ i ∈ S, w i * value i = 1)
    (bound : ∀ i ∈ S, |value i| ≤ b) :
    1 ≤ (∑ i ∈ S, |w i|)*b := by
  calc
    (1 : ℚ) = |∑ i ∈ S, w i * value i| := by rw [refute, abs_one]
    _ ≤ ∑ i ∈ S, |w i * value i| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ _ := by
      rw [Finset.sum_mul]
      apply Finset.sum_le_sum
      intro i hi
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (bound i hi) (abs_nonneg _)

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

-- Cap before taking expectations. Huge values on rare survivors are harmless.
theorem capped (S : Finset ι) (v : ι → K) (identity : ∑ i ∈ S, v i = 1) :
    1 ≤ ∑ i ∈ S, min 1 |v i| := by
  by_cases h : ∃ i ∈ S, 1 ≤ |v i|
  · obtain ⟨i, hi, hv⟩ := h
    calc
      (1 : K) = min 1 |v i| := (min_eq_left hv).symm
      _ ≤ _ := Finset.single_le_sum
        (f := fun j => min 1 |v j|) (fun j _ => le_min zero_le_one (abs_nonneg _)) hi
  · calc
      (1 : K) = |∑ i ∈ S, v i| := by rw [identity, abs_one]
      _ ≤ ∑ i ∈ S, |v i| := Finset.abs_sum_le_sum_abs _ _
      _ = _ := by
        apply Finset.sum_congr rfl
        intro i hi
        exact (min_eq_right (le_of_not_ge fun h' => h ⟨i, hi, h'⟩)).symm

theorem averageCap (S : Finset ι) (Ω : Finset α) (p : α → K)
    (positive : ∀ x ∈ Ω, 0 ≤ p x) (total : ∑ x ∈ Ω, p x = 1)
    (v : α → ι → K) (identity : ∀ x ∈ Ω, ∑ i ∈ S, v x i = 1)
    (charge : ι → K)
    (bound : ∀ i ∈ S, (∑ x ∈ Ω, p x * min 1 |v x i|) ≤ charge i) :
    1 ≤ ∑ i ∈ S, charge i := by
  calc
    (1 : K) = ∑ x ∈ Ω, p x := total.symm
    _ ≤ ∑ x ∈ Ω, p x * ∑ i ∈ S, min 1 |v x i| := by
      apply Finset.sum_le_sum
      intro x hx
      exact le_mul_of_one_le_right (positive x hx) (capped S (v x) (identity x hx))
    _ ≤ _ := by
      simp only [Finset.mul_sum]
      rw [Finset.sum_comm]
      exact Finset.sum_le_sum bound

#print axioms capped
#print axioms averageCap
#print axioms shrink
#print axioms grow
#print axioms nextBit
#print axioms incident
#print axioms defect
#print axioms exponent
#print axioms mass
end UnaryDiagonal
