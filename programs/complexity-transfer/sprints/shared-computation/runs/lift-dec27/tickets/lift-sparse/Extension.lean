import Mathlib.Data.Nat.Log
import Mathlib.Algebra.Group.Fin.Basic
import Mathlib.Algebra.Group.Pi.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Sigma
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! One sample for many tests, applied to maximal row extensions.
The only quantities counted here are codes and rows. -/

namespace Sparse

open Fintype

/-- A sample escaping every small set in a finite family. Repeats are allowed. -/
theorem escape {X C : Type} [Fintype X] [Fintype C] [Nonempty X]
    {N : ℕ} (h : card C < 2 ^ N) (S : C → Finset X)
    (small : ∀ c, 2 * (S c).card ≤ card X) :
    ∃ f : Fin N → X, ∀ c, ¬ ∀ i, f i ∈ S c := by
  classical
  by_contra hf
  let proj : (Σ c : C, Fin N → ↥(S c)) → Fin N → X := fun z i => z.2 i
  have onto : Function.Surjective proj := by
    intro f
    by_cases hc : ∃ c, ∀ i, f i ∈ S c
    · obtain ⟨c,hc⟩ := hc
      exact ⟨⟨c,fun i => ⟨f i,hc i⟩⟩,rfl⟩
    · exact (hf ⟨f,fun c h' => hc ⟨c,h'⟩⟩).elim
  have g := card_le_of_surjective proj onto
  simp only [card_sigma, card_fun, card_fin, Fintype.card_coe] at g
  have lt := Nat.mul_lt_mul_of_pos_right h (Nat.pow_pos (n := N) (card_pos (α := X)))
  apply (not_le_of_gt lt)
  calc
    2 ^ N * card X ^ N ≤ 2 ^ N * ∑ c, (S c).card ^ N := Nat.mul_le_mul_left _ g
    _ = ∑ c, (2 * (S c).card) ^ N := by simp only [mul_pow, Finset.mul_sum]
    _ ≤ ∑ _c : C, card X ^ N :=
        Finset.sum_le_sum (fun c _ => Nat.pow_le_pow_left (small c) _)
    _ = card C * card X ^ N := by simp

