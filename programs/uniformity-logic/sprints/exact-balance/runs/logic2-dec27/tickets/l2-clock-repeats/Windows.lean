import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.NormNum

/- Pair each upper endpoint in U with its lower endpoint f i.
   The ambient set D can include many unpaired positions. -/
namespace RepeatWindows
open Finset
variable {ι : Type} [DecidableEq ι]

def patch (U : Finset ι) (f : ι → ι) (A B : ι → ℤ) (i : ι) : ℤ :=
  if i ∈ U then A (f i) + (B i - B (f i)) else A i

theorem forced (U : Finset ι) (f : ι → ι) (A B : ι → ℤ)
    (sep : ∀ i ∈ U, f i ∉ U) {i : ι} (hi : i ∈ U) :
    patch U f A B i - patch U f A B (f i) = B i - B (f i) := by
  simp only [patch, if_pos hi, if_neg (sep i hi)]
  omega

-- No error term for the number of horizons or for repeated reads.
theorem disjointCharge (D U : Finset ι) (f : ι → ι) (E : ι → ℤ)
    (sub : U ⊆ D) (pairs : ∀ i ∈ U, f i ∈ D ∧ f i ∉ U)
    (inj : Set.InjOn f U) :
    (∑ i ∈ U, |E i - E (f i)|) ≤ ∑ i ∈ D, |E i| := by
  have im : U.image f ⊆ D \ U := by
    intro j hj
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hj
    exact mem_sdiff.mpr (pairs i hi)
  have h : (∑ i ∈ U.image f, |E i|) ≤ ∑ i ∈ D \ U, |E i| :=
    sum_le_sum_of_subset_of_nonneg im (fun _ _ _ => abs_nonneg _)
  rw [sum_image inj] at h
  refine le_trans (sum_le_sum fun i (_ : i ∈ U) => abs_sub (E i) (E (f i))) ?_
  rw [sum_add_distrib, add_comm]
  exact le_trans (add_le_add_right h _) (le_of_eq (sum_sdiff sub))

-- B is the computable base. The surcharge depends only on the true residual.
theorem cost (D U : Finset ι) (f : ι → ι) (A B C : ι → ℤ)
    (sub : U ⊆ D) (pairs : ∀ i ∈ U, f i ∈ D ∧ f i ∉ U)
    (inj : Set.InjOn f U) :
    (∑ i ∈ D, |patch U f A B i - C i|) ≤
      2 * (∑ i ∈ D, |A i - C i|) +
      ∑ i ∈ U, |(C i - C (f i)) - (B i - B (f i))| := by
  have im : U.image f ⊆ D := by
    intro j hj
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hj
    exact (pairs i hi).1
  have h : (∑ i ∈ U.image f, |A i - C i|) ≤ ∑ i ∈ D, |A i - C i| :=
    sum_le_sum_of_subset_of_nonneg im (fun _ _ _ => abs_nonneg _)
  rw [sum_image inj] at h
  have outside : (∑ i ∈ D \ U, |patch U f A B i - C i|) ≤
      ∑ i ∈ D, |A i - C i| := by
    refine le_trans (sum_le_sum ?_)
      (sum_le_sum_of_subset_of_nonneg (show D \ U ⊆ D from sdiff_subset)
        (fun _ _ _ => abs_nonneg _))
    intro i hi
    simp [patch, (mem_sdiff.mp hi).2]
  have inside : (∑ i ∈ U, |patch U f A B i - C i|) ≤
      ∑ i ∈ U, (|A (f i) - C (f i)| +
        |(C i - C (f i)) - (B i - B (f i))|) := by
    refine sum_le_sum fun i hi => ?_
    rw [show patch U f A B i - C i = (A (f i) - C (f i)) -
      ((C i - C (f i)) - (B i - B (f i))) by
        rw [patch, if_pos hi]
        omega]
    exact abs_sub _ _
  rw [sum_add_distrib] at inside
  rw [← sum_sdiff sub (f := fun i => |patch U f A B i - C i|)]
  omega

def triple (v : ℚ) := v^3 * (1 + v + v^2) / (1-v)^2

theorem tilt :
    triple (64/125) < 1 ∧ 1 < triple (51201/100000) ∧
    (13/25:ℚ)^3 / (1-13/25)^2 < 1 ∧
    (51201/100000:ℚ)^16 * triple (13/25) < (13/25:ℚ)^16 ∧
    2 < (128/125:ℚ)^30 := by
  norm_num [triple]

#print axioms tilt
#print axioms forced
#print axioms disjointCharge
#print axioms cost
end RepeatWindows
