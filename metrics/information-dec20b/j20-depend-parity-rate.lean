import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace EvenRate
open Finset

/-- Doubling a sign score across two bits of opposite disagreement masks. -/
theorem cancel (x y z j : ℝ) (hz : z^2 = 1) :
    j*x*y + j*(z*x)*(-z*y) = 0 := by
  linear_combination -j*x*y*hz

/-- At a fixed disagreement mask match the single shared bits to pair
parities. A and D bound squared amplitude sums on the two sectors. -/
theorem matchClasses {ι : Type} [Fintype ι] (a b p q : ι → ℝ) (A D : ℝ)
    (hp : ∑ i, p i ≤ 1) (hq : ∑ i, q i ≤ 1)
    (ha : ∀ i, (a i)^2 ≤ A * p i) (hb : ∀ i, (b i)^2 ≤ D * q i)
    (hA : 0 ≤ A) (hD : 0 ≤ D) :
    (∑ i, a i*b i)^2 ≤ A*D := by
  have H : ∑ i, (a i)^2 ≤ A := by
    apply (sum_le_sum (fun i _ => ha i)).trans
    rw [← mul_sum]
    exact mul_le_of_le_one_right hA hp
  have J : ∑ i, (b i)^2 ≤ D := by
    apply (sum_le_sum (fun i _ => hb i)).trans
    rw [← mul_sum]
    exact mul_le_of_le_one_right hD hq
  exact (sum_mul_sq_le_sq_mul_sq _ _ _).trans
    (mul_le_mul H J (sum_nonneg (fun _ _ => sq_nonneg _)) hA)

abbrev Mask (n : ℕ) := Fin n → Fin 4

noncomputable def weight {n : ℕ} (s : Mask n) : ℝ :=
  ∏ i, if s i = 0 then (3:ℝ) else 2

theorem total (n : ℕ) : ∑ s : Mask n, weight s = 9^n := by
  unfold weight
  rw [← Fintype.prod_sum (fun (_ : Fin n) (x : Fin 4) => if x = 0 then (3:ℝ) else 2)]
  norm_num [Fin.sum_univ_succ]

/-- Shorter masks use their inductive bounds. The all-agree mask
uses the current supremum and is paid for only once. -/
theorem maskStep (n : ℕ) (F : ℝ) (a b : Mask n → ℝ)
    (mass : ∑ i, (a i)^2 ≤ 1)
    (same : (b 0)^2 ≤ F)
    (short : ∀ i, i ≠ 0 → (b i)^2 ≤ weight i) :
    (∑ i, a i * b i)^2 ≤ F + 9^n - 3^n := by
  apply (sum_mul_sq_le_sq_mul_sq _ _ _).trans
  apply (mul_le_of_le_one_left (sum_nonneg (fun i _ => sq_nonneg (b i))) mass).trans
  have h : ∀ i : Mask n, (b i)^2 ≤
      weight i + (if i = 0 then F - 3^n else 0) := by
    intro i
    by_cases hi : i = 0
    · subst i
      have hw : weight (0 : Mask n) = 3^n := by simp [weight]
      rw [hw, if_pos rfl]
      linarith
    · simpa [hi] using short i hi
  apply (sum_le_sum (fun i _ => h i)).trans
  rw [sum_add_distrib, total]
  simp
  linarith

/-- Close the self-reference at every length. -/
theorem close (F : ℝ) (n : ℕ) (h : F^2 ≤ F + 9^n - 3^n) : F ≤ 3^n := by
  have hp : (9:ℝ)^n = (3^n:ℝ)^2 := by rw [← pow_mul, mul_comm, pow_mul]; norm_num
  rw [hp] at h
  have hp' : 1 ≤ (3:ℝ)^n := one_le_pow₀ (by norm_num)
  by_contra! h'
  nlinarith [mul_pos (sub_pos.mpr h') (show 0 < F + 3^n - 1 by linarith)]

/-- Induct simultaneously over all masks, given the conditional probability
decomposition. The least upper bound concerns fourth powers, so no attainment
on positive components is assumed. The index type can vary with the length. -/
theorem allLengths (Q : ℕ → Type) (F : ℕ → ℝ)
    (a b : ∀ n, Q n → Mask n → ℝ)
    (supremum : ∀ n, IsLUB (Set.range fun q : Q n =>
      (∑ s, a n q s * b n q s)^2) ((F n)^2))
    (mass : ∀ n q, ∑ s, (a n q s)^2 ≤ 1)
    (same : ∀ n q, (b n q 0)^2 ≤ F n)
    (changed : ∀ n q s, s ≠ 0 → ∃ k < n, ∃ D : ℝ, 0 ≤ D ∧
      (b n q s)^2 ≤ F k * D ∧ (3:ℝ)^k * D = weight s)
    (n : ℕ) : F n ≤ 3^n := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    apply close
    apply (supremum n).2
    rintro _ ⟨q, rfl⟩
    apply maskStep n (F n) (a n q) (b n q) (mass n q) (same n q)
    intro s hs
    obtain ⟨k, hk, D, hD, hbound, heq⟩ := changed n q s hs
    exact hbound.trans ((mul_le_mul_of_nonneg_right (ih k hk) hD).trans_eq heq)

#print axioms allLengths
#print axioms cancel
#print axioms matchClasses
#print axioms total
#print axioms maskStep
#print axioms close
end EvenRate
