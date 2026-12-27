import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Card

/-!
A layer names one wire, then branches on its value. All input assignments
are possible. Both the history sets and the hybrid inputs below are used
only for proof. No gate sees a history set.
-/

namespace FullRead

open Finset

abbrev Addr (n : ℕ) := Fin n → Bool
abbrev Table (n : ℕ) := Addr n → Bool
abbrev Wire (n : ℕ) := (Bool × Fin n) ⊕ Addr n
abbrev Input (n : ℕ) := Wire n → Bool
def len (n : ℕ) := 2*n + 2^n

variable {n : ℕ} {S : Type}

def row (z : Input n) (b : Bool) : Addr n := fun k => z (.inl (b,k))

def task (z : Input n) : Bool :=
  if row z false = row z true then z (.inr (row z true)) else false

def diag (a : Addr n) (V : Table n) : Input n :=
  Sum.elim (fun p => a p.2) V

structure Machine (n : ℕ) (S : Type) where
  initial : S
  wire : ℕ → S → Wire n
  move : ℕ → S → Bool → S
  answer : S → Bool

namespace Machine
variable (M : Machine n S)

def run (z : Input n) : ℕ → S
  | 0 => M.initial
  | t+1 => M.move t (run z t) (z (M.wire t (run z t)))

def past (z : Input n) : ℕ → Finset (Wire n)
  | 0 => ∅
  | t+1 => insert (M.wire t (M.run z t)) (past z t)

structure Valid : Prop where
  fresh : ∀ z t, t < len n → M.wire t (M.run z t) ∉ M.past z t
  full : ∀ z, M.past z (len n) = univ
  exactAnswer : ∀ z, M.answer (M.run z (len n)) = task z

theorem mono (z : Input n) {t u : ℕ} (h : t ≤ u) : M.past z t ⊆ M.past z u := by
  induction u, h using Nat.le_induction with
  | base => exact Subset.rfl
  | succ k _ ih => rw [past]; exact ih.trans (subset_insert _ _)

theorem replay {z y : Input n} {t : ℕ} (same : ∀ w ∈ M.past z t, y w = z w) :
    M.run y t = M.run z t ∧ M.past y t = M.past z t := by
  induction t with
  | zero => exact ⟨rfl,rfl⟩
  | succ t ih =>
    have prev := ih (fun w hw => same w (M.mono z (Nat.le_succ t) hw))
    have bit := same (M.wire t (M.run z t)) (by simp [past])
    simp only [run, past, prev.1, prev.2, bit, and_self]

def splice (z : Input n) (t : ℕ) (y : Input n) : Input n :=
  fun w => if w ∈ M.past z t then z w else y w

/-- From a reachable state one can run any proposed sequence of suffix
values by using the proposed input at each named wire. -/
def tail (t : ℕ) (s : S) (y : Input n) : ℕ → S
  | 0 => s
  | k+1 => M.move (t+k) (tail t s y k) (y (M.wire (t+k) (tail t s y k)))

def future (t : ℕ) (s : S) (y : Input n) : ℕ → Finset (Wire n)
  | 0 => ∅
  | k+1 => insert (M.wire (t+k) (M.tail t s y k)) (future t s y k)

theorem splice_run (ok : M.Valid) (z y : Input n) (t k : ℕ) (h : t+k ≤ len n) :
    let x := M.splice z t y
    let s := M.run z t
    M.run x (t+k) = M.tail t s y k ∧
      M.past x (t+k) = M.past z t ∪ M.future t s y k ∧
      Disjoint (M.past z t) (M.future t s y k) := by
  dsimp only
  induction k with
  | zero =>
    have e := M.replay (z := z) (y := M.splice z t y) (t := t)
      (by intro w hw; simp [splice, hw])
    simp [e.1, e.2, tail, future]
  | succ k ih =>
    obtain ⟨r,p,d⟩ := ih (by omega)
    have fresh := ok.fresh (M.splice z t y) (t+k) (by omega)
    rw [r, p, mem_union, not_or] at fresh
    have bit : M.splice z t y (M.wire (t+k) (M.tail t (M.run z t) y k)) =
        y (M.wire (t+k) (M.tail t (M.run z t) y k)) := if_neg fresh.1
    rw [Nat.add_succ, run, past, tail, future, r, bit, p]
    simp [Finset.union_insert, d, fresh.1]

