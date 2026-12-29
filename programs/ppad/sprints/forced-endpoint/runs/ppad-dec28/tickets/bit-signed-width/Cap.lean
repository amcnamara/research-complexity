import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.LinearAlgebra.Trace
import Mathlib.Data.Matrix.Rank
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Rank after capping each reciprocal pair of off-diagonal charges.
   The matrix may be signed and nonsymmetric. -/
open Matrix Finset
open scoped Matrix

namespace CappedRank
noncomputable section

variable {ι : Type} [Fintype ι] [DecidableEq ι]

/-- Standard trace inequality, by orthogonal projection onto the image. -/
theorem traceBound (A : Matrix ι ι ℝ) :
    A.trace ^ 2 ≤ (A.rank : ℝ) * ∑ i, ∑ j, A i j ^ 2 := by
  let b := EuclideanSpace.basisFun ι ℝ
  let L := toLin b.toBasis b.toBasis
  let V := LinearMap.range (L A)
  let p := V.orthogonalProjection.toLinearMap
  let f := V.subtype.comp p
  let P := LinearMap.toMatrix b.toBasis b.toBasis f
  have hk : p.comp V.subtype = LinearMap.id := by
    apply LinearMap.ext
    intro x
    exact Submodule.orthogonalProjection_mem_subspace_eq_self x
  have hp : P * A = A := by
    apply L.injective
    change toLin _ _ _ = _
    rw [Matrix.toLin_mul b.toBasis b.toBasis b.toBasis, Matrix.toLin_toMatrix]
    apply LinearMap.ext
    intro x
    exact congrArg Subtype.val (DFunLike.congr_fun hk (⟨L A x, x, rfl⟩ : V))
  have hs : Pᵀ = P := by
    have hsymm : f.IsSymmetric := V.orthogonalProjection_isSymmetric
    have hf : LinearMap.adjoint f = f := (LinearMap.isSymmetric_iff_isSelfAdjoint _).mp hsymm
    rw [← Matrix.conjTranspose_eq_transpose_of_trivial]
    exact (LinearMap.toMatrix_adjoint b b f).symm.trans (congrArg _ hf)
  have hi : P * P = P := by
    have hff : f.comp f = f := by
      simp only [f, LinearMap.comp_assoc, ← LinearMap.comp_assoc p V.subtype p, hk,
        LinearMap.id_comp]
    exact (LinearMap.toMatrix_comp b.toBasis b.toBasis b.toBasis f f).symm.trans
      (congrArg _ hff)
  have ht : P.trace = (A.rank : ℝ) := by
    unfold P f
    rw [← LinearMap.trace_eq_matrix_trace, LinearMap.trace_comp_comm', hk,
        LinearMap.trace_id, Matrix.rank_eq_finrank_range_toLin A b.toBasis b.toBasis]
  have eq (M N : Matrix ι ι ℝ) :
      (Mᵀ * N).trace = ∑ i, ∑ j, M i j * N i j := by
    simp only [Matrix.trace, diag_apply, mul_apply, transpose_apply]
    rw [sum_comm]
  have cs := sum_mul_sq_le_sq_mul_sq (univ : Finset (ι × ι))
    (fun x => P x.1 x.2) (fun x => A x.1 x.2)
  simp only [Fintype.sum_prod_type] at cs
  have hnorm : (∑ i, ∑ j, P i j ^ 2) = (A.rank : ℝ) := by
    simp only [sq]
    rw [← eq P P, hs, hi, ht]
  rw [← eq P A, hs, hp, hnorm] at cs
  exact cs

def cost (K : Matrix ι ι ℝ) (x : ι → ℝ) : ℝ := x ⬝ᵥ (K *ᵥ x)

omit [DecidableEq ι] in
lemma along (K : Matrix ι ι ℝ) (x d : ι → ℝ) (hd : cost K d = 0) (a : ℝ) :
    cost K (x + a • d) = cost K x +
      a * (x ⬝ᵥ (K *ᵥ d) + d ⬝ᵥ (K *ᵥ x)) := by
  unfold cost at *
  simp only [mulVec_add, mulVec_smul, add_dotProduct, dotProduct_add, smul_dotProduct,
    dotProduct_smul, smul_eq_mul, hd]
  ring

/-- The active support can avoid every saturated pair. The two entries
    of a pair have one common charge by symmetry of K. A small diagonal weight still counts at its actual size. -/
