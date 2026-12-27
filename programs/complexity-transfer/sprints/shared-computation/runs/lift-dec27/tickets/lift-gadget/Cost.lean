import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Price a single target label on a cubic star.
Triple and table are full products. A b-bit code depending arbitrarily
on the table selects a set of triples on which parity must be wrong. -/

namespace TripleCost
open Finset Fintype

abbrev Triple (A : Type) := Fin 3 → A
abbrev Table (A : Type) := Fin 3 → A → Bool

variable {A W : Type} [Fintype A] [DecidableEq A]

def hit (y : Table A) (p : Triple A) (c : Bool) : Prop :=
  ((y 0 (p 0) ^^ y 1 (p 1)) ^^ y 2 (p 2)) ≠ c

def proj (T : Finset (Triple A)) (i : Fin 3) := T.image (fun p => p i)

def spanSize (T : Finset (Triple A)) := univ.sup (fun i => (proj T i).card)

omit [Fintype A] in
theorem box (T : Finset (Triple A)) : T.card ≤ spanSize T ^ 3 := by
  let embed : T → (∀ i, ↥(proj T i)) :=
    fun p i => ⟨p.val i, mem_image_of_mem (fun q : Triple A => q i) p.property⟩
  have hi : Function.Injective embed := by
    intro p q eq
    exact Subtype.ext (funext (fun i => congrArg Subtype.val (congrFun eq i)))
  have bound := Fintype.card_le_of_injective embed hi
  rw [Fintype.card_coe, Fintype.card_pi] at bound
  refine bound.trans ?_
  calc
    _ ≤ ∏ _ : Fin 3, spanSize T := by
      apply Finset.prod_le_prod (fun _ _ => Nat.zero_le _)
      intro i hi
      rw [Fintype.card_coe]
      exact le_sup (f := fun j => (proj T j).card) hi
    _ = _ := by simp

omit [Fintype A] [DecidableEq A] in
theorem same_bit {p : Triple A} {c : Bool} {x y : Table A} (i : Fin 3)
    (a : hit x p c) (b : hit y p c) (same : ∀ j, j ≠ i → x j = y j) :
    x i (p i) = y i (p i) := by
  unfold hit at a b
  fin_cases i
  · rw [same 1 (by decide), same 2 (by decide)] at a
    exact (by decide : ∀ d e f g h : Bool,
      ((d ^^ f) ^^ g) ≠ h → ((e ^^ f) ^^ g) ≠ h → d = e) _ _ _ _ _ a b
  · rw [same 0 (by decide), same 2 (by decide)] at a
    exact (by decide : ∀ d e f g h : Bool,
      ((f ^^ d) ^^ g) ≠ h → ((f ^^ e) ^^ g) ≠ h → d = e) _ _ _ _ _ a b
  · rw [same 0 (by decide), same 1 (by decide)] at a
    exact (by decide : ∀ d e f g h : Bool,
      ((f ^^ g) ^^ d) ≠ h → ((f ^^ g) ^^ e) ≠ h → d = e) _ _ _ _ _ a b

