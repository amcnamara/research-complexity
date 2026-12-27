import Mathlib.FieldTheory.Finiteness
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Nat.Log
import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Fintype.Sigma

/-! Codimension needed to avoid every collision. A word is any finite
vector space over the binary field and the positions can be any finite type. -/
namespace DistinctProjection
open Module LinearMap
abbrev K := ZMod 2

def cost : ℕ → ℕ
  | 0 => 0
  | n + 1 => cost n + Nat.clog 2 (n + 1)

variable {W I : Type} [AddCommGroup W] [Module K W]

/-- Forget the i-th word in every translation of the affine space. -/
def forget (V : Submodule K (I → W)) (i : I) : V →ₗ[K] ({j // j ≠ i} → W) where
  toFun u j := u.val j.val
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

abbrev Free (V : Submodule K (I → W)) (i : I) := ker (forget V i)

theorem supported {V : Submodule K (I → W)} {i : I} (u : Free V i)
    {j : I} (h : j ≠ i) : u.val.val j = 0 := by
  exact congrFun (mem_ker.mp u.property) ⟨j, h⟩

/-- At each position allow every change supported on that position.
All labels across all the choices and positions are different. -/
theorem labels_injective (V : Submodule K (I → W)) (x : I → W)
    (safe : ∀ u : V, Function.Injective (x + u.val)) :
    Function.Injective (fun p : Σ i, Free V i => x p.1 + p.2.val.val p.1) := by
  rintro ⟨i,u⟩ ⟨j,v⟩ h
  change x i + u.val.val i = x j + v.val.val j at h
  by_cases hij : i = j
  · subst j
    have huv : u = v := by
      apply Subtype.ext
      apply Subtype.ext
      funext k
      by_cases hk : k = i
      · subst k
        exact add_left_cancel h
      · exact (supported u hk).trans (supported v hk).symm
    subst v
    rfl
  · exfalso
    apply hij
    apply safe (u.val + v.val)
    change x i + (u.val.val i + v.val.val i) = x j + (u.val.val j + v.val.val j)
    rw [supported v hij, supported u (Ne.symm hij), add_zero, zero_add]
    exact h

private theorem round_up {k a b : ℕ} (pos : 0 < k) (h : k * 2 ^ a ≤ 2 ^ b) :
    a + Nat.clog 2 k ≤ b := by
  have ab : a ≤ b := by
    apply (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    exact (Nat.le_mul_of_pos_left _ pos).trans h
  have hk : k ≤ 2 ^ (b - a) := by
    apply Nat.le_of_mul_le_mul_right _ (Nat.pow_pos (by decide : 0 < 2) (n := a))
    rw [← Nat.pow_add, Nat.sub_add_cancel ab]
    exact h
  have hh := (Nat.le_pow_iff_clog_le (by decide : 1 < 2)).mp hk
  omega

variable [Fintype W] [Fintype I]

theorem small_fiber (V : Submodule K (I → W)) (x : I → W)
    (safe : ∀ u : V, Function.Injective (x + u.val)) (pos : 0 < Fintype.card I) :
    ∃ i, finrank K (Free V i) + Nat.clog 2 (Fintype.card I) ≤ finrank K W := by
  classical
  letI : Nonempty I := Fintype.card_pos_iff.mp pos
  letI : ∀ i, Fintype (Free V i) := fun _ => Fintype.ofFinite _
  have sum := Fintype.card_le_of_injective _ (labels_injective V x safe)
  rw [Fintype.card_sigma] at sum
  obtain ⟨i, _, hi⟩ := Finset.exists_min_image Finset.univ
    (fun j => Fintype.card (Free V j)) Finset.univ_nonempty
  have h : Fintype.card I * Fintype.card (Free V i) ≤ Fintype.card W := by
    have aux := (Finset.sum_le_sum hi).trans sum
    simpa only [Finset.sum_const, Finset.card_univ, smul_eq_mul] using aux
  rw [Module.card_eq_pow_finrank (K := K) (V := Free V i),
    Module.card_eq_pow_finrank (K := K) (V := W), ZMod.card] at h
  exact ⟨i, round_up pos h⟩

/-- For every nonempty affine space x + V consisting of injective lists,
its codimension is at least the sum of the rounded-up binary logarithms. -/
theorem codimension (n : ℕ) (hn : Fintype.card I = n)
    (V : Submodule K (I → W)) (x : I → W)
    (safe : ∀ u : V, Function.Injective (x + u.val)) :
    finrank K V + cost n ≤ n * finrank K W := by
  classical
  induction n generalizing I with
  | zero =>
    letI : IsEmpty I := Fintype.card_eq_zero_iff.mp hn
    simp [cost, Module.finrank_zero_of_subsingleton]
  | succ n ih =>
    obtain ⟨i, hi⟩ := small_fiber V x safe (by omega)
    rw [hn] at hi
    have card : Fintype.card {j : I // j ≠ i} = n := by
      rw [Fintype.card_subtype_compl (fun j : I => j = i),
        Fintype.card_subtype_eq, hn]
      rfl
    have sub := ih card (range (forget V i)) (fun j => x j.val) (by
      intro u
      obtain ⟨v, hv⟩ := u.property
      intro j k he
      apply Subtype.ext
      apply safe v
      change x j.val + u.val j = x k.val + u.val k at he
      rw [← hv] at he
      exact he)
    have eq := (forget V i).finrank_range_add_finrank_ker
    change finrank K (range (forget V i)) + finrank K (Free V i) = finrank K V at eq
    rw [cost, Nat.succ_mul]
    omega

end DistinctProjection

#print axioms DistinctProjection.codimension
