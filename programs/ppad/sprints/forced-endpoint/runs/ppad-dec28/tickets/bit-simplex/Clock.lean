import Std

/- Finite-support identities for the unary counter and both masks. Nonzero
   means a flag is set. The trace facts used at a reset or hold are explicit. -/
namespace SimplexClock

def wrap (t i : Nat) := t = 0 ∧ i ≠ 0

def phases (z t i o prev next : Nat) : Prop :=
  t ≤ z ∧
  ((t = 0 ∧ i = 0 ∧ prev = 0) ∨ (wrap t i ∧ prev = z) ∨ prev + 1 = t) ∧
  ((t = z ∧ next = 0) ∨ (t = 0 ∧ o = 0 ∧ next = 0) ∨
   (t < z ∧ (t ≥ 1 ∨ o ≠ 0) ∧ next = t + 1))

variable {z t i o prev next j h : Nat}

theorem masks (a : phases z t i o prev next) (hz : 2 ≤ z)
    (hj : 1 ≤ j) (hjz : j ≤ z) :
    (j ≤ prev ↔ j+1 ≤ t ∨ wrap t i) ∧
    (j ≤ next ↔ t < z ∧ ((j = 1 ∧ (1 ≤ t ∨ o ≠ 0)) ∨ (1 < j ∧ j-1 ≤ t))) := by
  unfold phases wrap at a
  unfold wrap
  constructor <;> omega

theorem forward (a : phases z t i o prev next) (hz : 2 ≤ z)
    (hj : 1 ≤ j) (hh : 2 ≤ h) (hjz : j ≤ z) (hhz : h ≤ z)
    {i' o' ob p' n' : Nat} (b : phases z next i' o' p' n')
    (swap : t = z → i' ≠ 0 ∧ o' = ob)
    (hold : t = 0 → o = 0 → i' = i ∧ o' = o) :
    (next < h ↔ t = z ∨ t < h-1) ∧
    (wrap next i' ↔ t = z ∨ (wrap t i ∧ o = 0)) ∧
    (p' < h ↔ t < h ∧ (¬wrap t i ∨ o ≠ 0)) ∧
    (j ≤ n' ↔ ¬(z-1 ≤ t ∧ t < z) ∧
      ((j = 1 ∧ (1 ≤ next ∨ (t = z ∧ ob ≠ 0))) ∨ (1 < j ∧ j-1 ≤ next))) := by
  unfold phases wrap at a b
  unfold wrap
  refine ⟨?_, ?_, ?_, ?_⟩ <;> omega

theorem backward (a : phases z t i o prev next) (hz : 2 ≤ z)
    (hj : 1 ≤ j) (hh : 2 ≤ h) (hjz : j ≤ z) (hhz : h ≤ z)
    {i' o' p' n' : Nat} (b : phases z prev i' o' p' n')
    (start : t = 1 → i' = i ∧ o' ≠ 0)
    (hold : t = 0 → i = 0 → i' = i ∧ o' = o) :
    (j ≤ prev ↔ wrap t i ∨ j+1 ≤ t) ∧
    (wrap prev i' ↔ t = 1 ∧ i ≠ 0) ∧
    (p' < h ↔ (h = z ∧ ¬(t = 1 ∧ i ≠ 0)) ∨
       (h < z ∧ t < h+2 ∧ (2 ≤ t ∨ i = 0))) ∧
    (j ≤ n' ↔ j ≤ t ∨ (j = 1 ∧ i = 0 ∧ o ≠ 0)) := by
  unfold phases wrap at a b
  unfold wrap
  refine ⟨?_, ?_, ?_, ?_⟩ <;> omega

#print axioms masks
#print axioms forward
#print axioms backward

end SimplexClock
