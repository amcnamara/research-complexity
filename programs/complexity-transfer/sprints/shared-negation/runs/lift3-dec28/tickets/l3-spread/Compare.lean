import Mathlib.Order.Monotone.Basic

/-! The cutoff z at a position is the last old transcript with
the previous prefix and current bit zero. f is the new tag for this
fixed weight. target is the least active target, or a value above
the entire table for no live flag. -/
namespace SpreadGrid

structure Query where
  z : ℕ
  producer : Bool
  supply : Bool

def fold : List Query → Bool → Bool
  | [], out => out
  | b :: bs, out =>
    (b.producer && b.supply) || ((b.producer || b.supply) && fold bs out)

def valid (f : ℕ → ℕ) (target p sign : ℕ) (out : Bool) : List Query → Prop
  | [] => (out = true ↔ target ≤ f (2*p+sign))
  | b :: bs =>
    (b.producer = true ↔ b.z < p) ∧
    (b.supply = true ↔ target ≤ f (2*b.z+1)) ∧
    (b.producer ≠ b.supply → valid f target p sign out bs)

theorem threshold {f : ℕ → ℕ} (mono : Monotone f)
    {target p sign : ℕ} (bit : sign ≤ 1)
    {out : Bool} {qs : List Query}
    (h : valid f target p sign out qs) :
    fold qs out = true ↔ target ≤ f (2*p+sign) := by
  induction qs with
  | nil => exact h
  | cons b bs ih =>
    obtain ⟨atCut, supply, tail⟩ := h
    by_cases opp : b.producer ≠ b.supply
    · have pass : fold (b :: bs) out = fold bs out := by
        cases he : b.producer <;> cases se : b.supply <;> simp_all [fold]
      rw [pass]
      exact ih (tail opp)
    have same := not_not.mp opp
    cases val : b.producer with
    | false =>
      have off := same.symm.trans val
      have lower : p ≤ b.z := le_of_not_gt (by simpa [val] using atCut)
      have fail : ¬target ≤ f (2*b.z+1) := by simpa [off] using supply
      have bound := mono (show 2*p+sign ≤ 2*b.z+1 by omega)
      have small : ¬target ≤ f (2*p+sign) := fun le => fail (le.trans bound)
      simp [fold, val, off, small]
    | true =>
      have on := same.symm.trans val
      have upper := atCut.mp val
      have win := (supply.mp on).trans (mono (show 2*b.z+1 ≤ 2*p+sign by omega))
      simp [fold, val, on, win]

-- A single comparison for each missing sign. A selected upper
-- level stands for the last code and may occur only once on a
-- strictly descending list.
def code (cap last level : ℕ) := if level ≥ cap then last else level

theorem spacing {cap last top alt chosen δ : ℕ}
    (below : top < cap) (loss : alt + δ ≤ top)
    (minimized : code cap last chosen ≤ code cap last alt) :
    code cap last chosen + δ ≤ code cap last top := by
  have ha : alt < cap := by omega
  simpa [code, Nat.not_le_of_lt below, Nat.not_le_of_lt ha] using
    (Nat.add_le_add_right minimized δ).trans
      (show code cap last alt + δ ≤ top by
        simpa [code, Nat.not_le_of_lt ha] using loss)

theorem high_once {cap last top next : ℕ} (fits : cap ≤ last)
    (descends : code cap last next < code cap last top) :
    next < cap := by
  unfold code at *
  split at descends <;> split at descends <;> omega

#print axioms threshold
#print axioms spacing
#print axioms high_once
end SpreadGrid