/-- All histories at a node have the same prefix set. Compute it from
the node by complementing the wires in a zero-filled continuation. -/
def seen (t : ℕ) (s : S) : Finset (Wire n) :=
  (M.future t s (fun _ => false) (len n-t))ᶜ

theorem seen_run (ok : M.Valid) (z : Input n) {t : ℕ} (ht : t ≤ len n) :
    M.seen t (M.run z t) = M.past z t := by
  obtain ⟨_, u, d⟩ := M.splice_run ok z (fun _ => false) t (len n-t) (by omega)
  rw [Nat.add_sub_of_le ht, ok.full] at u
  ext w
  rw [seen, mem_compl]
  have h := Finset.mem_univ w
  rw [u, mem_union] at h
  exact ⟨fun hn => h.resolve_right hn, fun hp hf => disjoint_left.mp d hp hf⟩

def response (t : ℕ) (s : S) (y : Input n) : Bool :=
  M.answer (M.tail t s y (len n-t))

theorem response_run (ok : M.Valid) (z y : Input n) {t : ℕ} (ht : t ≤ len n) :
    M.response t (M.run z t) y = task (M.splice z t y) := by
  have h := (M.splice_run ok z y t (len n-t) (by omega)).1
  rw [Nat.add_sub_of_le ht] at h
  rw [response, ← h, ok.exactAnswer]

def touched (p : Finset (Wire n)) : Finset (Fin n) :=
  univ.filter (fun k => ∃ b, Sum.inl (b,k) ∈ p)

@[simp] theorem mem_touched {p : Finset (Wire n)} {k : Fin n} :
    k ∈ touched p ↔ ∃ b, Sum.inl (b,k) ∈ p := by simp [touched]

theorem growth (z : Input n) (t : ℕ) :
    (touched (M.past z (t+1))).card ≤ (touched (M.past z t)).card + 1 := by
  rw [past]
  cases M.wire t (M.run z t) with
  | inr y =>
    have eq : touched (insert (Sum.inr y) (M.past z t)) = touched (M.past z t) := by
      ext j; simp
    rw [eq]; omega
  | inl a =>
    refine le_trans (card_le_card ?_) (card_insert_le a.2 (touched (M.past z t)))
    intro j hj
    obtain ⟨b,hb⟩ := mem_touched.mp hj
    rcases mem_insert.mp hb with h | h
    · exact mem_insert.mpr (.inl (congrArg Prod.snd (Sum.inl.inj h)))
    exact mem_insert.mpr (.inr (mem_touched.mpr ⟨b,h⟩))

def spot (y : Addr n) (d : Bool) : Input n :=
  diag y (fun u => if u = y then d else false)

def prediction (t : ℕ) (s : S) (y : Addr n) : Bool :=
  M.response t s (spot y false)

theorem compatible (z : Input n) (t : ℕ) (y : Addr n)
    (h : ∀ b k, Sum.inl (b,k) ∈ M.past z t → z (.inl (b,k)) = y k) :
    task (M.splice z t (spot y (z (.inr y)))) = z (.inr y) := by
  have e (b : Bool) : row (M.splice z t (spot y (z (.inr y)))) b = y := by
    funext j
    unfold row splice
    split
    · exact h b j ‹_›
    · rfl
  rw [task, e, e, if_pos rfl]
  simp [splice, spot, diag]

