import Std

/-!
Integer block extraction for OR of three copies. S is the number of completed
prefixes after padding. The error cap e can come from a larger, partially
unfinished tree. Votes and ranks use the same list on all inputs.

Gate costs, implementation of the positive comparisons, and the real-weight
extension are separate arguments. No external libraries beyond Std.
-/

namespace Dyadic

variable {X : Type}

def put (v : Nat → X) (i : Nat) (x : X) : Nat → X :=
  fun j => if j = i then x else v j

def ready (g : X → Prop) (z : X) (i : Nat) (v : Nat → X) : Prop :=
  (∀ j, ¬g (v j)) ∧ (∀ j, i ≤ j → v j = z)

def hit (g : X → Prop) (v : Nat → X) : Prop := ∃ i, i < 3 ∧ g (v i)

structure ListBounds (g : X → Prop) (z : X) (S e : Nat)
    (U Y : (Nat → X) → Nat) : Prop where
  bounded : ∀ v, U v ≤ S
  across : ∀ v i x, v i = z → U v ≤ U (put v i x)
  yes : ∀ v, hit g v → S ≤ Y v + e
  no : ∀ v, ¬hit g v → Y v ≤ e

/-- The right side is one threshold of the sum of all odd cuts, restricted
to one new block. The threshold does not vary with the new block. -/
def extracts (g : X → Prop) (z : X) (S e : Nat)
    (U Y : (Nat → X) → Nat) : Prop :=
  ∃ i v, i < 3 ∧ ready g z i v ∧
    ∀ x, g x ↔ U v + S ≤ U (put v i x) + Y (put v i x) + e

variable {g : X → Prop} {z : X} {S e : Nat} {U Y : (Nat → X) → Nat}

theorem advance (b : ListBounds g z S e U Y) (miss : ¬extracts g z S e U Y)
    {i : Nat} (lt : i < 3) {v : Nat → X} (old : ready g z i v) :
    ∃ x, ready g z (i+1) (put v i x) ∧
      U v + S ≤ U (put v i x) + Y (put v i x) + e ∧ Y (put v i x) ≤ e := by
  apply Classical.byContradiction
  intro stuck
  apply miss
  refine ⟨i, v, lt, old, fun x => ⟨?_, ?_⟩⟩
  · intro hx
    have yes := b.yes (put v i x) ⟨i, lt, by simpa [put]⟩
    have inc := b.across v i x (old.2 i (Nat.le_refl i))
    omega
  · intro win
    apply Classical.byContradiction
    intro bad
    have next : ready g z (i+1) (put v i x) := by
      constructor
      · intro j
        by_cases h : j = i
        · simpa [put, h]
        · simpa [put, h] using old.1 j
      · intro j hj
        simp [put, show j ≠ i by omega, old.2 j (by omega)]
    have no : ¬hit g (put v i x) := fun ⟨j, _, p⟩ => next.1 j p
    exact stuck ⟨x, next, win, b.no _ no⟩

/-- At the equality boundary, all three increments and errors are exact. -/
theorem tight (b : ListBounds g z S e U Y) (hz : ¬g z)
    (enough : 3*e ≤ S) (miss : ¬extracts g z S e U Y) :
    S = 3*e ∧ ∃ v0 v1 v2 v3,
      v0 = (fun _ => z) ∧
      (∃ x, v1 = put v0 0 x) ∧ (∃ x, v2 = put v1 1 x) ∧ (∃ x, v3 = put v2 2 x) ∧
      U v0 = 0 ∧ U v1 = e ∧ U v2 = 2*e ∧ U v3 = 3*e ∧
      Y v1 = e ∧ Y v2 = e ∧ Y v3 = e := by
  let v0 : Nat → X := fun _ => z
  have start : ready g z 0 v0 := ⟨fun _ => hz, fun _ _ => rfl⟩
  obtain ⟨x, a, ax, nx⟩ := advance b miss (by decide : 0 < 3) start
  obtain ⟨y, c, ay, ny⟩ := advance b miss (by decide : 1 < 3) a
  obtain ⟨w, _, aw, nw⟩ := advance b miss (by decide : 2 < 3) c
  have bound := b.bounded (put (put (put v0 0 x) 1 y) 2 w)
  refine ⟨by omega, v0, put v0 0 x, put (put v0 0 x) 1 y,
    put (put (put v0 0 x) 1 y) 2 w, rfl, ⟨x,rfl⟩, ⟨y,rfl⟩, ⟨w,rfl⟩, ?_⟩
  omega

theorem extract (b : ListBounds g z S e U Y) (hz : ¬g z)
    (above : 3*e < S) : extracts g z S e U Y := by
  apply Classical.byContradiction
  intro miss
  have eq := (tight b hz (by omega) miss).1
  omega

theorem unfinished (j : Nat) (b : ListBounds g z S (2^j / 3) U Y) (hz : ¬g z)
    (miss : ¬extracts g z S (2^j / 3) U Y) :
    2^j % 3 ≤ 2^j - S := by
  have small : S ≤ 3 * (2^j / 3) :=
    Nat.le_of_not_gt (fun large => miss (extract b hz large))
  omega

theorem leftOver (j : Nat) : 2^j % 3 = 1 ∨ 2^j % 3 = 2 := by
  induction j with
  | zero => decide
  | succ j ih => rw [Nat.pow_succ]; omega

theorem fair (j : Nat) (b : ListBounds g z (2^j) (2^j / 3) U Y) (hz : ¬g z) :
    extracts g z (2^j) (2^j / 3) U Y := by
  apply extract b hz
  have := leftOver j
  omega

#print axioms tight
#print axioms extract
#print axioms unfinished
#print axioms leftOver
#print axioms fair
end Dyadic
