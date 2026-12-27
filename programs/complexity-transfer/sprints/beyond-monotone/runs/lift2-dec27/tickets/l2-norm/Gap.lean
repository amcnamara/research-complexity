import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! The common gap for both rounding arguments. Real approximations of
    the row functions are allowed. -/
namespace NormGap

theorem gapNonneg {x d : ℝ} (hx : 0 ≤ x) (sq : x ≤ x^2 + d)
    (small : x ≤ 1/2) : x ≤ 2*d := by
  nlinarith [mul_nonneg hx (sub_nonneg.mpr small)]

theorem throughAnd {x M d : ℝ} (hM : 2 ≤ M) (hd : 0 ≤ d) (price : 12*M*d ≤ 1)
    (h : x ≤ 2*d) : (x+d)*M + d ≤ 1/2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ M by linarith),
    mul_nonneg (sub_nonneg.mpr hM) hd]

theorem throughOr {x y M d : ℝ} (hM : 2 ≤ M) (hd : 0 ≤ d) (price : 12*M*d ≤ 1)
    (hy : 0 ≤ y) (a : x ≤ 2*d) (b : y ≤ 2*d) :
    x+d + (y+d) + (x+d)*(y+d) + d ≤ 1/2 := by
  have de : d ≤ 1/24 := by nlinarith [mul_nonneg (sub_nonneg.mpr hM) hd]
  have est := mul_le_mul (show x+d ≤ 3*d by linarith) (show y+d ≤ 3*d by linarith)
    (show 0 ≤ y+d by linarith) (show 0 ≤ 3*d by linarith)
  nlinarith [mul_nonneg hd (sub_nonneg.mpr de)]

/-- Zero is the predicate of being zero on a fixed column. At a failed AND we
    need one earlier failed operand, at a failed OR both. No injectivity on
    operand indices, no charging descendants. -/
def Local (Zero : ℕ → Prop) (B : ℕ → ℝ) (M d : ℝ) (i : ℕ) : Prop :=
  B i ≤ 1/2 ∨
  (∃ j < i, Zero j ∧ B i ≤ (B j+d)*M + d) ∨
  (∃ j < i, ∃ k < i, Zero j ∧ Zero k ∧
    B i ≤ B j+d + (B k+d) + (B j+d)*(B k+d) + d)

theorem physical (Zero : ℕ → Prop) (B : ℕ → ℝ) {M d : ℝ} (out : ℕ)
    (hM : 2 ≤ M) (hd : 0 ≤ d) (price : 12*M*d ≤ 1)
    (nonneg : ∀ i ≤ out, 0 ≤ B i)
    (idem : ∀ i ≤ out, B i ≤ (B i)^2 + d)
    (step : ∀ i ≤ out, Zero i → Local Zero B M d i)
    (accepts : B out = 1) : ¬ Zero out := by
  have all : ∀ i ≤ out, Zero i → B i ≤ 2*d := by
    intro i
    induction i using Nat.strong_induction_on with
    | h i ih =>
      intro le zi
      apply gapNonneg (nonneg i le) (idem i le)
      rcases step i le zi with h | ⟨j, hj, zj, h⟩ | ⟨j, hj, k, hk, zj, zk, h⟩
      · exact h
      · exact h.trans (throughAnd hM hd price (ih j hj (hj.le.trans le) zj))
      · have lj := hj.le.trans le
        have lk := hk.le.trans le
        exact h.trans (throughOr hM hd price (nonneg k lk)
          (ih j hj lj zj) (ih k hk lk zk))
  intro z
  have h := all out le_rfl z
  nlinarith [mul_nonneg (sub_nonneg.mpr hM) hd]

/-- Per-coset splitting of two equal-magnitude contributions. -/
theorem split {x y : ℝ} (heq : |x| = |y|) :
    |(x+y)/2| + |(x-y)/2| = |x| := by
  rcases abs_eq_abs.mp heq with h | h
  · rw [h, sub_self, zero_div, abs_zero, add_zero]
    congr 1
    linarith
  · rw [h, neg_add_cancel, zero_div, abs_zero, zero_add,
      show (-y-y)/2 = -y by linarith]

#print axioms gapNonneg
#print axioms throughAnd
#print axioms throughOr
#print axioms physical
#print axioms split
end NormGap
