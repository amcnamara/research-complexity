import Std

namespace SweepProjection
variable {I : Type}

-- R may represent just the assignments in a fixed interface class.
abbrev Row (I : Type) := I → Bool
def Varies (R : Row I → Prop) (i : I) : Prop :=
  ∃ u v, R u ∧ R v ∧ u i ≠ v i

def Product (R : Row I → Prop) (place : I → Nat) : Prop :=
  ∀ u v, R u → R v → ∀ j, R (fun i => if place i = j then u i else v i)

theorem change {R : Row I → Prop} {place : I → Nat} (mix : Product R place)
    {i h z : I} {bit : Bool}
    (rule : ∀ r, R r → r z = ((r i ^^ r h) ^^ bit))
    (varies : Varies R i) (sep : place i ≠ place h) : place i = place z := by
  apply Classical.byContradiction
  intro miss
  obtain ⟨u, v, ru, rv, diff⟩ := varies
  have f := rule _ (mix u v ru rv (place i))
  simp only [if_neg (Ne.symm miss), if_true, if_neg (Ne.symm sep)] at f
  rw [rule v rv] at f
  cases a : u i <;> cases b : v i <;> cases c : v h <;> cases bit <;>
    simp_all

theorem sameSweep {R : Row I → Prop} {place : I → Nat} (mix : Product R place)
    {i h z : I} {bit : Bool}
    (rule : ∀ r, R r → r z = ((r i ^^ r h) ^^ bit))
    (vi : Varies R i) (vh : Varies R h) : place i = place h := by
  apply Classical.byContradiction
  intro sep
  have rule' : ∀ r, R r → r z = ((r h ^^ r i) ^^ bit) := by
    intro r hr
    rw [rule r hr, Bool.xor_comm (r i) (r h)]
  exact sep ((change mix rule vi sep).trans (change mix rule' vh (Ne.symm sep)).symm)

theorem separatedPair {R : Row I → Prop} {place : I → Nat} (mix : Product R place)
    {x y : I} {bit : Bool} (rule : ∀ r, R r → r y = (r x ^^ bit))
    (sep : place x ≠ place y) : ¬ Varies R x := by
  rintro ⟨u, v, ru, rv, diff⟩
  have f := rule _ (mix u v ru rv (place x))
  simp only [if_neg (Ne.symm sep), if_true] at f
  rw [rule v rv] at f
  cases bit <;> simp_all

-- Each increment is bounded by c. Only indices with counts in [s,k-s]
-- can contribute positive mass to the clipped count after the first jump.
def clip (s k a : Nat) := min (a-s) (k-2*s)
def mid (s k a : Nat) : Bool := decide (s ≤ a ∧ a ≤ k-s)

theorem passes (s k c : Nat) (a : Nat → Nat) (zero : a 0 = 0)
    (p : Nat) (inc : ∀ i, i < p → a (i+1) ≤ a i + c) :
    clip s k (a p) ≤ c*((List.range p).countP (fun i => mid s k (a i)) + 1) := by
  induction p with
  | zero => simp [clip, zero]
  | succ p ih =>
    have h := ih (fun i hi => inc i (by omega))
    have q := inc p (by omega)
    rw [List.range_succ, List.countP_append, List.countP_cons, List.countP_nil]
    by_cases he : s ≤ a p ∧ a p ≤ k-s
    · simp only [mid, decide_eq_true he, if_true, Nat.zero_add]
      simp only [mid] at h
      rw [Nat.mul_add c (_ + 1) 1, Nat.mul_one]
      unfold clip at *
      omega
    · simp only [mid, decide_eq_false he, Bool.false_eq_true, if_false, Nat.add_zero]
      simp only [mid] at h
      have le : c ≤ c*((List.range p).countP (fun i => mid s k (a i)) + 1) := by
        rw [Nat.mul_add, Nat.mul_one]
        omega
      simp only [mid] at le
      unfold clip at *
      omega

#print axioms change
#print axioms sameSweep
#print axioms separatedPair
#print axioms passes
end SweepProjection
