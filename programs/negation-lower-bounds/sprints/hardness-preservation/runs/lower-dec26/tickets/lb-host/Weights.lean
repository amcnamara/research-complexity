import Std

/-!
A leaf view has a size and two bits indicating which constant endpoint
assignments force the corresponding answer. Only disjoint unions are charged.
-/
namespace Host

def maj (x y z : Bool) : Bool := (x && y) || (y && z) || (z && x)

abbrev Profile := Nat → Bool → Bool → Prop

/-- Recursive view profiles. The first index is the number of majority
levels, the second counts coordinates, the bits refer to zero and one. -/
inductive Views (seed : Profile) : Nat → Profile where
  | leaf {s a b} : seed s a b → Views seed 0 s a b
  | node {i s t u a b c d e f} :
    Views seed i s a b → Views seed i t c d → seed u e f →
    Views seed (i+1) (s+t+u) (maj a c e) (maj b d f)

def cost (v : Nat) (b : Bool) : Nat := if b then v else 0

theorem two_of_three (i v : Nat) (x y z : Bool) :
    (i+1+1) * cost v (maj x y z) ≤
    (i+1) * cost v x + (i+1) * cost v y + cost v z := by
  cases x <;> cases y <;> cases z <;>
    simp [maj,cost,Nat.add_mul,Nat.two_mul] <;> omega

variable {seed : Profile} {i s : Nat} {a b : Bool}

theorem lower (v w : Nat)
    (lb : ∀ {s x y}, seed s x y → cost v x + cost w y ≤ s)
    (view : Views seed i s a b) :
    (i+1) * (cost v a + cost w b) ≤ s := by
  induction view with
  | leaf h => simpa using lb h
  | @node j r t u x y z f g h _ _ aux left right =>
    rw [Nat.mul_add] at left right ⊢
    have zlb := two_of_three j v x z g
    have olb := two_of_three j w y f h
    have tail := lb aux
    omega

theorem upper (none : seed 0 false false) (best : seed s a b) (i : Nat) :
    Views seed i ((i+1)*s) a b := by
  have empty (j : Nat) : Views seed j 0 false false := by
    induction j with
    | zero => exact .leaf none
    | succ j ih => exact .node ih ih none
  induction i with
  | zero => simpa using (Views.leaf best)
  | succ i ih =>
    have h := Views.node ih (empty i) best
    have id (d : Bool) : maj d false d = d := by cases d <;> rfl
    rw [id,id,Nat.add_zero] at h
    rw [Nat.succ_mul]
    exact h

/-- The exact minimum for requiring both endpoint certificates.
The two singleton costs need not be equal. -/
theorem joint {p q u : Nat} (none : seed 0 false false)
    (best : seed u true true)
    (zeroCost : ∀ {s b}, seed s true b → p ≤ s)
    (oneCost : ∀ {s a}, seed s a true → q ≤ s)
    (bothCost : ∀ {s}, seed s true true → u ≤ s)
    (union : u ≤ p+q) (i : Nat) :
    Views seed i ((i+1)*u) true true ∧
    ∀ s, Views seed i s true true → (i+1)*u ≤ s := by
  refine ⟨upper none best i, ?_⟩
  have hp := zeroCost best
  have viewCost : ∀ {s a b}, seed s a b → cost p a + cost (u-p) b ≤ s := by
    intro s a b h
    cases a <;> cases b <;> simp [cost]
    · have := oneCost h
      omega
    · exact zeroCost h
    · have := bothCost h
      omega
  intro s h
  have lo := lower p (u-p) viewCost h
  simpa [cost, Nat.add_sub_of_le hp] using lo

#print axioms lower
#print axioms upper
#print axioms joint
end Host
