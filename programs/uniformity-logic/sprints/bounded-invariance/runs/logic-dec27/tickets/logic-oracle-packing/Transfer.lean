import Std.Tactic

/- Finite arithmetic for realization.md, Lean 4.19.0. -/
namespace Packing

def idx (b n : Nat) := (n + 2) ^ (b + 3)
def mid (b n : Nat) := idx b n + (idx b (n+1) - idx b n) / 2

theorem indexGap (b n C : Nat) (hn : 2*C ≤ n) :
    idx b n + 2 * (C * (n+3)^b + 1) ≤ idx b (n+1) := by
  have grow := Nat.pow_le_pow_left (show n+2 ≤ n+3 by omega) (b+2)
  have h := Nat.mul_le_mul_right (n+2) grow
  have hp : 0 < (n+3)^b := Nat.pow_pos (by omega)
  have hm : 2*C+2 ≤ (n+3)*(n+3) :=
    Nat.le_trans (by omega : 2*C+2 ≤ n+3) (Nat.le_mul_of_pos_right _ (by omega))
  have hspace := Nat.mul_le_mul_left ((n+3)^b) hm
  rw [Nat.mul_add, ← Nat.mul_assoc, Nat.mul_comm ((n+3)^b) 2,
      Nat.mul_assoc 2, Nat.mul_comm ((n+3)^b) C, ← Nat.mul_assoc _ (n+3) (n+3),
      ← Nat.pow_succ, ← Nat.pow_succ] at hspace
  rw [show b.succ.succ = b+2 from rfl] at hspace
  unfold idx
  rw [Nat.pow_succ (n+2) (b+2), Nat.pow_succ (n+3) (b+2)]
  rw [show (n+3)^(b+2)*(n+3) = (n+3)^(b+2)*(n+2) + (n+3)^(b+2)
      from Nat.mul_succ _ (n+2)]
  omega

theorem orderedGap (l r : Nat → Nat) (span : ∀ j, l j ≤ r j)
    (sep : ∀ j, r j < l (j+1)) (i j : Nat) (h : i < j) :
    r i + (j - i) ≤ l j := by
  induction j with
  | zero => omega
  | succ j ih =>
    have after := sep j
    have within := span j
    by_cases hij : i < j
    · have := ih hij
      omega
    · have : i = j := by omega
      subst i
      omega

theorem margins (l r : Nat → Nat) (span : ∀ j, l j ≤ r j)
    (sep : ∀ j, r j < l (j+1)) (b n C : Nat) (hn : 2*C ≤ n) :
    r (idx b n) + C * (n+3)^b < l (mid b n) ∧
    r (mid b n) + C * (n+3)^b < l (idx b (n+1)) := by
  have gap := indexGap b n C hn
  have midDef : mid b n = idx b n + (idx b (n+1) - idx b n)/2 := rfl
  have left := orderedGap l r span sep (idx b n) (mid b n) (by omega)
  have right := orderedGap l r span sep (mid b n) (idx b (n+1)) (by omega)
  omega

theorem transfer (l r : Nat → Nat) (span : ∀ j, l j ≤ r j)
    (sep : ∀ j, r j < l (j+1)) (b n C : Nat) (hn : 2*C ≤ n)
    (t time : Nat) (lo : r (idx b t) ≤ time + C * (t+2)^b)
    (hi : time ≤ r (idx b t) + C * (t+2)^b) :
    (t ≤ n → time < l (mid b n)) ∧ (n < t → r (mid b n) < time) := by
  have ordered : ∀ i j, i ≤ j → r i ≤ r j := by
    intro i j h
    rcases Nat.eq_or_lt_of_le h with eq | lt
    · exact Nat.le_of_eq (congrArg r eq)
    · have := orderedGap l r span sep i j lt
      have := span j
      omega
  constructor
  · intro h
    have monotone : idx b t ≤ idx b n :=
      Nat.pow_le_pow_left (by omega : t+2 ≤ n+2) _
    have := ordered _ _ monotone
    have maxErr := Nat.mul_le_mul_left C (Nat.pow_le_pow_left (by omega : t+2 ≤ n+3) b)
    have left := (margins l r span sep b n C hn).1
    omega
  · intro h
    cases t with
    | zero => omega
    | succ u =>
      have right := (margins l r span sep b u C (by omega)).2
      have monotone : idx b n ≤ idx b u :=
        Nat.pow_le_pow_left (by omega : n+2 ≤ u+2) _
      have next : idx b (n+1) ≤ idx b (u+1) :=
        Nat.pow_le_pow_left (by omega : n+1+2 ≤ u+1+2) _
      have gap := indexGap b n C hn
      have mm : mid b n ≤ mid b u := by
        unfold mid
        omega
      have middleEnd := span (idx b (u+1))
      rw [show u+1+2 = u+3 from rfl] at lo
      have := ordered _ _ mm
      omega

