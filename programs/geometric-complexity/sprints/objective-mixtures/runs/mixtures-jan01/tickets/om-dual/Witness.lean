import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The input profiles below are simultaneous across the entire dictionary.
   In the application u is the mean of tight columns and v is a losing column. -/
namespace MixtureWitness

open Finset
variable {ι : Type}

/-- A support inclusion gives a single scale for all factors. -/
theorem common_scale (I : Finset ι) (u v : ι → ℝ)
    (hu : ∀ i, 0 ≤ u i) (hc : ∀ i, 0 < v i → 0 < u i) :
    ∃ e : ℝ, 0 < e ∧ ∀ i ∈ I, e * v i ≤ u i := by
  classical
  induction I using Finset.induction_on with
  | empty => exact ⟨1, zero_lt_one, by simp⟩
  | @insert j J _ ih =>
    obtain ⟨e, he, hJ⟩ := ih
    by_cases h : 0 < v j
    · refine ⟨min e (u j / v j), lt_min he (div_pos (hc j h) h), ?_⟩
      intro i hi
      rcases mem_insert.mp hi with rfl | hi
      · exact (le_div_iff₀ h).mp (min_le_right _ _)
      · rcases le_total 0 (v i) with hp | hn
        · exact (mul_le_mul_of_nonneg_right (min_le_left _ _) hp).trans (hJ i hi)
        · exact (mul_nonpos_of_nonneg_of_nonpos
            (le_min he.le (div_pos (hc j h) h).le) hn).trans (hu i)
    · refine ⟨e, he, ?_⟩
      intro i hi
      rcases mem_insert.mp hi with rfl | hi
      · exact (mul_nonpos_of_nonneg_of_nonpos he.le (le_of_not_gt h)).trans (hu i)
      · exact hJ i hi

/-- Signed coefficients of total mass one, with all components tested together. -/
theorem simultaneous [Fintype ι] (u v : ι → ℝ) (loss : ℝ)
    (hu : ∀ i, 0 ≤ u i) (hc : ∀ i, 0 < v i → 0 < u i)
    (hl : 0 < loss) :
    ∃ a b : ℝ, a + b = 1 ∧
      (∀ i, 0 ≤ a * u i + b * v i) ∧ a * 0 + b * loss < 0 := by
  obtain ⟨e, he, h⟩ := common_scale univ u v hu hc
  refine ⟨1+e, -e, by ring, ?_, ?_⟩
  · intro i
    nlinarith [h i (mem_univ i), mul_nonneg he.le (hu i)]
  · simpa using mul_neg_of_neg_of_pos (neg_lt_zero.mpr he) hl

/-- The inversion formula uses only bit-valued inputs. -/
theorem comparison (x y m : ℝ)
    (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1) (hm : m = 0 ∨ m = 1) :
    let j := x + (1-y) + m
    (j-1)*(j-2)/2 = (1-m)*(1-x)*y + m*x*(1-y) := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;>
    rcases hm with rfl | rfl <;> norm_num

/-- If every two distinct rows admit a loss against the other mean's support,
    absence of witnesses bounds the number of rows. -/
theorem count {α : Type} [Fintype α] {b : ℕ}
    (u : α → Fin b → ℝ) (v : α → α → Fin b → ℝ) (loss : α → α → ℝ)
    (hu : ∀ x i, 0 ≤ u x i)
    (sub : ∀ x y i, 0 < v x y i → 0 < u y i)
    (sep : ∀ x y, x ≠ y → 0 < loss x y)
    (safe : ∀ x y a c, a + c = 1 → (∀ i, 0 ≤ a * u x i + c * v x y i) →
      0 ≤ a * 0 + c * loss x y) :
    Fintype.card α ≤ 2^b := by
  classical
  let profile (x : α) (i : Fin b) : Bool := decide (0 < u x i)
  have hinj : Function.Injective profile := by
    intro x y heq
    by_contra hxy
    have cover : ∀ i, 0 < v x y i → 0 < u x i := by
      intro i hi
      have e := congrFun heq i
      simpa [profile, sub x y i hi] using e
    obtain ⟨a, c, h1, h2, h3⟩ := simultaneous (u x) (v x y) (loss x y)
      (hu x) cover (sep x y hxy)
    exact (not_lt_of_ge (safe x y a c h1 h2)) h3
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective profile hinj

#print axioms common_scale
#print axioms simultaneous
#print axioms comparison
#print axioms count

end MixtureWitness
