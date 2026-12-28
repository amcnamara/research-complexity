import ExposedFibreSquares

/-! Finite steps for extracting a bounded candidate list and pricing coverage. -/
namespace PartialPairs
open Finset
noncomputable section

/-- Switch the partner bit, then add the independent auxiliary noise. -/
theorem switchGap (θ a b : ℝ) :
    (θ * a + (1-θ)*b) - ((1-θ)*a + θ*b) = (1-2*θ)*(b-a) := by ring

/-- g j is the centered projection of the test onto bit j, and b j is its
discrete difference. The hypotheses are the finite weighted moment identities
at a fixed synthetic word. -/
theorem boundedList {ι Ω : Type*} (I : Finset ι) (u : Finset Ω)
    (w f : Ω → ℝ) (g : ι → Ω → ℝ) (b : ι → ℝ)
    (v τ : ℝ) (hv : 0 ≤ v) (ht : 0 ≤ τ)
    (hw : ∀ x ∈ u, 0 ≤ w x)
    (hself : ∀ i ∈ I, ∑ x ∈ u, w x * g i x * f x =
      ∑ x ∈ u, w x * g i x * g i x)
    (hcross : ∀ i ∈ I, ∀ j ∈ I, j ≠ i → ∑ x ∈ u, w x * g i x * g j x = 0)
    (hnorm : ∀ i ∈ I, ∑ x ∈ u, w x * g i x * g i x = v * (b i)^2)
    (hvar : ∑ x ∈ u, w x * (f x)^2 ≤ 1) :
    ((I.filter fun i => τ ≤ b i).card : ℝ) * (v * τ^2) ≤ 1 := by
  classical
  let A := I.filter fun i => τ ≤ b i
  have hsub : A ⊆ I := filter_subset _ _
  have h := ExposedFibreSquares.bessel A u w f g hw
    (fun i hi => hself i (hsub hi))
    (fun i hi j hj => hcross i (hsub hi) j (hsub hj))
  calc
    _ = ∑ _i ∈ A, v * τ^2 := by simp [A]
    _ ≤ ∑ i ∈ A, ∑ x ∈ u, w x * g i x * g i x := by
      apply sum_le_sum
      intro i hi
      rw [hnorm i (hsub hi)]
      exact mul_le_mul_of_nonneg_left
        (pow_le_pow_left₀ ht (mem_filter.mp hi).2 2) hv
    _ ≤ 1 := h.trans hvar

/-- Turn the average switch gap into the mass of actual partners on the list. -/
theorem capture {Ω : Type*} (u : Finset Ω) (w b : Ω → ℝ) (τ r : ℝ)
    (hw : ∀ x ∈ u, 0 ≤ w x) (ht : 0 ≤ τ)
    (hb : ∀ x ∈ u, b x ≤ 1) (hr : 0 ≤ r) (hu : r ≤ 1)
    (mass : ∑ x ∈ u, w x = 1) :
    r * ∑ x ∈ u, w x * b x ≤ τ + ∑ x ∈ u.filter (fun x => τ ≤ b x), w x := by
  classical
  have sums : τ = ∑ x ∈ u, τ * w x := by rw [← mul_sum, mass, mul_one]
  rw [sum_filter, mul_sum]
  conv_rhs => lhs; rw [sums]
  rw [← sum_add_distrib]
  apply sum_le_sum
  intro x hx
  by_cases h : τ ≤ b x
  · simp only [if_pos h]
    have h1 := mul_le_mul_of_nonneg_left (hb x hx) hr
    nlinarith only [mul_nonneg ht (hw x hx),
      mul_le_mul_of_nonneg_left (show r * b x ≤ 1 by linarith) (hw x hx)]
  · simp only [if_neg h, add_zero]
    have h1 := mul_le_mul_of_nonneg_left (le_of_not_ge h) hr
    have h2 := mul_le_mul_of_nonneg_right hu ht
    nlinarith only [mul_le_mul_of_nonneg_left (show r*b x ≤ τ by linarith) (hw x hx)]

/-- Clip the first deficit between the two leading thresholds. -/
theorem clip (k a d : ℝ) (hd : 0 ≤ d) :
    k + max (a-d-k) 0 ≥ a - min d (max (a-k) 0) ∧
    k + (max (a-k) 0 + min d (max (a-k) 0)) ≥ a + min d (max (a-k) 0) := by
  constructor <;> simp only [min_def, max_def] <;> split_ifs <;> linarith

/-- α=1-b. Even with arbitrary marks, subtracting two charges per missed
vertex caps the saving by α, with the stated slack in both coverage estimates. -/
theorem coverage (s b r e : ℝ) (hb : b^2 = 1/2)
    (hr : 0 ≤ r) (he : 0 ≤ e)
    (h1 : s - s^2/2 - 1/4 - 2*e ≤ r)
    (h2 : s - 1/2 - 2*e ≤ r) :
    s - 2*r ≤ 1-b+4*e := by
  by_cases hl : s ≤ 1-b
  · linarith
  by_cases hu : b ≤ s
  · linarith
  have h := mul_nonneg (show 0 ≤ s-(1-b) by linarith) (show 0 ≤ b-s by linarith)
  nlinarith only [h, hb, h1]

/-- The large-deficit unmarked row still leaves a positive exponent. -/
theorem deep (L Δ D : ℝ) (hp : 0 ≤ L) (hl : L ≤ Δ) (ht : Δ ≤ 8.35*L)
    (hd : D ≤ Δ + 0.15*L) :
    0.225*Δ-0.19*D ≥ 0.005*Δ ∧ L/2+0.055*Δ-0.09*D ≥ 0.09*L := by
  constructor <;> linarith

end
end PartialPairs

#print axioms PartialPairs.switchGap
#print axioms PartialPairs.boundedList
#print axioms PartialPairs.capture
#print axioms PartialPairs.clip
#print axioms PartialPairs.coverage
#print axioms PartialPairs.deep
