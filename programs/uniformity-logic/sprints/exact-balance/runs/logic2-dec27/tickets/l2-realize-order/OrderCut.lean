import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Rows of these sums are joint branches for a single edge together with
the fixed comparison. No function assigning a rank to a name is used. -/
namespace OrderCut
open Finset

variable {ι : Type} [Fintype ι]

def mass (w f : ι → ℝ) : ℝ := ∑ i, w i * f i

/-- For a fixed anchor, pre is the strict source prefix. The target weak
prefix is pre + wrap, the source weak prefix is pre + tie. -/
theorem tiedRow (w pre tie wrap : ι → ℝ)
    (transport : mass w (fun i => pre i + wrap i) =
                 mass w (fun i => pre i + tie i)) :
    mass w tie = mass w wrap := by
  simp only [mass, mul_add, sum_add_distrib] at transport
  exact (add_left_cancel transport).symm

/-- A backwards closed event avoiding the first row has zero mass on the
anchor class, even under the conditioning that would witness a violation. -/
theorem noViolation (w pre tie wrap src dst : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hp : ∀ i, 0 ≤ pre i) (ht : ∀ i, 0 ≤ tie i)
    (hf : ∀ i, 0 ≤ src i)
    (avoids : ∀ i, dst i * wrap i = 0)
    (closed : ∀ i, dst i ≤ src i)
    (transport : mass w (fun i => dst i * (pre i + wrap i)) =
                 mass w (fun i => src i * (pre i + tie i))) :
    mass w (fun i => src i * tie i) = 0 := by
  have le : mass w (fun i => dst i * pre i) ≤ mass w (fun i => src i * pre i) := by
    apply sum_le_sum
    intro i _
    exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right (closed i) (hp i)) (hw i)
  have nonneg : 0 ≤ mass w (fun i => src i * tie i) := by
    apply sum_nonneg
    intro i _
    exact mul_nonneg (hw i) (mul_nonneg (hf i) (ht i))
  unfold mass at *
  simp only [mul_add, avoids, add_zero, sum_add_distrib] at transport
  linarith

/-- One clipped timer, integrating over single-step observations. -/
theorem oneTimer (w p p' incoming outgoing : ι → ℝ) (base : ℝ)
    (hw : ∀ i, 0 ≤ w i) (transport : mass w p' = mass w p)
    (step : ∀ i, base * outgoing i + p' i ≤ incoming i + p i) :
    base * mass w outgoing ≤ mass w incoming := by
  have h : mass w (fun i => base * outgoing i + p' i) ≤
           mass w (fun i => incoming i + p i) := by
    apply sum_le_sum
    intro i _
    exact mul_le_mul_of_nonneg_left (step i) (hw i)
  unfold mass at *
  simp only [mul_add, sum_add_distrib] at h
  rw [transport, add_le_add_iff_right] at h
  rw [Finset.mul_sum]
  refine le_trans (le_of_eq ?_) h
  refine sum_congr rfl ?_
  intro i _
  ring

/-- Iteration only needs the numerical signal masses from the preceding
theorem, not a joint experiment on all the timers or times. -/
theorem relayPrice (signals : ℕ → ℝ) (base : ℝ) (hb : 0 ≤ base) (d : ℕ)
    (step : ∀ i < d, base * signals (i+1) ≤ signals i)
    (last : signals d = 1) :
    base ^ d ≤ signals 0 := by
  suffices ∀ k ≤ d, base ^ k * signals k ≤ signals 0 by
    simpa [last] using this d le_rfl
  intro k hk
  induction k with
  | zero => simp
  | succ i ih =>
    rw [pow_succ, mul_assoc]
    exact (mul_le_mul_of_nonneg_left (step i hk) (pow_nonneg hb i)).trans (ih (by omega))

end OrderCut

#print axioms OrderCut.tiedRow
#print axioms OrderCut.noViolation
#print axioms OrderCut.oneTimer
#print axioms OrderCut.relayPrice
