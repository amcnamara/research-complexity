import Std

namespace ResidualVolume

/- h is the radius about the first centre and j is the number of
   flips among the Δ differing positions. -/
theorem overlapCut (h R Δ j : Nat) (far : 4 * R < 4 * h + Δ)
    (inside : h + Δ ≤ R + 2 * j) : Δ ≤ 4 * j := by omega

theorem coveredTooSmall (m W B M : Nat)
    (above : (m+1) * M < B) (covers : B ≤ (m+1) * W) :
    M < W := by
  exact Nat.lt_of_mul_lt_mul_left (Nat.lt_of_lt_of_le above covers)

/- T is (m+1) K 512^e v_R.  Intersection sum I and the sum V of
   the K' volumes are expressed in integer units. -/
theorem noLargePacking (T B W V I : Nat)
    (bucket : B ≤ 2 * T) (miss : W < 2 * B)
    (many : 16 * T ≤ V)
    (smallIntersections : 2 * I ≤ V) (union : V ≤ W + I) :
    False := by omega

variable {X : Type}
abbrev Gate (X : Type) := X → Prop
def layer (A B F : Gate X) : Gate X := fun x => A x ∨ (B x ∧ F x)

structure Step (P N P' N' A B : Gate X) : Prop where
  first : ∀ x, P x → ¬ P' x → A x
  zero : ∀ x, N x → ¬ A x
  one : ∀ x, P x → B x
  second : ∀ x, N x → B x → N' x

/- Simultaneously track an arbitrary terminal gate F matching the
   later promise, with unrestricted answers on the remaining rows. -/
def Bound (P N U V F : Gate X) : Prop :=
  (∀ x, P x → ¬ U x → F x) ∧ (∀ x, N x → F x → V x)

theorem join (P N P' N' A B U V F : Gate X)
    (step : Step P N P' N' A B) (sub : Bound P' N' U V F) :
    Bound P N U V (layer A B F) := by
  constructor
  · intro x hp out
    by_cases keep : P' x
    · exact Or.inr ⟨step.one x hp, sub.1 x keep out⟩
    · exact Or.inl (step.first x hp keep)
  · intro x hn passed
    rcases passed with h|⟨hb,hf⟩
    · exact False.elim (step.zero x hn h)
    · exact sub.2 x (step.second x hn hb) hf

def cascade (A B : Nat → Gate X) (c : Gate X) : Nat → Nat → Gate X
  | 0, _ => c
  | t+1, i => layer (A i) (B i) (cascade A B c t (i+1))

theorem across (P N A B : Nat → Gate X) (U V c : Gate X) (t i : Nat)
    (steps : ∀ j, i ≤ j → j < i + t →
      Step (P j) (N j) (P (j+1)) (N (j+1)) (A j) (B j))
    (endGate : Bound (P (i+t)) (N (i+t)) U V c) :
    Bound (P i) (N i) U V (cascade A B c t i) := by
  induction t generalizing i with
  | zero => exact endGate
  | succ t ih =>
    rw [cascade]
    apply join _ _ _ _ _ _ _ _ _ (steps i (Nat.le_refl i) (by omega))
    apply ih
    · intro j h1 h2
      exact steps j (by omega) (by omega)
    · rw [show i + 1 + t = i + (t+1) by omega]
      exact endGate

theorem twoOutputs (P N A B : Nat → Gate X) (t : Nat)
    (steps : ∀ j, j < t →
      Step (P j) (N j) (P (j+1)) (N (j+1)) (A j) (B j)) :
    Bound (P 0) (N 0) (P t) (fun _ => False)
      (cascade A B (fun _ => False) t 0) ∧
    Bound (P 0) (N 0) (fun _ => False) (N t)
      (cascade A B (fun _ => True) t 0) := by
  constructor
  · apply across
    · exact fun j _ hj => steps j (by omega)
    · simp [Bound]
  · apply across
    · exact fun j _ hj => steps j (by omega)
    · simp [Bound]

#print axioms overlapCut
#print axioms coveredTooSmall
#print axioms noLargePacking
#print axioms join
#print axioms across
#print axioms twoOutputs
end ResidualVolume
