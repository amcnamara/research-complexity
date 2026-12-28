import Std

/- Ranks are consecutive in one finite observation. No rank is fixed
   between different conditionings. -/
namespace BallRanks

def Next (m a b : Nat) : Prop := b = a+1 ∨ (a+1 = m ∧ b = 0)

def rotate (m y a : Nat) : Nat := if a < y then a+m else a

theorem rise {m y a b : Nat} (hy : y < m) (ab : Next m a b) (nb : b ≠ y) :
    rotate m y b = rotate m y a + 1 := by
  unfold rotate
  unfold Next at ab
  split <;> split <;> omega

/-- A nonempty vertical return to a tie meets every observed class.
    The final vertex is not counted. -/
theorem covers (m t y : Nat) (r : Nat → Nat) (hy : y < m) (pos : 0 < t)
    (moves : ∀ i, i < t → Next m (r i) (r (i+1))) (closes : r t = r 0) :
    ∃ i, i < t ∧ r i = y := by
  apply Classical.byContradiction
  intro no
  have avoids : ∀ i, i ≤ t → r i ≠ y := by
    intro i hi e
    by_cases he : i = t
    · rw [he,closes] at e
      exact no ⟨0,pos,e⟩
    · exact no ⟨i,by omega,e⟩
  have lifts : ∀ i, i ≤ t → rotate m y (r i) = rotate m y (r 0) + i := by
    intro i
    induction i with
    | zero => simp
    | succ i ih =>
      intro hi
      rw [rise hy (moves i hi) (avoids (i+1) hi), ih (by omega), Nat.add_assoc]
  have z := lifts t (by omega)
  rw [closes] at z
  omega

def Near (m a b t : Nat) : Prop :=
  (a ≤ b+t ∧ b ≤ a+t) ∨ a+m ≤ b+t ∨ b+m ≤ a+t

def Neighbour (m a b : Nat) : Prop :=
  a = b ∨ Next m a b ∨ Next m b a

theorem advance {m a b c t : Nat} (ha : a < m) (hc : c < m)
    (ab : Near m a b t) (bc : Neighbour m b c) : Near m a c (t+1) := by
  unfold Near at *
  unfold Neighbour Next at bc
  omega

/-- The bound is used on the restricted answer which contains the path
    and enough comparison witnesses from both arcs. -/
theorem path (m t : Nat) (r : Nat → Nat) (valid : ∀ i, i ≤ t → r i < m)
    (moves : ∀ i, i < t → Neighbour m (r i) (r (i+1))) :
    Near m (r 0) (r t) t := by
  induction t with
  | zero => exact Or.inl ⟨by omega,by omega⟩
  | succ t ih =>
    exact advance (valid 0 (by omega)) (valid (t+1) (by omega))
      (ih (fun i hi => valid i (by omega)) (fun i hi => moves i (by omega)))
      (moves t (by omega))

theorem twoArcs (m t : Nat) (r : Nat → Nat) (valid : ∀ i, i ≤ t → r i < m)
    (moves : ∀ i, i < t → Neighbour m (r i) (r (i+1)))
    (first : r 0 + t < r t) (other : r t + t < r 0 + m) : False := by
  have h := path m t r valid moves
  unfold Near at h
  omega

#print axioms rise
#print axioms covers
#print axioms advance
#print axioms path
#print axioms twoArcs
end BallRanks
