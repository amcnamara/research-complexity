import Mathlib.LinearAlgebra.Matrix.SchurComplement
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
open Matrix Finset

noncomputable section
namespace RowReview

variable {I J : Type*}

def outer (u : J → ℝ) := replicateCol Unit u * replicateRow Unit u

def gram (b : I → J → ℝ) (S : Finset I) := ∑ i ∈ S, outer (b i)

variable [DecidableEq I] [Fintype J] [DecidableEq J]

def leverage (G : Matrix J J ℝ) (z : J → ℝ) := z ⬝ᵥ (G⁻¹ *ᵥ z)

omit [DecidableEq I] in
theorem rank_one (G : Matrix J J ℝ) (h : IsUnit G.det) (u v : J → ℝ) :
    (G + replicateCol Unit u * replicateRow Unit v).det =
    G.det * (1 + v ⬝ᵥ (G⁻¹ *ᵥ u)) := by
  rw [det_add_replicateCol_mul_replicateRow h, Matrix.mul_assoc, ← replicateCol_mulVec,
    det_unique (n := Unit), Matrix.add_apply, Matrix.one_apply_eq, replicateRow_mul_replicateCol_apply]

omit [DecidableEq J] in
theorem synth (b : I → J → ℝ) (S : Finset I) (w : J → ℝ) :
    ∑ i ∈ S, (b i ⬝ᵥ w) • b i = gram b S *ᵥ w := by
  induction S using Finset.induction_on with
  | empty => simp [gram]
  | @insert i S hi ih =>
    have single : outer (b i) *ᵥ w = (b i ⬝ᵥ w) • b i := by
      ext j
      simp [outer, mulVec, dotProduct, mul_apply, Finset.mul_sum, mul_assoc, mul_comm, mul_left_comm]
    rw [sum_insert hi, ih, show gram b (insert i S) = outer (b i) + gram b S from
      sum_insert hi, add_mulVec, single]

omit [DecidableEq J] in
theorem energy (b : I → J → ℝ) (S : Finset I) (w : J → ℝ) :
    ∑ i ∈ S, (b i ⬝ᵥ w)^2 = (gram b S *ᵥ w) ⬝ᵥ w := by
  rw [← synth]
  induction S using Finset.induction_on with
  | empty => simp
  | @insert i S hi ih =>
    rw [sum_insert hi, sum_insert hi, add_dotProduct, smul_dotProduct, smul_eq_mul, sq, ih]

theorem coefficients (b : I → J → ℝ) (S : Finset I) (h : IsUnit (gram b S).det) (z : J → ℝ) :
    ∃ μ : I → ℝ, (∑ i ∈ S, μ i • b i) = z ∧
      ∑ i ∈ S, (μ i)^2 = leverage (gram b S) z := by
  refine ⟨fun i => b i ⬝ᵥ ((gram b S)⁻¹ *ᵥ z), ?_, ?_⟩
  · rw [synth, mulVec_mulVec, mul_nonsing_inv _ h, one_mulVec]
  · rw [energy, mulVec_mulVec, mul_nonsing_inv _ h, one_mulVec]
    rfl

omit [DecidableEq I] in
theorem total (b : I → J → ℝ) (S : Finset I) (h : IsUnit (gram b S).det) :
    ∑ i ∈ S, leverage (gram b S) (b i) = (Fintype.card J : ℝ) := by
  let G := gram b S
  calc
    _ = ∑ i ∈ S, (G⁻¹ * outer (b i)).trace := by
      apply sum_congr rfl
      intro i _
      unfold outer
      rw [← Matrix.mul_assoc, ← replicateCol_mulVec, trace_replicateCol_mul_replicateRow,
        dotProduct_comm]
      rfl
    _ = (G⁻¹ * gram b S).trace := by rw [← trace_sum, ← Matrix.mul_sum]; rfl
    _ = _ := by unfold G; rw [nonsing_inv_mul _ h, trace_one]

