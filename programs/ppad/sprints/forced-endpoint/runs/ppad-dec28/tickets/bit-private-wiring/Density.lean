import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Fintype.Sum
import Mathlib.Tactic.Ring
/- Counting a dense half in a transcript rectangle. No analytic estimates. -/
namespace PrefixParity
open Finset
variable {X M : Type} [Fintype X] [Fintype M]

omit [Fintype X] in
theorem pigeon [Nonempty M] (C : Finset X) (m : X → M) :
    ∃ E : Finset X, E ⊆ C ∧ C.card ≤ Fintype.card M * E.card ∧
      ∀ i ∈ E, ∀ j ∈ E, m i = m j := by
  classical
  obtain ⟨a, _, ha⟩ := Finset.exists_max_image univ
    (fun a => (C.filter fun i => m i = a).card) univ_nonempty
  refine ⟨_, filter_subset (fun i => m i = a) C, ?_, ?_⟩
  · calc
      C.card = ∑ j : M, (C.filter fun i => m i = j).card :=
        Finset.card_eq_sum_card_fiberwise (fun _ _ => mem_univ _)
      _ ≤ ∑ _ : M, (C.filter fun i => m i = a).card :=
        sum_le_sum (fun i hi => ha i hi)
      _ = _ := by simp
  · intro i hi j hj
    exact (mem_filter.mp hi).2.trans (mem_filter.mp hj).2.symm

/-- An abstract marking scheme. Equal marks ensure that the first
    member of one ordered pair is separated from the second of the other. -/
structure Marks (X M : Type) (sep : X → X → Prop) where
  mark : X → X → M
  cross : ∀ a b c d, sep a b → sep c d → mark a b = mark c d → sep a d

theorem halve [Nonempty X] [Nonempty M] {sep : X → X → Prop}
    (code : Marks X M sep) (B : ℕ)
    (marks : 2 * Fintype.card M ≤ B)
    (thin : ∀ V : Finset X, (¬ ∃ a ∈ V, ∃ b ∈ V, sep a b) →
      2 * B^3 * V.card ≤ Fintype.card X)
    (F : X → Finset X)
    (mass : Fintype.card X * Fintype.card X ≤ B^3 * ∑ i, (F i).card) :
    (∃ i, Fintype.card X ≤ B^2 * (F i).card) ∨
    ∃ (E : Finset X) (a d : X → X), Fintype.card X ≤ B^2 * E.card ∧
      (∀ i ∈ E, a i ∈ F i ∧ d i ∈ F i) ∧ ∀ i ∈ E, ∀ j ∈ E, sep (a i) (d j) := by
  classical
  by_cases h : ∃ i, Fintype.card X ≤ B^2 * (F i).card
  · exact .inl h
  right
  push_neg at h
  let N := Fintype.card X
  let rich := fun i => ∃ a ∈ F i, ∃ d ∈ F i, sep a d
  let U := univ.filter rich
  have budget (i : X) :
      2 * B^3 * (F i).card ≤ N + if rich i then 2*B*N else 0 := by
    split
    · calc
        _ = 2*B * (B^2 * (F i).card) := by ring
        _ ≤ 2*B * N := Nat.mul_le_mul_left _ (h i).le
        _ ≤ _ := by omega
    · simpa using thin _ (by assumption)
  have total : N ≤ 2*B * U.card := by
    have key : 2 * (N*N) ≤ N*N + 2*B*N * U.card := by
      calc
        _ ≤ 2 * (B^3 * ∑ i, (F i).card) := Nat.mul_le_mul_left _ mass
        _ = ∑ i, 2 * B^3 * (F i).card := by rw [← mul_assoc, mul_sum]
        _ ≤ ∑ i, (N + if rich i then 2*B*N else 0) :=
          sum_le_sum (fun i _ => budget i)
        _ = N*N + 2*B*N * U.card := by
          rw [sum_add_distrib, ← sum_filter]
          simp [U, N, mul_comm]
    apply Nat.le_of_mul_le_mul_right (c := N) _ (Fintype.card_pos)
    rw [show 2*B * U.card * N = 2*B*N * U.card by ring]
    omega
  have pick (i : X) : ∃ a d, i ∈ U → a ∈ F i ∧ d ∈ F i ∧ sep a d := by
    by_cases hi : i ∈ U
    · obtain ⟨a, ha, d, hd, hs⟩ := (mem_filter.mp hi).2
      exact ⟨a, d, fun _ => ⟨ha, hd, hs⟩⟩
    · exact ⟨i, i, fun hi' => (hi hi').elim⟩
  choose a d hpair using pick
  obtain ⟨E, he, howmany, same⟩ := pigeon U (fun i => code.mark (a i) (d i))
  refine ⟨E, a, d, ?_, ?_, ?_⟩
  · calc
      _ ≤ 2*B * U.card := total
      _ ≤ 2*B * (Fintype.card M * E.card) := Nat.mul_le_mul_left _ howmany
      _ = (2*Fintype.card M) * B * E.card := by ring
      _ ≤ B * B * E.card := Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ marks)
      _ = _ := by rw [pow_two]
  · intro i hi
    exact ⟨(hpair i (he hi)).1, (hpair i (he hi)).2.1⟩
  · intro i hi j hj
    exact code.cross _ _ _ _ (hpair i (he hi)).2.2 (hpair j (he hj)).2.2 (same i hi j hj)

