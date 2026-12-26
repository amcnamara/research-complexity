import Std.Tactic

/- Deterministic implications at one fixed seed input. Sparse tests need
   actual ≤ replacement, dense tests require the opposite inequality.
   No approximation guarantee at a *conditional* input is assumed. -/
namespace ResidualClip

def Le {α : Type} (x y : α → Prop) := ∀ i, x i → y i

/-- Taking the OR over the assignments below an address, with only their
    positive literals required. -/
def expand {α : Type} (p : (α → Prop) → Prop) (z : α → Prop) : Prop :=
  ∃ a, Le a z ∧ p a

theorem sparse {α : Type} (f p : (α → Prop) → Prop)
    (ok : ∀ a, f a → p a) (z z' : α → Prop) (h : Le z z') :
    f z → expand p z' := fun hit => ⟨z, h, ok z hit⟩

theorem dense {α : Type} (f p : (α → Prop) → Prop)
    (inc : ∀ a b, Le a b → f a → f b)
    (ok : ∀ a, p a → f a) (z z' : α → Prop) (h : Le z' z) :
    expand p z' → f z := by
  rintro ⟨a, ha, hit⟩
  exact inc a z (fun i v => h i (ha i v)) (ok a hit)

theorem thresholds (other selected level width budget : Nat) (answer : Prop)
    (hit : answer → level ≤ other + selected)
    (force : level + width < other + selected → answer)
    (narrow : width ≤ budget) :
    (selected ≤ budget → answer → level ≤ other + budget) ∧
    (8 * budget ≤ selected → 0 < budget → level ≤ other + budget → answer) := by
  constructor
  · intro h yes
    have := hit yes
    omega
  · intro h pos yes
    apply force
    omega

/-- The next instruction may read any already computed entry. Both programs
    use the same input. Out of range entries initially hold false. -/
abbrev Reg := Nat → Prop
abbrev Gate := Reg → Prop
def push (b : Prop) (x : Reg) : Reg
  | 0 => b
  | i+1 => x i

def run (x : Reg) : List Gate → Reg
  | [] => x
  | g :: tail => run (push (g x) x) tail

def Dominates (g g' : Gate) : Prop :=
  ∀ x y, Le x y → g x → g' y

inductive Ordered : List Gate → List Gate → Prop where
  | nil : Ordered [] []
  | cons {g g' : Gate} {t t' : List Gate} :
      Dominates g g' → Ordered t t' → Ordered (g :: t) (g' :: t')

theorem adaptive {p p' : List Gate} (ok : Ordered p p')
    (x y : Reg) (xy : Le x y) : Le (run x p) (run y p') := by
  induction ok generalizing x y with
  | nil => exact xy
  | cons h _ ih =>
    simp only [run]
    apply ih
    intro i
    cases i with
    | zero => exact h x y xy
    | succ j => exact xy j

theorem branchBudget (scale arity : Nat) :
    scale + arity * (2^(arity+4) * scale) =
      (1 + arity * 2^(arity+4)) * scale := by
  rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc]

/-- On the lower half of the OR reduction the tail need only answer
    correctly on a legal proposal. -/
theorem orStep (g target : Bool) (reply : Bool → Bool)
    (ok : reply (!g) = target) (subset : g = true → target = true) :
    (g || reply true) = target := by
  cases g <;> simp_all

end ResidualClip

#print axioms ResidualClip.sparse
#print axioms ResidualClip.dense
#print axioms ResidualClip.thresholds
#print axioms ResidualClip.adaptive
#print axioms ResidualClip.branchBudget
#print axioms ResidualClip.orStep
