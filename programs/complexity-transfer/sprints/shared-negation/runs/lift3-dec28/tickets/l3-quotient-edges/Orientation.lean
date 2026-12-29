import Mathlib.Data.Nat.Basic

namespace QuotientEdges

/-- On the common arguments opposite orientations are incomparable.
    Only the old one-outputs have to persist. -/
theorem orientation {A : Type} (f : A → Bool) (t u : Bool)
    (both : ∀ b, ∃ a, f a = b)
    (preserve : ∀ a, (t ^^ f a) = true → (u ^^ f a) = true) :
    t = u := by
  obtain ⟨a,ha⟩ := both (!t)
  have h := preserve a
  rw [ha] at h
  cases t <;> cases u <;> simp_all

/-- Changing the choice of generating colors translates the constant. -/
theorem flip (f t u z : Bool)
    (same : (t ^^ f) = (u ^^ (f ^^ z))) : u = (t ^^ z) := by
  cases f <;> cases t <;> cases u <;> cases z <;> simp_all

/-- Sum the charges of the changing steps in any increasing chain. -/
theorem transcript (word : ℕ → ℕ) (Y : ℕ → ℕ) (change : ℕ → ℕ)
    (n : ℕ)
    (asc : ∀ i < n, word i ≤ word (i+1))
    (stable : ∀ i < n, word i = word (i+1) → Y i = Y (i+1))
    (init : change 0 = 0)
    (step : ∀ i < n, change (i+1) = change i + if Y i = Y (i+1) then 0 else 1) :
    word 0 + change n ≤ word n := by
  induction n with
  | zero => simp [init]
  | succ n ih =>
    have old := ih (fun i h => asc i (by omega)) (fun i h => stable i (by omega))
      (fun i h => step i (by omega))
    have a := asc n (by omega)
    have b := stable n (by omega)
    rw [step n (by omega)]
    split <;> omega

/-- Centroid branch sum, after clearing the denominator of expansion
    and writing h*n and h*mass as integer weights. -/
theorem projected (total mass tree extra : ℕ)
    (branches : total ≤ mass + tree + 2*extra)
    (small : 2*(mass + tree) ≤ total) :
    total ≤ 4*extra := by omega

#print axioms orientation
#print axioms flip
#print axioms transcript
#print axioms projected

end QuotientEdges