theorem deletion (b : I → J → ℝ) (S : Finset I) (h : IsUnit (gram b S).det)
    {i : I} (hi : i ∈ S) :
    (gram b (S.erase i)).det = (gram b S).det * (1 - leverage (gram b S) (b i)) := by
  have neg : replicateCol Unit (-b i) = -replicateCol Unit (b i) := by ext; rfl
  have he : gram b (S.erase i) = gram b S +
      replicateCol Unit (-b i) * replicateRow Unit (b i) := by
    rw [neg, Matrix.neg_mul, ← sub_eq_add_neg, eq_sub_iff_add_eq]
    exact sum_erase_add _ _ hi
  rw [he, rank_one _ h, mulVec_neg, dotProduct_neg, ← sub_eq_add_neg]
  rfl

/-- Sum over every deletion of a single actual row, even if a deletion loses rank. -/
theorem all_deletions (b : I → J → ℝ) (S : Finset I) (h : IsUnit (gram b S).det) :
    ∑ i ∈ S, (gram b (S.erase i)).det =
      (gram b S).det * ((S.card : ℝ) - Fintype.card J) := by
  calc
    _ = ∑ i ∈ S, (gram b S).det * (1 - leverage (gram b S) (b i)) :=
        sum_congr rfl fun _ hi => deletion b S h hi
    _ = _ := by rw [← Finset.mul_sum, sum_sub_distrib, total b S h, sum_const,
      nsmul_eq_mul, mul_one]

/-- Add one row and compare every deletion with the maximizing set. -/
theorem outside (b : I → J → ℝ) (X D : Finset I) (sub : D ⊆ X)
    (pos : 0 < (gram b D).det)
    (best : ∀ E ⊆ X, E.card = D.card → (gram b E).det ≤ (gram b D).det)
    (z : I) (hz : z ∈ X) (hzD : z ∉ D) :
    ∃ μ : I → ℝ, (∑ i ∈ D, μ i • b i) = b z ∧
      ((D.card : ℝ) + 1 - Fintype.card J) * ∑ i ∈ D, (μ i)^2 ≤ Fintype.card J := by
  let S := insert z D
  have subS : S ⊆ X := insert_subset hz sub
  have size : S.card = D.card + 1 := card_insert_of_not_mem hzD
  have unitD := isUnit_iff_ne_zero.mpr pos.ne'
  obtain ⟨μ, hex, hμ⟩ := coefficients b D unitD (b z)
  have dpos : 0 ≤ leverage (gram b D) (b z) :=
    hμ ▸ (show 0 ≤ ∑ i ∈ D, (μ i)^2 from sum_nonneg (fun _ _ => sq_nonneg _))
  have aug : (gram b S).det =
      (gram b D).det * (1 + leverage (gram b D) (b z)) := by
    rw [show gram b S = outer (b z) + gram b D from sum_insert hzD, add_comm]
    exact rank_one _ unitD (b z) (b z)
  have unitS : IsUnit (gram b S).det := by
    rw [isUnit_iff_ne_zero, aug]
    exact (mul_pos pos (by linarith)).ne'
  have comp : ∑ i ∈ S, (gram b (S.erase i)).det ≤ ∑ _i ∈ S, (gram b D).det := by
    apply sum_le_sum
    intro i hi
    exact best _ (Subset.trans (erase_subset i S) subS) (by rw [card_erase_of_mem hi, size]; simp)
  rw [all_deletions b S unitS, sum_const, nsmul_eq_mul, aug, size, Nat.cast_add,
    Nat.cast_one, mul_assoc, mul_comm _ (gram b D).det] at comp
  have bound := le_of_mul_le_mul_left comp pos
  refine ⟨μ, hex, ?_⟩
  rw [hμ]
  linarith