theorem incompatible (z : Input n) (t : ℕ) (y : Addr n) (d : Bool)
    (h : ∃ b k, Sum.inl (b,k) ∈ M.past z t ∧ z (.inl (b,k)) ≠ y k) :
    task (M.splice z t (spot y d)) = task (M.splice z t (spot y false)) := by
  obtain ⟨b,k,hp,ne⟩ := h
  have e (u : Bool) : row (M.splice z t (spot y d)) u =
      row (M.splice z t (spot y false)) u := by
    funext l
    simp [row, splice, spot, diag]
  rw [task, task, e, e]
  split
  · rename_i eq
    have miss : row (M.splice z t (spot y false)) true ≠ y := by
      intro hy
      have hb : row (M.splice z t (spot y false)) b = y := by
        cases b
        · exact eq.trans hy
        · exact hy
      apply ne
      simpa [row, splice, hp] using congrFun hb k
    simp [splice, spot, diag] at miss ⊢
    simp [miss]
  · rfl

def positions (t : ℕ) (s : S) := touched (M.seen t s)

def atDiag (V : Table n) (t : ℕ) (a : Addr n) := M.run (diag a V) t

theorem positions_run (ok : M.Valid) (V : Table n) (a : Addr n) {t : ℕ}
    (ht : t ≤ len n) :
    M.positions t (M.atDiag V t a) = touched (M.past (diag a V) t) := by
  rw [positions, atDiag, M.seen_run ok _ ht]

/-- If two different touched restrictions merge, this node predicts the
original table on the entire subcube of the first restriction. Try a
suffix with just one possibly nonzero cell, then use the second history
to show this bit can be zeroed out without changing the answer. -/
theorem predict_of_merge (ok : M.Valid) (V : Table n) {t : ℕ} (ht : t ≤ len n)
    {s : S} {a c : Addr n}
    (ha : M.atDiag V t a = s) (hc : M.atDiag V t c = s)
    (diff : ∃ j ∈ M.positions t s, a j ≠ c j) (y : Addr n)
    (same : ∀ j ∈ M.positions t s, a j = y j) :
    V y = M.prediction t s y := by
  have hA : M.positions t s = touched (M.past (diag a V) t) :=
    ha ▸ M.positions_run ok V a ht
  have hC : M.positions t s = touched (M.past (diag c V) t) :=
    hc ▸ M.positions_run ok V c ht
  have matched : ∀ b k, Sum.inl (b,k) ∈ M.past (diag a V) t → diag a V (.inl (b,k)) = y k :=
    fun b k h => same k (hA.symm ▸ mem_touched.mpr ⟨b,h⟩)
  obtain ⟨k,hk,ne⟩ := diff
  have mismatch : ∃ b j, Sum.inl (b,j) ∈ M.past (diag c V) t ∧
      diag c V (.inl (b,j)) ≠ y j := by
    have h := same k hk
    rw [hC] at hk
    obtain ⟨b,hb⟩ := mem_touched.mp hk
    exact ⟨b,k,hb,fun he => ne (h.trans he.symm)⟩
  have onA (w) : M.response t s w = task (M.splice (diag a V) t w) := by
    rw [← ha, atDiag, M.response_run ok _ _ ht]
  have onC (w) : M.response t s w = task (M.splice (diag c V) t w) := by
    rw [← hc, atDiag, M.response_run ok _ _ ht]
  calc
    V y = M.response t s (spot y (V y)) := by
      rw [onA]; exact (M.compatible _ _ _ matched).symm
    _ = M.prediction t s y := by
      rw [prediction, onC, onC]
      exact M.incompatible _ _ _ _ mismatch

/-- Histories cannot diverge before a query on a differing coordinate. -/
theorem local_run (ok : M.Valid) (V : Table n) {t : ℕ} (ht : t ≤ len n)
    {a c : Addr n}
    (same : ∀ j ∈ M.positions t (M.atDiag V t a), c j = a j) :
    M.atDiag V t c = M.atDiag V t a := by
  rw [M.positions_run ok V a ht] at same
  apply (M.replay (t := t) (y := diag c V) (z := diag a V) ?_).1
  intro w hw
  cases w with
  | inr => rfl
  | inl p => exact same p.2 (mem_touched.mpr ⟨p.1,hw⟩)

#print axioms seen_run
#print axioms predict_of_merge
#print axioms local_run
end Machine
end FullRead
