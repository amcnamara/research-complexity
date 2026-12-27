import Std

/-!
Local lemmas for the auxiliary digits and an additive estimate.
The graph reconstruction, interval counting and entropy limit are hand proofs.
-/
namespace ClockMass

-- x/d is a slope. Keeping the fraction unreduced makes all tests linear.
def step (z : Nat × Nat) : Nat × Nat :=
  if z.1 ≤ 3 * z.2 then (2 * z.1, z.2) else (z.1, 3 * z.2)

def peak (z : Nat × Nat) : Prop :=
  3 * z.2 < z.1 ∧ z.1 ≤ 5 * z.2

theorem first : peak (step (step (1, 1))) := by
  unfold peak step
  decide

theorem boundedGap (z : Nat × Nat) (h : peak z) :
    peak (step (step z)) ∨ peak (step (step (step z))) ∨
      peak (step (step (step (step (step z))))) := by
  obtain ⟨x, d⟩ := z
  simp only [peak] at h
  have a : ¬ x ≤ 3*d := by omega
  have b : x ≤ 3*(3*d) := by omega
  by_cases h2 : 2*x ≤ 3*(3*d)
  · right
    by_cases h3 : 2*(2*x) ≤ 5*(3*d)
    · left
      simp only [step, peak, if_neg a, if_pos b, if_pos h2]
      omega
    · right
      have e : ¬ 2*(2*x) ≤ 3*(3*d) := by omega
      have f : 2*(2*x) ≤ 3*(3*(3*d)) := by omega
      simp only [step, peak, if_neg a, if_pos b, if_pos h2, if_neg e, if_pos f]
      omega
  · left
    simp only [step, peak, if_neg a, if_pos b]
    omega

def carry (x : Int) : Prop := -1 ≤ x ∧ x ≤ 2

-- u, d, v are three consecutive digits of a column. The peak is d.
-- l and r are the two perturbations at the column's left and right endpoints.
theorem change (u d v a b c e l r : Int)
    (digit : 3 ≤ d ∧ d ≤ 5)
    (lhs : -1 ≤ a ∧ a ≤ 0 ∧ -1 ≤ b ∧ b ≤ 0)
    (rhs : 0 ≤ c ∧ c ≤ 2 ∧ 0 ≤ e ∧ e ≤ 2)
    (incoming : 2*u - d = b - a) (outgoing : d - 3*v = e - c)
    (hl : 0 ≤ l ∧ l ≤ 1) (hr : 0 ≤ r ∧ r ≤ 1) :
    let m := d + l - r
    1 ≤ m ∧ m ≤ 6 ∧ carry (a+l) ∧ carry (b+r) ∧ carry (c-l) ∧ carry (e-r) ∧
    2*u - m = (b+r) - (a+l) ∧ m - 3*v = (e-r) - (c-l) := by
  simp only [carry]
  omega

theorem retrieve {ι : Type} (base : ι → Int) (s t : ι → Bool)
    (h : (fun i => base i + (if s i then 1 else 0)) =
         (fun i => base i + (if t i then 1 else 0))) : s = t := by
  funext i
  have hi := congrFun h i
  cases h1 : s i <;> cases h2 : t i <;> simp [h1, h2] at hi ⊢ <;> omega

-- Report a/k, 0 <= a <= k. The true mass is m/g and tolerance is 1/k.
def close (g k m a : Nat) : Prop :=
  a ≤ k ∧ a*g ≤ k*m + g ∧ k*m ≤ a*g + g

theorem overlap (g k m : Nat) (hk : 0 < k) :
    (∃ a, close g k 0 a ∧ close g k m a) ↔ k*m ≤ 2*g := by
  constructor
  · rintro ⟨a, ha, hb⟩
    simp only [close, Nat.mul_zero] at ha hb
    omega
  · intro h
    refine ⟨1, ?_⟩
    simp only [close, Nat.one_mul, Nat.mul_zero]
    omega

theorem test (g k m l a : Nat) (hg : 0 < g)
    (gap : m = 0 ∨ l ≤ m) (budget : 2*g < k*l) (report : close g k m a) :
    0 < m ↔ 2 ≤ a := by
  unfold close at report
  constructor
  · intro hm
    have bound := Nat.mul_le_mul_left k (show l ≤ m by omega)
    apply Classical.byContradiction
    intro small
    have smallMul := Nat.mul_le_mul_right g (show a ≤ 1 by omega)
    omega
  · intro high
    have largeMul := Nat.mul_le_mul_right g high
    apply Classical.byContradiction
    intro small
    have zero : m = 0 := by omega
    rw [zero, Nat.mul_zero] at report
    omega

#print axioms first
#print axioms boundedGap
#print axioms change
#print axioms retrieve
#print axioms overlap
#print axioms test

end ClockMass
