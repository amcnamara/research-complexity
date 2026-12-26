import Std.Tactic

/-!
An unfolded proof. A free leaf models a true constant or ignored input.
The selected branch of an OR can be paired with a free proof using the empty set.
Use a list with each active variable once when interpreting the counts as sizes.
-/

namespace ProofCounts

open Classical
variable {I : Type}
abbrev Mask (I : Type) := I → Prop

noncomputable def size (xs : List I) (p : Mask I) : Nat :=
  (xs.filter (fun i => decide (p i))).length

def either (p q : Mask I) : Mask I := fun i => p i ∨ q i
def both (p q : Mask I) : Mask I := fun i => p i ∧ q i
def fresh (p q : Mask I) : Mask I := fun i => p i ∧ ¬ q i
def empty : Mask I := fun _ => False

theorem step (xs : List I) (p q r t s : Mask I) :
    size xs (fresh (either p q) s) ≤
    size xs (fresh p r) + size xs (fresh q t) + size xs (fresh (either r t) s) := by
  induction xs with
  | nil => simp [size]
  | cons i xs ih =>
    unfold size fresh either at *
    by_cases a : p i <;> by_cases b : q i <;> by_cases c : r i <;>
      by_cases d : t i <;> by_cases e : s i <;> simp [a,b,c,d,e] at * <;> omega

theorem exactStep (xs : List I) (p q e : Mask I) :
    size xs (fresh p (either e q)) + size xs (fresh q (either e p)) +
      size xs (fresh (either (both p (either e q)) (both q (either e p)))
        (both (either p q) e)) =
    size xs (fresh (either p q) e) := by
  induction xs with
  | nil => simp [size]
  | cons i xs ih =>
    unfold size fresh both either at *
    by_cases a : p i <;> by_cases b : q i <;> by_cases c : e i <;>
      simp [a,b,c] at * <;> omega

inductive Proof (I : Type) where
  | free
  | atom (v : I)
  | join (l r : Proof I)

def used : Proof I → Mask I
  | .free => empty
  | .atom v => fun i => i = v
  | .join l r => either (used l) (used r)

-- Child names crossing the two outgoing edges have independent budgets.
inductive Charge (xs : List I) (b : Nat) : Proof I → Mask I → Nat → Prop where
  | free (s : Mask I) : Charge xs b .free s 0
  | atom (i : I) (s : Mask I) :
      Charge xs b (.atom i) s (size xs (fresh (used (.atom i)) s))
  | join {l r : Proof I} {u v : Mask I} {i j : Nat} (s : Mask I)
      (cu : size xs u ≤ b) (cv : size xs v ≤ b)
      (left : Charge xs b l u i) (right : Charge xs b r v j) :
      Charge xs b (.join l r) s (i + j + size xs (fresh (either u v) s))

-- At each child the outside contains the sibling as well as the old context.
def Thin (xs : List I) (b : Nat) : Proof I → Mask I → Prop
  | .free, _ => True
  | .atom _, _ => True
  | .join l r, e =>
      size xs (both (used l) (either e (used r))) ≤ b ∧
      size xs (both (used r) (either e (used l))) ≤ b ∧
      Thin xs b l (either e (used r)) ∧ Thin xs b r (either e (used l))

theorem sound {xs : List I} {b j : Nat} {t : Proof I} {s : Mask I}
    (h : Charge xs b t s j) : size xs (fresh (used t) s) ≤ j := by
  induction h with
  | free => simp [used, empty, fresh, size]
  | atom => exact Nat.le_refl _
  | @join l r u v i j s _ _ _ _ ih ik =>
    exact Nat.le_trans (step xs (used l) (used r) u v s)
      (Nat.add_le_add (Nat.add_le_add ih ik) (Nat.le_refl _))

theorem tight {xs : List I} {b : Nat} (t : Proof I) (e : Mask I)
    (h : Thin xs b t e) :
    Charge xs b t (both (used t) e) (size xs (fresh (used t) e)) := by
  induction t generalizing e with
  | free =>
    have hz : size xs (fresh (used (.free : Proof I)) e) = 0 := by
      simp [used, fresh, empty, size]
    rw [hz]
    exact .free _
  | atom i =>
    have he : fresh (used (.atom i)) e =
        fresh (used (.atom i)) (both (used (.atom i)) e) := by
      funext x
      apply propext
      unfold fresh both
      constructor
      · exact fun hpair => ⟨hpair.1, fun hboth => hpair.2 hboth.2⟩
      · exact fun hpair => ⟨hpair.1, fun he => hpair.2 ⟨hpair.1, he⟩⟩
    rw [he]
    exact .atom _ _
  | join l r ih ik =>
    obtain ⟨cu, cv, hl, hr⟩ := h
    have hjoin := Charge.join (both (used (.join l r)) e) cu cv (ih _ hl) (ik _ hr)
    simp only [used, exactStep] at hjoin
    exact hjoin

#print axioms sound
#print axioms tight

end ProofCounts
