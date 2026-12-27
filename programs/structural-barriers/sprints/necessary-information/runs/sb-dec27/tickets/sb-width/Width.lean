import ReadOnce
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Nat.Log
import Mathlib.Tactic.Ring

/-!
Simultaneous occupancy lower bound in the full adaptive bit model.
A single witness table is obtained by counting functions on subcubes.
-/

namespace FullRead
open Finset

variable {n : ℕ} {S : Type}

/-- Diagonal addresses agreeing on U have at least one free bit for
every coordinate outside U. -/
def cube (U : Finset (Fin n)) (a : ↥U → Bool) : Finset (Addr n) :=
  univ.filter (fun y => ∀ k : ↥U, y k = a k)

theorem cube_size (U : Finset (Fin n)) (a : ↥U → Bool) :
    2^(n-U.card) ≤ (cube U a).card := by
  let f (b : ↥(Uᶜ) → Bool) : ↥(cube U a) :=
    ⟨fun j => if h : j ∈ U then a ⟨j,h⟩ else b ⟨j,mem_compl.mpr h⟩, by
      simp only [cube, mem_filter, mem_univ, true_and]
      intro j
      simp [j.property]⟩
  have inj : Function.Injective f := by
    intro b c h
    funext j
    have hj : j.val ∉ U := mem_compl.mp j.property
    have e := congrFun (congrArg Subtype.val h) j.val
    simpa [f,hj] using e
  simpa [Fintype.card_fun, card_compl] using Fintype.card_le_of_injective f inj

/-- A prescribed output on C leaves only its complement to encode. -/
def agrees (g : Table n) (C : Finset (Addr n)) : Finset (Table n) :=
  univ.filter (fun V => ∀ y ∈ C, V y = g y)

theorem agrees_size (g : Table n) (C : Finset (Addr n)) :
    (agrees g C).card ≤ 2^(2^n-C.card) := by
  let f (V : ↥(agrees g C)) : ↥(Cᶜ) → Bool := fun y => V.val y
  have inj : Function.Injective f := by
    intro V U h
    apply Subtype.ext
    funext y
    by_cases hy : y ∈ C
    · exact ((mem_filter.mp V.property).2 y hy).trans
        ((mem_filter.mp U.property).2 y hy).symm
    · exact congrFun h ⟨y,mem_compl.mpr hy⟩
  simpa [Fintype.card_fun, card_compl, Addr] using Fintype.card_le_of_injective f inj

def exceptional (d : ℕ) (U : Finset (Fin n)) (g : Table n) : Finset (Table n) :=
  if U.card ≤ d then univ.biUnion (fun a => agrees g (cube U a)) else ∅

theorem exceptional_size (d : ℕ) (U : Finset (Fin n)) (g : Table n) :
    (exceptional d U g).card ≤ 2^d * 2^(2^n-2^(n-d)) := by
  unfold exceptional
  split
  · rename_i small
    refine le_trans (card_biUnion_le_card_mul _ _ (2^(2^n-2^(n-d))) ?_) ?_
    · intro a _
      refine (agrees_size g (cube U a)).trans (Nat.pow_le_pow_right (by decide) ?_)
      have sub : 2^(n-d) ≤ (cube U a).card :=
        le_trans (Nat.pow_le_pow_right (by decide) (Nat.sub_le_sub_left small n)) (cube_size U a)
      omega
    · apply Nat.mul_le_mul_right
      simp only [card_univ, Fintype.card_fun, Fintype.card_bool, Fintype.card_coe]
      exact Nat.pow_le_pow_right (by decide) small
  · simp

namespace Machine

variable (M : Machine n S)

