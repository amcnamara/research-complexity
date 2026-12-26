import Tuples

/-! Union over ordered tuples of preimages of bases. Every possible
valid tag, including all affine dependencies, is retained. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {t k j D : ℕ} {E : Type} [AddCommGroup E] [Module K E] [Finite E]
variable {P : Cuts t E} {S : Submodule K E}

theorem projected_count (sep : Separate P) (ok : Rule t E)
    (miss : ∀ v i, ∃ c, ¬ ok v i c) (size : finrank K S ≤ k) (le : k ≤ D)
    (p : Maps S j) (r : Rows t D) :
    rare (candidates P S ok) p (data P (kept p) r.1) ((2^k*(3/4:ℝ)^(t-3*D))^j) := by
  intro a
  let G := clearRows P S r.1
  let A := fiber (data P (kept p) r.1) a
  let T := univ.filter (directions p)
  have cover (x : Input t E) :
      (if Full j (p '' candidates P S ok x) then (1:ℝ) else 0) ≤
        ∑ z ∈ T, bit (hits P ok z G x) := by
    split
    next h =>
      obtain ⟨z,hz,basis⟩ := select_basis p _ h
      have mem : z ∈ T := mem_filter.mpr ⟨mem_univ _,basis⟩
      have good : hits P ok z G x := fun i _ => hz i.2 i.1
      rw [← show bit (hits P ok z G x) = 1 by simp [bit,good]]
      exact single_le_sum (f := fun z => bit (hits P ok z G x)) (fun _ _ => bit_nonneg _) mem
    exact sum_nonneg fun _ _ => bit_nonneg _
  have h := sum_le_sum (s := A) (fun x _ => cover x)
  rw [sum_comm (s := A) (t := T)] at h
  have total := sum_le_card_nsmul T (fun z => ∑ x ∈ A, bit (hits P ok z G x))
    ((3/4)^((G.card)*j)*A.card)
    (fun z hz => tuple_bound P r.1 ok miss (mem_filter.mp hz).2 a)
  rw [nsmul_eq_mul] at total
  have enough : t-3*D ≤ G.card := by
    unfold G clearRows
    rw [card_compl,Fintype.card_fin]
    have := (card_union_le r.1 (lost P S)).trans (Nat.add_le_add r.2 (lost_le sep S))
    omega
  have n : (T.card : ℝ) ≤ ((2:ℝ)^k)^j := by
    have bound : T.card ≤ ((2:ℕ)^k)^j := by
      apply (card_filter_le _ _).trans
      rw [card_univ,Fintype.card_fun,Fintype.card_fin,Module.card_eq_pow_finrank (K := K)]
      rw [show Fintype.card K = 2 by simp [K,ZMod.card]]
      exact Nat.pow_le_pow_left (Nat.pow_le_pow_right (by decide) size) _
    exact_mod_cast bound
  refine (h.trans total).trans ?_
  change _ ≤ (A.card:ℝ) * _
  rw [mul_pow,← pow_mul (3/4:ℝ),mul_comm (A.card:ℝ),← mul_assoc]
  exact mul_le_mul_of_nonneg_right (mul_le_mul n
    (pow_le_pow_of_le_one (by norm_num) (by norm_num) (Nat.mul_le_mul_right _ enough))
    (by positivity) (by positivity)) (by positivity)

#print axioms Mobile.projected_count
end
end Mobile