theorem extend_pos (b : I → J → ℝ) (E D : Finset I) (h : E ⊆ D)
    (he : 0 < (gram b E).det) : 0 < (gram b D).det := by
  suffices ∀ F : Finset I, Disjoint F E → 0 < (gram b (F ∪ E)).det by
    simpa only [sdiff_union_of_subset h] using this (D \ E) sdiff_disjoint
  intro F
  induction F using Finset.induction_on with
  | empty => simpa using he
  | @insert i F hi ih =>
    intro dis
    obtain ⟨hiE, disF⟩ := disjoint_insert_left.mp dis
    have hx : i ∉ F ∪ E := by simp [hi, hiE]
    have pos := ih disF
    have unit := isUnit_iff_ne_zero.mpr pos.ne'
    obtain ⟨μ, _, hμ⟩ := coefficients b _ unit (b i)
    rw [insert_union, show gram b (insert i (F ∪ E)) = outer (b i) + gram b (F ∪ E)
      from sum_insert hx, add_comm, outer, rank_one _ unit]
    apply mul_pos pos
    change 0 < 1 + leverage _ _
    rw [← hμ]
    exact add_pos_of_pos_of_nonneg one_pos (sum_nonneg (fun _ _ => sq_nonneg _))

/-- In coordinates of a basis drawn from X, those t rows have Gram matrix one.
The conclusion is written without square roots, with no norm condition on D itself. -/
theorem selection (b : I → J → ℝ) (X E : Finset I) (sub : E ⊆ X)
    (len : E.card = Fintype.card J) (seed : gram b E = 1)
    (ht : 0 < Fintype.card J) (k : ℕ) :
    ∃ D ⊆ X, D.card = min X.card ((1+2*k^2) * Fintype.card J) ∧
      ∀ z ∈ X, z ∉ D → ∃ μ : I → ℝ, (∑ i ∈ D, μ i • b i) = b z ∧
        2*(k : ℝ)^2 * ∑ i ∈ D, (μ i)^2 ≤ 1 := by
  let m := (1+2*k^2) * Fintype.card J
  by_cases small : X.card ≤ m
  · exact ⟨X, Subset.rfl, (min_eq_left small).symm, fun z hz h => False.elim (h hz)⟩
  have hm : E.card ≤ m := by unfold m; rw [len, add_mul, one_mul]; omega
  have mx : m ≤ X.card := by omega
  obtain ⟨A, ha, sa, ca⟩ := exists_subsuperset_card_eq sub hm mx
  have posA := extend_pos b E A ha (by rw [seed, det_one]; exact one_pos)
  have memA : A ∈ powersetCard m X := mem_powersetCard.mpr ⟨sa, ca⟩
  obtain ⟨D, hd, top⟩ := exists_max_image (powersetCard m X) (fun F => (gram b F).det) ⟨A, memA⟩
  obtain ⟨sd, cd⟩ := mem_powersetCard.mp hd
  have posD : 0 < (gram b D).det := lt_of_lt_of_le posA (top A memA)
  have best : ∀ F ⊆ X, F.card = D.card → (gram b F).det ≤ (gram b D).det :=
    fun F s c => top F (mem_powersetCard.mpr ⟨s, c.trans cd⟩)
  refine ⟨D, sd, cd.trans (min_eq_right mx).symm, ?_⟩
  intro z hz out
  obtain ⟨μ, rep, cost⟩ := outside b X D sd posD best z hz out
  refine ⟨μ, rep, ?_⟩
  have realdim : 0 < (Fintype.card J : ℝ) := by exact_mod_cast ht
  apply le_of_mul_le_mul_left _ realdim
  have eq : (D.card : ℝ) = (1+2*(k : ℝ)^2) * Fintype.card J := by
    rw [cd]
    unfold m
    push_cast
    rfl
  have nn : 0 ≤ ∑ i ∈ D, (μ i)^2 := sum_nonneg (fun _ _ => sq_nonneg _)
  rw [eq] at cost
  linarith

#print axioms coefficients
#print axioms all_deletions
#print axioms outside
#print axioms selection
end RowReview
end
