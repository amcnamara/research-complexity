import Mathlib.Data.Nat.Basic

namespace MovingBin

def clip (c : ℕ) (v : ℕ) (full : Prop) := c < v ∨ (c ≤ v ∧ full)

theorem clipBoth (c v : ℕ) (full yes no : Prop)
    (y : yes → c ≤ v ∧ full) (n : no → v ≤ c ∧ ¬ full) :
    (yes → clip c v full) ∧ (no → ¬ clip c v full) := by
  constructor
  · exact fun h => Or.inr (y h)
  · intro h w
    rcases w with w | w
    · exact (not_lt_of_ge (n h).1) w
    · exact (n h).2 w.2

theorem offCell (c v : ℕ) (full : Prop) (diff : v ≠ c) :
    clip c v full ↔ c < v := by
  unfold clip
  exact ⟨fun w => w.elim id (fun a => lt_of_le_of_ne a.1 (Ne.symm diff)), Or.inl⟩

/-- In either branch of the first comparison, one retained count suffices. -/
theorem missed (x y b t : ℕ) (large : 0 < b)
    (small : 4*y ≤ 4*x+b) (big : 4*x ≤ 4*y+b)
    (range : 3*b ≤ t ∧ t ≤ 5*b) :
    (16*x ≤ b → 8*y < t) ∧ (15*b ≤ 16*x → t ≤ 8*y) := by
  omega

/-- Lazy replay: off-cell queries need only be proved off-cell on the
original run. A call's location can be a function of every earlier reply. -/
def play {Q : Type} (ask : List Bool → Q) (oracle : Q → Bool) :
    ℕ → List Bool
  | 0 => []
  | n + 1 => let s := play ask oracle n
             oracle (ask s) :: s

theorem samePlay {Q : Type} (ask : List Bool → Q) (f g : Q → Bool)
    (n : ℕ) (ok : ∀ i < n, f (ask (play ask f i)) = g (ask (play ask f i))) :
    play ask f n = play ask g n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have prev := ih (fun i hi => ok i (Nat.lt_succ_of_lt hi))
    simp only [play]
    rw [ok n (Nat.lt_succ_self n), prev]

/-- The shared threshold before the slot remains unambiguous at a tie. -/
theorem crossCut (l h a b M i j : ℕ) (lo : a ≤ l) (hi : h ≤ b)
    (diff : i < j) (sameL : l < (i+1)*M) (sameR : j*M ≤ h) :
    l < (i+1)*M ∧ (i+1)*M ≤ h ∧ a < (i+1)*M ∧ (i+1)*M ≤ b := by
  have le : (i+1)*M ≤ j*M := Nat.mul_le_mul_right M diff
  omega

#print axioms clipBoth
#print axioms offCell
#print axioms missed
#print axioms samePlay
#print axioms crossCut
end MovingBin
