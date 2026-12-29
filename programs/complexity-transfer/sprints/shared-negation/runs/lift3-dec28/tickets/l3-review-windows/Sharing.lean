import Mathlib.Algebra.Module.NatInt
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Choose.Bounds

namespace WindowSharing

-- Global assignments are used for semantics, not stored by the circuit.
-- Each local type may have a different number of coordinates.
variable {I : Type} {X : I → Type}
abbrev Assignment (X : I → Type) := (i : I) → X i
variable (fixed : Assignment X → Prop) (live : (i : I) → X i → Prop)

def exterior (u : Set I) (x : Assignment X) :=
  ∃ z, fixed z ∧ (∀ i ∉ u, live i (z i)) ∧ (∀ i ∈ u, z i = x i)

def send (u v : Set I) (data : Assignment X → Prop) (x : Assignment X) :=
  ∃ y, data y ∧ (∀ i ∈ u, i ∉ v → live i (y i)) ∧ (∀ i ∈ v, y i = x i)

theorem descend (u v : Set I) (sub : v ⊆ u) (x : Assignment X) :
    send live u v (exterior fixed live u) x ↔ exterior fixed live v x := by
  constructor
  · rintro ⟨y,⟨z,eq,outside,agree⟩,added,kept⟩
    refine ⟨z,eq,?_,fun i hi => (agree i (sub hi)).trans (kept i hi)⟩
    intro i hv
    by_cases hu : i ∈ u
    · rw [agree i hu]
      exact added i hu hv
    · exact outside i hu
  · rintro ⟨z,eq,outside,agree⟩
    exact ⟨z,⟨z,eq,fun i hi => outside i (fun h => hi (sub h)),fun _ _ => rfl⟩,
      fun i _ hi => outside i hi,agree⟩

-- A parent table can be arbitrarily wrong except on its own matched index.
-- Only the unique matching group-weight guess is relevant.
theorem transfer (u v : Set I) (sub : v ⊆ u)
    (data : ℕ → Assignment X → Prop) (a o w t cap : ℕ)
    (bounded : w ≤ cap) (matchV : o+w+t = a)
    (parent : ∀ k, o+k = a → ∀ x, data k x ↔ exterior fixed live u x)
    (x : Assignment X) :
    (∃ j ≤ cap, j ≤ w ∧ a ≤ o+(t+j) ∧ send live u v (data (t+j)) x) ↔
      exterior fixed live v x := by
  have h : data (t+w) = exterior fixed live u :=
    funext fun y => propext (parent _ (by omega) y)
  rw [← descend fixed live u v sub x, ← h]
  constructor
  · rintro ⟨j,_,le,ge,proj⟩
    have : j = w := by omega
    subst j
    exact proj
  · exact fun proj => ⟨w,bounded,le_rfl,by omega,proj⟩

-- For g = 5+e, charge each stage at most a constant times N^(4+e).
-- M bounds the local augmented row length on all unions touched at stage b.
theorem stage (b N e C M : ℕ) (le : b ≤ N) (bal : b*M ≤ C*N) :
    (b-1).choose (4+e) * M^4 ≤ C^4 * N^(4+e) := by
  calc
    _ ≤ b^(4+e) * M^4 := Nat.mul_le_mul_right _
      ((Nat.choose_le_pow _ _).trans (Nat.pow_le_pow_left (by omega) _))
    _ = (b*M)^4 * b^e := by rw [Nat.pow_add, Nat.mul_pow, Nat.mul_right_comm]
    _ ≤ (C*N)^4 * N^e := Nat.mul_le_mul (Nat.pow_le_pow_left bal _)
      (Nat.pow_le_pow_left le _)
    _ = _ := by rw [Nat.mul_pow, Nat.pow_add, Nat.mul_assoc]

theorem internal (N e C : ℕ) (M : ℕ → ℕ)
    (bal : ∀ b < N, b*M b ≤ C*N) :
    (∑ b ∈ Finset.range N, (b-1).choose (4+e) * (M b)^4) ≤ C^4 * N^(5+e) := by
  calc
    _ ≤ ∑ _b ∈ Finset.range N, C^4 * N^(4+e) := by
      apply Finset.sum_le_sum
      intro b hb
      have lt := Finset.mem_range.mp hb
      exact stage b N e C _ lt.le (bal b lt)
    _ = _ := by
      simp only [Finset.sum_const, Finset.card_range, smul_eq_mul, Nat.cast_id]
      rw [show 5+e = (4+e)+1 by omega, Nat.pow_succ N, Nat.mul_comm N, Nat.mul_assoc]

#print axioms transfer
#print axioms internal
end WindowSharing
