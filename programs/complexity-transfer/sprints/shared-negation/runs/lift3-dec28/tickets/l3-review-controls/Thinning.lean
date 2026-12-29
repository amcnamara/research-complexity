import Mathlib.Tactic

/- One representative per control column, simultaneously for all helpers.
   A row of A records which copies each helper reads, split by column.
   Collisions, full groups and repeated supports are allowed. -/
namespace SparseControlCheck
open Finset

def hits {m d : ℕ} (A : Fin m → Finset (Fin d)) (x : Fin m → Fin d) : ℕ :=
  ∑ i, if x i ∈ A i then 1 else 0

theorem moment {m d : ℕ} (A : Fin m → Finset (Fin d)) (hd : 0 < d)
    (B : ℝ) (hB : 1 ≤ B) :
    (∑ x, B ^ hits A x) ≤ (d : ℝ) ^ m *
      Real.exp ((B - 1) * (∑ i, ((A i).card : ℝ)) / d) := by
  have hd' : (0 : ℝ) < d := by exact_mod_cast hd
  have hb : 0 ≤ B := le_trans zero_le_one hB
  let w (i : Fin m) (j : Fin d) := B ^ (if j ∈ A i then 1 else 0 : ℕ)
  let t (i : Fin m) := (B - 1) * ((A i).card : ℝ) / d
  have one (i : Fin m) : (∑ j, w i j) ≤ (d : ℝ) * Real.exp (t i) := by
    calc
      _ = ∑ j : Fin d, ((if j ∈ A i then B - 1 else 0) + 1) := by
        apply sum_congr rfl
        intro j _
        by_cases hj : j ∈ A i <;> simp [w, hj]
      _ = (d : ℝ) * (t i + 1) := by
        rw [sum_add_distrib, ← sum_filter]
        simp [t, mul_add, mul_div_cancel₀ _ hd'.ne', mul_comm]
        ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (Real.add_one_le_exp _) hd'.le
  calc
    _ = ∏ i, ∑ j, w i j := by
      rw [Fintype.prod_sum]
      simp only [w, prod_pow_eq_pow_sum, hits]
    _ ≤ ∏ i, (d : ℝ) * Real.exp (t i) := by
      apply prod_le_prod _ (fun i _ => one i)
      exact fun i _ => sum_nonneg (fun _ _ => pow_nonneg hb _)
    _ = _ := by
      rw [prod_mul_distrib, ← Real.exp_sum]
      simp [t, ← sum_div, ← mul_sum]

theorem simultaneous {m d r k : ℕ} (A : Fin r → Fin m → Finset (Fin d))
    (hd : 0 < d) (B S : ℝ) (hB : 1 ≤ B)
    (support : ∀ j, (∑ i, ((A j i).card : ℝ)) ≤ S)
    (budget : (r : ℝ) * Real.exp ((B - 1) * S / d) < B ^ k) :
    ∃ x : Fin m → Fin d, ∀ j, hits (A j) x < k := by
  have hd' : (0 : ℝ) < d := by exact_mod_cast hd
  have hb : 0 ≤ B := le_trans zero_le_one hB
  by_contra! bad
  have lower (x : Fin m → Fin d) : B ^ k ≤ ∑ j, B ^ hits (A j) x := by
    obtain ⟨j, hj⟩ := bad x
    exact (pow_le_pow_right₀ hB hj).trans
      (single_le_sum (f := fun j => B ^ hits (A j) x)
        (fun _ _ => pow_nonneg hb _) (mem_univ j))
  have impossible : (d : ℝ) ^ m * B ^ k < (d : ℝ) ^ m * B ^ k := by
    calc
      _ = ∑ _ : Fin m → Fin d, B ^ k := by simp [Fintype.card_fun]
      _ ≤ ∑ x, ∑ j, B ^ hits (A j) x := sum_le_sum (fun x _ => lower x)
      _ = ∑ j, ∑ x, B ^ hits (A j) x := sum_comm
      _ ≤ ∑ _ : Fin r, (d : ℝ) ^ m * Real.exp ((B - 1) * S / d) := by
        refine sum_le_sum (fun j _ => (moment (A j) hd B hB).trans ?_)
        exact mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr
          (div_le_div_of_nonneg_right
            (mul_le_mul_of_nonneg_left (support j) (sub_nonneg.mpr hB)) hd'.le))
          (pow_nonneg hd'.le _)
      _ = (d : ℝ) ^ m * (r * Real.exp ((B - 1) * S / d)) := by
        simp only [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]
        ring
      _ < _ := mul_lt_mul_of_pos_left budget (pow_pos hd' _)
  exact (lt_irrefl _) impossible

/- In the dual order the left task is smaller. Test the conjunction
   over all passing left words first, at the bottom of the cube. -/
theorem dual {L R X : Type} (l : L → Prop) (r : R → Prop)
    (H J : L → R → X → Prop) (lo hi : X)
    (monoH : ∀ u v x, H u v x → H u v hi)
    (monoJ : ∀ u v x, J u v lo → J u v x)
    (safeH : ∀ u v, ¬l u → ¬r v → ¬H u v hi)
    (safeJ : ∀ u v, r v → J u v lo)
    (hardR : ¬ ∀ v, r v ↔ ∀ u, l u → J u v lo)
    (hardL : ∀ v, ¬r v → ¬ ∀ u, l u ↔ H u v hi) :
    ∃ v, ¬r v ∧ ∃ u, l u ∧ ∀ x, ¬H u v x ∧ J u v x := by
  classical
  have selectR : ∃ v, ¬r v ∧ ∀ u, l u → J u v lo := by
    by_contra! fail
    apply hardR
    intro v
    refine ⟨fun yes u _ => safeJ u v yes, fun pass => ?_⟩
    by_contra no
    obtain ⟨u, hu, hj⟩ := fail v no
    exact hj (pass u hu)
  obtain ⟨v, hv, hj⟩ := selectR
  have selectL : ∃ u, l u ∧ ¬H u v hi := by
    by_contra! fail
    apply hardL v hv
    intro u
    exact ⟨fail u, fun hit => Classical.byContradiction
      (fun no => safeH u v no hv hit)⟩
  obtain ⟨u, hu, hh⟩ := selectL
  exact ⟨v, hv, u, hu, fun x =>
    ⟨fun h => hh (monoH u v x h), monoJ u v x (hj u hu)⟩⟩

#print axioms dual
#print axioms moment
#print axioms simultaneous
end SparseControlCheck
