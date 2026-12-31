import Mathlib.Tactic.ByContra
import Mathlib.Algebra.Algebra.Defs
import SlqCollision
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset

/- Count all slot assignments, including repeated labels. The criterion
   forces expansion on every small set of requests in a single policy. -/
namespace SlqSpread
open Finset SlqCollision SlqPatch
noncomputable section
open scoped Classical

theorem arithmetic {H N s w L b : ℕ} (lp : 0 < L) (bp : 0 < b) (bh : b ≤ H)
    (hn : H ≤ N) (ws : w ≤ s)
    (slack : H * N * 2^s * (H*s)^w < L^w) :
    H * (N^b * (2^(b*s) * (L^(N*s-b*w) * (b*s)^(b*w)))) < L^(N*s) := by
  have p : 0 < H := bp.trans_le bh
  have le : b*w ≤ N*s := Nat.mul_le_mul (bh.trans hn) ws
  have h₁ : H ≤ H^b := by
    simpa using Nat.pow_le_pow_right p (show 1 ≤ b from bp)
  have h₂ : (b*s)^(b*w) ≤ (H*s)^(b*w) := Nat.pow_le_pow_left (Nat.mul_le_mul_right _ bh) _
  calc
    _ ≤ H^b * (N^b * (2^(b*s) * (L^(N*s-b*w) * (H*s)^(b*w)))) :=
      Nat.mul_le_mul h₁ (Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ h₂)))
    _ = (H * N * 2^s * (H*s)^w)^b * L^(N*s-b*w) := by
      rw [Nat.mul_comm b s,Nat.mul_comm b w, pow_mul 2, pow_mul (H*s)]
      simp only [mul_pow]
      ring
    _ < (L^w)^b * L^(N*s-b*w) := Nat.mul_lt_mul_of_pos_right
      (Nat.pow_lt_pow_left slack bp.ne') (Nat.pow_pos lp)
    _ = _ := by rw [← pow_mul,← pow_add,Nat.mul_comm w b,Nat.add_sub_of_le le]

variable {Q C : Type} [Fintype Q] [DecidableEq Q] [Fintype C] [DecidableEq C]

def block (C : Type) [Fintype C] [DecidableEq C] (s w : ℕ) (B : Finset Q) :=
  few C (B ×ˢ (univ : Finset (Fin s))) (B.card*w)

def fails (Q C : Type) [Fintype Q] [DecidableEq Q] [Fintype C] [DecidableEq C]
    (s w b : ℕ) := (univ.powersetCard b).biUnion (block (Q := Q) C s w)

theorem batch [Nonempty C] {H s w b : ℕ} (bp : 0 < b) (bh : b ≤ H)
    (hn : H ≤ Fintype.card Q) (ws : w ≤ s)
    (slack : H * Fintype.card Q * 2^s * (H*s)^w < Fintype.card C ^ w) :
    H * (fails Q C s w b).card < (Fintype.card C)^(Fintype.card Q*s) := by
  have le (B : Finset Q) (hb : B ∈ univ.powersetCard b) :
      (block C s w B).card ≤ 2^(b*s) *
        (Fintype.card C^(Fintype.card Q*s-b*w) * (b*s)^(b*w)) := by
    have e := (mem_powersetCard.mp hb).2
    simpa only [block,card_product, card_univ,Fintype.card_prod,Fintype.card_fin,e]
      using compress (C := C) (B ×ˢ (univ : Finset (Fin s))) (B.card*w)
  have h := card_biUnion_le_card_mul _ _ _ le
  rw [card_powersetCard,card_univ] at h
  exact lt_of_le_of_lt (Nat.mul_le_mul_left H (h.trans
    (Nat.mul_le_mul_right _ (Nat.choose_le_pow _ _))))
    (arithmetic Fintype.card_pos bp bh hn ws slack)

def listOf {s : ℕ} (f : (Q × Fin s) → C) (a : Q) : Finset C :=
  univ.image (fun j => f (a,j))

omit [Fintype Q] [Fintype C] [DecidableEq Q] in
theorem area {s : ℕ} (f : (Q × Fin s) → C) (B : Finset Q) :
    B.biUnion (listOf f) = (B ×ˢ (univ : Finset (Fin s))).image f := by
  ext i
  simp only [listOf,mem_biUnion,mem_image,mem_product,mem_univ,true_and,and_true]
  constructor
  · rintro ⟨a,ha,j,hj⟩
    exact ⟨(a,j),ha,hj⟩
  · rintro ⟨⟨a,j⟩,ha,hi⟩
    exact ⟨a,ha,j,hi⟩

theorem obtainLists [Nonempty C] {H s w u l : ℕ} (hp : 0 < H)
    (hn : H ≤ Fintype.card Q) (eq : s = u+l+w)
    (slack : H * Fintype.card Q * 2^s * (H*s)^w < Fintype.card C ^ w) :
    ∃ S : Q → Finset C, (∀ a, (S a).card ≤ s) ∧ Spread S u l H := by
  let bad := (range H).biUnion (fun i => fails Q C s w (i+1))
  let total := Fintype.card C^(Fintype.card Q*s)
  have enough : bad.card < total := by
    have e := sum_lt_sum_of_nonempty (show (range H).Nonempty from ⟨0,mem_range.mpr hp⟩)
      (f := fun i => H * (fails Q C s w (i+1)).card)
      (g := fun _ => total) (fun i hi =>
        batch (Nat.succ_pos _) (mem_range.mp hi) hn (show w ≤ s by omega) slack)
    rw [← mul_sum,sum_const,smul_eq_mul,card_range] at e
    apply Nat.lt_of_mul_lt_mul_left
    exact lt_of_le_of_lt (Nat.mul_le_mul_left H (card_biUnion_le (s := range H)
      (t := fun i => fails Q C s w (i+1)))) e
  have avail : ∃ f : Q × Fin s → C, f ∉ bad := by
    by_contra wrong
    have covers (f : Q × Fin s → C) : f ∈ bad := by
      by_contra hn
      exact wrong ⟨f,hn⟩
    have le := card_le_card (show univ ⊆ bad from fun f _ => covers f)
    rw [card_univ,Fintype.card_fun,Fintype.card_prod,Fintype.card_fin] at le
    exact (Nat.not_le_of_gt enough) le
  obtain ⟨f,hf⟩ := avail
  refine ⟨listOf f, fun a => ?_, ?_⟩
  · unfold listOf
    simpa using card_image_le (s := univ) (f := fun j : Fin s => f (a,j))
  intro B hb
  by_contra hyp
  have h := Nat.lt_of_not_ge hyp
  have pos : 0 < B.card := by
    by_contra hn'
    rw [show B.card = 0 by omega, Nat.mul_zero] at h
    omega
  apply hf
  refine mem_biUnion.mpr ⟨B.card-1,mem_range.mpr (by omega),?_⟩
  rw [Nat.sub_add_cancel pos]
  refine mem_biUnion.mpr ⟨B,mem_powersetCard.mpr ⟨subset_univ B,rfl⟩,?_⟩
  rw [block,few,mem_filter,card_product,card_univ,Fintype.card_fin,← area]
  refine ⟨mem_univ _,?_⟩
  rw [show B.card*s = (u+l)*B.card+B.card*w by rw [eq]; ring]
  exact Nat.add_le_add_right h.le _

#print axioms arithmetic
#print axioms batch
#print axioms area
#print axioms obtainLists
end
end SlqSpread
