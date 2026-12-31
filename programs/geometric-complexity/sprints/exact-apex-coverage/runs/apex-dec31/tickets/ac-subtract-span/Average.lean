import Shear

namespace ApexShear

open Finset

/- Rows have weights μ. The indicators plus and minus represent the
   two nonzero signs. Both have mass p. The intercept base is free at
   each row, and the height coefficient is common. The row evaluation
   of a fixed lowest exposed point is anchor, with mean center.
   The whole support is value, and Y is its exposed face support. -/
variable {I B : Type*} [Fintype I] [Fintype B]

theorem marked_loss
    (old : B → I → ℝ → ℝ) (l h α β : I → ℝ)
    (Y : B → ℝ → ℝ) (μ plus minus base anchor value : B → ℝ)
    (C D height p L U center : ℝ)
    (spec : ∀ b i, Spectrum (old b i) (l i) (h i) C)
    (μpos : ∀ b, 0 ≤ μ b)
    (colors : ∀ b, (plus b = 1 ∧ minus b = 0) ∨
      (plus b = 0 ∧ minus b = 1) ∨ (plus b = 0 ∧ minus b = 0))
    (mass₁ : ∑ b, μ b * plus b = p) (mass₂ : ∑ b, μ b * minus b = p)
    (frac : 1/4 ≤ p) (pos : 0 ≤ D) (big : 4*C < D)
    (split : ∀ b t, Y b t = base b + height*t +
      ∑ i, (α i * old b i (t+2*D*plus b) + β i * old b i (t+2*D*minus b)))
    (low : L = height + ∑ i, (α i + β i)*l i)
    (high : U = height + ∑ i, (α i + β i)*h i)
    (width : L ≤ U)
    (conv : ∀ b, 2*Y b (-D/2) ≤ Y b (-D) + Y b 0)
    (support : ∀ b, anchor b - D*L ≤ Y b (-D))
    (point : ∀ b, anchor b ≤ value b)
    (face : ∀ b, Y b 0 ≤ value b)
    (mean : ∑ b, μ b * anchor b = center) :
    D*(U-L)/4 ≤ (∑ b, μ b * value b) - center := by
  let slack b := value b - anchor b
  have avg : (∑ b, μ b * slack b) = (∑ b, μ b * value b) - center := by
    simp only [slack, mul_sub, sum_sub_distrib, mean]
  rw [← avg]
  refine average μ slack plus minus D (U-L)
    (∑ i, α i * (h i - l i)) (∑ i, β i * (h i - l i)) p
    μpos ?_ mass₁ mass₂ (by rw [low, high]; exact jump l h α β height)
    frac pos (sub_nonneg.mpr width)
  intro b
  have upper : Y b 0 ≤ slack b + anchor b := by
    simp only [slack, sub_add_cancel]
    exact face b
  rcases colors b with ⟨hp,hm⟩ | ⟨hp,hm⟩ | ⟨hp,hm⟩
  · simp only [hp, hm, zero_mul, one_mul, add_zero]
    have sec := secant (old b) l h α β D (base b) height (spec b) big (Y b)
      (fun t => by simpa only [hp, hm, mul_one, mul_zero, add_zero] using split b t)
    rw [← low] at sec
    exact row _ _ _ _ _ _ _ _ sec (conv b) (support b) upper
  · simp only [hp, hm, zero_mul, one_mul, zero_add]
    have sec := secant (old b) l h β α D (base b) height (spec b) big (Y b)
      (fun t => by
        simp only [split b t, hp, hm, mul_one, mul_zero, add_zero]
        congr 1
        apply Finset.sum_congr rfl
        intro i _
        rw [add_comm])
    have swap : (height + ∑ i, (β i + α i)*l i) = L := by
      rw [low]
      congr 1
      apply Finset.sum_congr rfl
      intro i _
      rw [add_comm (β i)]
    rw [swap] at sec
    exact row _ _ _ _ _ _ _ _ sec (conv b) (support b) upper
  · simp only [hp, hm, zero_mul, add_zero, mul_zero, slack]
    exact sub_nonneg.mpr (point b)

#print axioms marked_loss
end ApexShear
