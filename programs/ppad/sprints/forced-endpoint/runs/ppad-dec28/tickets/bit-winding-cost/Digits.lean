import Mathlib.Tactic.Basic
import Mathlib.Tactic.Ring

namespace Winding

/-- Negative contribution in the expansion using +2,-1 in every base-four block. -/
def H (z : ℤ) : ℤ :=
  if z = 0 then 0 else 4*H ((z+1)/4) + z%2
termination_by z.natAbs
decreasing_by omega

lemma step (z : ℤ) : H z = 4*H ((z+1)/4) + z%2 := by
  by_cases e : z = 0
  · subst z
    have : H 0 = 0 := by rw [H]; simp
    rw [show ((0:ℤ)+1)/4 = 0 by decide, this]; decide
  · rw [H, if_neg e]

theorem size (z : ℤ) :
    (z = 0 ∧ H z = 0) ∨ (0 < z ∧ 0 ≤ H z ∧ H z < 2*z) ∨
    (z < 0 ∧ -z ≤ H z ∧ H z ≤ -3*z-2) := by
  by_cases e : z = 0
  · left
    exact ⟨e, by subst z; rw [H]; simp⟩
  · have h := size ((z+1)/4)
    rw [step z]
    omega
termination_by z.natAbs
decreasing_by omega

/-- A multiple of a power of two changes H by a multiple of that same power. -/
theorem shift (n : ℕ) (z a : ℤ) :
    ∃ r : ℤ, H (z+2^n*a) = H z + 2^n*r := by
  match n with
  | 0 =>
    exact ⟨H (z+2^0*a) - H z, by ring⟩
  | 1 =>
    rw [step, step z, pow_one]
    exact ⟨2*(H ((z+2*a+1)/4) - H ((z+1)/4)), by omega⟩
  | n+2 =>
    obtain ⟨r, hr⟩ := shift n ((z+1)/4) a
    refine ⟨r, ?_⟩
    rw [step, step z, pow_add]
    have e : (z+2^n*2^2*a+1)/4 = (z+1)/4 + 2^n*a := by
      rw [show (2:ℤ)^n*2^2*a = 4*(2^n*a) by ring]
      omega
    rw [e, hr]
    rw [show (2:ℤ)^n*2^2*a = 4*(2^n*a) by ring,
        show (2:ℤ)^n*2^2*r = 4*(2^n*r) by ring]
    omega

/-- The shifted winding bit only matters at the two middle quotients. -/
theorem inner {q B F z : ℤ} (hq : q > 0) (nf : F ≥ 0) (br : B ≥ z) (fl : F ≥ -1-z)
    (mr : 0 ≤ z → B+F ≤ 3*z+1) (ml : z < 0 → B+F ≤ -3*z-2) :
    (0 ≤ z → z < q →
       (F ≥ q → q ≤ B + H (z-q) ∧ B + H (z-q) < 2*q) ∧
       (B ≥ 2*q → 2*q ≤ B + H (z-q) ∧ B + H (z-q) < 3*q)) ∧
    (-q ≤ z → z < 0 →
       (B ≥ q → q ≤ B + H (z+q) ∧ B + H (z+q) < 2*q) ∧
       (F ≥ 2*q → B + H (z+q) < q)) := by
  have a := size (z-q)
  have b := size (z+q)
  constructor <;> intros <;> constructor <;> intros <;> omega

/-- t is the quotient of W by q minus one. -/
def admissible (i j t u : ℕ) : Prop :=
  i+j ≤ 2 ∧ 2 ≤ t+j ∧ t ≤ i+3 ∧ (i=2 → t≥3) ∧ (j=2 → t<3) ∧
  (t=3 → j=1 → u=1) ∧ (t=3 → i=2 → u=0) ∧
  (t=2 → i=1 → u=1) ∧ (t=2 → j=2 → u=0)

instance (i j t u : ℕ) : Decidable (admissible i j t u) := by
  unfold admissible
  infer_instance

def formula (i j t u : ℕ) :=
  let b := i%2
  let f := j%2
  let a := (t+1)%2
  let x := i/2
  let y := j/2
  let w := (t+1)/2%2
  (1+x+w+a*(x+y)+(1+u)*(f+a+(b+f)*a+x+y+w))%2

theorem table : ∀ i j : Fin 3, ∀ t : Fin 6, ∀ u : Fin 2,
    admissible i.val j.val t.val u.val →
    formula i.val j.val t.val u.val = if t.val ≥ 3 then 1 else 0 := by
  decide

#print axioms size
#print axioms shift
#print axioms inner
#print axioms table
end Winding
