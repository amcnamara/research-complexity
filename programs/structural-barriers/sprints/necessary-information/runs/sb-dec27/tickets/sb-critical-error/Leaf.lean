import Widths
import Coverage

/-! The refined child is contained in its ordinary first-zero class.
Use the parent counting lemma at each conditional pool of table indices. -/
namespace Critical
open Finset

theorem default_bound (q : ℕ) (qp : 1 ≤ q) :
    (2^q-1)^(q*2^q)*2^q ≤ (2^q)^(q*2^q) := by
  rcases eq_or_lt_of_le qp with eq|gt
  · subst q; decide
  have lo : Rare.trials q ≤ q*2^q := by
    have pow : 2^q = 4*2^(q-2) := by
      rw [show 4 = 2^2 by decide,← pow_add,show 2+(q-2)=q by omega]
    unfold Rare.trials
    rw [pow]
    linarith [Nat.zero_le (q*2^(q-2))]
  obtain ⟨a,ha⟩ := Nat.exists_eq_add_of_le lo
  rw [ha,pow_add,pow_add,Nat.mul_right_comm]
  exact Nat.mul_le_mul (Rare.all_fail q gt) (Nat.pow_le_pow_left (Nat.sub_le _ _) _)

variable {I : Type} [DecidableEq I]

/-- A split includes a bijective encoding of the parent pool by currently
unused chunks and the free choices, and the chosen first-zero class. -/
def split (q : ℕ) (parent child : Finset I) :=
  ∃ m : ℕ, ∃ e : ↥parent ≃ (Fin (q*2^q) → Fin (2^q)) × Fin m, ∃ b : ℕ,
    ∀ i ∈ child, ∃ h : i ∈ parent, Rare.first 0 (e ⟨i,h⟩).1 = b

theorem shrink {q : ℕ} (qp : 1 ≤ q) {a b : Finset I} (h : split q a b) :
    b.card * 2^q ≤ a.card := by
  classical
  obtain ⟨m,e,j,maps⟩ := h
  let V := univ.filter fun i : ↥a => Rare.first 0 (e i).1 = j
  have sub : b ⊆ V.image Subtype.val := by
    intro i hi
    obtain ⟨mem,hit⟩ := maps i hi
    exact mem_image.mpr ⟨⟨i,mem⟩,mem_filter.mpr ⟨mem_univ _,hit⟩,rfl⟩
  have cap := Rare.bucket e 0 j (by rw [Fintype.card_fin]; exact default_bound q qp)
  rw [Fintype.card_fin,Fintype.card_coe] at cap
  exact (Nat.mul_le_mul_right _ ((card_le_card sub).trans card_image_le)).trans cap

theorem hierarchy (q p : ℕ) (qp : 1 ≤ q) (pool : ℕ → Finset I)
    (branch : ∀ j < p, split q (pool j) (pool (j+1))) :
    (pool p).card * 2^(p*q) ≤ (pool 0).card := by
  induction p with
  | zero => simp
  | succ j ih =>
    rw [Nat.succ_mul,pow_add,Nat.mul_comm (2^(j*q)),← mul_assoc]
    exact (Nat.mul_le_mul_right _ (shrink qp (branch j (by omega)))).trans
      (ih (fun i hi => branch i (by omega)))

variable [Fintype I]

/-- The abstract ordered scan lists precisely cells before the selected
leaf, one representative, and cells after it. -/
theorem legal {t r q p g n : ℕ} (P : Params t r q p g) (nt : t ≤ n)
    (count : Fintype.card I = 2^n)
    (order : List I) (nd : order.Nodup) (all : ∀ i, i ∈ order)
    (rank : I → ℕ) (i j : I) (valid : rank i = rank j → j = i)
    (pool : ℕ → Finset I) (branch : ∀ l < p, split q (pool l) (pool (l+1)))
    (leaf : pool p = univ.filter fun a => rank a = rank j) :
    (Rare.scan order rank j).Nodup ∧ i ∈ Rare.scan order rank j ∧
      2^n - (2^(n-t) - 1) ≤ (Rare.scan order rank j).length := by
  obtain ⟨no,mem,len⟩ := Rare.once order rank i j nd all valid
  have cap := (hierarchy q p P.levels.1 pool branch).trans (card_le_univ _)
  rw [count] at cap len
  have lim : (pool p).card ≤ 2^(n-t) := by
    apply Nat.le_of_mul_le_mul_right (c := 2^t) _ (Nat.two_pow_pos _)
    rw [Nat.pow_sub_mul_pow _ nt]
    exact (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) P.levels.2.2.2.1)).trans cap
  rw [← leaf] at len
  exact ⟨no,mem,by have := Nat.two_pow_pos (n-t); omega⟩

#print axioms legal
end Critical
