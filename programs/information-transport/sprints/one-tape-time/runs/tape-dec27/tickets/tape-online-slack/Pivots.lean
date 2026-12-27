import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Block

/-! Keep at most one next-bit class in each low-digit residue.
    Take column i - 2^j for each retained row i. -/
namespace TapeSlack

theorem no_larger_lag {j i l k : ℕ} (hlt : l < i)
    (keep : i ≡ l [MOD 2^j] → i ≡ l [MOD 2^(j+1)])
    (lag : i + 2^j = l + 2^k) : False := by
  have hj : j < k := by
    by_contra! h
    have := Nat.pow_le_pow_right (by decide : 0 < 2) h
    omega
  have hmod : 2^k ≡ 0 [MOD 2^(j+1)] :=
    Nat.modEq_zero_iff_dvd.mpr (pow_dvd_pow _ hj)
  have halign : i + 2^j ≡ l + 0 [MOD 2^(j+1)] := by
    rw [lag]
    exact hmod.add_left _
  have small := halign.of_dvd (pow_dvd_pow 2 (Nat.le_succ j))
  have same : i ≡ l [MOD 2^j] := Nat.ModEq.add_right_cancel
    (Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)) small
  have bad := Nat.modEq_zero_iff_dvd.mp ((keep same).add_left_cancel halign)
  exact (Nat.not_le_of_gt (Nat.pow_lt_pow_right (by decide : 1 < 2) (Nat.lt_succ_self j)))
    (Nat.le_of_dvd (by positivity) bad)

/-- Unit diagonal and support on the actual taps suffice over every field.
    Rows are in increasing index order. The ambient projection may have
    additional rows and columns, which do not enter this square minor. -/
theorem pivot_rank {ι K : Type} [Fintype ι] [LinearOrder ι] [Field K]
    (j : ℕ) (row : ι → ℕ) (mono : StrictMono row)
    (keep : ∀ a b, row a ≡ row b [MOD 2^j] → row a ≡ row b [MOD 2^(j+1)])
    (A : Matrix ι ι K) (unit : ∀ a, A a a = 1)
    (tap : ∀ a b, A a b ≠ 0 → ∃ k : ℕ, row a + 2^j = row b + 2^k) :
    A.rank = Fintype.card ι := by
  have tri : A.BlockTriangular id := by
    intro a b hab
    by_contra h
    obtain ⟨k, eq⟩ := tap a b h
    exact no_larger_lag (mono hab) (keep a b) eq
  apply Matrix.rank_of_isUnit
  rw [Matrix.isUnit_iff_isUnit_det, Matrix.det_of_upperTriangular tri]
  simp [unit]

#print axioms no_larger_lag
#print axioms pivot_rank
end TapeSlack
