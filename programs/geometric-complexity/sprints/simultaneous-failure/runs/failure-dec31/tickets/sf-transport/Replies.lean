import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar accounting for actual refined winners and the obstruction
after a finite convex average of replies. See decision.md for separation. -/

namespace Transport.Replies
noncomputable section

variable {A B L I J : Type} [Fintype A] [Fintype B] [Fintype L] [Fintype I] [Fintype J]

/-- h is input support. x is the input evaluation on the target column.
y evaluates each refined winner separately at every input price. -/
theorem account (f x : B → A → ℝ) (g y : B → L → A → ℝ)
    (π h : A → ℝ) (cost : B → L → ℝ)
    (mass : ∀ a, ∑ b, f b a = π a)
    (winning : ∀ b l, cost b l = ∑ a, f b a * g b l a * y b l a)
    (reverse : ∑ a, π a * h a ≤ ∑ b, ∑ l, cost b l) :
    (∑ b, ∑ a, f b a * (h a - x b a - ∑ l, g b l a * y b l a)) ≤
      -(∑ b, ∑ a, f b a * x b a) := by
  have hh : (∑ b, ∑ a, f b a * h a) = ∑ a, π a * h a := by
    rw [Finset.sum_comm]
    simp only [← Finset.sum_mul, mass]
  have hy : (∑ b, ∑ a, f b a * (∑ l, g b l a * y b l a)) =
      ∑ b, ∑ l, cost b l := by
    apply Finset.sum_congr rfl
    intro b _
    simp only [winning, Finset.mul_sum, mul_assoc]
    rw [Finset.sum_comm]
  simp only [mul_sub, Finset.sum_sub_distrib, hh, hy]
  linarith only [reverse]

/-- A positive separating functional on finitely many challenges gives
one combined challenge. A reply to the latter defeats that separator. -/
theorem separator (weight : I → ℝ) (f : I → A → ℝ) (T H : A → ℝ)
    (answer : (∑ a, (∑ i, weight i * f i a) * (T a - H a)) ≤ 0) :
    (∑ i, weight i * ∑ a, f i a * (T a - H a)) ≤ 0 := by
  simp only [Finset.sum_mul, mul_assoc] at answer
  rw [Finset.sum_comm] at answer
  simpa only [Finset.mul_sum] using answer

/-- p and n are the positive and negative parts on the promised cells.
For a finite average within 1/100, even another error of 1/3 is impossible. -/
theorem robust (p n T W : I → ℝ) (ρ : ℝ) (hr : 0 < ρ)
    (hp : ∀ i, 0 ≤ p i) (hn : ∀ i, 0 ≤ n i)
    (pp : ∑ i, p i = 19 * ρ / 9) (nn : ∑ i, n i = 10 * ρ / 9)
    (hard : (∑ i, (p i - n i) * T i) ≤ -(10 * ρ / 9))
    (test : 0 ≤ ∑ i, (p i - n i) * W i)
    (onP : ∀ i, p i ≠ 0 → W i - T i ≤ 103 / 300)
    (onN : ∀ i, n i ≠ 0 → T i - W i ≤ 103 / 300) : False := by
  have cell (i : I) :
      (p i - n i) * W i - (p i - n i) * T i ≤ (p i + n i) * (103 / 300) := by
    have u : p i * (W i - T i) ≤ p i * (103 / 300) := by
      by_cases z : p i = 0
      · simp only [z, zero_mul, le_refl]
      · exact mul_le_mul_of_nonneg_left (onP i z) (hp i)
    have v : n i * (T i - W i) ≤ n i * (103 / 300) := by
      by_cases z : n i = 0
      · simp only [z, zero_mul, le_refl]
      · exact mul_le_mul_of_nonneg_left (onN i z) (hn i)
    linarith only [u,v]
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => cell i)
  rw [Finset.sum_sub_distrib, ← Finset.sum_mul, Finset.sum_add_distrib, pp, nn] at h
  linarith only [hard, test, h, hr]

omit [Fintype A] [Fintype B] in
/-- The fresh positive multipliers u and the common source slacks v
give the left factors indexed by I × J. -/
theorem source (u : I → A → ℝ) (v : J → A → ℝ) (s : I → B → A → ℝ)
    (z : I → J → B → ℝ) (hu : ∀ i a, 0 ≤ u i a) (hv : ∀ j a, 0 ≤ v j a)
    (hz : ∀ i j b, 0 ≤ z i j b)
    (affine : ∀ i b a, s i b a = ∑ j, v j a * z i j b) :
    ∃ (l : I × J → A → ℝ) (r : I × J → B → ℝ),
      (∀ ij a, 0 ≤ l ij a) ∧ (∀ ij b, 0 ≤ r ij b) ∧
      ∀ a b, (∑ i, u i a * s i b a) = ∑ ij, l ij a * r ij b := by
  refine ⟨fun ij a => u ij.1 a * v ij.2 a, fun ij b => z ij.1 ij.2 b,
    fun ij a => mul_nonneg (hu _ _) (hv _ _), fun ij b => hz _ _ _, ?_⟩
  intro a b
  simp only [affine, Finset.mul_sum, Fintype.sum_prod_type, mul_assoc]

#print axioms account
#print axioms separator
#print axioms robust
#print axioms source

end
end Transport.Replies
