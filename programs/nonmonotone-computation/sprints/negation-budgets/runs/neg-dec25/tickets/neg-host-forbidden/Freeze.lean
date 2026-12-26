import CslibFrontier.Computability.Circuit.Boolean.Substitution
import CslibFrontier.Computability.Circuit.Boolean.NotCost
import CslibFrontier.Computability.Circuit.Erase
import CslibFrontier.Computability.Circuit.Simulation

/-! Simultaneous partial gate replacement using the public replacement API.
Compare the full transcript specialization in CF Boolean/SignedTranscript.lean.
No topological prefix or non-sharing hypothesis is needed here. -/

namespace Cslib.Circuits.Boolean.Avoid
open Finset
variable {n m q : ℕ}

/-- At most q NOTs remain after discounting gates whose individual output
bits are determined by the S-coordinates on the promised domain. -/
def Remaining (A : BitString n → Prop) (S : Finset (Fin n))
    (c : Circuit signature n 1) (q : ℕ) : Prop :=
  ∃ B : Finset (Fin c.size), c.program.cost notCost ≤ q + B.card ∧
    (∀ i ∈ B, (c.program.lines i).op = .not) ∧
    ∀ i ∈ B, ∀ x y, A x → A y → (∀ k ∈ S, x k = y k) →
      c.program.trace interpretation x (.gate i) = c.program.trace interpretation y (.gate i)

private def fixedLine {g : ℕ} (b : Bool) : Line signature n g := ⟨.const b, Fin.elim0⟩

private theorem fixed_map {g g' : ℕ} (b : Bool) (f : Wire n g → Wire n g') :
    (fixedLine b).mapWires f = fixedLine b := by
  unfold Line.mapWires fixedLine
  congr 1 with a
  exact a.elim0

/-- One common substitution may induce different constants at different gates
and in different outcomes. Each selected gate keeps its old index. -/
theorem freeze {A : BitString n → Prop} {S : Finset (Fin n)}
    (c : Circuit signature n 1) (rem : Remaining A S c q)
    (ρ : Fin n → Fin m ⊕ Bool) (inside : ∀ y, A (substitute ρ y))
    (same : ∀ k ∈ S, ∀ y z, substitute ρ y k = substitute ρ z k) :
    ∃ d : Circuit signature m 1, d.size ≤ c.size+2 ∧ d.program.cost notCost ≤ q ∧
      ∀ y, d.eval interpretation y 0 = c.eval interpretation (substitute ρ y) 0 := by
  obtain ⟨B, bound, onlyNot, agree⟩ := rem
  let x := substitute ρ (fun _ => false)
  let r (i : Fin c.size) := if i ∈ B then some (c.program.trace interpretation x (.gate i))
    else none
  let d : Circuit signature n 1 :=
    ⟨c.program.replaceGatesWith (fun l => l) fixedLine r, c.outputs⟩
  have charge : d.program.cost notCost + B.card = c.program.cost notCost := by
    have count : B.card = ∑ i : Fin c.size, if i ∈ B then (1 : ℕ) else 0 := by simp
    rw [Program.cost_eq_sum, Program.cost_eq_sum, count]
    change (∑ i : Fin c.size, notCost (d.program.lines i).op) + _ = _
    rw [← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    have lines := c.program.lines_replaceGatesWith (fun l => l) fixedLine
      (fun _ _ => rfl) fixed_map r i
    change d.program.lines i = _ at lines
    rw [lines]
    by_cases hi : i ∈ B
    · simp [r, hi, Option.elim, fixedLine, onlyNot i hi]
    · simp [r, hi, Option.elim]
  refine ⟨d.comp (substituteCircuit ρ), ?_, ?_, fun y => ?_⟩
  · rw [Circuit.size_comp, size_substituteCircuit, Nat.add_comm]
  · rw [Circuit.cost_program_comp, cost_program_substituteCircuit]
    simp only [notCost_const, zero_add]
    omega
  · rw [Circuit.eval_comp, eval_substituteCircuit]
    apply c.program.trace_replaceGatesWith (fun l => l) fixedLine (fun _ _ => rfl)
      fixed_map r interpretation interpretation (substitute ρ y) id (fun _ => True)
      (fun _ _ _ => trivial) (fun _ _ _ => rfl) (fun _ _ => rfl) ?_ (c.outputs 0) trivial
    intro i u _ h
    by_cases hi : i ∈ B
    · simp [r, hi] at h
      subst u
      exact agree i hi x _ (inside _) (inside y) (fun k hk => same k hk _ _)
    · simp [r, hi] at h

#print axioms freeze
end Cslib.Circuits.Boolean.Avoid
