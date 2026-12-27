import Std

/- One tape, with a fixed common sequence of transition claims. Control,
   head positions and their bounds are checked separately on each pass. -/
namespace LogCross

structure Request (α : Type) where
  cell : Nat
  seen : α
  put : α

def change {α : Type} (tape : Nat → α) (e : Request α) (i : Nat) : α :=
  if i = e.cell then e.put else tape i

def checks {α : Type} (keep : Nat → Prop) [DecidablePred keep]
    (tape : Nat → α) : List (Request α) → Prop
  | [] => True
  | e :: es => (keep e.cell → tape e.cell = e.seen) ∧
      checks keep (if keep e.cell then change tape e else tape) es

theorem projection {α : Type} (keep : Nat → Prop) [DecidablePred keep]
    (es : List (Request α)) (a b : Nat → α)
    (agree : ∀ i, keep i → a i = b i) :
    checks keep a es ↔ checks keep b es := by
  induction es generalizing a b with
  | nil => simp [checks]
  | cons e es ih =>
    simp only [checks]
    apply and_congr
    · exact ⟨fun h he => (agree _ he).symm.trans (h he),
             fun h he => (agree _ he).trans (h he)⟩
    · apply ih
      intro i hi
      by_cases he : keep e.cell
      · simp [he, change, agree i hi]
      · simp [he, agree i hi]

theorem sharedReads {α : Type} {r : Nat} (part : Nat → Fin r)
    (es : List (Request α)) (a : Nat → α) :
    checks (fun _ => True) a es ↔
      ∀ j, checks (fun i => part i = j) a es := by
  induction es generalizing a with
  | nil => simp [checks]
  | cons e es ih =>
    have next (j : Fin r) :
        checks (fun i => part i = j)
          (if part e.cell = j then change a e else a) es ↔
        checks (fun i => part i = j) (change a e) es := by
      apply projection
      intro i hi
      by_cases hj : part e.cell = j
      · simp [hj]
      · have hn : i ≠ e.cell := by
          intro he
          exact hj (he ▸ hi)
        simp [hj, change, hn]
    simp only [checks, if_true, true_implies, ih, next]
    exact ⟨fun h j => ⟨fun _ => h.1, h.2 j⟩,
      fun h => ⟨(h (part e.cell)).1 rfl, fun j => (h j).2⟩⟩

theorem paidReturns (l : Nat) (hl : 0 < l) :
    0 < (l+1)/2 ∧ (l+1)/2 + ((l+1)/2 - 1) ≤ l ∧ l ≤ 2*((l+1)/2) := by
  omega

theorem withinPasses {l c i : Nat} (hl : 0 < l) (hc : 0 < c)
    (hi : i < c*l^3) : i / (2*c*l^2) < (l+1)/2 := by
  have hp : 0 < 2*c*l^2 := Nat.mul_pos (Nat.mul_pos (by decide) hc) (Nat.pow_pos hl)
  apply (Nat.div_lt_iff_lt_mul hp).mpr
  have h := Nat.mul_le_mul_right (c*l^2) (paidReturns l hl).2.2
  apply Nat.lt_of_lt_of_le hi
  simpa [Nat.pow_succ, Nat.mul_comm, Nat.mul_assoc, Nat.mul_left_comm] using h

#print axioms sharedReads
#print axioms withinPasses
#print axioms paidReturns
end LogCross
