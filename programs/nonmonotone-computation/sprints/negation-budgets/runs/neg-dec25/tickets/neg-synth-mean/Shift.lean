import Std

namespace ErrorShift

/-- w is vertex weight and k is the selected layer. v means the target
    agrees with even parity. x marks the moved point and y its successors. -/
def score (w k : Nat) (v x y : Bool) : Nat :=
  if v then
    if w < k ∨ x = true then w+1
    else if w = k ∨ y = true then w else w-1
  else w

theorem adjacent (w k : Nat) (v x y v' x' y' : Bool)
    (touch : x = true → y' = true) :
    score w k v x y ≤ score (w+1) k v' x' y' := by
  unfold score
  cases x <;> cases y' <;> simp_all <;> repeat' split
  all_goals omega

theorem range (w k n : Nat) (v x y : Bool) (hw : w ≤ n) (hk : k ≤ n)
    (below : x = true → w < n) :
    score w k v x y ≤ n ∧ w ≤ score w k v x y + 1 ∧ score w k v x y ≤ w+1 := by
  unfold score
  cases x <;> simp_all <;> repeat' split
  all_goals omega

theorem wrong (w k : Nat) (v x y : Bool) (cx : x = true → w = k)
    (cy : y = true → w = k + 1) :
    score w k v x y % 2 ≠ (w + v.toNat) % 2 ↔
    v = true ∧ ((w = k ∧ x = false) ∨ y = true) := by
  cases v <;> cases x <;> cases y <;> simp [score] at * <;> (repeat' split) <;> omega

/-- Each shifted slot at the test vertex contributes its ordinary error
    minus a departure plus an arrival. L records which slots were shifted. -/
def count {α : Type} (p : α → Bool) (L : List α) := (L.filter p).length

theorem balance {α : Type} (layer out incoming : α → Bool) (L : List α)
    (same : ∀ a, out a = true → layer a = true)
    (next : ∀ a, incoming a = true → layer a = false) :
    count (fun a => (layer a && !out a) || incoming a) L + count out L =
      count layer L + count incoming L := by
  unfold count
  induction L with
  | nil => rfl
  | cons a L ih =>
    have h := same a
    have g := next a
    simp only [List.filter_cons]
    cases e : layer a <;> cases f : out a <;> cases i : incoming a <;>
      simp [e, f, i] at h g ⊢ <;> omega

/-- For one special vertex, all arriving path slots depart again.
    The root gets a separate slot, included in the recurrence. -/
theorem load {α : Type} (layer out incoming : α → Bool) (L : List α)
    (same : ∀ a, out a = true → layer a = true)
    (next : ∀ a, incoming a = true → layer a = false)
    (base ordinary unit root : Nat)
    (allocation : ordinary + unit * count layer L = base + unit * root)
    (paths : count out L = root + count incoming L) :
    ordinary + unit * count (fun a => (layer a && !out a) || incoming a) L = base := by
  have h := congrArg (fun n => unit * n) (balance layer out incoming L same next)
  dsimp only at h
  rw [paths, Nat.mul_add, Nat.mul_add unit root,
    Nat.mul_add unit (count layer L)] at h
  omega

#print axioms adjacent
#print axioms range
#print axioms wrong
#print axioms balance
#print axioms load
end ErrorShift
