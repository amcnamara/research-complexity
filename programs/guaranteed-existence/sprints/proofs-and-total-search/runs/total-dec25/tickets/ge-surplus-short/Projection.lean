import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring

/-! A literal restriction can identify any number of coordinates.
The transfer below keeps the same indexed list over the target cube.
We allow constant pins, dead sources, repeated tests and both polarities. -/
namespace ShortBoard
variable {A B I R : Type*}

inductive Pin (A : Type*)
  | fixed (b : Bool)
  | test (i : A) (b : Bool)

def readBit (x : A → Bool) : Pin A → Bool
  | .fixed b => b
  | .test i b => x i == b

def project (σ : A → Pin B) : Pin A → Pin B
  | .fixed b => .fixed b
  | .test i b => match σ i with
    | .fixed a => .fixed (a == b)
    | .test j a => .test j (a == b)

def liftBits (σ : A → Pin B) (x : B → Bool) (i : A) := readBit x (σ i)

theorem onePin (σ : A → Pin B) (x : B → Bool) (p : Pin A) :
    readBit x (project σ p) = readBit (liftBits σ x) p := by
  cases p with
  | fixed b => rfl
  | test i b =>
    simp only [project, readBit, liftBits]
    cases σ i with
    | fixed a => rfl
    | test j a =>
      simp only [readBit]
      cases x j <;> cases a <;> cases b <;> rfl

def mask (l : List (Pin A)) (x : A → Bool) := l.all (readBit x)

theorem arbitraryMask (σ : A → Pin B) (x : B → Bool) (l : List (Pin A)) :
    mask (l.map (project σ)) x = mask l (liftBits σ x) := by
  induction l with
  | nil => rfl
  | cons p l ih =>
    simp only [mask, List.map_cons, List.all_cons, onePin] at ih ⊢
    rw [ih]

/-- A source family is given by its predicates. A live source must
restrict to a permitted predicate. Dead terms stay zero in the list. -/
theorem transport [AddCommMonoid R] [One R] (σ : A → Pin B)
    (J : Finset I) (c : I → R) (src : I → (A → Bool) → Bool)
    (dst : I → (B → Bool) → Bool) (guards : I → List (Pin A))
    (sources : ∀ i ∈ J, ∀ x, dst i x = src i (liftBits σ x))
    (proof : ∀ w, (∑ i ∈ J, if src i w && mask (guards i) w then c i else 0) = 1)
    (x : B → Bool) :
    (∑ i ∈ J, if dst i x && mask ((guards i).map (project σ)) x then c i else 0) = 1 := by
  refine Eq.trans ?_ (proof (liftBits σ x))
  apply Finset.sum_congr rfl
  intro i hi
  rw [sources i hi x, arbitraryMask]

def faults (a b z : Bool) : Bool × Bool × Bool :=
  (a && !z, b && !z, !a && !b && z)

/-- Every bracketing of three live leaves has these two forks up to exchange.
The first two surviving patterns use functionality. -/
theorem forks : ∀ a b c : Bool,
    faults a b (!c) = (a && c, b && c, !a && !b && !c) ∧
    faults (!c) c true = (false,false,false) ∧
    faults c (!c) true = (false,false,false) ∧
    faults a false a = (false,false,false) ∧
    faults false a a = (false,false,false) := by decide

/-- Gate errors after substituting absence products. Each expression
is an explicit multiple of a Boolean defect of a child or of the gate. -/
theorem gateProducts [CommRing R] (a b : R) :
    (a*b)*(1-a) = -b*(a^2-a) ∧
    (a*b)*(1-b) = -a*(b^2-b) ∧
    (1-a*b)*a*b = -((a*b)^2-a*b) ∧
    (a*b)^2-a*b = (a^2-a)*b^2+a*(b^2-b) ∧
    (1-a)^2-(1-a) = a^2-a := by
  constructor
  · ring
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

#print axioms onePin
#print axioms arbitraryMask
#print axioms transport
#print axioms forks
#print axioms gateProducts
end ShortBoard
