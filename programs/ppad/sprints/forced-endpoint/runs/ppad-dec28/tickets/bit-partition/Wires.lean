import Std

/- The permutation block. "p" maps output positions to input positions. -/
namespace WirePartition
variable {I : Type} [DecidableEq I]
abbrev Block (I : Type) := I → Bool

def unitAt (i : I) : Block I := fun k => decide (k = i)
def zeroes : Block I := fun _ => false

structure V (I : Type) where
  c : Bool
  t : Block I
  w : Block I
  f : Block I
  r : Block I

def s : V I := ⟨false, zeroes, zeroes, zeroes, zeroes⟩
def u (i : I) : V I := ⟨false, unitAt i, zeroes, zeroes, zeroes⟩
def v (i j : I) : V I := ⟨true, unitAt i, zeroes, zeroes, unitAt j⟩

def S (i j : I) (a : V I) : V I :=
  ⟨a.t i, unitAt i, zeroes, zeroes, fun k => a.t i && unitAt j k⟩

def P (p : I → I) (a : V I) : V I :=
  ⟨false, fun k => a.r (p k), zeroes, zeroes, zeroes⟩

def Injects (p : I → I) : Prop := ∀ i k, p i = p k → i = k

theorem first (i j : I) (p : I → I) : P p s = s ∧ S i j s = u i ∧
    u i ≠ s ∧ P p (u i) = s ∧ S i j (u i) = v i j := by
  refine ⟨rfl, rfl, ?_, rfl, ?_⟩
  · intro h
    have bad := congrArg (fun a => a.t i) h
    simp [u, s, unitAt, zeroes] at bad
  · simp [S, v, u, unitAt]
    rfl

theorem tails (i j : I) (p : I → I) (hp : Injects p) (a : V I) :
    P p (S i j a) = a ↔ a = s ∨ (a = u i ∧ p i = j) := by
  have good (h : p i = j) (k : I) : unitAt j (p k) = unitAt i k := by
    have equiv : p k = j ↔ k = i :=
      ⟨fun hk => hp _ _ (hk.trans h.symm), fun e => e.symm ▸ h⟩
    simp only [unitAt, equiv]
  constructor
  · intro h
    cases e : a.t i with
    | false =>
      left
      rw [← h]
      simp only [P, S, e, Bool.false_and]
      rfl
    | true =>
      have hit := congrArg (fun b => b.t i) h
      simp [S, P, e, unitAt] at hit
      right
      refine ⟨h.symm.trans ?_, hit⟩
      simp only [S, P, e, Bool.true_and, good hit]
      rfl
  · rintro (rfl | ⟨rfl, h⟩)
    · rfl
    · rw [(first i j p).2.2.2.2]
      simp only [P, v, good h]
      rfl

-- Two permutations giving the same column of answers must agree everywhere.
omit [DecidableEq I] in
theorem columns (p q : I → I) (h : ∀ i j, p i = j ↔ q i = j) : p = q := by
  funext i
  exact ((h i (p i)).mp rfl).symm

#print axioms first
#print axioms tails
#print axioms columns
end WirePartition