lemma thin (K : Matrix ι ι ℝ) (w : ι → ℝ) (diag : ∀ i, K i i = w i * w i)
    (sym : ∀ i j, K i j = K j i)
    (s : Finset ι) (hs : ∀ i ∈ s, 0 < w i)
    (x : ι → ℝ) (hx : ∀ i, 0 ≤ x i) (xs : ∀ i, x i ≠ 0 → i ∈ s) :
    ∃ y : ι → ℝ, (∀ i, 0 ≤ y i) ∧ y ⬝ᵥ w = x ⬝ᵥ w ∧ cost K y ≤ cost K x ∧
      ∀ i j, y i ≠ 0 → y j ≠ 0 → i ≠ j → K i j ≠ w i * w j := by
  induction s using Finset.strongInductionOn generalizing x
  · rename_i s ih
    by_cases done : ∀ i j, x i ≠ 0 → x j ≠ 0 → i ≠ j → K i j ≠ w i * w j
    · exact ⟨x, hx, rfl, le_rfl, done⟩
    push_neg at done
    obtain ⟨i,j,hi,hj,hij,he⟩ := done
    have is := xs i hi
    have js := xs j hj
    have wi := hs i is
    have wj := hs j js
    let d : ι → ℝ := Pi.single i (w j) - Pi.single j (w i)
    have hd : cost K d = 0 := by
      simp only [cost, d, mulVec_sub, sub_dotProduct, dotProduct_sub, single_dotProduct,
        Matrix.mulVec, dotProduct_single, diag, he, sym j i]
      ring
    have hw : d ⬝ᵥ w = 0 := by
      simp only [d, sub_dotProduct, single_dotProduct]
      ring
    let slope := x ⬝ᵥ (K *ᵥ d) + d ⬝ᵥ (K *ᵥ x)
    have step : ∃ a : ℝ, a * slope ≤ 0 ∧
        (∀ k, 0 ≤ (x + a • d) k) ∧ ∃ k ∈ s, (x + a • d) k = 0 := by
      have di : d i = w j := by simp [d, Pi.single_apply, hij]
      have dj : d j = -w i := by simp [d, Pi.single_apply, Ne.symm hij]
      have other (k) (ki : k ≠ i) (kj : k ≠ j) : d k = 0 := by
        simp [d, Pi.single_apply, ki, kj]
      rcases le_total 0 slope with ha | ha
      · let a := -(x i / w j)
        have na : a ≤ 0 := neg_nonpos.mpr (div_nonneg (hx i) wj.le)
        have zero : (x + a • d) i = 0 := by
          simp [a, di, wj.ne']
        refine ⟨a, mul_nonpos_of_nonpos_of_nonneg na ha, ?_, i, is, zero⟩
        intro k
        by_cases ki : k = i
        · subst k; exact zero.ge
        apply add_nonneg (hx k)
        by_cases kj : k = j
        · rw [kj, Pi.smul_apply, dj, smul_eq_mul]
          exact mul_nonneg_of_nonpos_of_nonpos na (neg_nonpos.mpr wi.le)
        simp [other k ki kj]
      · let a := x j / w i
        have pa : 0 ≤ a := div_nonneg (hx j) wi.le
        have zero : (x + a • d) j = 0 := by
          simp [a, dj, wi.ne']
        refine ⟨a, mul_nonpos_of_nonneg_of_nonpos pa ha, ?_, j, js, zero⟩
        intro k
        by_cases kj : k = j
        · subst k; exact zero.ge
        apply add_nonneg (hx k)
        by_cases ki : k = i
        · rw [ki, Pi.smul_apply, di, smul_eq_mul]
          exact mul_nonneg pa wj.le
        simp [other k ki kj]
    obtain ⟨a,ha,hpos,k,hks,zero⟩ := step
    have subset (l) (hl : (x + a • d) l ≠ 0) : l ∈ s.erase k := by
      refine mem_erase.mpr ⟨fun e => hl (e ▸ zero), ?_⟩
      by_cases li : l = i
      · exact li.symm ▸ is
      by_cases lj : l = j
      · exact lj.symm ▸ js
      exact xs l (by simpa [d, Pi.single_apply, li, lj] using hl)
    obtain ⟨y,hy,hwt,hcost,good⟩ := ih _ (erase_ssubset hks)
      (fun l ml => hs l (mem_of_mem_erase ml)) _ hpos subset
    refine ⟨y,hy,?_,hcost.trans ?_,good⟩
    · rw [hwt, add_dotProduct, smul_dotProduct, hw, smul_zero, add_zero]
    · rw [along K x d hd]
      exact add_le_of_nonpos_right ha

/-- Both directions of a pair share the same cap. The sum in the
    rank bound is over ordered pairs, including the diagonal. -/
def fee (A : Matrix ι ι ℝ) (t : ι → ℝ) (i j : ι) :=
  min (t i * t j) ((A i j ^ 2 + A j i ^ 2) / 2)

theorem capped (A : Matrix ι ι ℝ) (t : ι → ℝ) (ht : ∀ i, 0 ≤ t i)
    (ha : ∀ i, t i ≤ |A i i|) :
    (∑ i, t i) ^ 2 ≤ (A.rank : ℝ) * ∑ i, ∑ j, fee A t i j := by
  let K : Matrix ι ι ℝ := fun i j => fee A t i j
  have diagK (i) : K i i = t i * t i := by
    apply min_eq_left
    nlinarith [sq_le_sq.mpr (show |t i| ≤ |A i i| from (abs_of_nonneg (ht i)).trans_le (ha i))]
  have sym (i j) : K i j = K j i := by
    simp only [K, fee, mul_comm (t i), add_comm (A i j ^ 2)]
  let x (i) : ℝ := if 0 < t i then 1 else 0
  have hx (i) : 0 ≤ x i := by simp only [x]; split <;> norm_num
  have hx1 (i) : x i ≤ 1 := by simp only [x]; split <;> norm_num
  obtain ⟨y, hy, same, lower, ok⟩ := thin K t diagK sym
    (univ.filter (fun i => 0 < t i)) (fun i hi => (mem_filter.mp hi).2)
    x hx (fun i hi => mem_filter.mpr ⟨mem_univ _, by_contra fun h =>
      hi (if_neg h)⟩)
  have tot : y ⬝ᵥ t = ∑ i, t i := by
    rw [same, dotProduct]
    apply sum_congr rfl
    intro i _
    by_cases h : 0 < t i
    · simp [x, h]
    · simp [x, (not_lt.mp h).antisymm (ht i)]
  have budget : cost K x ≤ ∑ i, ∑ j, fee A t i j := by
    simp only [cost, mulVec, dotProduct, mul_sum]
    refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
    have hn : 0 ≤ K i j := le_min (mul_nonneg (ht i) (ht j)) (by positivity)
    calc
      _ ≤ 1 * (K i j * 1) :=
        mul_le_mul (hx1 i) (mul_le_mul_of_nonneg_left (hx1 j) hn)
          (mul_nonneg hn (hx j)) zero_le_one
      _ = _ := by simp [K]
  let z (i) := t i / A i i
  have hz (i) : z i * A i i = t i := by
    by_cases h : A i i = 0
    · have h0 := ha i
      rw [h, abs_zero] at h0
      rw [h, mul_zero, (ht i).antisymm h0]
    · exact div_mul_cancel₀ _ h
  have hz1 (i) : z i ^ 2 ≤ 1 := by
    have le : |z i| ≤ 1 := by
      unfold z
      rw [abs_div, abs_of_nonneg (ht i)]
      exact div_le_one_of_le₀ (ha i) (abs_nonneg _)
    simpa using (sq_le_sq.mpr (le.trans (le_of_eq (abs_one (α := ℝ)).symm)))
  let B := diagonal (fun i => √(y i) * z i) * A * diagonal (fun i => √(y i))
  have bt : B.trace = ∑ i, t i := by
    rw [← tot]
    simp only [B, Matrix.trace, diag_apply, mul_diagonal, diagonal_mul, dotProduct]
    refine sum_congr rfl fun i _ => ?_
    rw [show √(y i) * z i * A i i * √(y i) =
        (√(y i)) ^ 2 * (z i * A i i) by ring, Real.sq_sqrt (hy i), hz]
  have entry (i j) : B i j ^ 2 ≤ y i * (A i j ^ 2 * y j) := by
    simp only [B, mul_diagonal, diagonal_mul, mul_pow, Real.sq_sqrt (hy i),
      Real.sq_sqrt (hy j)]
    calc
      _ ≤ y i * 1 * A i j ^ 2 * y j := by
        exact mul_le_mul_of_nonneg_right
          (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (hz1 i) (hy i))
            (sq_nonneg _)) (hy j)
      _ = _ := by ring
  have pair (i j) : (B i j ^ 2 + B j i ^ 2) / 2 ≤ y i * (K i j * y j) := by
    by_cases eq : i = j
    · subst j
      have e : B i i = y i * t i := by
        simp only [B, mul_diagonal, diagonal_mul]
        rw [show √(y i) * z i * A i i * √(y i) =
            (√(y i)) ^ 2 * (z i * A i i) by ring, Real.sq_sqrt (hy i), hz]
      rw [e, diagK]
      exact le_of_eq (by ring)
    have h : (B i j ^ 2 + B j i ^ 2) / 2 ≤
        y i * (((A i j ^ 2 + A j i ^ 2) / 2) * y j) := by
      linarith only [entry i j, entry j i]
    by_cases zi : y i = 0
    · simpa [zi] using h
    by_cases zj : y j = 0
    · simpa [zj] using h
    have hk : K i j = (A i j ^ 2 + A j i ^ 2) / 2 := by
      apply min_eq_right
      exact le_of_not_ge fun h' => ok i j zi zj eq (min_eq_left h')
    rwa [hk]
  have sq : (∑ i, ∑ j, B i j ^ 2) ≤ cost K y := by
    calc
      _ = ∑ i, ∑ j, (B i j ^ 2 + B j i ^ 2) / 2 := by
        simp only [← sum_div, sum_add_distrib]
        rw [sum_comm (f := fun i j => B j i ^ 2)]
        ring
      _ ≤ ∑ i, ∑ j, y i * (K i j * y j) :=
        sum_le_sum fun i _ => sum_le_sum fun j _ => pair i j
      _ = _ := by simp only [cost, mulVec, dotProduct, mul_sum]
  have br : B.rank ≤ A.rank :=
    (Matrix.rank_mul_le_left _ _).trans (Matrix.rank_mul_le_right _ _)
  calc
    _ = B.trace ^ 2 := by rw [bt]
    _ ≤ _ := traceBound B
    _ ≤ _ := mul_le_mul (Nat.cast_le.mpr br) (sq.trans (lower.trans budget))
      (by positivity) (by positivity)

#print axioms traceBound
#print axioms thin
#print axioms capped
end
end CappedRank
