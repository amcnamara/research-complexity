import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

/- Finite resource inequality in precision.md. Each group has B positions,
   a i of them tested. A hit deletes one tested position. -/

namespace ChannelDeletion
open Finset
variable {I Ω : Type*} [Fintype I] [Fintype Ω]

/-- Per outcome, charge intact positions to survivors and lost ones to the
extra denominator unit. Real division by zero is zero in the empty case. -/
theorem split (a h : I → ℝ) (R : ℝ) (hR : 0 ≤ R)
    (hits : ∀ i, h i = 0 ∨ h i = 1) (cap : ∀ i, h i ≤ a i)
    (mass : ∑ i, (a i - h i) ≤ R) :
    ∑ i, a i / (R + h i) ≤ 1 + ∑ i, h i / (R + 1) := by
  have part (i : I) :
      a i / (R + h i) ≤ (a i - h i) / R + h i / (R + 1) := by
    rcases hits i with hi|hi
    · simp [hi]
    · have hn : 1 ≤ a i := hi ▸ cap i
      rw [hi]
      rcases hR.eq_or_lt with h0|hp
      · have hz : a i - h i ≤ R :=
          (single_le_sum (f := fun j => a j - h j)
            (fun j _ => sub_nonneg.mpr (cap j)) (mem_univ i)).trans mass
        rw [hi, ← h0] at hz
        simp [← h0]
        linarith
      · have hle : (a i - 1) / (R + 1) ≤ (a i - 1) / R :=
          div_le_div_of_nonneg_left (by linarith) hp (by linarith)
        linarith [sub_div (a i) 1 (R + 1)]
  refine (sum_le_sum fun i (_ : i ∈ univ) => part i).trans ?_
  rw [sum_add_distrib, ← sum_div]
  apply add_le_add_right
  rcases hR.eq_or_lt with h0|hp
  · simp [← h0]
  · exact (div_le_iff₀ hp).mpr (by simpa using mass)

/-- Conditional on the row, each deletion hits with probability a i / B
independently of the survivor count with this deletion undone. -/
theorem budget (a : I → ℝ) (h : Ω → I → ℝ) (R w : Ω → ℝ) (B : ℝ)
    (hB : 1 < B) (hw : ∀ o, 0 ≤ w o) (norm : ∑ o, w o = 1)
    (hR : ∀ o, 0 ≤ R o) (hits : ∀ o i, h o i = 0 ∨ h o i = 1)
    (cap : ∀ o i, h o i ≤ a i) (mass : ∀ o, ∑ i, (a i - h o i) ≤ R o)
    (indep : ∀ (i : I) (g : ℝ → ℝ),
      (∑ o, w o * (h o i * g (R o + h o i))) =
        (a i / B) * ∑ o, w o * g (R o + h o i)) :
    (∑ i, (a i / B) * ∑ o, w o * (1 / (R o + h o i))) ≤ 1 / (B - 1) := by
  let T := ∑ i, (a i / B) * ∑ o, w o * (1 / (R o + h o i))
  have left : B * T = ∑ o, w o * ∑ i, a i / (R o + h o i) := by
    dsimp [T]
    rw [mul_sum]
    simp_rw [mul_sum]
    rw [sum_comm]
    apply sum_congr rfl
    intro o _
    apply sum_congr rfl
    intro i _
    have hn : B ≠ 0 := by linarith
    rw [← mul_assoc B, mul_div_cancel₀ _ hn]
    ring
  have right : T = ∑ o, w o * ∑ i, h o i / (R o + 1) := by
    dsimp [T]
    have he (i : I) := (indep i (fun x => 1 / x)).symm
    simp_rw [he, mul_sum]
    rw [sum_comm]
    apply sum_congr rfl
    intro o _
    apply sum_congr rfl
    intro i _
    rcases hits o i with hi|hi <;> simp [hi]
  have step : B * T ≤ 1 + T := by
    rw [left, right]
    have hh := sum_le_sum fun o (_ : o ∈ univ) =>
      mul_le_mul_of_nonneg_left (split a (h o) (R o) (hR o) (hits o) (cap o) (mass o)) (hw o)
    simpa only [mul_add, mul_one, sum_add_distrib, norm] using hh
  change T ≤ _
  apply (le_div_iff₀ (by linarith : 0 < B - 1)).mpr
  linarith

#print axioms split
#print axioms budget
end ChannelDeletion
