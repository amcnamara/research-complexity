import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

namespace Mirror
open Finset

/-- Check that the two extra helper populations and the adjustable bank
fit, the profile construction has room, and the prefix denominator works. -/
theorem resources (v : ℕ) (large : 2560 ≤ v) :
    let d := (v - (v + 1) / 2) / 128
    let s := (v + 1) / 2 - 5 * d
    d = v / 256 ∧ 10 ≤ d ∧ 256 * d ≤ v ∧ s + 94 * d + 8 ≤ v ∧
      101 * d - 2 ≤ v - 2 - s - 32 * d ∧ v * (v - 1) / 2 ≤ 65536 * (d * d) := by
  dsimp only
  refine ⟨by omega, by omega, by omega, by omega, by omega, ?_⟩
  have hv : v ≤ 282 * ((v - (v + 1) / 2) / 128) := by omega
  have hh : 2 * (v * (v - 1) / 2) ≤ v * (v - 1) := by omega
  nlinarith [Nat.mul_le_mul hv hv, Nat.mul_le_mul_left v (Nat.sub_le v 1)]

theorem capacity (d b T : ℕ) (hd : 10 ≤ d) (hb : 1 ≤ b) (fit : 2*b*T ≤ d) :
    (2+4*b)*T ≤ 4*d-2 ∧ T*(20+53*b) ≤ 51*d-10 := by
  have h : 2*T ≤ d := by nlinarith [Nat.mul_le_mul_right T hb]
  constructor <;> nlinarith [Nat.sub_add_cancel (show 2 ≤ 4*d by omega),
    Nat.sub_add_cancel (show 10 ≤ 51*d by omega)]

theorem costs (d b : ℕ) (hd : 10 ≤ d) :
    10+29*b+5*(2+4*b)+4*b = 20+53*b ∧
    29*d + 5*(4*d-2) + 2*d = 51*d-10 := by omega

/-- Under partial exposure the copy is already high if it will stand for
a stage helper. After full exposure its residual degree is exact. -/
theorem support (d t k : ℕ) (lo : 16*d ≤ t) (hi : t ≤ 32*d) (hk : k ≤ 2*d) :
    14*d ≤ t - 2*d + k ∧ t - 2*d + k ≤ t ∧ t - 2*d + 2*d = t ∧ t - 2*d ≤ 30*d := by omega

/-- Anonymous positions copy the two possible degrees in the core.
Completion makes every position equal to the next level's base. -/
def copyDegree (D b j i : ℕ) : ℕ := if i < (2+4*b)*j then D+5 else D

theorem update (D b j i : ℕ) :
    copyDegree D b (j+1) i =
      copyDegree D b j i +
        (if (2+4*b)*j ≤ i ∧ i < (2+4*b)*(j+1) then 5 else 0) := by
  simp only [copyDegree, Nat.mul_add, Nat.mul_one]
  split_ifs <;> omega

variable {I J : Type}

def qualified (s : Finset I) (deg : I → ℕ) (a : ℕ) : ℕ :=
  (s.filter fun i => a ≤ deg i).card

theorem inject_count (S : Finset I) (T : Finset J) (u : I → ℕ) (v : J → ℕ)
    (f : I → J) (mem : ∀ i ∈ S, f i ∈ T) (inj : Set.InjOn f ↑S)
    (grow : ∀ i ∈ S, u i ≤ v (f i)) :
    ∀ a, qualified S u a ≤ qualified T v a := by
  intro a
  apply card_le_card_of_injOn f
  · intro i hi
    obtain ⟨h, ha⟩ := mem_filter.mp hi
    exact mem_filter.mpr ⟨mem i h, ha.trans (grow i h)⟩
  · intro i hi j hj eq
    exact inj (mem_filter.mp hi).1 (mem_filter.mp hj).1 eq

/-- For a fresh twin S excludes the stage helper, u x is the opposite
endpoint degree D, and y is the retained helper. For a different
incident pair S is its actual old intersection and y is newly common. -/
theorem replacement [DecidableEq I] (S T : Finset I) (u v : I → ℕ) (x y : I)
    (fresh : y ∉ S) (kept : y ∈ T) (pay : u x ≤ v y)
    (rest : ∀ i ∈ S, i ≠ x → i ∈ T ∧ u i ≤ v i) :
    ∀ a, qualified S u a ≤ qualified T v a := by
  apply inject_count S T u v (fun i => if i = x then y else i)
  · intro i hi
    split_ifs with h
    · exact kept
    · exact (rest i hi h).1
  · intro i hi j hj h
    change i ∈ S at hi
    change j ∈ S at hj
    dsimp only at h
    split_ifs at h <;> subst_vars <;> first | rfl | contradiction
  · intro i hi
    split_ifs with h
    · exact h.symm ▸ pay
    · exact (rest i hi h).2

#print axioms resources
#print axioms capacity
#print axioms costs
#print axioms support
#print axioms update
#print axioms inject_count
#print axioms replacement
end Mirror