variable {I Q : Type} [Fintype I] [Fintype Q]

def apart (x y : I → Q) : Prop := ∀ i, x i ≠ y i

/-- A family with no everywhere-different pair is covered by the
    coordinate slices through any one of its words. -/
theorem slices [DecidableEq I] (V : Finset (I → Q))
    (bad : ¬ ∃ a ∈ V, ∃ b ∈ V, apart a b) :
    V.card * Fintype.card Q ≤ Fintype.card I * Fintype.card (I → Q) := by
  classical
  by_cases h : V.Nonempty
  · obtain ⟨a, ha⟩ := h
    let T (i : I) := V.filter (fun z => z i = a i)
    have cover : V ⊆ univ.biUnion T := by
      intro z hz
      have hk : ¬ ∀ i, z i ≠ a i := fun he => bad ⟨z, hz, a, ha, he⟩
      push_neg at hk
      obtain ⟨i, hi⟩ := hk
      exact mem_biUnion.mpr ⟨i, mem_univ _, mem_filter.mpr ⟨hz, hi⟩⟩
    have inject (i : I) : (T i).card * Fintype.card Q ≤ Fintype.card (I → Q) := by
      rw [← card_univ, ← card_univ, ← card_product]
      refine card_le_card_of_injOn (fun z => Function.update z.1 i z.2)
        (fun _ _ => mem_univ _) ?_
      intro x hx y hy e
      have px := (mem_filter.mp (mem_product.mp hx).1).2
      have py := (mem_filter.mp (mem_product.mp hy).1).2
      change Function.update x.1 i x.2 = Function.update y.1 i y.2 at e
      apply Prod.ext
      · funext j
        by_cases eq : j = i
        · subst j
          exact px.trans py.symm
        · simpa only [Function.update_of_ne eq] using congrFun e j
      · simpa only [Function.update_self] using congrFun e i
    calc
      _ ≤ (∑ i, (T i).card) * Fintype.card Q :=
        Nat.mul_le_mul_right _ ((card_le_card cover).trans card_biUnion_le)
      _ = ∑ i, (T i).card * Fintype.card Q := sum_mul _ _ _
      _ ≤ ∑ _ : I, Fintype.card (I → Q) := sum_le_sum (fun i _ => inject i)
      _ = _ := by simp
  · simp [not_nonempty_iff_eq_empty.mp h]

theorem thin_fibres [DecidableEq I] [Nonempty Q] (B : ℕ)
    (large : 2 * B^3 * Fintype.card I ≤ Fintype.card Q)
    (V : Finset (I → Q)) (bad : ¬ ∃ a ∈ V, ∃ b ∈ V, apart a b) :
    2 * B^3 * V.card ≤ Fintype.card (I → Q) := by
  apply Nat.le_of_mul_le_mul_right (c := Fintype.card Q) _ Fintype.card_pos
  calc
    _ = 2 * B^3 * (V.card * Fintype.card Q) := by ring
    _ ≤ 2 * B^3 * (Fintype.card I * Fintype.card (I → Q)) :=
      Nat.mul_le_mul_left _ (slices V bad)
    _ = (2 * B^3 * Fintype.card I) * Fintype.card (I → Q) := by ring
    _ ≤ Fintype.card Q * Fintype.card (I → Q) := Nat.mul_le_mul_right _ large
    _ = _ := Nat.mul_comm _ _

