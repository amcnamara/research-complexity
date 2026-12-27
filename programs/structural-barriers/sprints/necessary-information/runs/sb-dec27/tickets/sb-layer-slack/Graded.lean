import Volume

/-! Graded diagonal executions. A gate's rank and its set of already
queried table cells are fixed by the gate. The full-domain argument for
this hypothesis is in proof.md. Address steps may use the entire index.
Table steps may inspect only the bit at the gate's stated coordinate. -/

namespace Slack
open Finset

variable {I V : Type} {n L : ℕ}

structure Program (n L : ℕ) (I V : Type) [DecidableEq I] where
  start : V
  stop : V
  rank : V → ℕ
  read : V → Finset I
  wire : V → Option I
  addrStep : V → I → V
  dataStep : V → Bool → V
  output : V → Bool
  path : (I → Bool) → I → ℕ → V
  pos : (I → Bool) → I → I → ℕ
  initial : ∀ x i, path x i 0 = start
  final : ∀ x i t, L < t → path x i t = stop
  ranked : ∀ x i t, t ≤ L → rank (path x i t) = t
  step : ∀ x i t, t < L → path x i (t+1) =
    match wire (path x i t) with
    | none => addrStep (path x i t) i
    | some j => dataStep (path x i t) (x j)
  once : ∀ x i j, pos x i j < L
  lookup : ∀ x i t j, t < L → (wire (path x i t) = some j ↔ pos x i j = t)
  seen : ∀ x i t j, j ∈ read (path x i t) ↔ pos x i j < t
  addrCount : ∀ x i, ((range L).filter (fun t => wire (path x i t) = none)).card ≤ 2*n

namespace Program
variable [DecidableEq I] (P : Program n L I V)
def addresses (x : I → Bool) (i : I) :=
  (range L).filter fun t => P.wire (P.path x i t) = none

theorem monotone (x : I → Bool) (i : I) {s t : ℕ} (hst : s ≤ t) :
    P.read (P.path x i s) ⊆ P.read (P.path x i t) :=
  fun j hj => (P.seen x i t j).mpr (((P.seen x i s j).mp hj).trans_le hst)

theorem progress (x : I → Bool) (i : I) (s t : ℕ) :
    (P.read (P.path x i t) \ P.read (P.path x i s)).card ≤ t-s := by
  rw [← Nat.card_Ico]
  apply card_le_card_of_injOn (P.pos x i)
  · intro j hj
    have h := mem_sdiff.mp hj
    exact mem_Ico.mpr ⟨le_of_not_gt ((P.seen x i s j).not.mp h.2), (P.seen x i t j).mp h.1⟩
  intro j _ k _ he
  have a := (P.lookup x i _ j (P.once x i j)).mpr rfl
  have b := (P.lookup x i _ k (P.once x i j)).mpr he.symm
  exact Option.some.inj (a.symm.trans b)

/-- A table-only walk for a fixed table, starting at any vertex.
Outputs the number of table steps and the first gate after them. -/
def chase (x : I → Bool) : ℕ → V → ℕ × V
  | 0, v => (0, v)
  | k+1, v =>
    match P.wire v with
    | none => (0,v)
    | some j =>
      let q := chase x k (P.dataStep v (x j))
      (q.1+1,q.2)

def distance (x : I → Bool) (v : V) := (P.chase x (L-P.rank v) v).1
def leave (x : I → Bool) (v : V) := (P.chase x (L-P.rank v) v).2

