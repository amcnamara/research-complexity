import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

open Module
namespace SwitchSplit

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [FiniteDimensional K V] [AddCommGroup W] [Module K W]

-- Map to the disabled positions. The small-kernel premise is local
-- to the parent. Disjoint outputs on the children give a rank split.
theorem split_rank (A B : Submodule K V) (f : V →ₗ[K] W) (d : ℕ)
    (ha : ∃ x ∈ A, f x ≠ 0) (hb : ∃ y ∈ B, f y ≠ 0)
    (apart : ∀ x ∈ A, ∀ y ∈ B, f x = f y → f x = 0)
    (small : finrank K ↥((A ⊔ B) ⊓ LinearMap.ker f) ≤ d) :
    finrank K A < finrank K ↥(A ⊔ B) ∧
    finrank K B < finrank K ↥(A ⊔ B) ∧
    finrank K A + finrank K B ≤ finrank K ↥(A ⊔ B) + d := by
  have left : A < A ⊔ B := by
    refine lt_of_le_of_ne le_sup_left ?_
    intro h
    obtain ⟨y, hy, ne⟩ := hb
    exact ne (apart y ((le_sup_right.trans h.ge) hy) y hy rfl)
  have right : B < A ⊔ B := by
    refine lt_of_le_of_ne le_sup_right ?_
    intro h
    obtain ⟨x, hx, ne⟩ := ha
    exact ne (apart x hx x ((le_sup_left.trans h.ge) hx) rfl)
  have incl : A ⊓ B ≤ (A ⊔ B) ⊓ LinearMap.ker f := by
    refine le_inf (inf_le_left.trans le_sup_left) ?_
    intro x hx
    exact LinearMap.mem_ker.mpr (apart x hx.1 x hx.2 rfl)
  have bound := (Submodule.finrank_mono incl).trans small
  exact ⟨Submodule.finrank_lt_finrank_of_lt left,
    Submodule.finrank_lt_finrank_of_lt right, by
      rw [← Submodule.finrank_sup_add_finrank_inf_eq A B]
      exact Nat.add_le_add_left bound _⟩

inductive Tree (d : ℕ) : ℕ → ℕ → Prop where
  | leaf (r : ℕ) : 0 < r → Tree d r 1
  | branch {a b r i j : ℕ} : Tree d a i → Tree d b j →
      a < r → b < r → a+b ≤ r+d → Tree d r (i+j)

theorem coarse {d r n : ℕ} (tree : Tree d r n) :
    0 < r ∧ n ≤ 2 ^ (r-1) := by
  induction tree with
  | leaf r pos => exact ⟨pos, Nat.one_le_pow _ _ (by decide)⟩
  | @branch a b r i j _ _ la lb _ ia ib =>
    have ar : i ≤ 2 ^ (r-2) :=
      ia.2.trans (Nat.pow_le_pow_right (by decide) (by omega))
    have br : j ≤ 2 ^ (r-2) :=
      ib.2.trans (Nat.pow_le_pow_right (by decide) (by omega))
    refine ⟨by omega, ?_⟩
    rw [show r-1 = r-2+1 by omega, pow_succ]
    omega

theorem leaves {d r n : ℕ} (tree : Tree d r n) :
    n ≤ 2^d * max 1 (r-d) := by
  induction tree with
  | leaf r _ => exact Nat.mul_pos (by positivity) (by omega)
  | @branch a b r i j ta tb la lb add ia ib =>
    by_cases h : r ≤ d+1
    · have small := (coarse (Tree.branch ta tb la lb add)).2
      have dp : r-1 ≤ d := by omega
      rw [max_eq_left (show r-d ≤ 1 by omega), mul_one]
      exact small.trans (Nat.pow_le_pow_right (by decide) dp)
    · have step : max 1 (a-d) + max 1 (b-d) ≤ max 1 (r-d) := by omega
      exact (Nat.add_le_add ia ib).trans (by
        rw [← Nat.mul_add]
        exact Nat.mul_le_mul_left _ step)

#print axioms split_rank
#print axioms leaves

end SwitchSplit
