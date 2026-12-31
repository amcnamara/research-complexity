import Std

/- Local arithmetic and finite arguments for the independent review.
   No assumptions about the existence or size of a generator. -/
namespace ParityReview

/- Section 1. These are identities on existing wire values and a bound on
   one full-precision step. The penalty check takes only two scalar slacks. -/

theorem wireIdentities (a b c e : Int) :
    (a + c) - (b + e) = (a - b) + (c - e) ∧
    (a + e) - (b + c) = (a - b) - (c - e) ∧
    max (a + e) (c + b) - (b + e) = max (a - b) (c - e) ∧
    (a + b) % 2 = (a - b) % 2 := by
  simp only [Int.max_def]
  split <;> split <;> omega

theorem boundedStep (a b m : Int) (ha : -m ≤ a ∧ a ≤ m) (hb : -m ≤ b ∧ b ≤ m) :
    (-2*m ≤ a + b ∧ a + b ≤ 2*m) ∧ (-m ≤ max a b ∧ max a b ≤ m) := by
  rw [Int.max_def]
  split <;> omega

theorem penalty (y z t : Int) (bit : y = 0 ∨ y = 1) (ht : 0 ≤ t) :
    y - z*z - t ≤ 1 ∧
    (y - z*z - t = 1 ↔ y = 1 ∧ z = 0 ∧ t = 0) := by
  have hn : 0 ≤ z*z := by
    by_cases h : 0 ≤ z
    · exact Int.mul_nonneg h h
    · have h' : 0 ≤ -z := by omega
      simpa only [Int.neg_mul_neg] using Int.mul_nonneg h' h'
  have hz : z*z = 0 ↔ z = 0 := by rw [Int.mul_eq_zero, or_self]
  omega

/- Section 2. Prices and all support evaluations here are integral.
   Coordinates at a crossing are oriented so the target step is +1. -/

theorem shiftedProbe (p c a x : Int) (before : p % 2 = c % 2)
    (after : (p + a) % 2 = (c + x) % 2) : a % 2 = x % 2 ∧ ∃ q : Int, a = x + 2*q :=
  ⟨by omega, (a - x)/2, by omega⟩

theorem unitJump (a b x y : Int) (unit : y - x = 1) (orientation : a ≤ b)
    (old : a % 2 = x % 2) (new : b % 2 = y % 2) :
    ∃ k : Int, 0 ≤ k ∧ b - a = 1 + 2*k :=
  ⟨(b - a - 1)/2, by omega, by omega⟩

/-- The four indices are the evaluations of the old and new vertices of
    P and C at a fixed destination price. The pivot coordinates a,b,x,y
    concern the wall being crossed, independently of this price. -/
