import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic

namespace Common
open Finset
open scoped Classical

variable {X L : Type} [Fintype L] [AddCommGroup L]

/-- A translated list of independent vectors can have only a
    limited number of hits in a fixed subspace. -/
lemma translateCount (hits : Finset L) (B : Finset L) (cap : ℕ)
    (each : ∀ a : L, ∑ b ∈ B, (if a+b ∈ hits then 1 else 0 : ℕ) ≤ cap) :
    B.card * hits.card ≤ Fintype.card L * cap := by
  have shift (b : L) :
      ∑ a : L, (if a+b ∈ hits then 1 else 0 : ℕ) = hits.card := by
    let f : L → ℕ := fun a => if a ∈ hits then 1 else 0
    calc
      _ = ∑ a : L, f a := Equiv.sum_comp (Equiv.addRight b) f
      _ = hits.card := by simp [f, ← sum_filter]
  have h := sum_le_sum (s := univ) (fun a _ => each a)
  rw [sum_comm] at h
  simpa [shift] using h

/-- r(A) is the dimension of the projection onto the coordinates in A.
    For x in A use a basis of the modulated vector on its support T.
    The cap is the dimension left after forcing zero outside T. -/
theorem peel (hits : X → Finset L) (r : Finset X → ℕ)
    (step : ∀ (A : Finset X) (x : X), x ∈ A →
      ∃ T : Finset X, T ⊆ A ∧ x ∈ T ∧ r (A \ T) ≤ r A ∧
        ∃ B : Finset L, B.card = T.card ∧
          ∀ a : L, ∑ b ∈ B, (if a+b ∈ hits x then 1 else 0 : ℕ) ≤ r A - r (A \ T))
    (A : Finset X) : ∑ x ∈ A, (hits x).card ≤ Fintype.card L * r A := by
  induction A using Finset.strongInductionOn with
  | _ A ih =>
    by_cases non : A.Nonempty
    · obtain ⟨x,hx,top⟩ := exists_max_image A (fun x => (hits x).card) non
      obtain ⟨T,sub,tx,le,B,hB,each⟩ := step A x hx
      have rem := ih (A \ T) (sdiff_ssubset sub ⟨x,tx⟩)
      have block := translateCount (hits x) B _ each
      rw [hB, Nat.mul_sub] at block
      have cap := Nat.mul_le_mul_left (Fintype.card L) le
      have small : ∑ y ∈ T, (hits y).card ≤ T.card * (hits x).card := by
        simpa using sum_le_sum (s := T) (fun y hy => top y (sub hy))
      rw [← sum_sdiff sub]
      omega
    · simp [not_nonempty_iff_eq_empty.mp non]

#print axioms peel

end Common