theorem chase_ok (x : I → Bool) (i : I) (s k : ℕ) (h : s+k = L) :
    let z := P.chase x k (P.path x i s)
    s+z.1 ≤ L ∧ z.2 = P.path x i (s+z.1) ∧
    (s+z.1 = L ∨ s+z.1 ∈ P.addresses x i) ∧
    ∀ a ∈ P.addresses x i, s ≤ a → s+z.1 ≤ a := by
  induction k generalizing s with
  | zero =>
    simp only [chase, Nat.add_zero] at *
    exact ⟨h.le, trivial, Or.inl h, fun _ _ hl => hl⟩
  | succ k ih =>
    have hs : s < L := by omega
    have hx := P.step x i s hs
    rw [chase]
    cases ha : P.wire (P.path x i s) with
    | none =>
      exact ⟨hs.le, rfl, Or.inr (mem_filter.mpr ⟨mem_range.mpr hs, ha⟩),
        fun _ _ hl => hl⟩
    | some j =>
      simp only [ha] at hx
      simp only [← hx]
      have hyp := ih (s+1) (by omega)
      dsimp only at hyp ⊢
      rw [show ∀ u : ℕ, s+(u+1) = s+1+u from fun _ => by omega]
      refine ⟨hyp.1, hyp.2.1, hyp.2.2.1, ?_⟩
      intro a hm hlo
      have : s ≠ a := by
        rintro rfl
        have := (mem_filter.mp hm).2
        rw [ha] at this
        contradiction
      exact hyp.2.2.2 a hm (by omega)

theorem segment (x : I → Bool) (i : I) (s : ℕ) (hs : s ≤ L) :
    let v := P.path x i s
    let t := s + P.distance x v
    t ≤ L ∧ P.leave x v = P.path x i t ∧ (t = L ∨ t ∈ P.addresses x i) ∧
    ∀ a ∈ P.addresses x i, s ≤ a → t ≤ a := by
  dsimp only [leave, distance]
  rw [P.ranked x i _ hs]
  exact P.chase_ok x i s (L-s) (by omega)

theorem next (x : I → Bool) (i : I) (a : ℕ) (ha : a ∈ P.addresses x i)
    (s : ℕ) (hs : s ≤ a) :
    s + P.distance x (P.path x i s) ∈ P.addresses x i ∧
    s + P.distance x (P.path x i s) ≤ a := by
  have hl := mem_range.mp (mem_filter.mp ha).1
  have z := P.segment x i s (by omega)
  have h := z.2.2.2 a ha hs
  exact ⟨z.2.2.1.resolve_left (by dsimp only at *; omega), h⟩

def answer (x : I → Bool) (i : I) := P.output (P.path x i L)

theorem pref {x y : I → Bool} {i : I} {s : ℕ} (hs : s ≤ L)
    (same : ∀ j ∈ P.read (P.path x i s), x j = y j) :
    ∀ t ≤ s, P.path x i t = P.path y i t := by
  intro t ht
  induction t with
  | zero => rw [P.initial, P.initial]
  | succ t ih =>
    have htL : t < L := by omega
    rw [P.step x i t htL, P.step y i t htL, ← ih (by omega)]
    cases h : P.wire (P.path x i t) with
    | none => rfl
    | some j =>
      have eq := (P.lookup x i _ _ htL).mp h
      dsimp only
      rw [same j ((P.seen _ _ _ _).mpr (by omega))]

theorem suff {x y : I → Bool} {i : I} {s : ℕ} (hs : s ≤ L)
    (join : P.path x i s = P.path y i s)
    (same : ∀ j, j ∉ P.read (P.path x i s) → x j = y j) :
    P.answer x i = P.answer y i := by
  unfold answer
  congr 1
  suffices h : ∀ t, s ≤ t → t ≤ L → P.path x i t = P.path y i t from h L hs le_rfl
  intro t ht
  induction t, ht using Nat.le_induction with
  | base => exact fun _ => join
  | succ t he ih =>
    intro hl
    have htL : t < L := by omega
    rw [P.step x i t htL, P.step y i t htL, ← ih htL.le]
    cases h : P.wire (P.path x i t) with
    | none => rfl
    | some j =>
      have eq := (P.lookup x i _ _ htL).mp h
      dsimp only
      rw [same j ((P.seen _ _ _ _).not.mpr (by omega))]

#print axioms segment
#print axioms pref
#print axioms suff
end Program
end Slack
