import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Integral coordinates. A complete triangle walk includes the three
   displacements inside the words. Each may be a sum of many events. -/
namespace ActualEndpoints

theorem loop (a b c u v w r s t : ℤ) :
    ((b + 2*v) - (a + 2*u)) + ((c + 2*r) - (b + 2*w)) +
      ((a + 2*t) - (c + 2*s)) = -2 * ((w-v) + (s-r) + (u-t)) := by
  ring

/-- Read in two independent coordinates along the first two rays.
    The internal total in each coordinate is twice i or twice j. -/
theorem lengths (l m n i j : ℤ) (h₁ : l - m + 2*i = 0)
    (h₂ : m - n + 2*j = 0) :
    (l = m ∧ m = n) ↔ (i = 0 ∧ j = 0) := by
  constructor <;> rintro ⟨_, _⟩ <;> constructor <;> linarith

/-- An interior crossing in the x sector requires opposite coefficients on
    y and z. Positive gaps are measured from the common winner x. -/
theorem sector (a b c h k : ℤ) (nz : b ≠ 0 ∨ c ≠ 0)
    (balance : a + b + c = 0) (hh : 0 < h) (hk : 0 < k)
    (tie : b*h + c*k = 0) :
    (b < 0 ∧ 0 < c ∨ c < 0 ∧ 0 < b) ∧ (a = 0 → b = -c) := by
  refine ⟨?_, fun _ => by linarith⟩
  rcases lt_trichotomy b 0 with hb | hb | hb
  · left
    exact ⟨hb, pos_of_mul_pos_left (by linarith [mul_neg_of_neg_of_pos hb hh] : 0 < c*k)
      hk.le⟩
  · rw [hb, zero_mul, zero_add] at tie
    exact False.elim (nz.elim (fun h' => h' hb) (fun h' => h' ((mul_eq_zero.mp tie).resolve_right hk.ne')))
  · right
    exact ⟨neg_of_mul_neg_left (by linarith [mul_pos hb hh] : c*k < 0) hk.le, hb⟩

variable {G : Type*} [AddCommGroup G]

/-- Two candidate slopes from a common translate of two alternatives.
    All other Minkowski contributions may vary in the same set A. -/
def Wins (w : G →+ ℤ) (A : Set G) (b c r : G) : Prop :=
  (∃ a ∈ A, r = a + b ∨ r = a + c) ∧
  ∀ a ∈ A, w (a + b) ≤ w r ∧ w (a + c) ≤ w r

theorem separates {w v : G →+ ℤ} {A : Set G} {b c r : G}
    (h : w c < w b) (k : v b < v c)
    (hw : Wins w A b c r) (hv : Wins v A b c r) : False := by
  obtain ⟨a, ha, h' | h'⟩ := hw.1
  · have t := (hv.2 a ha).2
    rw [h', map_add, map_add] at t
    exact (not_lt_of_ge t) (add_lt_add_left k _)
  · have t := (hw.2 a ha).1
    rw [h', map_add, map_add] at t
    exact (not_lt_of_ge t) (add_lt_add_left h _)

/-- Even after adjoining arbitrary other summands, the incident endpoints
    are distinct when each pair of walls reverses a segment strictly. -/
theorem split {I : Type*} (price : I → G →+ ℤ) (rep : I → G)
    (flip : ∀ i j, i ≠ j → ∃ (A : Set G) (b c : G),
      price i c < price i b ∧ price j b < price j c ∧
      Wins (price i) A b c (rep i) ∧ Wins (price j) A b c (rep j)) :
    Function.Injective rep := by
  intro i j he
  by_contra h
  obtain ⟨A, b, c, h₁, h₂, hw, hv⟩ := flip i j h
  rw [← he] at hv
  exact separates h₁ h₂ hw hv

#print axioms loop
#print axioms lengths
#print axioms sector
#print axioms separates
#print axioms split
end ActualEndpoints
