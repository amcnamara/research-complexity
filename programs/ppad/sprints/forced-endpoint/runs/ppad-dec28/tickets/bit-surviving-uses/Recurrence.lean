import Walk

namespace Survivor
open Function
variable {I : Type} {d u B : Nat} {S : Map I}
    {v w : Nat → Word I}

/-- The three permitted ways of continuing a coordinate after the
    initial. Ordinary walks use the first clause with h=1. -/
def rule (S : Map I) (v w : Nat → Word I) (d u B t : Nat) (i : I) :=
  (∃ h j b, 0 < h ∧ h ≤ B ∧ delay v d u h i j b ∧
    w t i = (w (t-h) j ^^ b)) ∨
  (∃ h r j a b, r < h ∧ h ≤ B ∧ delay v d u h i j a ∧ delay v d u r i j b ∧
    w t i = (w (t-(h-r)) i ^^ (b ^^ a))) ∨
  w t i = S (w (t-1)) i

theorem predicts (fwd : ∀ t, d ≤ t → t < u → S (v t) = v (t+1))
    (initial : ∀ t, d ≤ t → t ≤ d+B → w t = v t)
    (step : ∀ t, d+B < t → t ≤ u → ∀ i, rule S v w d u B t i)
    (t : Nat) (lo : d ≤ t) (hi : t ≤ u) : w t = v t := by
  induction t using Nat.strong_induction_on with
  | h t ih =>
    by_cases young : t ≤ d+B
    · exact initial t lo young
    funext i
    rcases step t (by omega) hi i with
      ⟨h,j,b,pos,small,run,eq⟩ | ⟨h,r,j,a,b,lt,small,run1,run2,eq⟩ | eq
    · rw [eq,ih (t-h) (by omega) (by omega) (by omega), run t (by omega) hi]
    · rw [eq,ih (t-(h-r)) (by omega) (by omega) (by omega),
        (signedPeriod run1 run2 lt).2 t (by omega) hi]
    · rw [eq,ih (t-1) (by omega) (by omega) (by omega),
        fwd (t-1) (by omega) (by omega),Nat.sub_add_cancel (by omega : 1 ≤ t)]

def valid (S P : Map I) (w : Nat → Word I) (t : Nat) :=
  S (w t) = w (t+1) ∧ P (w (t+1)) = w t

/-- At the first bad equation the current word is the true path word,
    with at most d further successful steps. -/
theorem firstFailure {P : Map I} {L b : Nat}
    (room : 2*d ≤ L)
    (path : ∀ t < L, valid S P v t)
    (sink : ¬tail S P (v L))
    (middle : ∀ t, d ≤ t → t ≤ L-d → w t = v t)
    (bd : d ≤ b)
    (ok : ∀ t, d ≤ t → t < b → valid S P w t)
    (miss : ¬valid S P w b) :
    L-d ≤ b ∧ b ≤ L ∧ w b = v b ∧ L-b ≤ d := by
  have through : ∀ t, d ≤ t → t ≤ b → t ≤ L → w t = v t := by
    intro t
    induction t using Nat.strong_induction_on with
    | h t ih =>
      intro lo before last
      by_cases eq : t = d
      · exact middle t lo (by omega)
      have prev := ih (t-1) (by omega) (by omega) (by omega) (by omega)
      have s := (ok (t-1) (by omega) (by omega)).1
      have f := (path (t-1) (by omega)).1
      rw [prev,f,Nat.sub_add_cancel (by omega : 1 ≤ t)] at s
      exact s.symm
  have upper : b ≤ L := by
    by_contra late
    have h := ok L (by omega) (by omega)
    apply sink
    unfold tail
    rw [← through L (by omega) (by omega) le_rfl,h.1,h.2]
  have lower : L-d ≤ b := by
    by_contra early
    apply miss
    unfold valid
    rw [middle b bd (by omega),middle (b+1) (by omega) (by omega)]
    exact path b (by omega)
  exact ⟨lower,upper,through b bd le_rfl upper,by omega⟩

#print axioms predicts
#print axioms firstFailure
end Survivor
