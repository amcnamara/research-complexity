import Std

/-!
A path certificate for the paired guard lower bound. A includes the
polynomial loss and the putative saving factor in one split. D bounds
the number of colors per weight. Z covers terminal costs and overhead.
The upper successor may reuse its block. The lower successor spends it.
-/
namespace PairPath

variable {V : Type}

structure Ledger (V : Type) where
  M : V → Nat
  R : V → Nat
  S : V → Nat
  steps : V → Nat
  blocks : V → Nat
  split : V → Prop
  upper : V → V
  lower : V → V
  decU : ∀ i, split i → steps (upper i) < steps i
  decL : ∀ i, split i → steps (lower i) < steps i
  keep : ∀ i, split i → blocks (upper i) ≤ blocks i
  spend : ∀ i, split i → blocks (lower i) < blocks i

variable (t : Ledger V) (Z A D G : Nat)

/-- The lower successor can be chosen to maximize the exact cost among
all lower weights. A absorbs their number as well as the rounding loss. -/
def paid (i : V) : Prop :=
  t.M i ≤ A * max Z (max (t.M (t.upper i)) (D * t.M (t.lower i)))

def potential (i : V) := A ^ t.steps i * D ^ t.blocks i * Z

theorem cover (a : 1 ≤ A) (d : 1 ≤ D) (i : V) : Z ≤ potential t Z A D i := by
  have ha : 1 ≤ A ^ t.steps i := Nat.pow_pos a
  have hd : 1 ≤ D ^ t.blocks i := Nat.pow_pos d
  have h : 1 ≤ A ^ t.steps i * D ^ t.blocks i :=
    Nat.mul_le_mul ha hd
  simpa using Nat.mul_le_mul_right Z h

theorem transfer (a : 1 ≤ A) (d : 1 ≤ D) {i j : V} {e : Nat}
    (h : t.steps j < t.steps i) (b : t.blocks j + e ≤ t.blocks i) :
    A * (D^e * potential t Z A D j) ≤ potential t Z A D i := by
  have hs := Nat.pow_le_pow_right a (show t.steps j + 1 ≤ t.steps i from h)
  have hb := Nat.pow_le_pow_right d b
  rw [Nat.pow_succ] at hs
  rw [Nat.pow_add] at hb
  unfold potential
  refine Nat.le_trans (Nat.le_of_eq ?_) (Nat.mul_le_mul_right Z (Nat.mul_le_mul hs hb))
  ac_rfl

theorem descend (a : 1 ≤ A) (d : 1 ≤ D) {i : V} (s : t.split i)
    (localBound : paid t Z A D i)
    (tooBig : potential t Z A D i < t.M i) :
    ∃ j, t.steps j < t.steps i ∧ potential t Z A D j < t.M j := by
  have hu := t.decU i s
  have hl := t.decL i s
  by_cases upper : potential t Z A D (t.upper i) < t.M (t.upper i)
  · exact ⟨_, hu, upper⟩
  by_cases lower : potential t Z A D (t.lower i) < t.M (t.lower i)
  · exact ⟨_, hl, lower⟩
  have up : A * potential t Z A D (t.upper i) ≤ potential t Z A D i := by
    simpa using transfer t Z A D a d (e := 0) hu (t.keep i s)
  have lo : A * (D * potential t Z A D (t.lower i)) ≤ potential t Z A D i := by
    simpa using transfer t Z A D a d (e := 1) hl (t.spend i s)
  have z := Nat.le_trans (Nat.mul_le_mul_left A (cover t Z A D a d (t.upper i))) up
  have u := Nat.le_trans (Nat.mul_le_mul_left A (Nat.le_of_not_gt upper)) up
  have l := Nat.le_trans (Nat.mul_le_mul_left A
    (Nat.mul_le_mul_left D (Nat.le_of_not_gt lower))) lo
  have casesMax (x y : Nat) : max x y = x ∨ max x y = y := by omega
  unfold paid at localBound
  rcases casesMax (t.M (t.upper i)) (D * t.M (t.lower i)) with he | he <;>
    rw [he] at localBound
  · rcases casesMax Z (t.M (t.upper i)) with hz | hz <;> rw [hz] at localBound <;> omega
  · rcases casesMax Z (D * t.M (t.lower i)) with hz | hz <;> rw [hz] at localBound <;> omega

/-- A single excessive root cost forces a split beating the proposed
factor, with no assumption about the number of leaves. -/
theorem expensive (a : 1 ≤ A) (d : 1 ≤ D)
    (terminal : ∀ i, ¬ t.split i → t.M i ≤ Z)
    (charge : ∀ i, t.split i → t.R i ≤ G * t.S i → paid t Z A D i)
    (root : V) (hard : potential t Z A D root < t.M root) :
    ∃ i, t.split i ∧ G * t.S i < t.R i := by
  suffices ∀ n i, t.steps i ≤ n → potential t Z A D i < t.M i →
      ∃ j, t.split j ∧ G * t.S j < t.R j from
    this _ _ (Nat.le_refl _) hard
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro i hi big
    have s : t.split i := by
      apply Classical.byContradiction
      intro stop
      exact Nat.not_lt_of_ge (Nat.le_trans (terminal i stop) (cover t Z A D a d i)) big
    by_cases cheap : t.R i ≤ G * t.S i
    · obtain ⟨j,hj,h⟩ := descend t Z A D a d s (charge i s cheap) big
      exact ih (t.steps j) (by omega) j (Nat.le_refl _) h
    · exact ⟨i,s,Nat.lt_of_not_ge cheap⟩

#print axioms cover
#print axioms transfer
#print axioms descend
#print axioms expensive
end PairPath