variable {n : ℕ}

/-- Select one witness coordinate in distinct binary words. -/
noncomputable def witness (hn : 0 < n) (x y : Fin n → Bool) : Fin n :=
  if h : ∃ j, x j ≠ y j then Classical.choose h else ⟨0, hn⟩

theorem chosen (hn : 0 < n) (x y : Fin n → Bool) (h : x ≠ y) :
    x (witness hn x y) ≠ y (witness hn x y) := by
  have ex : ∃ j, x j ≠ y j := by
    by_contra! he
    exact h (funext he)
  unfold witness
  rw [dif_pos ex]
  exact Classical.choose_spec ex

noncomputable def bitMarks (I : Type) (hn : 0 < n) :
    Marks (I → Fin n → Bool) (I → Fin n × Bool) apart where
  mark x y i := (witness hn (x i) (y i), x i (witness hn (x i) (y i)))
  cross a b c d _ cd common i ad := by
    have e := congrFun common i
    obtain ⟨index, side⟩ := Prod.mk.inj e
    rw [index, ad] at side
    exact chosen hn _ _ (cd i) side.symm

theorem half_words (h n B : ℕ) (hn : 0 < n)
    (marks : 2 * (2*n)^h ≤ B) (large : 2 * B^3 * h ≤ 2^n)
    (F : (Fin h → Fin n → Bool) → Finset (Fin h → Fin n → Bool))
    (mass : (2^n)^h * (2^n)^h ≤ B^3 * ∑ i, (F i).card) :
    (∃ i, (2^n)^h ≤ B^2 * (F i).card) ∨
    ∃ (E : Finset (Fin h → Fin n → Bool)) (a d : (Fin h → Fin n → Bool) → Fin h → Fin n → Bool),
      (2^n)^h ≤ B^2 * E.card ∧ (∀ i ∈ E, a i ∈ F i ∧ d i ∈ F i) ∧
        ∀ i ∈ E, ∀ j ∈ E, apart (a i) (d j) := by
  letI : Nonempty (Fin n) := ⟨⟨0, hn⟩⟩
  have size : Fintype.card (Fin h → Fin n → Bool) = (2^n)^h := by simp [Fintype.card_fun]
  rw [← size] at mass ⊢
  apply halve (bitMarks (Fin h) hn) B _ _ F mass
  · simpa [Fintype.card_fun, Fintype.card_prod, mul_comm] using marks
  · apply thin_fibres B
    simpa [Fintype.card_fun] using large

#print axioms pigeon
#print axioms halve
#print axioms slices
#print axioms thin_fibres
#print axioms chosen
#print axioms half_words
end PrefixParity

namespace PrefixParity
open Finset

abbrev Words (n p : ℕ) := Fin p → Fin n → Bool
variable {n h B : ℕ}

/-- The agreement positions are precisely the first t positions. -/
def Boundary (x y : Words n h) (t : ℕ) : Prop :=
  t ≤ h ∧ ∀ i, x i = y i ↔ i.val < t

theorem fix_left {x y : Words n h} {t : ℕ} (u : Words n h) (e : Boundary x y t) :
    Boundary (Fin.append u x) (Fin.append u y) (h+t) := by
  refine ⟨Nat.add_le_add_left e.1 h, ?_⟩
  intro i
  refine Fin.addCases (m := h) (n := h) ?_ ?_ i
  · intro j
    rw [Fin.append_left, Fin.append_left]
    change u j = u j ↔ j.val < h+t
    exact iff_of_true rfl (by omega)
  · intro j
    rw [Fin.append_right, Fin.append_right, e.2]
    change j.val < t ↔ h+j.val < h+t
    omega

theorem break_right {x y a d : Words n h} {t : ℕ} (far : apart a d)
    (e : Boundary x y t) : Boundary (Fin.append x a) (Fin.append y d) t := by
  have ht := e.1
  refine ⟨by omega, ?_⟩
  intro i
  refine Fin.addCases (m := h) (n := h) ?_ ?_ i
  · intro j
    rw [Fin.append_left, Fin.append_left]
    exact e.2 j
  · intro j
    rw [Fin.append_right, Fin.append_right]
    change a j = d j ↔ h + j.val < t
    exact iff_of_false (far j) (by omega)