#print axioms transfer
end Packing

namespace Countdown

/-- Bits are stored least significant first, including high zero padding. -/
def value : List Bool → Nat
  | [] => 0
  | b :: xs => (if b then 1 else 0) + 2 * value xs

def ones : List Bool → Nat
  | [] => 0
  | b :: xs => (if b then 1 else 0) + ones xs

/-- None is the final scan to the upper blank. Some returns new bits and borrows. -/
def scan : List Bool → Option (List Bool × Nat)
  | [] => none
  | true :: xs => some (false :: xs, 0)
  | false :: xs =>
    match scan xs with
    | none => none
    | some (ys, z) => some (true :: ys, z+1)

theorem noStep (xs : List Bool) (h : scan xs = none) :
    value xs = 0 ∧ ones xs = 0 := by
  induction xs with
  | nil => exact ⟨rfl, rfl⟩
  | cons b xs ih =>
    cases b with
    | true => simp [scan] at h
    | false =>
      cases hs : scan xs with
      | some p => simp [scan, hs] at h
      | none => simp [value, ones, (ih hs).1, (ih hs).2]

theorem oneStep (xs ys : List Bool) (z : Nat) (h : scan xs = some (ys, z)) :
    value xs = value ys + 1 ∧ ones ys + 1 = ones xs + z ∧ xs.length = ys.length := by
  induction xs generalizing ys z with
  | nil => simp [scan] at h
  | cons b xs ih =>
    cases b with
    | true =>
      simp only [scan, Option.some.injEq, Prod.mk.injEq] at h
      rcases h with ⟨rfl, rfl⟩
      simp [value, ones, Nat.add_comm]
    | false =>
      cases hs : scan xs with
      | none => simp [scan, hs] at h
      | some p =>
        obtain ⟨tail, j⟩ := p
        obtain ⟨hv, ho, hl⟩ := ih tail j hs
        simp only [scan, hs, Option.some.injEq, Prod.mk.injEq] at h
        rcases h with ⟨rfl, rfl⟩
        simp [value, ones, hl]
        omega

inductive Wait : List Bool → Nat → Prop where
  | final {xs} : scan xs = none → Wait xs (xs.length + 1)
  | step {xs ys z ticks} :
    scan xs = some (ys,z) → Wait ys ticks → Wait xs (2*z + 2 + ticks)

theorem terminates (xs : List Bool) : ∃ ticks, Wait xs ticks := by
  suffices ∀ n ys, value ys = n → ∃ ticks, Wait ys ticks from this _ xs rfl
  intro n
  induction n with
  | zero =>
    intro ys hy
    cases h : scan ys with
    | none => exact ⟨_, .final h⟩
    | some p =>
      obtain ⟨us, z⟩ := p
      have := (oneStep ys us z h).1
      omega
  | succ n ih =>
    intro ys hy
    cases h : scan ys with
    | none => exact ⟨_, .final h⟩
    | some p =>
      obtain ⟨us, z⟩ := p
      have := (oneStep ys us z h).1
      obtain ⟨ticks, ht⟩ := ih us (by omega)
      exact ⟨_, .step h ht⟩

theorem waitExact {xs ticks} (hw : Wait xs ticks) :
    ticks + 2 * ones xs = 4 * value xs + xs.length + 1 := by
  induction hw with
  | @final xs h =>
    obtain ⟨hv, ho⟩ := noStep xs h
    omega
  | @step xs ys z ticks h _ ih =>
    obtain ⟨hv, ho, hl⟩ := oneStep xs ys z h
    omega

theorem countBound (xs : List Bool) : ones xs ≤ xs.length := by
  induction xs with
  | nil => exact Nat.le_refl 0
  | cons b xs ih =>
    cases b <;> simp [ones] <;> omega

theorem waitError (H : Nat) (xs : List Bool) (hv : value xs = H/4) :
    ∃ ticks, Wait xs ticks ∧ ticks ≤ H + xs.length + 3 ∧ H ≤ ticks + xs.length + 3 := by
  obtain ⟨ticks, hw⟩ := terminates xs
  have := countBound xs
  have := waitExact hw
  exact ⟨ticks, hw, by omega, by omega⟩

#print axioms waitExact
#print axioms waitError
end Countdown