/-- The family may also contain large sets. -/
theorem sample {X C : Type} [Fintype X] [Fintype C] [Nonempty X]
    {N : ℕ} (h : card C < 2 ^ N) (S : C → Finset X) :
    ∃ f : Fin N → X, ∀ c, (∀ i, f i ∈ S c) → card X < 2 * (S c).card := by
  classical
  let small c := if 2 * (S c).card ≤ card X then S c else ∅
  have bound (c : C) : 2 * (small c).card ≤ card X := by
    unfold small
    split
    · assumption
    · simp
  obtain ⟨f,hf⟩ := escape h small bound
  refine ⟨f,fun c hc => lt_of_not_ge fun h' => hf c ?_⟩
  simpa only [small, if_pos h'] using hc

abbrev Row (n m : ℕ) := Fin n → Fin m
abbrev Table (n m : ℕ) := Fin n → Fin m → Bool
abbrev Node (n m s : ℕ) := Table n m ⊕ (Fin s × Fin s × (Bool → Bool → Bool))
abbrev Code (n m s : ℕ) := Fin s → Node n m s

variable {n m s : ℕ}

theorem count (n m s : ℕ) : card (Code n m s) = (2^(n*m) + 16*s^2)^s := by
  simp only [Code, Node, Table, card_fun, card_fin, card_prod, card_sum, card_bool]
  rw [← pow_mul, Nat.mul_comm m n]
  ring

/-- Which bit values falsify all literals at a given position of this occurrence? -/
abbrev Label (n : ℕ) := Fin n → Bool → Prop
abbrev Shape (n s : ℕ) := Fin s → Label n ⊕ (Fin s × Fin s)
abbrev Columns (n m s : ℕ) := Fin s → Table n m → Prop
abbrev Rows (n m s : ℕ) := Fin s → Row n m → Prop

/-- All obligations imposed by vertex v on one row x with membership vector p. -/
def rule (G : Shape n s) (T : Columns n m s) (x : Row n m)
    (p : Fin s → Bool) (v : Fin s) : Prop :=
  match G v with
  | .inl L => ∀ i y, T v y → L i (y i (x i))
  | .inr (j,k) => ∀ y, T v y → (p j = true ∧ T j y) ∨ (p k = true ∧ T k y)

noncomputable def bit (P : Prop) : Bool := by
  classical
  exact decide P

@[simp] theorem bit_eq (P : Prop) : bit P = true ↔ P := by
  classical
  simp [bit]

def ok (c : Code n m s) (x : Row n m) (p : Fin s → Bool) (v : Fin s) : Prop :=
  match c v with
  | .inl b => ∀ i, b i (x i) = true
  | .inr (j,k,g) => g (p j) (p k) = true

noncomputable def encode (G : Shape n s) (T : Columns n m s) : Code n m s :=
  fun v => match G v with
    | .inl L => .inl (fun i a => bit (∀ y, T v y → L i (y i a)))
    | .inr (j,k) => .inr (j,k,fun a b => bit (∀ y, T v y →
                          (a = true ∧ T j y) ∨ (b = true ∧ T k y)))

theorem exact_code (G : Shape n s) (T : Columns n m s) (x : Row n m)
    (p : Fin s → Bool) (v : Fin s) :
    ok (encode G T) x p v ↔ rule G T x p v := by
  cases h : G v with
  | inl L => simp [ok, encode, rule, h]
  | inr pair =>
    obtain ⟨j,k⟩ := pair
    simp [ok, encode, rule, h]

def legal (G : Shape n s) (T : Columns n m s) (R : Rows n m s) : Prop :=
  ∀ x v, R v x → rule G T x (fun u => bit (R u x)) v

/-- Membership via a consistent selection of vertices. Even disconnected
vertices can be omitted, so fixed-size arrays can include unused entries. -/
def ext (c : Code n m s) : Rows n m s :=
  fun v x => ∃ p : Fin s → Bool, p v = true ∧ ∀ u, p u = true → ok c x p u

theorem maximal (G : Shape n s) (T : Columns n m s) (R : Rows n m s)
    (h : legal G T R) (v : Fin s) (x : Row n m) (hx : R v x) :
    ext (encode G T) v x := by
  refine ⟨fun u => bit (R u x), (bit_eq _).mpr hx, ?_⟩
  intro u hu
  exact (exact_code G T x _ u).mpr (h x u ((bit_eq _).mp hu))

/-- Intersect all extended rows with any common restriction.
The same witness for a parent suffices for a chosen child. -/
theorem feasible (G : Shape n s) (T : Columns n m s) (U : Row n m → Prop) :
    legal G T (fun v x => U x ∧ ext (encode G T) v x) := by
  rintro x v ⟨hx,p,hv,hp⟩
  have hr := (exact_code G T x p v).mp (hp v hv)
  unfold rule at hr ⊢
  cases h : G v with
  | inl L =>
    rw [h] at hr
    exact hr
  | inr pair =>
    obtain ⟨j,k⟩ := pair
    rw [h] at hr
    intro y hy
    rcases hr y hy with ⟨hj,hj'⟩ | ⟨hk,hk'⟩
    · exact .inl ⟨(bit_eq _).mpr ⟨hx,p,hj,hp⟩,hj'⟩
    · exact .inr ⟨(bit_eq _).mpr ⟨hx,p,hk,hp⟩,hk'⟩

/-- One list of N rows suffices for every shape, every labelling and all column
sets. Fix a common root slot, for example the last. Conditions such as
acyclicity and a full column set at the root are inherited unchanged. -/
theorem dense [NeZero m] (o : Fin s) {N : ℕ}
    (bound : (2^(n*m) + 16*s^2)^s < 2^N) :
    ∃ f : Fin N → Row n m, ∀ (G : Shape n s) (T : Columns n m s) (R : Rows n m s),
    legal G T R → (∀ i, R o (f i)) →
    ∃ (E : Finset (Row n m)) (V : Rows n m s),
      card (Row n m) < 2 * E.card ∧ legal G T V ∧
      (∀ x, V o x ↔ x ∈ E) ∧ (∀ v x, V v x → x ∈ E) ∧
      (∀ v x, R v x → R o x → V v x) := by
  classical
  let D (c : Code n m s) := Finset.univ.filter (ext c o)
  rw [← count] at bound
  obtain ⟨f,hf⟩ := sample bound D
  refine ⟨f,?_⟩
  intro G T R h hroot
  let E := D (encode G T)
  have iffE (x) : x ∈ E ↔ ext (encode G T) o x := by simp [E, D]
  have hE (x) (hx : R o x) : x ∈ E := (iffE x).mpr (maximal G T R h o x hx)
  refine ⟨E, fun v x => x ∈ E ∧ ext (encode G T) v x,
          hf _ (fun i => hE _ (hroot i)), feasible G T (fun x => x ∈ E), ?_,
          fun _ _ hv => hv.1, fun v x hv ho => ⟨hE x ho, maximal G T R h v x hv⟩⟩
  exact fun x => ⟨And.left, fun hx => ⟨hx,(iffE x).mp hx⟩⟩

/-- The same sample lemma applied to the shifts missing each point. -/
theorem translates {X : Type} [AddCommGroup X] [Fintype X] {q : ℕ}
    (h : card X < 2^q) (E : Finset X) (hd : card X < 2 * E.card) :
    ∃ shift : Fin q → X, ∀ x : X, ∃ j, x - shift j ∈ E := by
  classical
  let miss (x : X) := Eᶜ.map (Equiv.subLeft x).toEmbedding
  have small (x : X) : 2 * (miss x).card ≤ card X := by
    unfold miss
    rw [Finset.card_map, Finset.card_compl]
    omega
  obtain ⟨shift,hs⟩ := escape h miss small
  refine ⟨shift,fun x => ?_⟩
  by_contra hx
  apply hs x
  intro j
  apply Finset.mem_map.mpr
  refine ⟨x - shift j,Finset.mem_compl.mpr (fun hj => hx ⟨j,hj⟩),?_⟩
  change x - (x - shift j) = shift j
  exact sub_sub_cancel x (shift j)

def relabel [NeZero m] (h : Row n m) (y : Table n m) : Table n m :=
  fun i a => y i (a + h i)

theorem decoded [NeZero m] (h x : Row n m) (y : Table n m) (i : Fin n) :
    relabel h y i ((x - h) i) = y i (x i) := by
  simp [relabel]

theorem pullback [NeZero m] (G : Shape n s) (T : Columns n m s) (V : Rows n m s)
    (hv : legal G T V) (h : Row n m) :
    legal G (fun v y => T v (relabel h y)) (fun v x => V v (x-h)) := by
  intro x v hx
  have hr := hv (x-h) v hx
  unfold rule at hr ⊢
  cases hl : G v with
  | inl L =>
    rw [hl] at hr
    intro i y hy
    rw [← decoded h x y i]
    exact hr i (relabel h y) hy
  | inr pair =>
    obtain ⟨j,k⟩ := pair
    rw [hl] at hr
    exact fun y hy => hr (relabel h y) hy

def draws (n m s : ℕ) := s * (n*m + 5 + 2 * Nat.clog 2 s) + 1
def copies (n m : ℕ) := Nat.clog 2 (m^n) + 1

theorem enough (n m s : ℕ) : (2^(n*m) + 16*s^2)^s < 2^draws n m s := by
  let a := n*m
  let b := 2 * Nat.clog 2 s
  have hb : s^2 ≤ 2^b := by
    unfold b
    rw [Nat.mul_comm, pow_mul]
    exact Nat.pow_le_pow_left (Nat.le_pow_clog (by decide) s) _
  have h₁ : 2^a ≤ 2^(a+4+b) := Nat.pow_le_pow_right (by decide) (by omega)
  have h₂ : 16*s^2 ≤ 2^(a+4+b) := by
    calc
      _ ≤ 16 * 2^b := Nat.mul_le_mul_left 16 hb
      _ = 2^(4+b) := (pow_add 2 4 b).symm
      _ ≤ _ := Nat.pow_le_pow_right (by decide) (by omega)
  have h₃ : 2^a + 16*s^2 ≤ 2^(a+5+b) := by
    rw [show a+5+b = a+4+b+1 by omega, pow_succ 2 (a+4+b)]
    omega
  calc
    _ ≤ (2^(a+5+b))^s := Nat.pow_le_pow_left h₃ _
    _ = 2^(s*(a+5+b)) := by rw [← pow_mul, Nat.mul_comm (a+5+b)]
    _ < _ := Nat.pow_lt_pow_right (by decide) (Nat.lt_succ_self _)

/-- Simultaneous transfer to a row cover by q copies of exactly the input
shape and labels. The root slot and capacity s are fixed before sampling. -/
theorem transfer (n m s : ℕ) [NeZero m] (o : Fin s) :
    ∃ f : Fin (draws n m s) → Row n m,
    ∀ (G : Shape n s) (T : Columns n m s) (R : Rows n m s),
    legal G T R → (∀ i, R o (f i)) → (∀ y, T o y) →
    ∃ (T' : Fin (copies n m) → Columns n m s) (R' : Fin (copies n m) → Rows n m s),
      (∀ j, legal G (T' j) (R' j)) ∧
      (∀ j y, T' j o y) ∧ (∀ x, ∃ j, R' j o x) := by
  obtain ⟨f,hf⟩ := dense o (enough n m s)
  refine ⟨f,?_⟩
  intro G T R hr ha hy
  obtain ⟨E,V,hE,hV,ho,_⟩ := hf G T R hr ha
  have hq : card (Row n m) < 2 ^ copies n m := by
    simp only [Row, card_fun, card_fin, copies]
    exact lt_of_le_of_lt (Nat.le_pow_clog (by decide) (m^n))
      (Nat.pow_lt_pow_right (by decide) (Nat.lt_succ_self _))
  obtain ⟨h,hh⟩ := translates hq E hE
  refine ⟨fun j v y => T v (relabel (h j) y), fun j v x => V v (x-h j),
          fun j => pullback G T V hV (h j), fun j y => hy _, fun x => ?_⟩
  obtain ⟨j,hj⟩ := hh x
  exact ⟨j,(ho _).mpr hj⟩

#print axioms Sparse.transfer

end Sparse