theorem restrict_half (hn : 0 < n) (marks : 2 * (2*n)^h ≤ B)
    (large : 2 * B^3 * h ≤ 2^n)
    (D : Finset (Words n (h+h))) (mass : (2^n)^(h+h) ≤ B^3 * D.card) :
    ∃ (E : Finset (Words n h)) (l r : Words n h → Words n (h+h)) (s : ℕ),
      (2^n)^h ≤ B^2 * E.card ∧ (∀ i ∈ E, l i ∈ D ∧ r i ∈ D) ∧
        ∀ i ∈ E, ∀ j ∈ E, ∀ t, Boundary i j t → Boundary (l i) (r j) (s+t) := by
  classical
  let F (u : Words n h) := univ.filter fun v : Words n h => Fin.append u v ∈ D
  have count : D.card ≤ ∑ i, (F i).card := by
    let left (x : Words n (h+h)) : Words n h := fun i => x (Fin.castAdd h i)
    let right (x : Words n (h+h)) : Words n h := fun i => x (Fin.natAdd h i)
    have glue (x) : Fin.append (left x) (right x) = x := Fin.append_castAdd_natAdd
    rw [card_eq_sum_card_fiberwise (s := D) (t := univ) (f := left) (fun _ _ => mem_univ _)]
    refine sum_le_sum (fun u _ => card_le_card_of_injOn right ?_ ?_)
    · intro x hx
      obtain ⟨xd, eq⟩ := mem_filter.mp hx
      exact mem_filter.mpr ⟨mem_univ _, by rw [← eq, glue]; exact xd⟩
    · intro x hx y hy he
      rw [← glue x, ← glue y, (mem_filter.mp hx).2, (mem_filter.mp hy).2, he]
  rw [pow_add] at mass
  rcases half_words h n B hn marks large F (mass.trans (Nat.mul_le_mul_left _ count)) with
    ⟨u, big⟩ | ⟨E, a, d, big, mem, far⟩
  · refine ⟨F u, Fin.append u, Fin.append u, h, big, ?_, ?_⟩
    · exact fun _ hi => ⟨(mem_filter.mp hi).2, (mem_filter.mp hi).2⟩
    · exact fun _ _ _ _ _ => fix_left u
  · refine ⟨E, fun i => Fin.append i (a i), fun i => Fin.append i (d i), 0, big, ?_, ?_⟩
    · exact fun i hi => ⟨(mem_filter.mp (mem i hi).1).2, (mem_filter.mp (mem i hi).2).2⟩
    · intro i hi j hj t et
      rw [Nat.zero_add]
      exact break_right (far i hi j hj) et

#print axioms restrict_half
end PrefixParity

namespace PrefixParity
open Finset
variable {A Z : Type} {B : ℕ}

/-- The bit transcript is packed into blocks over an alphabet of size B.
    Only the first r blocks are read. Agreement on a prefix guarantees
    that a crossed input pair also has that prefix. -/
def Same (d : ℕ) (x y : ℕ → Fin B) := ∀ i, i < d → x i = y i

