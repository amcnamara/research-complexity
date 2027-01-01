import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.Deriv.Slope
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp

/- Finite support price certificates. Each support is a predicate on the
   row and column labels of one flattening. -/
namespace TensorPriceCheck
open Finset

variable {A B C D : Type*}

/-- A nonnegative test charging at most one on each allowed rectangle. -/
def Packing (S : A × B → Prop) (d : A × B → ℝ) : Prop :=
  (∀ e, 0 ≤ d e) ∧ ∀ (I : Finset A) (J : Finset B),
    (∀ i ∈ I, ∀ j ∈ J, S (i, j)) → ∑ e ∈ I ×ˢ J, d e ≤ 1

def unpair (k : (A × C) × (B × D)) : (A × B) × (C × D) :=
  ((k.1.1, k.2.1), (k.1.2, k.2.2))

/-- Rows and columns may each correlate the two factors arbitrarily. -/
theorem productPacking {S : A × B → Prop} {T : C × D → Prop}
    {d : A × B → ℝ} {g : C × D → ℝ} (hd : Packing S d) (hg : Packing T g) :
    Packing (fun k => S (unpair k).1 ∧ T (unpair k).2)
            (fun k => d (unpair k).1 * g (unpair k).2) := by
  classical
  refine ⟨fun _ => mul_nonneg (hd.1 _) (hg.1 _), ?_⟩
  intro I J h
  let U := I.image Prod.fst ×ˢ J.image Prod.fst
  let V := I.image Prod.snd ×ˢ J.image Prod.snd
  have hu : ∑ e ∈ U, d e ≤ 1 := by
    apply hd.2
    intro i hi j hj
    obtain ⟨a, ha, rfl⟩ := mem_image.mp hi
    obtain ⟨b, hb, rfl⟩ := mem_image.mp hj
    exact (h a ha b hb).1
  have hv : ∑ e ∈ V, g e ≤ 1 := by
    apply hg.2
    intro i hi j hj
    obtain ⟨a, ha, rfl⟩ := mem_image.mp hi
    obtain ⟨b, hb, rfl⟩ := mem_image.mp hj
    exact (h a ha b hb).2
  have sub : (I ×ˢ J).image unpair ⊆ U ×ˢ V := by
    intro x hx
    obtain ⟨⟨a, b⟩, hab, rfl⟩ := mem_image.mp hx
    obtain ⟨ha, hb⟩ := mem_product.mp hab
    exact mem_product.mpr
      ⟨mem_product.mpr ⟨mem_image_of_mem _ ha, mem_image_of_mem _ hb⟩,
       mem_product.mpr ⟨mem_image_of_mem _ ha, mem_image_of_mem _ hb⟩⟩
  calc
    _ = ∑ z ∈ (I ×ˢ J).image unpair, d z.1 * g z.2 := by
      rw [sum_image]
      intro x _ y _ he
      exact congrArg (fun z : (A × B) × (C × D) => ((z.1.1, z.2.1), (z.1.2, z.2.2))) he
    _ ≤ ∑ z ∈ U ×ˢ V, d z.1 * g z.2 :=
      sum_le_sum_of_subset_of_nonneg sub fun _ _ _ => mul_nonneg (hd.1 _) (hg.1 _)
    _ = (∑ e ∈ U, d e) * ∑ f ∈ V, g f := by rw [sum_product, sum_mul_sum]
    _ ≤ 1 := mul_le_one₀ hu (sum_nonneg fun _ _ => hg.1 _) hv

/-- A feasible test d with p = d * r certifies optimal expected log coverage.
    Both ratios must be positive only where p is positive. -/
theorem logCertificate {E : Type*} (s : Finset E) (p d r v : E → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (mass : ∑ i ∈ s, p i = 1)
    (hd : ∀ i ∈ s, 0 ≤ d i) (hv : ∀ i ∈ s, 0 ≤ v i)
    (pos : ∀ i ∈ s, 0 < p i → 0 < r i ∧ 0 < v i)
    (sat : ∀ i ∈ s, d i * r i = p i)
    (test : ∑ i ∈ s, d i * v i ≤ 1) :
    ∑ i ∈ s, p i * Real.log (v i) ≤ ∑ i ∈ s, p i * Real.log (r i) := by
  apply sub_nonpos.mp
  rw [← sum_sub_distrib]
  calc
    _ ≤ ∑ i ∈ s, (d i * v i - p i) := by
      apply sum_le_sum
      intro i hi
      rcases (hp i hi).eq_or_lt with hz | hpos
      · simpa [← hz] using mul_nonneg (hd i hi) (hv i hi)
      obtain ⟨hr, hvi⟩ := pos i hi hpos
      have logbound := Real.log_le_sub_one_of_pos (div_pos hvi hr)
      rw [Real.log_div hvi.ne' hr.ne'] at logbound
      rw [← mul_sub]
      apply (mul_le_mul_of_nonneg_left logbound hpos.le).trans
      rw [mul_sub, mul_one, ← sat i hi, mul_assoc, mul_div_cancel₀ _ hr.ne']
    _ ≤ 0 := by rw [sum_sub_distrib, mass]; exact sub_nonpos.mpr test

/-- Take s to be the positive support of the law. A maximizer of log
    coverage along the segment towards v gives the required linear bound,
    even if v has zeros on s. -/
theorem testOfOptimal {E : Type*} (s : Finset E) (p r v : E → ℝ)
    (mass : ∑ i ∈ s, p i = 1) (hr : ∀ i ∈ s, 0 < r i)
    (opt : ∀ t : ℝ, 0 < t → t < 1 →
      ∑ i ∈ s, p i * Real.log (r i + t * (v i - r i)) ≤ ∑ i ∈ s, p i * Real.log (r i)) :
    ∑ i ∈ s, p i / r i * v i ≤ 1 := by
  have slope : HasDerivAt (fun t : ℝ => ∑ i ∈ s, p i * Real.log (r i + t * (v i - r i)))
      (∑ i ∈ s, (p i / r i * v i - p i)) 0 := by
    apply HasDerivAt.sum
    intro i hi
    have line := ((hasDerivAt_id' (0 : ℝ)).mul_const (v i - r i)).const_add (r i)
    have h := (line.log (by simpa using (hr i hi).ne')).const_mul (p i)
    apply h.congr_deriv
    simp only [one_mul, zero_mul, add_zero]
    field_simp [(hr i hi).ne']
    ring
  rw [sum_sub_distrib, mass] at slope
  apply sub_nonpos.mp
  apply le_of_tendsto slope.tendsto_slope_zero_right
  filter_upwards [Ioo_mem_nhdsGT (show (0 : ℝ) < 1 from zero_lt_one)] with t ht
  simp only [zero_add, zero_mul, add_zero, smul_eq_mul]
  exact mul_nonpos_of_nonneg_of_nonpos (inv_nonneg.mpr ht.1.le) (sub_nonpos.mpr (opt t ht.1 ht.2))

#print axioms productPacking
#print axioms logCertificate
#print axioms testOfOptimal
end TensorPriceCheck
