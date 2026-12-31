import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.Linarith

namespace RequestSharing
open Module LinearMap Submodule
open scoped Classical
noncomputable section

/-- Twice the monomial growth for up to 2u−1 leading monomials. -/
def growth (u n : ℤ) := 2*u*n - n*n + n + 2*(u-1)*max 0 (n-u)

/-- Splitting the leading terms between two nonempty groups incurs a
    strict extra payment when their total exceeds the variable count. -/
theorem split (u a b : ℤ) (ha : 1 ≤ a) (hb : 1 ≤ b) (h : a+b < 2*u) :
    growth u (a+b) + 2*max 0 (a+b-u) ≤ growth u a + growth u b := by
  unfold growth
  by_cases small : a+b ≤ u
  · rw [max_eq_left (show a+b-u ≤ 0 by omega), max_eq_left (show a-u ≤ 0 by omega),
        max_eq_left (show b-u ≤ 0 by omega)]
    nlinarith
  rw [max_eq_right (show 0 ≤ a+b-u by omega)]
  by_cases left : a ≤ u
  · rw [max_eq_left (show a-u ≤ 0 by omega)]
    by_cases right : b ≤ u
    · rw [max_eq_left (show b-u ≤ 0 by omega)]
      nlinarith [mul_nonneg (sub_nonneg.mpr left) (sub_nonneg.mpr right)]
    · rw [max_eq_right (show 0 ≤ b-u by omega)]
      nlinarith [mul_nonneg (sub_nonneg.mpr ha) (show 0 ≤ b-u by omega)]
  · rw [max_eq_right (show 0 ≤ a-u by omega), max_eq_left (show b-u ≤ 0 by omega)]
    nlinarith [mul_nonneg (sub_nonneg.mpr hb) (show 0 ≤ a-u by omega)]

theorem oneGroup (u k a b : ℤ) (hk : 1 ≤ k) (budget : k*(k+1) < 2*u)
    (ha : 1 ≤ a) (hb : 1 ≤ b) (h : a+b = 2*u-k) :
    2*u^2 < growth u a + growth u b := by
  have lt : k < u := by nlinarith
  have step := split u a b ha hb (by omega)
  rw [h] at step
  unfold growth at step ⊢
  rw [max_eq_right (show 0 ≤ 2*u-k-u by omega)] at step
  nlinarith

/-- Any complement of fewer labels than the product dimension misses
    a nonzero function. A request avoiding X must be a zero of it. -/
theorem rareMiss {Q I O P : Type} [AddCommGroup P] [Module ℝ P] [FiniteDimensional ℝ P]
    [Zero O] [Fintype I] [DecidableEq I] (words : Finset Q) (cost : Q → Finset I)
    (C : P →ₗ[ℝ] (I → ℝ)) (value : P → Q → O) (z : ℕ)
    (dense : ∀ p ≠ 0, (words.filter (fun q => value p q = 0)).card ≤ z)
    (reads : ∀ p q, (∀ i ∈ cost q, C p i = 0) → value p q = 0)
    (X : Finset I) (few : Xᶜ.card < finrank ℝ P) :
    (words.filter (fun q => Disjoint (cost q) X)).card ≤ z := by
  let R : P →ₗ[ℝ] (↥(Xᶜ : Finset I) → ℝ) :=
    LinearMap.pi (fun i => (LinearMap.proj i.val).comp C)
  have h : finrank ℝ (↥(Xᶜ : Finset I) → ℝ) < finrank ℝ P := by
    rw [finrank_pi, Fintype.card_coe]
    exact few
  obtain ⟨p,hp,ne⟩ := exists_mem_ne_zero_of_ne_bot
    (ker_ne_bot_of_finrank_lt (f := R) h)
  apply le_trans _ (dense p ne)
  apply Finset.card_le_card
  intro q hq
  obtain ⟨w,disj⟩ := Finset.mem_filter.mp hq
  refine Finset.mem_filter.mpr ⟨w,reads p q ?_⟩
  intro i hi
  have out : i ∈ Xᶜ := Finset.mem_compl.mpr (Finset.disjoint_left.mp disj hi)
  exact congrFun (mem_ker.mp hp) ⟨i,out⟩

end
#print axioms split
#print axioms oneGroup
#print axioms rareMiss
end RequestSharing
