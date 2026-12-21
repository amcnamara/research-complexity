import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace AdaptiveMenu

def hankel (K : ℕ) (x : ℕ → ℝ) : Matrix (Fin (K+1)) (Fin (K+1)) ℝ :=
  fun r j => x ((r.val + 2) + (j.val + 2))

/-- The shifted Hankel matrix of any combination of K answers factors through K
coordinates. No distinctness, sign, or nonvanishing assumptions. -/
theorem menuRank (K : ℕ) (a u v : Fin K → ℝ) :
    (hankel K (fun i => ∑ l, a l * u l ^ (2*(K+2)-i) * v l ^ i)).rank ≤ K := by
  let L : Matrix (Fin (K+1)) (Fin K) ℝ :=
    fun r l => a l * u l ^ (K-r.val) * v l ^ (r.val+2)
  let R : Matrix (Fin K) (Fin (K+1)) ℝ :=
    fun l j => u l ^ (K-j.val) * v l ^ (j.val+2)
  have hf : hankel K (fun i => ∑ l, a l * u l ^ (2*(K+2)-i) * v l ^ i) = L * R := by
    ext r j
    unfold hankel
    rw [Matrix.mul_apply]
    apply Finset.sum_congr rfl
    intro l _
    have h : 2*(K+2)-((r.val+2)+(j.val+2)) = (K-r.val)+(K-j.val) := by omega
    dsimp [L, R]
    rw [h, pow_add, pow_add (v l) (r.val+2)]
    ring
  rw [hf]
  exact (Matrix.rank_mul_le_left L R).trans
    (L.rank_le_card_width.trans (Fintype.card_fin K).le)

#print axioms menuRank
end AdaptiveMenu
