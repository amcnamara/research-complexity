import Std

/- Local identities for the common-pool proof. Integers suffice for the
   alternating sums and the scaled two-input dual. -/
namespace SharedMass

def bounded (m a b : Int) : Prop :=
  -m ≤ a ∧ a ≤ m ∧ -m ≤ b ∧ b ≤ m ∧ -m ≤ a - b ∧ a - b ≤ m

/-- For a two-bit relation, subtract the second column contribution. -/
def row (s t : Bool) (a b : Int) : Int :=
  (if s then a else 0) - (if t then b else 0)

/-- A relation is neither of the two diagonals. -/
def allowed (s t u v : Bool) : Prop :=
  ¬(s = v ∧ t = u ∧ s ≠ t)

theorem contract (s t u v : Bool) (m a b : Int)
    (h : allowed s t u v) (cap : bounded m a b) :
    bounded m (row s t a b) (row u v a b) := by
  unfold bounded at *
  cases s <;> cases t <;> cases u <;> cases v <;>
    simp [allowed, row] at h ⊢ <;> omega

/-- One new edge sends a fixed final bit to a bounded pair. -/
theorem endBit (p q : Bool) :
    bounded 1 (if p then 1 else 0) (if q then 1 else 0) := by
  cases p <;> cases q <;> unfold bounded <;> decide

/-- A product of edge transfer matrices still acts by contraction. -/
abbrev Transfer := Int × Int → Int × Int

def stable (T : Transfer) : Prop :=
  ∀ m p, bounded m p.1 p.2 → bounded m (T p).1 (T p).2

theorem chain (ts : List Transfer) (h : ∀ t ∈ ts, stable t) :
    stable (fun p => ts.foldl (fun q t => t q) p) := by
  induction ts with
  | nil => exact fun _ _ hp => hp
  | cons t ts ih =>
    intro m p hp
    exact ih (fun u hu => h u (by simp [hu])) m (t p)
      (h t (by simp) m p hp)

theorem traceBound (T : Transfer) (h : stable T) :
    -2 ≤ (T (1,0)).1 + (T (0,1)).2 ∧ (T (1,0)).1 + (T (0,1)).2 ≤ 2 := by
  have a := h 1 (1,0) (by unfold bounded; decide)
  have b := h 1 (0,1) (by unfold bounded; decide)
  unfold bounded at a b
  omega

/-- If neither value of the private input is pinned, holding the sibling
    at y yields a signed sum over a new bit, masked by y. -/
theorem compress (y : Bool) (f : Bool → Int) :
    f (false && y) - f (true && y) =
    if y then f false - f true else 0 := by
  cases y <;> simp

/-- A compressed gate with two private inputs and no direct pin
    contributes just one new free bit. -/
theorem pairCompress (f : Bool → Int) :
    (f (false && false) - f (true && false)) -
    (f (false && true) - f (true && true)) = f true - f false := by
  simp
  omega

/-- If the odd diagonal is an atom then every atom containing the even
    diagonal must contain all four points. Weights are scaled by two. -/
theorem pairDual (a b c d : Bool) (h : a = true → d = true → b = true ∧ c = true) :
    let w : Int := 2 * (if a then 1 else 0) + 2 * (if d then 1 else 0) -
      (if b then 1 else 0) - (if c then 1 else 0)
    (-2 ≤ w ∧ w ≤ 2) := by
  cases a <;> cases b <;> cases c <;> cases d <;> simp_all <;> decide

/-- Simultaneous compression and path bounds spend at most one
    factor of two per three gates. -/
theorem exponent (r l : Nat) : min l ((r-l)/2) ≤ r/3 := by omega

#print axioms contract
#print axioms endBit
#print axioms chain
#print axioms traceBound
#print axioms compress
#print axioms pairCompress
#print axioms pairDual
#print axioms exponent

end SharedMass

/- A second lemma for the arbitrary binary basis. Each move keeps all
   preceding columns. Atoms may test the new output repeatedly with any
   unary predicate. The row type can already be restricted to a promise. -/
namespace GateCharge

abbrev Col (X : Type) := X → Bool
abbrev Pool (X : Type) := Col X → Prop
variable {X : Type}

inductive Atom (A : Pool X) : Col X → Prop
  | all : Atom A (fun _ => true)
  | test {p z} (prev : Atom A p) (hz : A z) (lit : Bool → Bool) :
      Atom A (fun x => p x && lit (z x))

def extend (A : Pool X) (u v : Col X) (f : Bool → Bool → Bool) : Pool X :=
  fun z => A z ∨ z = fun x => f (u x) (v x)

inductive Builds (I : Pool X) : Nat → Pool X → Prop
  | start : Builds I 0 I
  | gate {A n u v} (prev : Builds I n A) (hu : A u) (hv : A v)
      (f : Bool → Bool → Bool) : Builds I (n+1) (extend A u v f)

theorem cofactor {A : Pool X} {u v p : Col X} {f : Bool → Bool → Bool}
    (hv : A v) (side : Bool) (hp : Atom (extend A u v f) p) :
    ∃ q, Atom A q ∧ ∀ x, u x = side → q x = p x := by
  induction hp with
  | all => exact ⟨_, .all, fun _ _ => rfl⟩
  | @test p z _ hz lit ih =>
    obtain ⟨q,hq,eq⟩ := ih
    rcases hz with old | rfl
    · refine ⟨_, hq.test old lit, ?_⟩
      intro x hx
      simp only [eq x hx]
    · refine ⟨_, hq.test hv (fun b => lit (f side b)), ?_⟩
      intro x hx
      simp only [eq x hx,hx]

def Additive (L : Col X → Int) : Prop :=
  ∀ (p q r : Col X), (∀ x, (q x && r x) = false) →
    (∀ x, p x = (q x || r x)) → L p = L q + L r

theorem liftTest {I A : Pool X} {s : Nat} {L : Col X → Int} {m : Int}
    (add : Additive L) (start : ∀ p, Atom I p → -m ≤ L p ∧ L p ≤ m)
    (run : Builds I s A) :
    ∀ p, Atom A p → -(m * 2^s) ≤ L p ∧ L p ≤ m * 2^s := by
  induction run with
  | start => simpa using start
  | @gate A n u v prev hu hv f ih =>
    intro p hp
    obtain ⟨q,hq,eq⟩ := cofactor hv false hp
    obtain ⟨r,hr,er⟩ := cofactor hv true hp
    have lo := ih _ (hq.test hu Bool.not)
    have hi := ih _ (hr.test hu id)
    have split : L p = L (fun x => q x && !(u x)) + L (fun x => r x && id (u x)) := by
      apply add
      · intro x
        cases h : u x <;> simp [h]
      · intro x
        cases h : u x
        · simp [h, eq x h]
        · simp [h, er x h]
    rw [split, Int.pow_succ, ← Int.mul_assoc]
    omega

#print axioms cofactor
#print axioms liftTest

end GateCharge
