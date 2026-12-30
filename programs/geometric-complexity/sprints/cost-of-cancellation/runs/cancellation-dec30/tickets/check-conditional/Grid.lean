import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ConditionalGrid
open Matrix Finset

variable {X Y : Type*} {k D : ℕ}

/-- The grid can have arbitrary labels. The entries of H model perturbed
readings. A common column translation is irrelevant to pair differences. -/
def sample (H : X → Y → ℝ) (r : Fin k → X) (c : Fin k → Y) :
    Matrix (Fin k) (Fin k) ℝ := Matrix.of (fun i j => H (r i) (c j))

def Largest (H : X → Y → ℝ) (r : Fin k → X) (c : Fin k → Y) :=
  ∀ (u : Fin k → X) (v : Fin k → Y),
    |(sample H u v).det| ≤ |(sample H r c).det|

private theorem attained [Fintype X] [Fintype Y] [Nonempty X] [Nonempty Y]
    (H : X → Y → ℝ) (n : ℕ) :
    ∃ (r : Fin n → X) (c : Fin n → Y), Largest H r c := by
  classical
  obtain ⟨⟨r, c⟩, _, best⟩ := exists_max_image univ
    (fun p : (Fin n → X) × (Fin n → Y) => |(sample H p.1 p.2).det|) univ_nonempty
  exact ⟨r, c, fun u v => best (u, v) (mem_univ _)⟩

private theorem collision [Fintype X] (code : X → Y → Fin D)
    (inj : Function.Injective code) (big : D ^ k < Fintype.card X)
    (c : Fin k → Y) :
    ∃ x y w, (∀ i, code x (c i) = code y (c i)) ∧
      1 ≤ |((code x w).val : ℝ) - ((code y w).val : ℝ)| := by
  classical
  let f (x : X) (i : Fin k) := code x (c i)
  have bad : ¬Function.Injective f := by
    intro ok
    have h := Fintype.card_le_of_injective f ok
    rw [Fintype.card_fun, Fintype.card_fin, Fintype.card_fin] at h
    exact not_le_of_gt big h
  obtain ⟨x, y, eq, ne⟩ := Function.not_injective_iff.mp bad
  have diff : ∃ w, code x w ≠ code y w := by
    apply Classical.byContradiction
    intro h
    exact ne (inj (funext fun w => Classical.byContradiction fun hw => h ⟨w, hw⟩))
  obtain ⟨w, hw⟩ := diff
  refine ⟨x, y, w, congrFun eq, ?_⟩
  have h : ((code x w).val : ℤ) - (code y w).val ≠ 0 := by
    apply sub_ne_zero.mpr
    exact_mod_cast (show (code x w).val ≠ (code y w).val from fun e => hw (Fin.ext e))
  exact_mod_cast Int.one_le_abs h

/-- Difference of the two augmented determinants, split at the new column. -/
private theorem expand (H : X → Y → ℝ) (r : Fin k → X) (c : Fin k → Y)
    (x y : X) (w : Y) :
    (sample H (Fin.cons x r) (Fin.cons w c)).det -
      (sample H (Fin.cons y r) (Fin.cons w c)).det =
    (H x w - H y w) * (sample H r c).det +
      ∑ i : Fin k, (-1 : ℝ) ^ i.succ.val * (H x (c i) - H y (c i)) *
        (sample H r ((Fin.cons w c) ∘ i.succ.succAbove)).det := by
  have del (z : X) (j : Fin (k+1)) :
      (sample H (Fin.cons z r) (Fin.cons w c)).submatrix Fin.succ j.succAbove =
        sample H r ((Fin.cons w c) ∘ j.succAbove) := by
    ext i l
    simp [sample]
  have cols : (Fin.cons w c) ∘ (0 : Fin (k+1)).succAbove = c := by
    funext i
    simp
  rw [det_succ_row_zero, det_succ_row_zero, ← sum_sub_distrib, Fin.sum_univ_succ]
  simp only [del, cols]
  congr 1
  · simp [sample, sub_mul]
  · apply sum_congr rfl
    intro i _
    simp only [sample, of_apply, Fin.cons_zero, Fin.cons_succ]
    ring

variable [Fintype X]
variable (code : X → Y → Fin D) (inj : Function.Injective code)
variable (H : X → Y → ℝ) (E : ℝ) (nonneg : 0 ≤ E)
variable (err : ∀ x y w,
  |(H x w - H y w) - (((code x w).val : ℝ) - ((code y w).val : ℝ))| ≤ E)