structure Transcript (A Z : Type) (B r : ℕ) where
  msg : A → Z → ℕ → Fin B
  answer : A → Z → ℕ
  mix : ∀ a z a' z' d, d ≤ r → Same d (msg a z) (msg a' z') → Same d (msg a z') (msg a z)
  leaf : ∀ a z a' z', Same r (msg a z) (msg a' z') → answer a z = answer a' z'

variable {n r h : ℕ}

theorem descend (T : Transcript A Z B r) (d : ℕ) (room : d < r)
    (C : Finset (Words n h)) (mass : (2^n)^h ≤ B^2 * C.card)
    (row : Words n h → A) (col : Words n h → Z)
    (w : ℕ → Fin B) (hist : ∀ x ∈ C, Same d (T.msg (row x) (col x)) w) :
    ∃ (D : Finset (Words n h)) (v : ℕ → Fin B), D ⊆ C ∧ (2^n)^h ≤ B^3 * D.card ∧
      ∀ x ∈ D, ∀ y ∈ D, Same (d+1) (T.msg (row x) (col y)) v := by
  letI : Nonempty (Fin B) := ⟨w 0⟩
  obtain ⟨D, sub, save, same⟩ := pigeon C (fun x => T.msg (row x) (col x) d)
  rw [Fintype.card_fin] at save
  have many : (2^n)^h ≤ B^3 * D.card := by
    rw [show B^3 = B^2 * B by ring, mul_assoc]
    exact mass.trans (Nat.mul_le_mul_left _ save)
  have live : D.Nonempty := by
    have pos : 0 < (2^n)^h := Nat.pow_pos (Nat.pow_pos (by decide))
    by_contra bad
    rw [not_nonempty_iff_eq_empty.mp bad, card_empty, Nat.mul_zero] at many
    omega
  obtain ⟨u, hu⟩ := live
  have diag (x) (hx : x ∈ D) (y) (hy : y ∈ D) :
      Same (d+1) (T.msg (row x) (col x)) (T.msg (row y) (col y)) := by
    intro i hi
    rcases Nat.eq_or_lt_of_le (Nat.le_of_lt_succ hi) with eq|lt
    · exact eq.symm ▸ same x hx y hy
    · exact (hist x (sub hx) i lt).trans (hist y (sub hy) i lt).symm
  refine ⟨D, T.msg (row u) (col u), sub, many, ?_⟩
  intro x hx y hy i hi
  exact (T.mix _ _ _ _ _ room (diag x hx y hy) i hi).trans (diag x hx u hu i hi)

theorem adversary (T : Transcript A Z B r) (hn : 0 < n)
    (base : 2 * B^2 ≤ 2^n)
    (marks : 2 * (2*n)^(2^r) ≤ B) (large : 2 * B^3 * 2^r ≤ 2^n)
    (k : ℕ) (d h : ℕ) (steps : d+k=r) (size : h=2^k)
    (C : Finset (Words n h)) (mass : (2^n)^h ≤ B^2 * C.card)
    (row : Words n h → A) (col : Words n h → Z)
    (w : ℕ → Fin B) (hist : ∀ x ∈ C, Same d (T.msg (row x) (col x)) w)
    (offset : ℕ)
    (correct : ∀ x ∈ C, ∀ y ∈ C, ∀ t, Boundary x y t →
      T.answer (row x) (col y) = (offset+t)%2) : False := by
  induction k generalizing d h w offset with
  | zero =>
    simp only [pow_zero] at size
    subst h
    simp only [Nat.add_zero] at steps
    subst d
    rw [pow_one] at mass
    have big : 1 < C.card := by
      by_contra! le
      have bnd := Nat.mul_le_mul_left (B^2) le
      have pos : 0 < 2^n := Nat.pow_pos (by decide)
      omega
    obtain ⟨x, hx, y, hy, ne⟩ := one_lt_card.mp big
    have same : Same r (T.msg (row x) (col x)) (T.msg (row y) (col y)) :=
      fun i hi => (hist x hx i hi).trans (hist y hy i hi).symm
    have v := T.leaf _ _ _ _ (T.mix _ _ _ _ _ (Nat.le_refl r) same)
    have hit : Boundary x x 1 := ⟨le_rfl, fun i => iff_of_true rfl i.isLt⟩
    have miss : Boundary x y 0 := by
      refine ⟨Nat.zero_le _, fun i => iff_of_false (fun eq => ne ?_) (Nat.not_lt_zero _)⟩
      exact funext fun j => (Subsingleton.elim i j : i = j) ▸ eq
    rw [correct x hx y hy 0 miss, correct x hx x hx 1 hit] at v
    omega
  | succ k ih =>
    rw [pow_succ, mul_two] at size
    subst h
    obtain ⟨D, v, sub, many, same⟩ := descend T d (by omega) C mass row col w hist
    have small : 2^k ≤ 2^r := Nat.pow_le_pow_right (by decide) (by omega)
    have mk : 2 * (2*n)^(2^k) ≤ B :=
      (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by omega) small)).trans marks
    obtain ⟨E, l, u, s, big, mem, lift⟩ :=
      restrict_half hn mk ((Nat.mul_le_mul_left _ small).trans large) D many
    refine ih (d+1) (2^k) (by omega) rfl E big (row ∘ l) (col ∘ u) v ?_ (offset+s) ?_
    · exact fun x hx => same _ (mem x hx).1 _ (mem x hx).2
    · intro x hx y hy t ht
      rw [Nat.add_assoc]
      exact correct _ (sub (mem x hx).1) _ (sub (mem y hy).2) _ (lift _ hx _ hy t ht)

