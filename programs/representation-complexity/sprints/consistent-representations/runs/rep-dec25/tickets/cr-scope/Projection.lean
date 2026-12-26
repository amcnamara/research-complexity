import Mathlib.Algebra.MvPolynomial.Funext
import Mathlib.Algebra.CharZero.Infinite
import Mathlib.Data.Real.Basic

/- A single product of positive singleton tables works for all the given
   linear functionals. No bound on the number of rows beyond finiteness. -/
namespace ProjectedSupport

open MvPolynomial Finset

variable {I A J : Type*} [Fintype I] [DecidableEq I] [Fintype A] [Fintype J]

theorem simultaneous (P : (I → A) → ℝ) (L : J → (I → A) → ℝ) :
    ∃ t : I → A → ℝ, (∀ i a, 0 < t i a) ∧
      ∀ j, (∑ x, L j x * P x * ∏ i, t i (x i)) ≠ 0 ↔
        ∃ x, L j x * P x ≠ 0 := by
  classical
  let R : J → MvPolynomial (I × A) ℝ :=
    fun j => ∑ x, C (L j x * P x) * ∏ i, X (i, x i) ^ 2
  have ev (j : J) (u : I × A → ℝ) :
      eval u (R j) = ∑ x, L j x * P x * ∏ i, u (i, x i) ^ 2 := by
    simp [R, map_sum, map_prod]
  let active := univ.filter fun j => ∃ x, L j x * P x ≠ 0
  have hn (j : J) (hj : j ∈ active) : R j ≠ 0 := by
    obtain ⟨x, hx⟩ := (mem_filter.mp hj).2
    let u : I × A → ℝ := fun p => if p.2 = x p.1 then 1 else 0
    have select : eval u (R j) = L j x * P x := by
      rw [ev, sum_eq_single x]
      · simp [u]
      · intro y _ hy
        obtain ⟨i, hi⟩ := Function.ne_iff.mp hy
        have zero : (∏ k, u (k, y k) ^ 2) = 0 :=
          prod_eq_zero (mem_univ i) (by simp [u, hi])
        rw [zero, mul_zero]
      · simp
    intro h
    exact hx (by rw [← select, h, map_zero])
  let G : MvPolynomial (I × A) ℝ := (∏ p : I × A, X p) * ∏ j ∈ active, R j
  have positive : G ≠ 0 :=
    mul_ne_zero (prod_ne_zero_iff.mpr (fun p _ => X_ne_zero p)) (prod_ne_zero_iff.mpr hn)
  obtain ⟨u, hu⟩ : ∃ u, eval u G ≠ 0 := by
    by_contra! h
    exact positive (MvPolynomial.funext fun u => by rw [h, map_zero])
  have both : (∏ p, u p) * (∏ j ∈ active, eval u (R j)) ≠ 0 := by
    simpa only [G, map_mul, map_prod, eval_X] using hu
  obtain ⟨hu', hr⟩ := mul_ne_zero_iff.mp both
  refine ⟨fun i a => u (i, a) ^ 2,
    fun i a => sq_pos_of_ne_zero (prod_ne_zero_iff.mp hu' _ (mem_univ (i, a))), ?_⟩
  intro j
  constructor
  · intro nz
    by_contra hempty
    apply nz
    apply Finset.sum_eq_zero
    intro x _
    have hzero : L j x * P x = 0 := by
      by_contra h
      exact hempty ⟨x, h⟩
    rw [hzero, zero_mul]
  · intro h
    rw [← ev]
    exact prod_ne_zero_iff.mp hr j (mem_filter.mpr ⟨mem_univ j, h⟩)

#print axioms simultaneous

/-- If one projected coordinate vanishes for all sign choices of a scalar
amplitude, the linear row never touches its support. -/
theorem forced_zero {X : Type*} [Fintype X] (a L : X → ℝ)
    (h : ∀ b : X → ℝ, (∀ x, b x ^ 2 = a x ^ 2) → ∑ x, L x * b x = 0)
    (y : X) : L y * a y ^ 2 = 0 := by
  classical
  let b : X → ℝ := fun x => if x = y then -a x else a x
  have hb : ∀ x, b x ^ 2 = a x ^ 2 := by
    intro x
    by_cases e : x = y <;> simp [b, e]
  have hs : (∑ x, (L x * a x - L x * b x)) = 0 := by
    rw [sum_sub_distrib, h a (fun _ => rfl), h b hb, sub_zero]
  rw [sum_eq_single y] at hs
  · simp only [b, if_true, mul_neg, sub_neg_eq_add] at hs
    have hz := add_self_eq_zero.mp hs
    rw [sq, ← mul_assoc, hz, zero_mul]
  · intro x _ hxy
    simp [b, hxy]
  · simp

#print axioms forced_zero

end ProjectedSupport