/-- The first layer attaining depth d on this table works simultaneously
for all diagonal addresses, regardless of earlier choices of variables. -/
theorem first_layer (ok : M.Valid) (V : Table n) {d : ℕ} (hd : d ≤ n) :
    ∃ t ≤ len n, (∃ a, d ≤ (M.positions t (M.atDiag V t a)).card) ∧
      ∀ c, (M.positions t (M.atDiag V t c)).card ≤ d := by
  classical
  let reaches (t : ℕ) := t ≤ len n ∧ ∃ a, d ≤ (M.positions t (M.atDiag V t a)).card
  have last : ∃ t, reaches t := by
    refine ⟨len n, le_rfl, fun _ => false, ?_⟩
    rw [M.positions_run ok _ _ le_rfl, ok.full]
    simpa [touched] using hd
  let t := Nat.find last
  obtain ⟨ht, hit⟩ := Nat.find_spec last
  refine ⟨t, ht, hit, ?_⟩
  intro c
  rw [M.positions_run ok V c ht]
  by_cases zero : t = 0
  · change (touched (M.past (diag c V) t)).card ≤ _
    rw [zero]; simp [past, touched]
  have lt : t-1 < t := by omega
  have low : (M.positions (t-1) (M.atDiag V (t-1) c)).card < d := by
    by_contra! big
    exact Nat.find_min last lt ⟨lt.le.trans ht, c, big⟩
  rw [M.positions_run ok V c (lt.le.trans ht)] at low
  have up := M.growth (diag c V) (t-1)
  rw [Nat.sub_add_cancel (show 1 ≤ t by omega)] at up
  exact up.trans low

def flipAt (a : Addr n) (j : Fin n) : Addr n :=
  fun k => if k = j then !a k else a k

/-- A run with just one address bit flipped (in both copies) must still
touch that position if the original run touched it. -/
theorem flip_touched (ok : M.Valid) (V : Table n) {t : ℕ} (ht : t ≤ len n)
    (a : Addr n) (j : Fin n) (hj : j ∈ M.positions t (M.atDiag V t a)) :
    j ∈ M.positions t (M.atDiag V t (flipAt a j)) := by
  by_contra miss
  have eq : M.atDiag V t a = M.atDiag V t (flipAt a j) := by
    apply M.local_run ok V ht
    intro k hk
    have ne : k ≠ j := by rintro rfl; exact miss hk
    simp [flipAt,ne]
  rw [eq] at hj
  exact miss hj

/-- An address with d touched positions occupies a state and has d
distinct one-bit neighbors occupying different states in the same layer. -/
theorem occupied [Fintype S] (ok : M.Valid) (V : Table n) {t : ℕ} (ht : t ≤ len n)
    (a : Addr n) (separate : ∀ b c, M.atDiag V t b = M.atDiag V t c →
      ∀ j ∈ M.positions t (M.atDiag V t b), b j = c j) :
    (M.positions t (M.atDiag V t a)).card + 1 ≤ Fintype.card S := by
  let U := M.positions t (M.atDiag V t a)
  let f : Option ↥U → S
    | none => M.atDiag V t a
    | some j => M.atDiag V t (flipAt a j)
  have single (j : ↥U) : M.atDiag V t a ≠ M.atDiag V t (flipAt a j) := by
    intro e
    have h := separate a _ e j.val j.property
    simp [flipAt] at h
  have inj : Function.Injective f := by
    rintro (_ | j) (_ | k) h
    · rfl
    · exact (single k h).elim
    · exact (single j h.symm).elim
    · have e : M.atDiag V t (flipAt a j) = M.atDiag V t (flipAt a k) := h
      have same := separate _ _ e j (M.flip_touched ok V ht a j j.property)
      by_cases eq : j.val = k.val
      · rw [Subtype.ext eq]
      simp [flipAt, eq] at same
  simpa [Fintype.card_option, U] using Fintype.card_le_of_injective f inj

theorem layer_bound [Fintype S] (ok : M.Valid) {d : ℕ} (hd : d ≤ n)
    (small : Fintype.card S ≤ d) (V : Table n) :
    ∃ b : Fin (len n+1) × S,
      V ∈ exceptional d (M.positions b.1 b.2) (M.prediction b.1 b.2) := by
  obtain ⟨t,ht,⟨a,hit⟩,low⟩ := M.first_layer ok V hd
  by_contra no
  have separate : ∀ b c, M.atDiag V t b = M.atDiag V t c →
      ∀ j ∈ M.positions t (M.atDiag V t b), b j = c j := by
    intro b c eq j hj
    by_contra diff
    apply no
    let s := M.atDiag V t b
    refine ⟨(⟨t, by omega⟩,s), ?_⟩
    change V ∈ exceptional d (M.positions t (M.atDiag V t b)) _
    rw [exceptional, if_pos (low b)]
    refine mem_biUnion.mpr ⟨fun k => b k.val, mem_univ _, ?_⟩
    apply mem_filter.mpr
    refine ⟨mem_univ _, ?_⟩
    intro y hy
    apply M.predict_of_merge ok V ht (a := b) (c := c) rfl eq.symm ⟨j,hj,diff⟩ y
    intro k hk
    exact ((mem_filter.mp hy).2 ⟨k,hk⟩).symm
  exact (Nat.not_succ_le_self _)
    ((M.occupied ok V ht a separate).trans (small.trans hit))

