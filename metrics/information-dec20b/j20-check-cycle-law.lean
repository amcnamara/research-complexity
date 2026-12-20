import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace CycleCheck

open Finset

/-- Independent input slots on each side. Each output slot is labelled
by both masks, so inner products never introduce unintended cross terms. -/
theorem glue {ι κ α β V : Type} [Fintype ι] [Fintype κ] [Fintype V]
    (x : ι → α) (y : κ → β) (f : ι → κ → α → V → ℝ)
    (g : ι → κ → β → V → ℝ) (b : ι → κ → α → β → ℝ)
    (h : ∀ i j a c, ∑ v, f i j a v * g i j c v = b i j a c) :
    (∑ z : (ι × κ) × V,
      f z.1.1 z.1.2 (x z.1.1) z.2 * g z.1.1 z.1.2 (y z.1.2) z.2) =
    ∑ i, ∑ j, b i j (x i) (y j) := by
  simp only [Fintype.sum_prod_type, h]

/-- Centering the adaptive projection leaves only the mask difference. -/
theorem center (a b p : ℝ) :
    2*(p*a+(1-p)*b) = a+b+(2*p-1)*(a-b) := by ring

/-- Final finite bound from the mean trace comparison. -/
theorem total (full mean charge err rank var scale : ℝ)
    (hf : full ≤ 2*mean) (hc : mean + err ≤ 2*charge)
    (hs : 0 ≤ scale)
    (he : err^2 ≤ rank*var) (hv : rank*var ≤ scale^2) :
    full ≤ 4*charge + 2*scale := by
  have hl : -scale ≤ err := by nlinarith
  linarith

#print axioms glue
#print axioms center
#print axioms total
end CycleCheck