/-- A table in a fixed fiber can give up one bit per position on a
largest projection while still being uniquely recoverable. -/
theorem fiber (enc : Table A → W) [DecidableEq W] (w : W) (c : Bool)
    (T : Finset (Triple A)) (wrong : ∀ y, enc y = w → ∀ p ∈ T, hit y p c) :
    Fintype.card {y // enc y = w} * 2 ^ spanSize T ≤ Fintype.card (Table A) := by
  obtain ⟨i, _, h⟩ := exists_mem_eq_sup (univ : Finset (Fin 3)) univ_nonempty
    (fun j => (proj T j).card)
  let put : ({y // enc y = w} × (↥(proj T i) → Bool)) → Table A :=
    fun z j a => if j = i then
      if ha : a ∈ proj T i then z.2 ⟨a, ha⟩ else z.1.val j a
      else z.1.val j a
  have hi : Function.Injective put := by
    rintro ⟨x, u⟩ ⟨y, v⟩ eq
    have same : ∀ j, j ≠ i → x.val j = y.val j := by
      intro j hj
      simpa [put, hj] using congrFun eq j
    apply Prod.ext
    · apply Subtype.ext
      change x.val = y.val
      funext j a
      by_cases hj : j = i
      · subst j
        by_cases ha : a ∈ proj T i
        · obtain ⟨p, hp, rfl⟩ := mem_image.mp ha
          exact same_bit i (wrong _ x.property p hp) (wrong _ y.property p hp) same
        · simpa [put, ha] using congrFun (congrFun eq i) a
      · exact congrFun (same j hj) a
    · change u = v
      funext a
      simpa [put, a.property] using congrFun (congrFun eq i) a.val
  have count := Fintype.card_le_of_injective put hi
  rw [Fintype.card_prod, Fintype.card_fun, Fintype.card_coe, Fintype.card_bool] at count
  rwa [spanSize, h]

lemma cube_exp (j : ℕ) : (j+1)^3 ≤ 8*2^j := by
  induction j with
  | zero => decide
  | succ j ih =>
    match j with
    | 0 | 1 | 2 => decide
    | t + 3 =>
      rw [pow_succ 2]
      have he : (t+3+1+1)^3 ≤ 2 * (t+3+1)^3 := by ring_nf; omega
      exact he.trans ((Nat.mul_le_mul_left 2 ih).trans (by ring_nf; omega))

lemma price (l b : ℕ) (hb : 1 ≤ b) :
    2^b * l^3 ≤ 2^b*b^3 + (8*b^3)*2^l := by
  by_cases h : l ≤ b
  · exact (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left h _)).trans (Nat.le_add_right _ _)
  obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le (Nat.le_of_not_le h)
  have hu : b+j ≤ b*(j+1) := by
    rw [Nat.mul_add, Nat.mul_one, Nat.add_comm _ b]
    exact Nat.add_le_add_left (by simpa using Nat.mul_le_mul_right j hb) _
  calc
    _ ≤ 2^b * (b*(j+1))^3 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hu _)
    _ = 2^b * b^3 * (j+1)^3 := by ring
    _ ≤ 2^b * b^3 * (8*2^j) := Nat.mul_le_mul_left _ (cube_exp j)
    _ = 8 * b^3 * 2^(b+j) := by rw [pow_add]; ring
    _ ≤ _ := Nat.le_add_left _ _

/-- One target label covers at most nine times b cubed triples on
average. The entire statement counts finite sets, with no distributional
hypothesis on the code of the random source table. -/
theorem per_label [Fintype W] [DecidableEq W] (enc : Table A → W)
    (T : W → Finset (Triple A)) (c : Bool) (b : ℕ) (hb : 1 ≤ b)
    (capacity : Fintype.card W ≤ 2^b)
    (sound : ∀ y, ∀ p ∈ T (enc y), hit y p c) :
    ∑ y : Table A, (T (enc y)).card ≤ 9*b^3*Fintype.card (Table A) := by
  let h := fun w => Fintype.card {y // enc y = w}
  have count : ∑ w, h w = Fintype.card (Table A) := by
    simpa [h] using Fintype.sum_fiberwise' enc (fun _ => (1 : ℕ))
  have localCost (w : W) : 2^b * (h w * (T w).card) ≤
      2^b*b^3 * h w + 8*b^3 * Fintype.card (Table A) := by
    have a : h w * 2^spanSize (T w) ≤ Fintype.card (Table A) :=
      fiber enc w c (T w) (by intro y eq; rw [← eq]; exact sound y)
    calc
      _ ≤ 2^b * (h w * spanSize (T w)^3) :=
        Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (box _))
      _ = h w * (2^b * spanSize (T w)^3) := by ring
      _ ≤ h w * (2^b*b^3 + 8*b^3 * 2^spanSize (T w)) :=
        Nat.mul_le_mul_left _ (price _ b hb)
      _ = 2^b*b^3 * h w + 8*b^3 * (h w * 2^spanSize (T w)) := by ring
      _ ≤ _ := Nat.add_le_add_left (Nat.mul_le_mul_left _ a) _
  have partition : ∑ y, (T (enc y)).card = ∑ w, h w * (T w).card := by
    simpa [h] using (Fintype.sum_fiberwise' enc (fun w => (T w).card)).symm
  rw [partition]
  apply Nat.le_of_mul_le_mul_left _ (show 0 < (2:ℕ)^b from Nat.pow_pos (by decide))
  calc
    _ = ∑ w, 2^b * (h w * (T w).card) := mul_sum ..
    _ ≤ ∑ w, (2^b*b^3 * h w + 8*b^3 * Fintype.card (Table A)) :=
      Finset.sum_le_sum (fun w _ => localCost w)
    _ = 2^b*b^3 * Fintype.card (Table A) +
        Fintype.card W * (8*b^3 * Fintype.card (Table A)) := by
      rw [sum_add_distrib, ← mul_sum, count, sum_const, card_univ, nsmul_eq_mul]
      simp
    _ ≤ 2^b*b^3 * Fintype.card (Table A) + 2^b * (8*b^3 * Fintype.card (Table A)) :=
      Nat.add_le_add_left (Nat.mul_le_mul_right _ capacity) _
    _ = _ := by ring

#print axioms per_label
end TripleCost
