import Std

/-! A free chain of padding words above and below a common section forces
agreement there. Any extremal witness restricting to the section has the
right core projection. No counting or entropy estimates are assumed here. -/
namespace DistanceSection

variable {I J : Type}
abbrev Word (I : Type) := I → Prop

def le (x y : Word I) := ∀ i, x i → y i
def lt (x y : Word I) := le x y ∧ ¬ le y x
def inc (H : Word I → Prop) := ∀ x y, le x y → H x → H y

def chain (c : Nat → Word I) (t : Nat) :=
  ∀ i j, i < j → j ≤ t → lt (c i) (c j)

def heightAtMost (G H : Word I → Prop) (t : Nat) :=
  ∀ c : Nat → Word I, chain c t → ∃ i, i ≤ t ∧ (G (c i) ↔ H (c i))

def pad (x : Word I) (y : Word J) : Word (Sum I J) := Sum.elim x y
def core (z : Word (Sum I J)) : Word I := fun i => z (.inl i)

theorem padChain (x : Word I) {c : Nat → Word J} {t : Nat} (h : chain c t) :
    chain (fun i => pad x (c i)) t := by
  intro i j a b
  obtain ⟨p,q⟩ := h i j a b
  constructor
  · rintro (u | v) w
    · exact w
    · exact p v w
  · exact fun e => q (fun v => e (.inr v))

variable (G H : Word (Sum I J) → Prop) (Q : Word I → Prop)

theorem forced {t : Nat} (height : heightAtMost G H t) (up : inc H)
    (z : Word J) (c d : Nat → Word J) (low : chain c t) (high : chain d t)
    (down : ∀ i, i ≤ t → le (c i) z) (above : ∀ i, i ≤ t → le z (d i))
    (constLo : ∀ x i, i ≤ t → (G (pad x (c i)) ↔ Q x))
    (constHi : ∀ x i, i ≤ t → (G (pad x (d i)) ↔ Q x))
    (x : Word I) : H (pad x z) ↔ Q x := by
  constructor
  · intro yes
    obtain ⟨i,b,e⟩ := height _ (padChain x high)
    apply (constHi x i b).mp
    apply e.mpr
    apply up (pad x z) _ _ yes
    rintro (u | v) w
    · exact w
    · exact above i b v w
  · intro q
    obtain ⟨i,b,e⟩ := height _ (padChain x low)
    apply up _ _ _ (e.mp ((constLo x i b).mpr q))
    rintro (u | v) w
    · exact w
    · exact down i b v w

def minOne (Q : Word I → Prop) (x : Word I) :=
  Q x ∧ ∀ y, le y x → Q y → le x y

def maxZero (Q : Word I → Prop) (x : Word I) :=
  ¬ Q x ∧ ∀ y, le x y → ¬ Q y → le y x

theorem antisym {x y : Word I} (a : le x y) (b : le y x) : x = y := by
  funext i
  exact propext ⟨a i,b i⟩

variable (z : Word J) (agree : ∀ x, H (pad x z) ↔ Q x) (up : inc H)
include agree up

theorem liftMin (x : Word I) (minX : minOne Q x)
    (w : Word (Sum I J)) (small : le w (pad x z)) (yes : H w) :
    core w = x := by
  have lo : le (core w) x := fun i => small (.inl i)
  apply antisym lo
  apply minX.2 _ lo
  apply (agree _).mp
  apply up _ _ _ yes
  rintro (u | v) h
  · exact h
  · exact small (.inr v) h

theorem liftMax (x : Word I) (maxX : maxZero Q x)
    (w : Word (Sum I J)) (big : le (pad x z) w) (no : ¬ H w) :
    core w = x := by
  have lo : le x (core w) := fun i => big (.inl i)
  apply antisym _ lo
  apply maxX.2 _ lo
  intro bad
  apply no
  apply up _ _ _ ((agree _).mpr bad)
  rintro (u | v) h
  · exact h
  · exact big (.inr v) h

#print axioms forced
#print axioms liftMin
#print axioms liftMax
end DistanceSection
