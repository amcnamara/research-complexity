import Std

namespace Stretch

-- Count transitions with each specified tail colour along one replacing path.
def count (c : Bool) : List Bool → Nat
  | [] | [_] => 0
  | a :: b :: w => (if a = c ∧ b ≠ c then 1 else 0) + count c (b :: w)

def separate : List Bool → Prop
  | [] | [_] | [_,_] => True
  | a :: b :: d :: w => (a = b ∨ b = d) ∧ separate (b :: d :: w)

def stop (a : Bool) : List Bool → Bool
  | [] => a
  | b :: w => stop b w

theorem balance (a : Bool) (w : List Bool) :
    count false (a::w) + a.toNat = count true (a::w) + (stop a w).toNat := by
  induction w generalizing a with
  | nil => simp [count,stop]
  | cons b w ih =>
    have h := ih b
    cases a <;> cases b <;> simp [count, stop] at * <;> omega

-- In particular the single old edge cannot lose its old directional crossing.
theorem retain (a : Bool) (w : List Bool) (h : stop a w ≠ a) :
    0 < count a (a::w) := by
  have b := balance a w
  cases e : stop a w <;> cases a <;> simp_all <;> omega

theorem packing : ∀ w : List Bool, separate w →
    2 * (count false w + count true w) ≤ w.length
  | [], _ => by simp [count]
  | [a], _ => by simp [count]
  | [a,b], _ => by cases a <;> cases b <;> simp [count]
  | a::b::d::w, h => by
    obtain ⟨step, tail⟩ := h
    rcases step with eq | eq
    · subst a
      have ih := packing (b::d::w) tail
      simp only [List.length_cons] at ih ⊢
      cases b <;> simp [count] at * <;> omega
    · subst d
      have sub : separate (b::w) := by
        cases w with
        | nil => trivial
        | cons z w => exact tail.2
      have ih := packing (b::w) sub
      cases a <;> cases b <;> simp [count] at * <;> omega

-- Write the common answer at imbalance zero as D, and the answer at
-- one as E.  Affineness specifies the extrapolation to any integer t.
def affine (D E t : Int) := D + (E-D) * t

theorem promised_optimum (D E h s : Int) (room : 2*s ≤ h) (pos : 1 ≤ s)
    (sat : h-s ≤ affine D E (2*s-h)) (far : 0 ≤ affine D E h) :
    h-s ≤ D ∧ h-s ≤ E := by
  unfold affine at *
  by_cases t : D ≤ E
  · have l := Int.mul_nonpos_of_nonneg_of_nonpos
      (show 0 ≤ E-D by omega) (show 2*s-h ≤ 0 by omega)
    omega
  · have a := Int.mul_nonpos_of_nonpos_of_nonneg
      (show E-D+1 ≤ 0 by omega) (show 0 ≤ h by omega)
    have b := Int.mul_nonpos_of_nonpos_of_nonneg
      (show E-D+1 ≤ 0 by omega) (show 0 ≤ h-1 by omega)
    rw [Int.add_mul, Int.one_mul] at a
    rw [Int.mul_sub, Int.mul_one, Int.add_mul, Int.one_mul] at b
    omega

#print axioms balance
#print axioms retain
#print axioms packing
#print axioms promised_optimum
end Stretch
