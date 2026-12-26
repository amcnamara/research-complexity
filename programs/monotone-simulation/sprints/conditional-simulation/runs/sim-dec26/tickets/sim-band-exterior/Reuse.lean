import Std

namespace Reuse

/- A no with a smaller key than every yes lies at or below the
   minimum yes rank. A yes beyond all no lies at or above the maximum. -/
theorem first (r a : Nat) (earlier : 2*r ≤ 2*a+1) :
    r ≤ a ∧ ¬(2*r ≥ 2*a+1) := by omega

theorem last (r b : Nat) (later : 2*b ≤ 2*r+1) :
    b ≤ r ∧ 2*r+1 ≥ 2*b+1 := by omega

theorem forwardPlateau (lo hi no yes : Nat)
    (plateau : lo = hi) (cov : no ≤ hi) (valid : lo ≤ yes) :
    2*no < 2*hi+1 ∧ 2*hi+1 ≤ 2*yes+1 := by omega

theorem backwardPlateau (lo hi no yes : Nat)
    (plateau : lo = hi) (cov : lo ≤ yes) (valid : no ≤ hi) :
    2*no < 2*lo+1 ∧ 2*lo+1 ≤ 2*yes+1 := by omega

inductive Increasing : List Nat → List Nat → Prop where
| nil : Increasing [] []
| cons {a b : Nat} {x y : List Nat} : a ≤ b → Increasing x y → Increasing (a::x) (b::y)

theorem uniqueVector (a b : List Nat) (inc : Increasing a b)
    (eq : a.sum = b.sum) : a = b := by
  have aux (x y : List Nat) (h : Increasing x y) : x.sum ≤ y.sum := by
    induction h with
    | nil => exact Nat.le_refl _
    | cons le _ ih =>
      simp only [List.sum_cons]
      exact Nat.add_le_add le ih
  induction inc with
  | nil => rfl
  | cons le h ih =>
    have h' := aux _ _ h
    simp only [List.sum_cons] at eq
    have e := ih (by omega)
    rw [e]
    congr 1
    omega

theorem cost (counts : List Nat) (g : Nat)
    (allowed : ∀ x ∈ counts, x ≤ g) : counts.sum ≤ counts.length * g := by
  induction counts with
  | nil => simp
  | cons x xs ih =>
    have h := allowed x (by simp)
    have k := ih (fun z hz => allowed z (by simp [hz]))
    simp only [List.sum_cons, List.length_cons, Nat.add_mul, Nat.one_mul]
    omega

theorem blocks (i j p c d : Nat) (lt : i < j) (cmax : c < p) :
    p*i+c < p*j+d := by
  have h := Nat.mul_le_mul_left p (show i+1 ≤ j from lt)
  rw [Nat.mul_add, Nat.mul_one] at h
  omega

#print axioms first
#print axioms last
#print axioms forwardPlateau
#print axioms backwardPlateau
#print axioms uniqueVector
#print axioms cost
#print axioms blocks

end Reuse