/-- Even arbitrary block transcript maps with rectangular prefixes
    cannot compute the parity on the prefix promise in r blocks. -/
theorem lower (n B r : ℕ) (hn : 0 < n)
    (base : 2 * B^2 ≤ 2^n) (marks : 2 * (2*n)^(2^r) ≤ B)
    (large : 2 * B^3 * 2^r ≤ 2^n)
    (T : Transcript (Words n (2^r)) (Words n (2^r)) B r)
    (correct : ∀ x y t, Boundary x y t → T.answer x y = t%2) : False := by
  have one : 1 ≤ B := Nat.zero_lt_of_lt (T.msg (fun _ _ => false) (fun _ _ => false) 0).isLt
  refine adversary T hn base marks large r 0 (2^r) (Nat.zero_add _) rfl univ ?_ id id
    (fun _ => ⟨0, one⟩) (fun _ _ _ hi => (Nat.not_lt_zero _ hi).elim) 0 ?_
  · rw [card_univ]
    simp only [Words, Fintype.card_fun, Fintype.card_bool, Fintype.card_fin]
    exact Nat.le_mul_of_pos_left _ (Nat.pow_pos one)
  · intro x _ y _ t ht
    simpa using correct x y t ht

#print axioms descend
#print axioms adversary
#print axioms lower
end PrefixParity

namespace PrefixParity

/-- One binary message, with speaker fixed at its node. -/
abbrev Ask (A Z : Type) := (A → Bool) ⊕ (Z → Bool)

inductive Tree (A Z : Type)
  | leaf (output : ℕ)
  | node (f : Ask A Z) (branch : Bool → Tree A Z)

namespace Tree
variable {A Z : Type}

def say (f : Ask A Z) (a : A) (z : Z) : Bool := Sum.elim (· a) (· z) f

theorem say_cross (f : Ask A Z) (a a' : A) (z z' : Z)
    (e : say f a z = say f a' z') : say f a z' = say f a z := by
  cases f
  · rfl
  · exact e.symm

def cost : Tree A Z → A → Z → ℕ
  | leaf _, _, _ => 0
  | node f p, a, z => cost (p (say f a z)) a z + 1

def result : Tree A Z → A → Z → ℕ
  | leaf c, _, _ => c
  | node f p, a, z => result (p (say f a z)) a z

/-- Pad short paths with zero bits. Truncate only when decoding. -/
def path : Tree A Z → A → Z → ℕ → Bool
  | leaf _, _, _, _ => false
  | node f _, a, z, 0 => say f a z
  | node f p, a, z, i+1 => path (p (say f a z)) a z i

def cut : Tree A Z → A → Z → ℕ → ℕ
  | leaf c, _, _, _ => c
  | node _ _, _, _, 0 => 0
  | node f p, a, z, i+1 => cut (p (say f a z)) a z i

theorem enough (P : Tree A Z) (a : A) (z : Z) (d : ℕ) (ok : P.cost a z ≤ d) :
    P.cut a z d = P.result a z := by
  induction P generalizing d with
  | leaf c => rfl
  | node f p ih =>
    cases d with
    | zero => simp [cost] at ok
    | succ d =>
      rw [cut, result]
      exact ih _ d (Nat.le_of_succ_le_succ ok)

theorem trace (P : Tree A Z) (a a' : A) (z z' : Z) (d : ℕ)
    (same : ∀ i < d, P.path a z i = P.path a' z' i) :
    P.cut a z d = P.cut a' z' d ∧ ∀ i < d, P.path a z' i = P.path a z i := by
  induction P generalizing d with
  | leaf _ => exact ⟨rfl, fun _ _ => rfl⟩
  | node f p ih =>
    cases d with
    | zero => exact ⟨rfl, fun _ hi => (Nat.not_lt_zero _ hi).elim⟩
    | succ d =>
      have first : say f a z = say f a' z' := same 0 (Nat.succ_pos _)
      have crossed := say_cross _ _ _ _ _ first
      have rest := ih (say f a z) d (by
        intro i hi
        have eq := same (i+1) (Nat.succ_lt_succ hi)
        rwa [path, path, ← first] at eq)
      constructor
      · rw [cut, cut, ← first]
        exact rest.1
      · intro i hi
        cases i with
        | zero => exact crossed
        | succ i =>
          rw [path, path, crossed]
          exact rest.2 i (Nat.lt_of_succ_lt_succ hi)

