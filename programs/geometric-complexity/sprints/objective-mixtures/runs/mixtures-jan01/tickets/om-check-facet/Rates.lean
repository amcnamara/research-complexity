import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Quantifier check. Instances can be empty at some sizes. The hypotheses
   below are the geometric comparisons proved in the review. -/
namespace FacetReview

noncomputable def size (r : ℕ) : ℝ := (r : ℝ) ^ 2 * Real.log r

theorem scales (r m : ℕ) (hr : 17 ≤ r) (hm : m = (r - 2) / 3) :
    1 ≤ size m ∧ size r ≤ 50 * size m := by
  have h5 : 5 ≤ (m : ℝ) := by exact_mod_cast (show 5 ≤ m by omega)
  have h0 : 0 < (r : ℝ) := by exact_mod_cast (show 0 < r by omega)
  have hle : (r : ℝ) ≤ 5 * (m : ℝ) := by exact_mod_cast (show r ≤ 5 * m by omega)
  have h2 : (2 : ℝ) ≤ m := by linarith
  have hlo : (1 : ℝ) / 2 ≤ Real.log m := by
    have h := Real.one_sub_inv_le_log_of_pos (show (0 : ℝ) < 2 by norm_num)
    exact le_trans (by norm_num at h ⊢; exact h) (Real.log_le_log (by norm_num) h2)
  have hhi : Real.log r ≤ 2 * Real.log m := by
    have h := Real.log_le_log h0 (show (r : ℝ) ≤ (m : ℝ) ^ 2 by nlinarith)
    rw [Real.log_pow] at h
    norm_num at h
    exact h
  unfold size
  constructor
  · have h := mul_le_mul (show (2 : ℝ) ≤ (m : ℝ)^2 by nlinarith) hlo
      (by norm_num) (sq_nonneg _)
    linarith only [h]
  · have hsq := (sq_le_sq₀ h0.le (h0.trans_le hle).le).mpr hle
    have h := mul_le_mul_of_nonneg_left hhi (sq_nonneg (r : ℝ))
    have h' := mul_le_mul_of_nonneg_right hsq (show 0 ≤ 2 * Real.log m by linarith)
    linarith only [h, h']

variable {I : ℕ → Type*}

/-- Both constants are fixed before choosing a threshold for all instances. -/
def uniformRate (p charge : ∀ r, I r → ℝ) : Prop :=
  ∀ K C : ℝ, 0 < K → 0 < C → ∃ n : ℕ, ∀ r ≥ n, ∀ i : I r,
    p r i ≤ K * size r → C * size r < charge r i

/-- table m is the joint direct price at size 12m. The global realization
    may be a completely different instance of a smaller size. -/
theorem rates (p h a : ∀ r, I r → ℝ) (table : ℕ → ℝ) (n₀ : ℕ)
    (mono : ∀ r ≥ n₀, ∀ i, a r i ≤ h r i)
    (down : ∀ r ≥ n₀, ∀ i, table ((r - 2) / 3) ≤ a r i + 4 * p r i + 1)
    (up : ∀ m ≥ n₀, ∃ j : I m, p m j ≤ table m + 1 ∧ h m j ≤ 5 * table m + 4) :
    uniformRate p a ↔ uniformRate p h := by
  constructor
  · intro localRate K C hK hC
    obtain ⟨n, hn⟩ := localRate K C hK hC
    exact ⟨max n n₀, fun r hr i hp =>
      lt_of_lt_of_le (hn r (by omega) i hp) (mono r (by omega) i)⟩
  intro globalRate K C hK hC
  let U := 50 * (C + 4 * K)
  have hu : 0 < U := by unfold U; linarith
  obtain ⟨n, hn⟩ := globalRate (U + 2) (5 * U + 9) (by linarith) (by linarith)
  refine ⟨3 * (n + n₀) + 17, ?_⟩
  intro r hr i hp
  let m := (r - 2) / 3
  have hm : m = (r - 2) / 3 := rfl
  obtain ⟨one, bound⟩ := scales r m (by omega) hm
  by_contra! cheap
  have cheapTable : table m ≤ U * size m + 1 := by
    have hb := mul_le_mul_of_nonneg_left bound (show 0 ≤ C + 4 * K by linarith)
    have cost : table m ≤ a r i + 4 * p r i + 1 := down r (by omega) i
    unfold U
    linarith only [cost, hp, cheap, hb]
  obtain ⟨j, hjp, hjh⟩ := up m (by omega)
  have budget : p m j ≤ (U + 2) * size m := by
    linarith only [hjp, cheapTable, one]
  have expensive := hn m (by omega) j budget
  linarith only [expensive, hjh, cheapTable, one]

#print axioms scales
#print axioms rates

end FacetReview
