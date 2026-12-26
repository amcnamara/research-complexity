import CslibFrontier.Computability.Circuit.Boolean.HalfCliqueMatching
import CslibFrontier.Computability.Circuit.Boolean.Substitution
import CslibFrontier.Foundations.Analysis.Convex.StdSimplex
import Mathlib.Tactic.NormNum

/-!
Use the actual matching-based HALF-CLIQUE theorem at the ceiling threshold.
No monotonicity of the receiving function is needed. All circuits here count
constant gates. The caller may reserve two extra gates to encode free constants.
-/
open Cslib Cslib.BitString.Graph Cslib.Circuits Cslib.Circuits.Boolean
open Cslib.Circuits.Boolean.Signed Convexity Filter

namespace LowerTransfer

def base (N : ℕ) := Nat.log 2 N - Nat.log 2 (Nat.log 2 N)

/-- The conclusion applies to every circuit and every wiring of the indicated
arity, even if the projection was selected after seeing the circuit. -/
theorem ceilingProjection (A : ℕ) :
    ∃ D : ℕ, ∀ᶠ v : ℕ in atTop, ∀ {n : ℕ} (C : Circuit signature n 1)
      (ρ : Fin n → Fin (edgeCount v) ⊕ Bool),
      C.size + 2 ≤ edgeCount v ^ A →
      (∀ x, C.eval interpretation (substitute ρ x) 0 = clique v ((v + 1) / 2) x) →
      base (edgeCount v) ≤ C.program.cost notCost + D := by
  obtain ⟨D, lower⟩ := halfClique_negations (fun v => (v + 1) / 2) (fun _ => Or.inr rfl) A
  refine ⟨D, ?_⟩
  filter_upwards [lower] with v hv
  intro n C ρ size computes
  let p : StdSimplex ℝ Unit := .ofFintype (fun _ => 1) (by simp) (by simp)
  have claim := hv p (fun _ => C.comp (substituteCircuit ρ)) (C.program.cost notCost)
    (fun _ => by rw [Circuit.size_comp, size_substituteCircuit]; omega)
    (fun _ => by simp only [Circuit.cost_program_comp, cost_program_substituteCircuit,
      notCost_const, zero_add, add_zero, le_refl])
    (fun x => by
      simp only [Circuit.eval_comp, eval_substituteCircuit, computes]
      norm_num [p])
  unfold base
  omega

#print axioms halfClique_negations
#print axioms ceilingProjection

/-- Absorb both pairs of constants. The onset may depend on the degree. -/
theorem powerRoom {n N a : ℕ} (near : n ≤ 32 * N) (large : 32 ^ a + 4 ≤ N) :
    n ^ a + 4 ≤ N ^ (a + 1) := by
  have hp := Nat.pow_le_pow_left near a
  rw [mul_pow] at hp
  have pos : 0 < N := lt_of_lt_of_le (Nat.zero_lt_succ (32 ^ a + 3)) large
  have extra : 4 ≤ 4 * N ^ a := Nat.le_mul_of_pos_right _ (Nat.pow_pos pos)
  calc
    n ^ a + 4 ≤ 32 ^ a * N ^ a + 4 * N ^ a := Nat.add_le_add hp extra
    _ = (32 ^ a + 4) * N ^ a := (Nat.add_mul _ _ _).symm
    _ ≤ N * N ^ a := Nat.mul_le_mul_right _ large
    _ = N ^ (a + 1) := (pow_succ' _ _).symm

theorem floorLoss {n N : ℕ} (pos : 0 < N) (lo : N ≤ n) (hi : n ≤ 32 * N) :
    base n ≤ base N + 5 := by
  have hp : n < 2 ^ (Nat.log 2 N + 1 + 5) := by
    rw [pow_add, Nat.mul_comm]
    exact lt_of_le_of_lt hi (Nat.mul_lt_mul_of_pos_left
      (Nat.lt_pow_succ_log_self Nat.one_lt_two N) (by decide : 0 < (32 : ℕ)))
  have h₁ := Nat.log_lt_of_lt_pow (by omega : n ≠ 0) hp
  have h₂ := Nat.log_mono_right (b := 2) (Nat.log_mono_right (b := 2) lo)
  unfold base
  omega

/-- One arbitrary divergent loss in the ambient bit count excludes every
fixed polynomial. The sum formulation avoids truncating a negative budget.
The two extra gates in the conclusion pay for translating free constants. -/
theorem allPowers (v loss : ℕ → ℕ) (grows : Tendsto v atTop atTop)
    (lengths : ∀ᶠ n in atTop, edgeCount (v n) ≤ n ∧ n ≤ 32 * edgeCount (v n))
    (diverges : Tendsto loss atTop atTop) (a : ℕ) :
    ∀ᶠ n in atTop, ∀ (C : Circuit signature n 1)
      (ρ : Fin n → Fin (edgeCount (v n)) ⊕ Bool),
      (∀ x, C.eval interpretation (substitute ρ x) 0 = clique (v n) ((v n + 1) / 2) x) →
      C.program.cost notCost + loss n ≤ base n → n ^ a + 2 < C.size := by
  obtain ⟨D, bound⟩ := ceilingProjection (a + 1)
  filter_upwards [grows.eventually bound, lengths, diverges.eventually_ge_atTop (D + 6),
    eventually_ge_atTop (32 * (32 ^ a + 4))] with n hn len margin large
  intro C ρ computes budget
  by_contra! small
  have enough : 32 ^ a + 4 ≤ edgeCount (v n) := by omega
  have room := powerRoom len.2 enough
  have price := hn C ρ (by omega) computes
  have pos := lt_of_lt_of_le (Nat.zero_lt_succ (32 ^ a + 3)) enough
  have delta := floorLoss pos len.1 len.2
  omega

#print axioms powerRoom
#print axioms floorLoss
#print axioms allPowers

end LowerTransfer