/-- Either the width exceeds d, or the shallow nodes together can cover
the full space of tables by agreements on subcubes. -/
theorem alternative [Fintype S] (ok : M.Valid) {d : ℕ} (hd : d ≤ n) :
    d+1 ≤ Fintype.card S ∨
      2^(2^(n-d)) ≤ (len n+1) * Fintype.card S * 2^d := by
  by_cases wide : d+1 ≤ Fintype.card S
  · exact .inl wide
  right
  let E (b : Fin (len n+1) × S) :=
    exceptional d (M.positions b.1 b.2) (M.prediction b.1 b.2)
  have cover : (univ : Finset (Table n)) ⊆ univ.biUnion E := by
    intro V _
    obtain ⟨b,h⟩ := M.layer_bound ok hd (by omega) V
    exact mem_biUnion.mpr ⟨b, mem_univ _, h⟩
  have h := (card_le_card cover).trans
    (card_biUnion_le_card_mul _ E _ (fun b _ => exceptional_size d _ _))
  rw [card_univ, card_univ, Fintype.card_prod, Fintype.card_fin] at h
  have size : Fintype.card (Table n) = 2^(2^n) := by
    simp [Table, Addr, Fintype.card_fun]
  rw [size, ← Nat.mul_assoc] at h
  apply Nat.le_of_mul_le_mul_right _ (Nat.pow_pos (n := 2^n-2^(n-d)) (by decide : 0 < 2))
  rw [← Nat.pow_add, Nat.add_sub_of_le (Nat.pow_le_pow_right (by decide : 0 < 2)
    (Nat.sub_le n d))]
  exact h

private theorem overhead (k : ℕ) (hk : 3 ≤ k) : 2*k+1 ≤ 2^k := by
  induction k, hk using Nat.le_induction with
  | base => decide
  | succ k _ ih => rw [pow_succ]; omega

/-- Every valid full read-once machine needs at least n minus the
ceiling of log base two of n states, including all current control. -/
theorem linear_width [Fintype S] (ok : M.Valid) :
    n - Nat.clog 2 n ≤ Fintype.card S := by
  have start : 0 < Fintype.card S := Fintype.card_pos_iff.mpr ⟨M.initial⟩
  by_contra! narrow
  have logpos := Nat.clog_pos (by decide : 1 < 2) (show 2 ≤ n by omega)
  let d := n - Nat.clog 2 n - 1
  have hd : d ≤ n := by omega
  rcases M.alternative ok hd with wide | cost
  · omega
  have nd : n-d = Nat.clog 2 n + 1 := by omega
  have big : 2*n ≤ 2^(n-d) := by
    rw [nd, pow_succ, Nat.mul_comm 2 n]
    exact Nat.mul_le_mul_right 2 (Nat.le_pow_clog (by decide : 1 < 2) n)
  have limit : len n+1 ≤ 2*2^n := by
    unfold len
    have h := overhead n (by omega)
    omega
  have factor : 2 * Fintype.card S < 2^(n-d) := by omega
  have prod : 0 < 2^n * 2^d := Nat.mul_pos (Nat.pow_pos (by decide)) (Nat.pow_pos (by decide))
  apply (Nat.not_lt_of_ge cost)
  calc
    _ ≤ 2*2^n*Fintype.card S*2^d := Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ limit)
    _ = 2*Fintype.card S * (2^n * 2^d) := by ring
    _ < 2^(n-d)*(2^n*2^d) := Nat.mul_lt_mul_of_pos_right factor prod
    _ = 2^(2*n) := by rw [← Nat.pow_add, ← Nat.pow_add, show n-d+(n+d) = 2*n by omega]
    _ ≤ _ := Nat.pow_le_pow_right (by decide) big

#print axioms alternative
#print axioms linear_width
end Machine
end FullRead
