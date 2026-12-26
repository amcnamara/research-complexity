import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.NoncommRing

/-! Rank cost of sliding generators past a word in a rectangular norm formula. -/
open Matrix

namespace NormDefect
variable {ι κ : Type} [Fintype ι] [Fintype κ] [DecidableEq ι] [DecidableEq κ]

omit [DecidableEq ι] in
theorem subadd (A B : Matrix ι ι ℝ) :
    (A + B).rank ≤ A.rank + B.rank := by
  rw [Matrix.rank, Matrix.rank, Matrix.rank, mulVecLin_add]
  rw [← Submodule.finrank_sup_add_finrank_inf_eq]
  apply le_trans _ (Nat.le_add_right _ _)
  apply Submodule.finrank_mono
  rintro _ ⟨v, rfl⟩
  exact Submodule.mem_sup.mpr
    ⟨_, LinearMap.mem_range_self _ _, _, LinearMap.mem_range_self _ _, rfl⟩

/-- Compression to an isometric copy costs at most twice the codimension. -/
theorem compression {P : Matrix ι κ ℝ} (hp : Pᵀ * P = 1)
    {R : Matrix ι ι ℝ} {k : ℕ} (hz : (Pᵀ * R * P).rank ≤ k) :
    R.rank ≤ 2 * (Fintype.card ι - Fintype.card κ) + k := by
  let Q := P * Pᵀ
  have hp' : Fintype.card κ ≤ P.rank := by
    simpa only [hp, rank_one] using rank_mul_le_right Pᵀ P
  have hq : (1 - Q).rank ≤ Fintype.card ι - Fintype.card κ := by
    have h : (1 - Q) * P = 0 := by
      simp only [Q, Matrix.sub_mul, Matrix.one_mul, Matrix.mul_assoc, hp, Matrix.mul_one,
        sub_self]
    have := rank_add_rank_le_card_of_mul_eq_zero h
    omega
  have hzr : (Q * R * Q).rank ≤ k := by
    have e : Q * R * Q = P * (Pᵀ * R * P) * Pᵀ := by simp only [Q, Matrix.mul_assoc]
    rw [e]
    exact (rank_mul_le_left _ _).trans ((rank_mul_le_right _ _).trans hz)
  have e : R = (1-Q)*R + (Q*R)*(1-Q) + Q*R*Q := by
    rw [Matrix.sub_mul, Matrix.one_mul, Matrix.mul_sub, Matrix.mul_one, sub_add_sub_cancel,
        sub_add_cancel]
  calc
    _ = ((1-Q)*R + (Q*R)*(1-Q) + Q*R*Q).rank := congrArg Matrix.rank e
    _ ≤ _ := subadd _ _
    _ ≤ ((1-Q).rank + (1-Q).rank) + k :=
      Nat.add_le_add ((subadd _ _).trans
        (Nat.add_le_add (rank_mul_le_left _ _) (rank_mul_le_right _ _))) hzr
    _ ≤ _ := by omega

theorem anticommutator {P : Matrix ι κ ℝ} (hp : Pᵀ * P = 1)
    {A B : Matrix ι ι ℝ} {k : ℕ}
    (ha : (Pᵀ * (A + Aᵀ) * P).rank ≤ k) (hb : (Pᵀ * (B + Bᵀ) * P).rank ≤ k)
    (hab : (Pᵀ * (Aᵀ * B + Bᵀ * A) * P).rank ≤ k) :
    (A * B + B * A).rank ≤ 6 * (Fintype.card ι - Fintype.card κ) + 3*k := by
  let R := Aᵀ * B + Bᵀ * A
  have hr := compression hp hab
  have hr' : (-R).rank ≤ R.rank := by
    simpa only [Matrix.neg_mul, Matrix.one_mul] using
      rank_mul_le_right (-(1 : Matrix ι ι ℝ)) R
  have e : A * B + B * A = (A + Aᵀ) * B + (B + Bᵀ) * A + -R := by
    dsimp [R]
    noncomm_ring
  rw [e]
  refine (subadd _ _).trans (Nat.add_le_add ((subadd _ _).trans
    (Nat.add_le_add ((rank_mul_le_left _ _).trans (compression hp ha))
      ((rank_mul_le_left _ _).trans (compression hp hb)))) (hr'.trans hr) |>.trans ?_)
  omega

private theorem rank_scale (A : Matrix ι ι ℝ) (s : ℝ) :
    (s • A).rank ≤ A.rank := by
  simpa only [Matrix.smul_mul, Matrix.one_mul] using
    rank_mul_le_right (s • (1 : Matrix ι ι ℝ)) A

/-- The signs are +1 for a repeated letter, -1 for a different one. -/
theorem slide (A : Matrix ι ι ℝ) (letter : ℕ → Matrix ι ι ℝ) (sign : ℕ → ℝ)
    (k : ℕ) (h : ∀ i, (A * letter i - sign i • (letter i * A)).rank ≤ k)
    (w : List ℕ) :
    (A * (w.map letter).prod - (w.map sign).prod • ((w.map letter).prod * A)).rank ≤
      w.length * k := by
  induction w with
  | nil => simp
  | cons i w ih =>
    simp only [List.length_cons, List.map_cons, List.prod_cons]
    let W := (w.map letter).prod
    let s := (w.map sign).prod
    have e : A * (letter i * W) - (sign i * s) • (letter i * W * A) =
        (A * letter i - sign i • (letter i * A)) * W +
          sign i • (letter i * (A * W - s • (W * A))) := by
      rw [Matrix.sub_mul, Matrix.smul_mul, Matrix.mul_sub, Matrix.mul_smul, smul_sub,
        smul_smul, Matrix.mul_assoc, Matrix.mul_assoc, Matrix.mul_assoc, sub_add_sub_cancel]
    rw [e, Nat.add_mul, one_mul, Nat.add_comm]
    exact (subadd _ _).trans (Nat.add_le_add ((rank_mul_le_left _ _).trans (h i))
      ((rank_scale _ _).trans ((rank_mul_le_right _ _).trans ih)))

end NormDefect

#print axioms NormDefect.anticommutator
#print axioms NormDefect.slide
