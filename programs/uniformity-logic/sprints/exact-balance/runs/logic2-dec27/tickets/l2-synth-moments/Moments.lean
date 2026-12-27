import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Eval.Degree
import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Tactic.Ring

/- Certificates for exact integer histograms, using ordinary powers, including order zero. -/
namespace HistoryMoments
open Polynomial Finset

lemma euler (p : ℤ[X]) (i : ℕ) :
    (X * derivative p).coeff i = p.coeff i * (i : ℤ) := by
  cases i with
  | zero => simp
  | succ i => rw [coeff_X_mul, coeff_derivative, Nat.cast_succ]

lemma loseOne (p : ℤ[X]) (k : ℕ) (root : (1-X)^(k+1) ∣ p) :
    (1-X)^k ∣ X * derivative p := by
  obtain ⟨g,rfl⟩ := root
  rw [derivative_mul, derivative_pow, Nat.add_sub_cancel]
  refine ⟨X * (C ((k+1 : ℕ) : ℤ) * derivative (1-X) * g + (1-X) * derivative g), ?_⟩
  rw [pow_succ]
  ring

theorem vanish (k n : ℕ) (p : ℤ[X]) (size : p.natDegree < n)
    (root : (1-X)^(k+1) ∣ p) :
    ∑ i ∈ range n, p.coeff i * (i : ℤ)^k = 0 := by
  induction k generalizing p with
  | zero =>
    have h : p.eval 1 = 0 := by
      obtain ⟨g, rfl⟩ := root
      simp
    rw [eval_eq_sum_range' size] at h
    simpa using h
  | succ k ih =>
    have degree : (X * derivative p).natDegree ≤ p.natDegree := by
      apply natDegree_le_iff_coeff_eq_zero.mpr
      intro i hi
      rw [euler, coeff_eq_zero_of_natDegree_lt hi, zero_mul]
    rw [← ih _ (degree.trans_lt size) (loseOne p (k+1) root)]
    apply sum_congr rfl
    intro i _
    rw [euler, pow_succ]
    ring

theorem matching (n m : ℕ) (b q : ℤ[X]) (root : (1-X)^(m+1) ∣ b)
    (size : (b*q).natDegree < n) (left right : ℕ → ℕ)
    (counts : ∀ i < n, (left i : ℤ) - right i = (b*q).coeff i) (k : ℕ) (hk : k ≤ m) :
    ∑ i ∈ range n, (left i : ℤ) * (i : ℤ)^k =
      ∑ i ∈ range n, (right i : ℤ) * (i : ℤ)^k := by
  have dv : (1-X)^(k+1) ∣ b*q :=
    dvd_mul_of_dvd_left ((pow_dvd_pow _ (Nat.succ_le_succ hk)).trans root) _
  rw [← sub_eq_zero, ← sum_sub_distrib, ← vanish k n _ size dv]
  apply sum_congr rfl
  intro i hi
  rw [← sub_mul, counts i (mem_range.mp hi)]

theorem disparity (b q : ℤ[X]) (unit : b.coeff 0 = 1) (left right total : ℕ)
    (counts : (left : ℤ) - right = (b*q).coeff 0) :
    ((total : ℤ) - right) - (total - (left : ℤ)) = q.coeff 0 := by
  simp [coeff_mul, unit] at counts
  omega

#print axioms loseOne
#print axioms vanish
#print axioms matching
#print axioms disparity
end HistoryMoments