inductive Crossing : Int → Int → Int → Int → Prop where
  | same {p c p' : Int} (gain : p ≤ p') : Crossing p c p' c
  | change {p c p' c' : Int} (a b x y : Int)
      (unit : y - x = 1) (orientation : a ≤ b)
      (old : a % 2 = x % 2) (new : b % 2 = y % 2)
      (toward : c ≤ c') (parallel : p' - p = (b-a)*(c'-c)) :
      Crossing p c p' c'

theorem Crossing.gain {p c p' c' : Int} (step : Crossing p c p' c') :
    p - c ≤ p' - c' := by
  cases step with
  | same h => omega
  | change a b x y unit orientation old new toward parallel =>
    obtain ⟨k, hk, eq⟩ := unitJump a b x y unit orientation old new
    have h := Int.mul_le_mul_of_nonneg_right (show 1 ≤ b - a by omega)
      (show 0 ≤ c' - c by omega)
    rw [Int.one_mul] at h
    omega

/-- At one integer price, p,c,q evaluate the output vertex, its binary
    label and their half-difference. The geometric premises are normal
    cone inclusion at winners and an improving edge at each nonwinner. -/
theorem supportIdentity {V : Type} (p c q : V → Int) (m h : Int) (winner : V)
    (peak : p winner = m) (upper : ∀ v, p v ≤ m)
    (labels : ∀ v, p v = m → c v = h)
    (halves : ∀ v, p v = c v + 2*q v)
    (edges : ∀ v, p v < m → ∃ u, p v < p u ∧ Crossing (p v) (c v) (p u) (c u)) :
    m = h + 2*q winner ∧ ∀ v, q v ≤ q winner := by
  have eq := labels winner peak
  have head := halves winner
  have bound : ∀ k : Nat, ∀ v, m - p v ≤ (k : Int) → q v ≤ q winner := by
    intro k
    induction k with
    | zero =>
      intro v hv
      have cap := upper v
      have he := labels v (by omega)
      have hs := halves v
      omega
    | succ k ih =>
      intro v hv
      have cap := upper v
      have hs := halves v
      by_cases top : p v = m
      · have he := labels v top
        omega
      · obtain ⟨u, better, step⟩ := edges v (by omega)
        have hu := ih u (by omega)
        have hq := halves u
        have mono := step.gain
        omega
  exact ⟨by omega, fun v => bound (m - p v).toNat v (by omega)⟩

theorem residualParity (p c q : Int) (h : p = c + 2*q) : p % 2 = c % 2 := by omega

/- Section 3. Project every exposed face to the same oriented coordinate
   of the primitive direction. An interval of length zero is a point. -/

structure Span where
  lo : Int
  hi : Int
  ordered : lo ≤ hi

def Span.len (s : Span) : Int := s.hi - s.lo

theorem outputLength (s t : Span) (a b : Int) (unit : b - a = 1)
    (low : s.lo = a + 2*t.lo) (high : s.hi = b + 2*t.hi) :
    s.len = 1 + 2*t.len ∧ s.len % 2 = 1 := by
  unfold Span.len
  omega

def SplitEnds (s t : Span) : Prop :=
  (s.lo < t.lo ∧ s.hi < t.hi) ∨ (t.lo < s.lo ∧ t.hi < s.hi)

theorem oddHull (s t : Span) (hs : s.len % 2 = 0) (ht : t.len % 2 = 0)
    (h : (max s.hi t.hi - min s.lo t.lo) % 2 = 1) :
    SplitEnds s t ∧ (s.lo - t.lo) % 2 = 1 := by
  unfold Span.len at hs ht
  unfold SplitEnds
  rw [Int.max_def, Int.min_def] at h
  split at h <;> split at h <;> omega

/-- A strict maximum records just the winning child. The order uses wire
    indices, so reusing a child at any number of gates costs no copies. -/
inductive View where
  | point
  | add (i j : Nat)
  | strict (i : Nat)
  | tie (i j : Nat)

def Rule (r : Nat → Prop) (s : Nat → Span) (g : Nat) : View → Prop
  | .point => (s g).len = 0
  | .add i j => i < g ∧ j < g ∧ r i ∧ r j ∧ (s g).len = (s i).len + (s j).len
  | .strict i => i < g ∧ r i ∧ (s g).len = (s i).len
  | .tie i j => i < g ∧ j < g ∧ r i ∧ r j ∧
      (s g).lo = min (s i).lo (s j).lo ∧ (s g).hi = max (s i).hi (s j).hi

private theorem leastReached (p : Nat → Prop) (n : Nat) (h : p n) :
    ∃ g, p g ∧ ∀ i, i < g → ¬p i := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases alt : ∃ i, i < n ∧ p i
    · obtain ⟨i, lt, hi⟩ := alt
      exact ih i lt hi
    · exact ⟨n, h, fun i lt hi => alt ⟨i, lt, hi⟩⟩

theorem firstEligible (r : Nat → Prop) (s : Nat → Span) (view : Nat → View)
    (rules : ∀ g, r g → Rule r s g (view g))
    (out : Nat) (root : r out) (odd : (s out).len % 2 = 1) :
    ∃ g i j, r g ∧ (s g).len % 2 = 1 ∧
      (∀ k, k < g → r k → (s k).len % 2 = 0) ∧
      view g = .tie i j ∧ r i ∧ r j ∧
      (s i).len % 2 = 0 ∧ (s j).len % 2 = 0 ∧
      SplitEnds (s i) (s j) ∧ ((s i).lo - (s j).lo) % 2 = 1 := by
  obtain ⟨g, ⟨hg, hodd⟩, first⟩ := leastReached
    (fun i => r i ∧ (s i).len % 2 = 1) out ⟨root, odd⟩
  have even : ∀ k, k < g → r k → (s k).len % 2 = 0 := by
    intro k lt hr
    have no : (s k).len % 2 ≠ 1 := fun h => first k lt ⟨hr, h⟩
    omega
  have hgates := rules g hg
  cases e : view g with
  | point =>
    rw [e, Rule] at hgates
    omega
  | add i j =>
    rw [e, Rule] at hgates
    obtain ⟨li, lj, ri, rj, sum⟩ := hgates
    have hi := even i li ri
    have hj := even j lj rj
    omega
  | strict i =>
    rw [e, Rule] at hgates
    obtain ⟨li, ri, inheritLen⟩ := hgates
    have hi := even i li ri
    omega
  | tie i j =>
    rw [e, Rule] at hgates
    obtain ⟨li, lj, ri, rj, low, high⟩ := hgates
    have hi := even i li ri
    have hj := even j lj rj
    refine ⟨g, i, j, hg, hodd, even, e, ri, rj, hi, hj, oddHull _ _ hi hj ?_⟩
    unfold Span.len at hodd
    rwa [←high, ←low]

theorem endpointResidue (length direction : Int) (odd : length % 2 = 1) :
    length * direction % 2 = direction % 2 := by
  rw [Int.mul_emod, odd, Int.one_mul]
  omega

/- The products are indexed symmetrically by the two unequal indices.
   No diagonal entries of the product array are needed. -/
variable {I : Type}

def SameSignature (x y u v : I → Bool) : Prop :=
  (∀ i, (x i ^^ y i) = (u i ^^ v i)) ∧
  (∀ i j, i ≠ j → ((x i && x j) ^^ (y i && y j)) = ((u i && u j) ^^ (v i && v j)))

private theorem pivot :
    ∀ a b c d : Bool, a ≠ b → (a ^^ b) = (c ^^ d) →
      (a = c ∧ b = d) ∨ (a = d ∧ b = c) := by decide

private theorem bitAt :
    ∀ a b c d s t : Bool, s ≠ t → (a ^^ b) = (c ^^ d) →
      ((a && s) ^^ (b && t)) = ((c && s) ^^ (d && t)) →
      a = c ∧ b = d := by decide

private theorem orderedPair {x y u v : I → Bool} (sig : SameSignature x y u v)
    (j : I) (diff : x j ≠ y j) (orient : x j = u j ∧ y j = v j) :
    x = u ∧ y = v := by
  have both : ∀ i, x i = u i ∧ y i = v i := by
    intro i
    by_cases h : i = j
    · exact h.symm ▸ orient
    · have hp := sig.2 i j h
      rw [←orient.1, ←orient.2] at hp
      exact bitAt _ _ _ _ _ _ diff (sig.1 i) hp
  exact ⟨funext fun i => (both i).1, funext fun i => (both i).2⟩

theorem pairSeparation {x y u v : I → Bool} (diff : x ≠ y) (sig : SameSignature x y u v) :
    (x = u ∧ y = v) ∨ (x = v ∧ y = u) := by
  have witness : ∃ j, x j ≠ y j :=
    Classical.byContradiction fun h => diff (funext fun i =>
      Classical.byContradiction fun hi => h ⟨i, hi⟩)
  obtain ⟨j, hj⟩ := witness
  cases pivot _ _ _ _ hj (sig.1 j) with
  | inl h => exact .inl (orderedPair sig j hj h)
  | inr h =>
    have swap : SameSignature x y v u :=
      ⟨fun i => (sig.1 i).trans (Bool.xor_comm _ _),
       fun i k ne => (sig.2 i k ne).trans (Bool.xor_comm _ _)⟩
    exact .inr (orderedPair swap j hj h)

#print axioms wireIdentities
#print axioms boundedStep
#print axioms penalty
#print axioms shiftedProbe
#print axioms unitJump
#print axioms supportIdentity
#print axioms residualParity
#print axioms outputLength
#print axioms oddHull
#print axioms firstEligible
#print axioms endpointResidue
#print axioms pairSeparation

end ParityReview
