import Continuation
import Squares

/-! For each size use a finite sample space of pairs of lists. Only the
short sizes need be Boolean. At every positive size up to r² we assume the
three moment representations; at zero only one polynomial equality. -/

namespace GridDegree
open Polynomial Finset

structure Rows (I : Type) where
  support : Finset I
  mass : I → ℝ
  nonnegative : ∀ i ∈ support, 0 ≤ mass i
  total : ∑ i ∈ support, mass i = 1
  blue : I → ℝ
  red : I → ℝ

variable {I : Type}

noncomputable def avg (R : Rows I) (f : I → ℝ) := ∑ i ∈ R.support, R.mass i * f i

lemma variance (R : Rows I) : (avg R R.red)^2 ≤ avg R (fun i => (R.red i)^2) := by
  let m := avg R R.red
  have h : 0 ≤ ∑ i ∈ R.support, R.mass i * (R.red i - m)^2 :=
    sum_nonneg fun i hi => mul_nonneg (R.nonnegative i hi) (sq_nonneg _)
  have eq : ∀ i, R.mass i * (R.red i - m)^2 =
      R.mass i * (R.red i)^2 - R.mass i * R.red i * (2*m) + R.mass i * m^2 :=
    fun _ => by ring
  simp only [eq, sum_add_distrib, sum_sub_distrib] at h
  rw [← sum_mul, ← sum_mul, R.total] at h
  dsimp [m, avg] at *
  nlinarith

theorem degree {r d : ℕ} (hr : 1 ≤ r) (rows : ℕ → Rows I)
    (blue red sqred : ℝ[X])
    (db : blue.natDegree ≤ d) (dr : red.natDegree ≤ d) (ds : sqred.natDegree ≤ 2*d)
    (moments : ∀ k : ℕ, 1 ≤ k → k ≤ r*r →
      blue.eval (k:ℝ) = avg (rows k) (rows k).blue ∧
      red.eval (k:ℝ) = avg (rows k) (rows k).red ∧
      sqred.eval (k:ℝ) = avg (rows k) (fun i => ((rows k).red i)^2))
    (short : ∀ k : ℕ, 1 ≤ k → k ≤ r → ∀ i ∈ (rows k).support,
      (rows k).blue i = 0 ∧ ((rows k).red i = 0 ∨ (rows k).red i = 1))
    (singleton : ∀ i ∈ (rows 1).support, (rows 1).red i = 1)
    (formal : red.eval 0 = blue.eval 0) : r ≤ 2*d := by
  by_contra! hd
  have hrr : r ≤ r*r := by nlinarith
  apply SquareGrid.impossible hd
  refine GridContinuation.longGrid hd blue red sqred db dr ds ?_ ?_ formal ?_ ?_
  · intro j
    have a := (moments (j.val+1) (by omega) (by omega)).1
    rw [Nat.cast_add, Nat.cast_one] at a
    rw [a, avg]
    exact sum_eq_zero fun i hi => by
      rw [(short (j.val+1) (by omega) (by omega) i hi).1, mul_zero]
  · intro j
    obtain ⟨b, c⟩ := (moments (j.val+1) (by omega) (by omega)).2
    rw [Nat.cast_add, Nat.cast_one] at b c
    rw [b, c, avg, avg]
    refine sum_congr rfl fun i hi => ?_
    rcases (short (j.val+1) (by omega) (by omega) i hi).2 with h | h <;> simp [h]
  · have b := (moments 1 (by omega) (by omega)).2.1
    rw [Nat.cast_one] at b
    rw [b, avg, ← (rows 1).total]
    refine sum_congr rfl fun i hi => ?_
    rw [singleton i hi, mul_one]
  · intro k hk hkr
    obtain ⟨b, c⟩ := (moments k hk hkr).2
    rw [b, c]
    exact variance _

#print axioms degree
end GridDegree