noncomputable def key (b : ℕ) : (Fin b → Bool) ≃ Fin (2^b) :=
  Fintype.equivFinOfCardEq (by simp [Fintype.card_fun])

noncomputable def packBits (b : ℕ) (x : ℕ → Bool) (j : ℕ) : Fin (2^b) :=
  key b (fun i => x (b*j + i.val))

theorem pack_eq (b : ℕ) (hb : 0 < b) (d : ℕ) (x y : ℕ → Bool) :
    Same d (packBits b x) (packBits b y) ↔ ∀ i < d*b, x i = y i := by
  constructor
  · intro same i hi
    have eq := (key b).injective (same (i/b) ((Nat.div_lt_iff_lt_mul hb).mpr hi))
    have e := congrFun eq ⟨i%b, Nat.mod_lt i hb⟩
    change x (b*(i/b)+i%b) = y (b*(i/b)+i%b) at e
    rwa [Nat.div_add_mod] at e
  · intro bits j hj
    apply congrArg (key b)
    funext i
    apply bits
    calc
      _ < b*(j+1) := by rw [Nat.mul_succ]; exact Nat.add_lt_add_left i.isLt _
      _ ≤ b*d := Nat.mul_le_mul_left _ hj
      _ = d*b := Nat.mul_comm _ _

noncomputable def blocked (P : Tree A Z) (b r : ℕ) (hb : 0 < b) :
    Transcript A Z (2^b) r where
  msg a z := packBits b (P.path a z)
  answer a z := P.cut a z (r*b)
  mix a z a' z' d _ same :=
    (pack_eq b hb d _ _).mpr (P.trace a a' z z' (d*b) ((pack_eq b hb d _ _).mp same)).2
  leaf a z a' z' same :=
    (P.trace a a' z z' (r*b) ((pack_eq b hb r _ _).mp same)).1

/-- Both speakers pay. No condition on cost or answer outside the promise. -/
theorem bit_lower (n r : ℕ) (hn : 4 ≤ n) (marks : 2 * (2*n)^(2^r) ≤ 2^(n/4))
    (P : Tree (Words n (2^r)) (Words n (2^r)))
    (correct : ∀ x y t, Boundary x y t → P.result x y = t%2) :
    ∃ x y t, Boundary x y t ∧ r*(n/4)+1 ≤ P.cost x y := by
  have hb : 0 < n/4 := by omega
  have base : 2 * (2^(n/4))^2 ≤ 2^n := by
    rw [← Nat.pow_mul, Nat.mul_comm 2, ← Nat.pow_succ]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  have count : 2 * 2^r ≤ 2^(n/4) := by
    apply LE.le.trans _ marks
    apply Nat.mul_le_mul_left
    exact (Nat.lt_two_pow_self.le : 2^r ≤ 2^(2^r)).trans (Nat.pow_le_pow_left (by omega) _)
  have large : 2 * (2^(n/4))^3 * 2^r ≤ 2^n := by
    calc
      _ = (2 * 2^r) * (2^(n/4))^3 := by ring
      _ ≤ 2^(n/4) * (2^(n/4))^3 := Nat.mul_le_mul_right _ count
      _ = 2^(n/4 * 4) := by rw [Nat.pow_mul]; ring
      _ ≤ _ := Nat.pow_le_pow_right (by decide) (by omega)
  by_contra! cheap
  refine lower n (2^(n/4)) r (by omega) base marks large (P.blocked (n/4) r hb) ?_
  intro x y t bound
  exact (P.enough x y (r*(n/4)) (Nat.le_of_lt_succ (cheap x y t bound))).trans
    (correct x y t bound)

#print axioms trace
#print axioms pack_eq
#print axioms bit_lower
end Tree
end PrefixParity
