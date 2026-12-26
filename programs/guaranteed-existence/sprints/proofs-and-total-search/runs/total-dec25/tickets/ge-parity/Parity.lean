import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Group.Equiv.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! An integer obstruction to representing unit flux by residual and row observations.
The diagonal of each padded input matrix is ignored. -/
namespace Residual
open Finset
abbrev Q := ZMod 2 × ZMod 2
abbrev W := Fin 3 → Bool
abbrev Tag (t : ℕ) := Fin t → W
abbrev Input (t : ℕ) := (Fin t → Q) × (Fin t → Fin t → Fin 3 → Q)
variable {t : ℕ}

def readAt (x : Input t) (z : Tag t) (i : Fin t) : Q :=
  x.1 i + ∑ j, ∑ k, if i ≠ j ∧ z j k then x.2 i j k else 0

def h (a : W) (r : Q) : ℤ :=
  if a = (fun _ => false) then 1 - (if r = 0 then 4 else 0)
  else (if r = 0 then 1 else 0) - (if r = (0,1) then 1 else 0)

theorem centered (a : W) : ∑ r : Q, h a r = 0 := by
  by_cases e : a = (fun _ => false) <;>
    simp [h, e, sum_sub_distrib, Q, Fintype.card_prod, ZMod.card]

def Valid (x : Input t) (z : Tag t) : Prop :=
  ∀ i, (z i ≠ (fun _ => false)) ↔ readAt x z i = 0

def test (z : Tag t) (x : Input t) : ℤ := ∏ i, h (z i) (readAt x z i)

theorem valid_test {z : Tag t} {x : Input t} (hv : Valid x z) : test z x = 1 := by
  apply prod_eq_one
  intro i _
  specialize hv i
  by_cases a : z i = (fun _ => false)
  · have b : readAt x z i ≠ 0 := fun he => (hv.mpr he) a
    simp [h, a, b]
  · have hz : (0 : Q) ≠ (0,1) := by decide
    simp [h, a, hv.mp a, hz]

theorem read_add (x y : Input t) (z : Tag t) (i : Fin t) :
    readAt (x+y) z i = readAt x z i + readAt y z i := by
  have hite (P : Prop) [Decidable P] (a b : Q) :
      (if P then a+b else 0) = (if P then a else 0) + (if P then b else 0) := by
    split <;> simp
  simp only [readAt, Prod.fst_add, Prod.snd_add, Pi.add_apply, hite, sum_add_distrib]
  exact add_add_add_comm _ _ _ _


/-- A translation of the inputs that only shifts one site's tested residual.
The multiplier is unchanged by the translation. -/
theorem vanish (z : Tag t) (f : Input t → ℤ) (i : Fin t) (shift : Q → Input t)
    (fixed : ∀ x d, f (x + shift d) = f x)
    (hits : ∀ d l, readAt (shift d) z l = if l = i then d else 0) :
    ∑ x, test z x * f x = 0 := by
  let g (x : Input t) := test z x * f x
  have fiber (x : Input t) : ∑ d, g (x + shift d) = 0 := by
    let rest := ∏ l ∈ univ.erase i, h (z l) (readAt x z l)
    have eq (d : Q) :
        g (x + shift d) = h (z i) (readAt x z i + d) * rest * f x := by
      unfold g test
      rw [fixed, ← mul_prod_erase _ _ (mem_univ i), read_add, hits, if_pos rfl]
      congr 2
      apply prod_congr rfl
      intro l hl
      rw [read_add, hits, if_neg (mem_erase.mp hl).1, add_zero]
    simp_rw [eq]
    have hz : ∑ d, h (z i) (readAt x z i + d) = 0 :=
      (Equiv.sum_comp (Equiv.addLeft (readAt x z i)) (h (z i))).trans (centered _)
    rw [← sum_mul, ← sum_mul, hz, zero_mul, zero_mul]
  have zeroSum : ∑ d : Q, ∑ x, g (x + shift d) = 0 := by
    rw [sum_comm]
    exact sum_eq_zero fun x _ => fiber x
  have perm (d : Q) : ∑ x, g (x + shift d) = ∑ x, g x :=
    Equiv.sum_comp (Equiv.addRight (shift d)) g
  simp_rw [perm] at zeroSum
  have hcard : Fintype.card Q = 4 := by simp [Q, Fintype.card_prod, ZMod.card]
  simp [sum_const, hcard] at zeroSum
  exact zeroSum

def LocalOn (f : Input t → ℤ) (w : Tag t) (S : Finset (Fin t)) : Prop :=
  ∀ x y, readAt x w = readAt y w → (∀ i ∈ S, x.2 i = y.2 i) → f x = f y

def change (i j : Fin t) (k : Fin 3) (w : Tag t) (d : Q) : Input t :=
  (fun l => if l = i ∧ w j k then d else 0,
   fun l m n => if l = i ∧ m = j ∧ n = k then (if w j k then -d else d) else 0)