include inj nonneg err in
theorem step {r : Fin k → X} {c : Fin k → Y}
    {r' : Fin (k+1) → X} {c' : Fin (k+1) → Y}
    (prev : Largest H r c) (next : Largest H r' c')
    (big : D ^ k < Fintype.card X) (small : ((k : ℝ)+1)*E ≤ 1/2) :
    |(sample H r c).det| ≤ 4 * |(sample H r' c').det| := by
  obtain ⟨x, y, w, agree, apart⟩ := collision code inj big c
  let M := |(sample H r c).det|
  let N := |(sample H r' c').det|
  let B := fun z => (sample H (Fin.cons z r) (Fin.cons w c)).det
  let extra := fun i : Fin k => (-1 : ℝ) ^ i.succ.val * (H x (c i) - H y (c i)) *
    (sample H r ((Fin.cons w c) ∘ i.succ.succAbove)).det
  have tail : |∑ i, extra i| ≤ k*(E*M) := by
    apply (abs_sum_le_sum_abs _ _).trans
    calc
      _ ≤ ∑ _i : Fin k, E*M := by
        apply sum_le_sum
        intro i _
        have ai := err x y (c i)
        rw [agree i, sub_self, sub_zero] at ai
        dsimp only [extra]
        rw [abs_mul, abs_mul, abs_neg_one_pow, one_mul]
        exact mul_le_mul ai (prev r _) (abs_nonneg _) nonneg
      _ = _ := by simp
  have large : 1-E ≤ |H x w - H y w| := by
    have tri := abs_sub_abs_le_abs_sub
      (((code x w).val : ℝ) - ((code y w).val : ℝ)) (H x w - H y w)
    rw [abs_sub_comm _ (H x w - H y w)] at tri
    linarith only [apart, tri, err x y w]
  have both : |B x - B y| ≤ N + N :=
    (abs_sub _ _).trans (add_le_add (next _ _) (next _ _))
  have eq : (H x w - H y w) * (sample H r c).det =
      B x - B y - ∑ i, extra i := by
    exact (eq_sub_iff_add_eq.mpr (expand H r c x y w).symm)
  have h : (1-E)*M ≤ N + N + k*(E*M) := by
    apply (mul_le_mul_of_nonneg_right large (abs_nonneg _)).trans
    dsimp only [M]
    rw [← abs_mul, eq]
    exact (abs_sub _ _).trans (add_le_add both tail)
  change M ≤ 4*N
  linarith only [h, mul_le_mul_of_nonneg_right small (show 0 ≤ M from abs_nonneg _)]

variable [Fintype Y] [Nonempty X] [Nonempty Y]

include inj nonneg err in
private theorem positive (Dpos : 1 ≤ D) (count : D ^ k < Fintype.card X)
    (scale : ((k : ℝ)+1)*E ≤ 1/2) :
    ∃ (r : Fin k → X) (c : Fin k → Y), Largest H r c ∧ 0 < |(sample H r c).det| := by
  induction k with
  | zero =>
    obtain ⟨r, c, h⟩ := attained H 0
    exact ⟨r, c, h, by simp⟩
  | succ k ih =>
    have count' := lt_of_le_of_lt (Nat.pow_le_pow_right Dpos (Nat.le_succ k)) count
    have scale' : ((k : ℝ)+1)*E ≤ 1/2 := by
      rw [Nat.cast_succ] at scale
      linarith
    obtain ⟨r, c, h, hp⟩ := ih count' scale'
    obtain ⟨u, v, h'⟩ := attained H (k+1)
    refine ⟨u, v, h', ?_⟩
    have hstep := step code inj H E nonneg err h h' count' scale'
    linarith only [hp, hstep]

include inj nonneg err in
/-- More than D^k distinct grid rows give k+1 readings and k+1
coordinates whose perturbed square has a left inverse bounded entrywise
by four. No bounded condition number of the given lift is assumed. -/
theorem extract (Dpos : 1 ≤ D) (count : D ^ k < Fintype.card X)
    (scale : ((k : ℝ)+1)*E ≤ 1/2) :
    ∃ (u : Fin (k+1) → X) (v : Fin (k+1) → Y)
      (Z : Matrix (Fin (k+1)) (Fin (k+1)) ℝ),
        Z * sample H u v = 1 ∧ ∀ i j, |Z i j| ≤ 4 := by
  obtain ⟨r, c, h, hp⟩ := positive code inj H E nonneg err Dpos count scale
  obtain ⟨u, v, h'⟩ := attained H (k+1)
  have hstep := step code inj H E nonneg err h h' count scale
  let A := sample H u v
  have ha : 0 < |A.det| := by
    dsimp only [A]
    linarith only [hp, hstep]
  refine ⟨u, v, A⁻¹, nonsing_inv_mul A (isUnit_iff_ne_zero.mpr (abs_pos.mp ha)), ?_⟩
  intro i j
  rw [Matrix.inv_def, Ring.inverse_eq_inv, Matrix.smul_apply, smul_eq_mul, abs_mul, abs_inv,
      inv_mul_le_iff₀ ha, adjugate_fin_succ_eq_det_submatrix, abs_mul, abs_neg_one_pow,
      one_mul, mul_comm]
  exact (h (u ∘ j.succAbove) (v ∘ i.succAbove)).trans hstep

#print axioms step
#print axioms extract
end ConditionalGrid
