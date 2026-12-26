import Std

/- Disjoint intervals with a tree available only at some indices.
   p counts the exceptions strictly before an index.  Values of g at
   the exceptions are arbitrary, and are never compared. -/
namespace Observation

def Good (p : Nat → Nat) (i : Nat) : Prop := p i = p (i+1)

theorem charged (g p : Nat → Nat) (f H : Nat)
    (pref : ∀ i j, i ≤ j → p i ≤ p j)
    (order : ∀ i j, i ≤ j → j < H → Good p i → Good p j → g i ≤ g j)
    (jump : ∀ i, i+f < H → Good p i → Good p (i+f) → g i < g (i+f))
    (n base lo hi : Nat) (left : lo ≤ base) (fit : base + n*(f+1) ≤ hi)
    (right : hi < H) (low : Good p lo) (high : Good p hi) :
    g lo + n + p base ≤ g hi + p hi := by
  induction n generalizing base lo with
  | zero =>
    simp only [Nat.zero_mul] at fit
    have := order lo hi (by omega) right low high
    have := pref base hi (by omega)
    omega
  | succ n ih =>
    rw [Nat.succ_mul] at fit
    have room : base + (f+1) + n*(f+1) ≤ hi := by omega
    have weak := pref base (base+(f+1)) (by omega)
    by_cases used : p base < p (base+(f+1))
    · have := ih (base+(f+1)) lo (by omega) room low
      omega
    have first : Good p base := by
      unfold Good
      have := pref base (base+1) (by omega)
      have := pref (base+1) (base+(f+1)) (by omega)
      omega
    have last : Good p (base+f) := by
      unfold Good
      have := pref base (base+f) (by omega)
      have := pref (base+f) (base+f+1) (by omega)
      rw [← Nat.add_assoc] at weak used
      omega
    have a := order lo base left (by omega) low first
    have b := jump base (by omega) first last
    have c := ih (base+(f+1)) (base+f) (by omega) room last
    omega

/- A strict increase follows from nonconstancy somewhere between comparable
   corners. No observation bound on the intermediate points is required. -/
theorem corners {α : Type} (score : α → Nat) (lo hi : α)
    (between : ∀ x, score lo ≤ score x ∧ score x ≤ score hi)
    (different : ∃ x y, score x ≠ score y) :
    score lo < score hi := by
  obtain ⟨x,y,h⟩ := different
  have := between x
  have := between y
  omega

theorem sumBound {α : Type} (a c : α → Nat) (d b : Nat)
    (bound : ∀ x, a x + d ≤ c x + b) (xs : List α) :
    (xs.map a).sum + xs.length*d ≤ (xs.map c).sum + xs.length*b := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul]
    have := bound x
    omega

/- After clearing the common orbit denominator the only equality needed
   is that of the observable at the lower index on the two orbits. -/
theorem meanLoss {α : Type} (sx sy gx gy : α → Nat) (d b : Nat) (xs : List α)
    (same : (xs.map gx).sum = (xs.map gy).sum)
    (lower : ∀ z, sy z ≤ gy z)
    (upper : ∀ z, gx z + d ≤ sx z + b) :
    (xs.map sy).sum + xs.length*d ≤ (xs.map sx).sum + xs.length*b := by
  have a := sumBound sy gy 0 0 (by simpa using lower) xs
  have c := sumBound gx sx d b upper xs
  simp only [Nat.mul_zero, Nat.add_zero] at a
  omega

#print axioms Observation.charged
#print axioms Observation.corners
#print axioms Observation.sumBound
#print axioms Observation.meanLoss
end Observation
