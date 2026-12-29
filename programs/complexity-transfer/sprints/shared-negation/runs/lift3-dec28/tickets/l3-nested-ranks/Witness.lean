import Mathlib.Tactic

/-! Union lower bound from first and pair moments for a family of
nonzero primal and dual witnesses in a random flag. -/
namespace NestedWitness
open Finset

theorem count_one {z : ℕ} :
    (z : ℝ) - ((z : ℝ) * (z - 1))/2 ≤ (if 0 < z then 1 else 0 : ℝ) := by
  rcases z with _|z
  · norm_num
  rcases z with _|z
  · norm_num
  have h : (2 : ℝ) ≤ ((z+1+1 : ℕ) : ℝ) := by exact_mod_cast (by omega : 2 ≤ z+1+1)
  rw [if_pos (by omega)]
  nlinarith

variable {ι E : Type*} [DecidableEq ι]

noncomputable def ind (T : Finset ι) (i : ι) : ℝ := if i ∈ T then 1 else 0

theorem total (K T : Finset ι) (sub : T ⊆ K) :
    ∑ i ∈ K, ind T i = (T.card : ℝ) := by
  unfold ind
  rw [← sum_filter]
  have h : K.filter (· ∈ T) = T := by
    ext i
    exact mem_filter.trans (and_iff_right_of_imp (@sub i))
  simp [h]

theorem pairs (K T : Finset ι) (sub : T ⊆ K) :
    ∑ i ∈ K, ∑ j ∈ K, ind T i * (ind T j - if j = i then 1 else 0) =
    (T.card : ℝ) * (T.card - 1) := by
  have h : ∀ i ∈ K, ∑ j ∈ K, ind T i * (ind T j - if j = i then 1 else 0) =
      ind T i * (T.card - 1) := by
    intro i hi
    rw [← mul_sum, sum_sub_distrib, total K T sub]
    simp [hi]
  rw [sum_congr rfl h, ← sum_mul, total K T sub]

/-- The diagonal summands vanish. The constant three allows an arbitrary
fixed incidence between a vector and a covector. -/
theorem union_lower (K : Finset ι) (X : Finset E) (w : E → ℝ)
    (hw : ∀ e ∈ X, 0 ≤ w e) (T : E → Finset ι) (sub : ∀ e ∈ X, T e ⊆ K)
    (p : ι → ℝ) (first : ∀ i ∈ K, ∑ e ∈ X, w e * ind (T e) i = p i)
    (second : ∀ i ∈ K, ∀ j ∈ K,
       ∑ e ∈ X, w e * (ind (T e) i * (ind (T e) j - if j = i then 1 else 0))
         ≤ 3 * p i * p j) :
    (∑ i ∈ K, p i) - 3 * (∑ i ∈ K, p i)^2 / 2 ≤
      ∑ e ∈ X, w e * (if 0 < (T e).card then 1 else 0) := by
  have eq : ∑ e ∈ X, w e * (T e).card = ∑ i ∈ K, p i := by
    calc
      _ = ∑ e ∈ X, ∑ i ∈ K, w e * ind (T e) i := by
        apply sum_congr rfl
        intro e he
        rw [← mul_sum, total K _ (sub e he)]
      _ = _ := by rw [sum_comm]; exact sum_congr rfl first
  have bd : ∑ e ∈ X, w e * ((T e).card * ((T e).card - 1)) ≤
      3 * (∑ i ∈ K, p i)^2 := by
    calc
      _ = ∑ e ∈ X, ∑ i ∈ K, ∑ j ∈ K,
          w e * (ind (T e) i * (ind (T e) j - if j = i then 1 else 0)) := by
        apply sum_congr rfl
        intro e he
        rw [← pairs K _ (sub e he)]
        simp only [mul_sum]
      _ ≤ ∑ i ∈ K, ∑ j ∈ K, 3 * p i * p j := by
        rw [sum_comm]
        apply sum_le_sum
        intro i hi
        rw [sum_comm]
        exact sum_le_sum (second i hi)
      _ = _ := by simp only [← sum_mul, ← mul_sum]; ring
  calc
    _ ≤ ∑ e ∈ X, w e * ((T e).card - ((T e).card * ((T e).card - 1))/2) := by
      simp only [mul_sub, ← mul_div_assoc, sum_sub_distrib, ← sum_div] at bd ⊢
      rw [eq]
      linarith
    _ ≤ _ := sum_le_sum (fun e he => mul_le_mul_of_nonneg_left count_one (hw e he))

#print axioms union_lower
end NestedWitness
