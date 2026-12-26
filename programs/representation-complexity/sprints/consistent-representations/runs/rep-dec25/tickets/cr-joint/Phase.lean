import Mathlib.Data.Complex.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.Ring

namespace Phase
open scoped ComplexConjugate
open Complex

/-- Only the factors in the chosen component exchange places. -/
theorem switch (a b c d : ℂ) (h : a * conj b = -(b * conj a)) :
    (a * c) * conj (b * d) + (b * c) * conj (a * d) = 0 := by
  rw [map_mul, map_mul]
  calc
    _ = (a * conj b + b * conj a) * c * conj d := by ring
    _ = 0 := by rw [h, neg_add_cancel, zero_mul, zero_mul]

/-- The index type consists of the supported labelings on one input.
    The specification of the component switch is a hypothesis. -/
theorem cancellation {ι : Type} [Fintype ι] (f : ι → ℂ)
    (s : ι × ι → ι × ι) (hinv : Function.Involutive s)
    (hoff : ∀ p, p.1 ≠ p.2 → (s p).1 ≠ (s p).2)
    (hchange : ∀ p, p.1 ≠ p.2 → s p ≠ p)
    (hpart : ∀ p, p.1 ≠ p.2 → ∃ a b c d : ℂ,
      f p.1 = a*c ∧ f p.2 = b*d ∧ f (s p).1 = b*c ∧ f (s p).2 = a*d ∧
      a * conj b = -(b * conj a)) :
    normSq (∑ i, f i) = ∑ i, normSq (f i) := by
  classical
  let g : ι × ι → ℂ := fun p => f p.1 * conj (f p.2)
  have hzero : ∑ p ∈ Finset.univ.filter (fun p : ι × ι => p.1 ≠ p.2), g p = 0 := by
    refine Finset.sum_involution (fun p _ => s p) ?_ ?_ ?_ ?_
    · intro p hp
      obtain ⟨a,b,c,d,ha,hb,hc,hd,h⟩ := hpart p (Finset.mem_filter.mp hp).2
      dsimp [g]
      rw [ha, hb, hc, hd]
      exact switch a b c d h
    · exact fun p hp _ => hchange p (Finset.mem_filter.mp hp).2
    · exact fun p hp => Finset.mem_filter.mpr ⟨Finset.mem_univ _,
        hoff p (Finset.mem_filter.mp hp).2⟩
    · exact fun p _ => hinv p
  have hsum : ∑ p, g p = ∑ i, (normSq (f i) : ℂ) := by
    rw [← Finset.sum_filter_add_sum_filter_not Finset.univ
      (fun p : ι × ι => p.1 ≠ p.2) g, hzero, zero_add, Finset.sum_filter,
      Fintype.sum_prod_type]
    simp [g, mul_conj]
  apply Complex.ofReal_injective
  rw [Complex.ofReal_sum, ← hsum, Fintype.sum_prod_type, ← Complex.mul_conj, map_sum,
      Finset.sum_mul]
  simp only [g, Finset.mul_sum]

#print axioms switch
#print axioms cancellation
end Phase
