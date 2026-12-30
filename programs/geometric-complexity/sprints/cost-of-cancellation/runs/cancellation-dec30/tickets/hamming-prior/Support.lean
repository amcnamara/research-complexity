import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Active positions in an exact nonnegative factorization with zero diagonal
blocks encode the indices by binary words. The cut estimate also works for
signed products if the disjointness of their supports is given. -/

namespace HammingPrior

open Finset Matrix

variable {J R C T : Type} [Fintype J] [Fintype C]

theorem restrictRank (F : Matrix R J ℝ) (G : Matrix J C ℝ) (S : Finset J)
    (hz : ∀ i l j, j ∉ S → F i j * G j l = 0) :
    (F * G).rank ≤ S.card := by
  let L : Matrix R S ℝ := fun i j => F i j
  let M : Matrix S C ℝ := fun j l => G j l
  have factor : F * G = L * M := by
    ext i l
    rw [Matrix.mul_apply, Matrix.mul_apply]
    refine (Finset.sum_subset (Finset.subset_univ S) (fun j _ hj => hz i l j hj)).symm.trans ?_
    exact Finset.sum_subtype S (fun _ => Iff.rfl) (fun j => F i j * G j l)
  rw [factor, ← Fintype.card_coe S]
  exact (Matrix.rank_mul_le_left L M).trans (Matrix.rank_le_card_width L)

variable [DecidableEq J]

/-- A separate, directed bound for every ordered pair of blocks. -/
theorem supportWords (F : T → Matrix R J ℝ) (G : T → Matrix J C ℝ)
    (hf : ∀ a i j, 0 ≤ F a i j) (hg : ∀ a j l, 0 ≤ G a j l)
    (diag : ∀ a, F a * G a = 0) :
    ∃ I : T → Finset J, ∀ a b, (F a * G b).rank ≤ (I a \ I b).card := by
  classical
  let I (a : T) := Finset.univ.filter (fun j => ∃ i, F a i j ≠ 0)
  refine ⟨I, fun a b => restrictRank (F a) (G b) _ ?_⟩
  intro i l j hj
  by_cases hi : F a i j = 0
  · exact mul_eq_zero_of_left hi _
  have ha : j ∈ I a := mem_filter.mpr ⟨mem_univ _, i, hi⟩
  have hb : j ∈ I b := by
    by_contra h
    exact hj (mem_sdiff.mpr ⟨ha, h⟩)
  obtain ⟨u, hu⟩ := (mem_filter.mp hb).2
  have hzero : (∑ k, F b u k * G b k l) = 0 := by
    rw [← Matrix.mul_apply, diag]
    rfl
  have h := (sum_eq_zero_iff_of_nonneg (fun k _ =>
    mul_nonneg (hf b u k) (hg b k l))).mp hzero j (mem_univ _)
  exact mul_eq_zero_of_right _ ((mul_eq_zero.mp h).resolve_left hu)

variable [Fintype T]

/-- Directed Plotkin counting, before imposing any minimum distance. -/
theorem cutBudget (I : T → Finset J) :
    4 * (∑ a, ∑ b, (I a \ I b).card) ≤ Fintype.card J * Fintype.card T ^ 2 := by
  classical
  let x (j : J) (a : T) : ℕ := if j ∈ I a then 1 else 0
  let y (j : J) (a : T) : ℕ := if j ∈ I a then 0 else 1
  have split (a b : T) :
      (I a \ I b).card = ∑ j, x j a * y j b := by
    have eq : I a \ I b = univ.filter (fun j => j ∈ I a ∧ j ∉ I b) := by
      ext j
      simp
    rw [eq, card_filter]
    apply sum_congr rfl
    intro j _
    by_cases h : j ∈ I a <;> by_cases h' : j ∈ I b <;> simp [x, y, h, h']
  have one (j : J) :
      4 * (∑ a, ∑ b, x j a * y j b) ≤ Fintype.card T ^ 2 := by
    have total : (∑ a, x j a) + (∑ b, y j b) = Fintype.card T := by
      rw [← sum_add_distrib]
      have h (a : T) : x j a + y j a = 1 := by
        by_cases hj : j ∈ I a <;> simp [x, y, hj]
      simp [h]
    simp only [← Finset.mul_sum, ← Finset.sum_mul]
    rw [← total]
    have quad (u v : ℕ) : 4 * (u * v) ≤ (u + v) ^ 2 := by
      have h : 4 * ((u : ℤ) * v) ≤ ((u : ℤ) + v) ^ 2 := by
        nlinarith [sq_nonneg ((u : ℤ) - v)]
      exact_mod_cast h
    exact quad _ _
  simp_rw [split]
  calc
    _ = 4 * (∑ j, ∑ a, ∑ b, x j a * y j b) := by
      conv_lhs => arg 2; enter [2, a]; rw [Finset.sum_comm]
      rw [Finset.sum_comm]
    _ ≤ ∑ _j : J, Fintype.card T ^ 2 := by
      rw [Finset.mul_sum]
      exact sum_le_sum fun j _ => one j
    _ = _ := by simp

/-- Rational margins in the entropy comparison. -/
theorem margins :
    ((1 / 2 - 1 / 1880 : ℚ) ^ 2 < (973 / 2040) * (1 - 973 / 2040)) ∧
    ((5170 : ℕ) ^ 5 < 2 ^ 62) ∧
    ((62 / (5 * 1880) : ℚ) < (27 / 1000) / (102 / 25)) := by
  norm_num

#print axioms restrictRank
#print axioms supportWords
#print axioms cutBudget
#print axioms margins

end HammingPrior
