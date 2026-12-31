import Mathlib.Data.Matrix.Rank
import Mathlib.Algebra.Field.Subfield.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-!
A single price orbit.  The finite matrix argument works after choosing an
independent subset of the prices over the field of the comparison.
-/
namespace OrbitTest

open Matrix

variable {F : Type*} [Field F]

theorem det_mem {n : ℕ} (K : Subfield F) (A : Matrix (Fin n) (Fin n) F)
    (h : ∀ i j, A i j ∈ K) : A.det ∈ K := by
  let B : Matrix (Fin n) (Fin n) K := Matrix.of fun i j => ⟨A i j, h i j⟩
  have hm : K.subtype.mapMatrix B = A := by ext; rfl
  have he : K.subtype B.det = A.det := by rw [RingHom.map_det, hm]
  rw [← he]
  exact B.det.property

/-- The diagonal value excluded from each field need only be excluded
relative to the off-diagonal entries and the other diagonal values. -/
def Fresh {n : ℕ} (A : Matrix (Fin n) (Fin n) F) :=
  ∀ i, ∃ K : Subfield F, A i i ∉ K ∧ ∀ j k, j ≠ i ∨ k ≠ i → A j k ∈ K

theorem fresh_det {n : ℕ} (A : Matrix (Fin n) (Fin n) F) (h : Fresh A) :
    A.det ≠ 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hs : Fresh (A.submatrix Fin.succ Fin.succ) := by
      intro i
      obtain ⟨K, hi, hK⟩ := h i.succ
      refine ⟨K, hi, fun j k hjk => hK j.succ k.succ ?_⟩
      simpa using hjk
    have hn := ih _ hs
    obtain ⟨K, ha, hk⟩ := h 0
    have htail (j : Fin (n+1)) : (A.submatrix Fin.succ j.succAbove).det ∈ K :=
      det_mem K _ fun i k => hk i.succ _ (.inl (Fin.succ_ne_zero i))
    have hd : (A.submatrix Fin.succ Fin.succ).det ∈ K :=
      det_mem K _ fun i k => hk i.succ _ (.inl (Fin.succ_ne_zero i))
    intro hz
    rw [det_succ_row_zero, Fin.sum_univ_succ] at hz
    have hzero : (0 : Fin (n+1)).succAbove = Fin.succ := by ext; simp
    simp only [Fin.val_zero, pow_zero, one_mul, hzero] at hz
    apply ha
    have he := eq_neg_of_add_eq_zero_left hz
    rw [(eq_div_iff hn).mpr he]
    apply K.div_mem _ hd
    apply K.neg_mem
    apply K.sum_mem
    intro i _
    exact K.mul_mem (K.mul_mem (K.pow_mem (K.neg_mem K.one_mem) _)
      (hk 0 _ (.inr (Fin.succ_ne_zero i)))) (htail i.succ)

theorem fresh_rank {n : ℕ} (A : Matrix (Fin n) (Fin n) F) (h : Fresh A) :
    A.rank = n := by
  rw [A.rank_of_isUnit (A.isUnit_iff_isUnit_det.mpr (isUnit_iff_ne_zero.mpr
    (fresh_det A h))), Fintype.card_fin]


/-- If a diagonal with fresh parameters is recovered as a price comparison
plus a rank factorization of the remainder, count its physical coordinates. -/
theorem compare {n : ℕ} {I : Type*} [Fintype I]
    (C : Matrix (Fin n) (Fin n) F) (t : Fin n → F)
    (A : Matrix (Fin n) I F) (B : Matrix I (Fin n) F)
    (h : diagonal t = C + A * B)
    (hK : ∀ i, ∃ K : Subfield F, t i ∉ K ∧
      (∀ j, j ≠ i → t j ∈ K) ∧ ∀ j k, C j k ∈ K) :
    n ≤ Fintype.card I := by
  have hf : Fresh (A * B) := by
    rw [show A * B = diagonal t - C by rw [h, add_sub_cancel_left]]
    intro i
    obtain ⟨K, hi, ht, hc⟩ := hK i
    refine ⟨K, ?_, ?_⟩
    · rw [sub_apply, diagonal_apply_eq]
      intro he
      exact hi (sub_add_cancel (t i) (C i i) ▸ K.add_mem he (hc i i))
    · intro j k hjk
      rw [sub_apply]
      refine K.sub_mem ?_ (hc j k)
      by_cases hj : j = k
      · subst k
        rw [diagonal_apply_eq]
        exact ht _ (hjk.elim id id)
      rw [diagonal_apply_ne _ hj]
      exact K.zero_mem
  rw [← fresh_rank _ hf]
  exact (rank_mul_le_left A B).trans A.rank_le_card_width

/-- The two labels exchanged with unused positions delete their incident
entries. The four-row difference leaves only the two-endpoint term. -/
theorem two_swaps (t l r u v : ℝ) :
    t * ((1-l)*(1-u) - (1-l)*(1-v) - (1-r)*(1-u) + (1-r)*(1-v)) =
    t * (l-r) * (u-v) := by ring

#print axioms compare
#print axioms two_swaps
#print axioms det_mem
#print axioms fresh_det
#print axioms fresh_rank
end OrbitTest