theorem change_read (i j : Fin t) (hij : i ≠ j) (k : Fin 3)
    (w z : Tag t) (d : Q) (l : Fin t) :
    readAt (change i j k w d) z l =
      if l = i ∧ z j k ≠ w j k then d else 0 := by
  unfold readAt change
  rw [sum_eq_single j]
  · rw [sum_eq_single k]
    · by_cases e : l = i
      · subst l
        cases a : w j k <;> cases b : z j k <;> simp [a, b, hij]
      · simp [e]
    · intro n _ hn
      simp [hn]
    · simp
  · intro m _ hm
    simp [hm]
  · simp

theorem off_tag {w z : Tag t} (ne : z ≠ w) (S : Finset (Fin t)) (hs : S.card + 1 < t)
    (f : Input t → ℤ) (hf : LocalOn f w S) : ∑ x, test z x * f x = 0 := by
  obtain ⟨j, hj⟩ := Function.ne_iff.mp ne
  obtain ⟨k, hk⟩ := Function.ne_iff.mp hj
  have ex : ∃ i, i ∉ insert j S := by
    by_contra no
    have hc : (univ : Finset (Fin t)).card ≤ (insert j S).card :=
      card_le_card fun i _ => Classical.byContradiction fun hn => no ⟨i, hn⟩
    have hle := card_insert_le j S
    simp at hc
    omega
  obtain ⟨i, hi⟩ := ex
  simp only [mem_insert, not_or] at hi
  refine vanish z f i (change i j k w) ?_ ?_
  · intro x d
    apply hf
    · funext l
      rw [read_add, change_read i j hi.1]
      simp
    · intro l hl
      have e : l ≠ i := fun a => hi.2 (a ▸ hl)
      funext m n
      simp [change, e]
  · intro d l
    rw [change_read i j hi.1]
    simp [hk]

def dual (x : Input t) : ℤ := 1 - ∑ z, test z x

theorem total (ht : 0 < t) : ∑ x : Input t, dual x = (Fintype.card (Input t) : ℤ) := by
  let i : Fin t := ⟨0, ht⟩
  have hz (z : Tag t) : ∑ x, test z x = 0 := by
    have hv := vanish z (fun _ => 1) i
      (fun d => (fun l => if l = i then d else 0, 0)) (fun _ _ => rfl)
      (by intro d l; simp [readAt])
    simpa using hv
  simp only [dual, sum_sub_distrib]
  rw [sum_comm]
  simp [hz]

theorem orthogonal (w : Tag t) (S : Finset (Fin t)) (hs : S.card + 1 < t)
    (f : Input t → ℤ) (hf : LocalOn f w S) (hv : ∀ x, f x ≠ 0 → Valid x w) :
    ∑ x, dual x * f x = 0 := by
  simp only [dual, sub_mul, one_mul, sum_mul, sum_sub_distrib]
  rw [sum_comm, sum_eq_single w]
  · apply sub_eq_zero.mpr
    apply sum_congr rfl
    intro x _
    by_cases h0 : f x = 0
    · simp [h0]
    · rw [valid_test (hv x h0), one_mul]
  · intro z _ hzw
    exact off_tag hzw S hs f hf
  · simp

/-- Every finite signed identity on valid residual cylinders touches all but
at most one row in some term. The index type can include arbitrary copies. -/
theorem row_bound {L : Type} [Fintype L] (ht : 0 < t) (tag : L → Tag t)
    (rows : L → Finset (Fin t)) (f : L → Input t → ℤ)
    (hf : ∀ l, LocalOn (f l) (tag l) (rows l))
    (hv : ∀ l x, f l x ≠ 0 → Valid x (tag l))
    (balance : ∀ x, ∑ l, f l x = 1) :
    ∃ l, (∃ x, f l x ≠ 0) ∧ t ≤ (rows l).card + 1 := by
  by_contra hno
  have hz (l : L) : ∑ x, dual x * f l x = 0 := by
    by_cases he : ∃ x, f l x ≠ 0
    · have hlt := lt_of_not_ge fun hge => hno ⟨l, he, hge⟩
      exact orthogonal _ _ hlt _ (hf l) (hv l)
    · apply sum_eq_zero
      intro x _
      have hx : f l x = 0 := Classical.byContradiction fun hn => he ⟨x, hn⟩
      rw [hx, mul_zero]
  have hz' : ∑ x, ∑ l, dual x * f l x = 0 := by
    rw [sum_comm]
    exact sum_eq_zero fun l _ => hz l
  simp_rw [← mul_sum, balance, mul_one] at hz'
  rw [total ht] at hz'
  exact (Nat.cast_ne_zero.mpr Fintype.card_pos.ne') hz'

#print axioms Residual.row_bound
end Residual
