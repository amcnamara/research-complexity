import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Int

/- L¹ fitting on a band with two empty margins. The left endpoint offset
   will not be saved in the representation. -/
namespace RepeatFit
open Finset
variable {ι : Type}

def loss (s : Finset ι) (f g : ι → ℤ) := ∑ i ∈ s, |f i - g i|

theorem project (s : Finset ι) (A T P F : ι → ℤ)
    (best : loss s F A ≤ loss s P A) :
    loss s F T ≤ 2 * loss s A T + loss s P T := by
  unfold loss at *
  have l : (∑ i ∈ s, |F i - T i|) ≤
      ∑ i ∈ s, (|F i - A i| + |A i - T i|) := by
    apply sum_le_sum
    intro i _
    rw [show F i - T i = F i - A i - (T i - A i) by omega, abs_sub_comm (A i)]
    exact abs_sub _ _
  have r : (∑ i ∈ s, |P i - A i|) ≤
      ∑ i ∈ s, (|P i - T i| + |A i - T i|) := by
    apply sum_le_sum
    intro i _
    rw [show P i - A i = P i - T i - (A i - T i) by omega]
    exact abs_sub _ _
  rw [sum_add_distrib] at l r
  omega

theorem plateau (s D : Finset ι) (sub : s ⊆ D) (F T : ι → ℤ) (v : ℤ)
    (flat : ∀ i ∈ s, F i - T i = v) :
    (s.card : ℤ) * |v| ≤ loss D F T := by
  calc
    _ = ∑ _i ∈ s, |v| := by rw [sum_const, nsmul_eq_mul]
    _ = ∑ i ∈ s, |F i - T i| :=
      sum_congr rfl fun i hi => by rw [flat i hi]
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg sub (fun _ _ _ => abs_nonneg _)

-- Equally sized subwindows of the two empty margins suffice.
theorem totals (L R D : Finset ι) (ls : L ⊆ D) (rs : R ⊆ D) (eq : L.card = R.card)
    (F T : ι → ℤ) (z q : ℤ) (left : ∀ i ∈ L, F i - T i = z)
    (right : ∀ i ∈ R, F i - T i = z + q) :
    (L.card : ℤ) * |q| ≤ 2 * loss D F T := by
  have u := plateau L D ls F T z left
  have v := plateau R D rs F T (z + q) right
  rw [← eq] at v
  have h : |q| ≤ |z + q| + |z| := by
    simpa only [add_comm z q, add_sub_cancel_right] using abs_sub (z+q) z
  have hh := mul_le_mul_of_nonneg_left h (by omega : 0 ≤ (L.card : ℤ))
  rw [mul_add] at hh
  omega

theorem recenter (s : Finset ι) (F T : ι → ℤ) (z : ℤ) :
    (∑ i ∈ s, |F i - T i - z|) ≤ loss s F T + (s.card : ℤ) * |z| := by
  refine le_trans (sum_le_sum fun i (_ : i ∈ s) => abs_sub (F i - T i) z) ?_
  rw [sum_add_distrib, sum_const, nsmul_eq_mul]
  exact le_rfl

#print axioms project
#print axioms plateau
#print axioms totals
#print axioms recenter
end RepeatFit
