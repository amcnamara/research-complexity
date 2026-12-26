import CslibFrontier.Computability.Circuit.Monotone.MatchingExponential.Circuits.OfCircuit
import CslibFrontier.Computability.Circuit.Monotone.MatchingExponential.Graph.Hardness
import CslibFrontier.Computability.Circuit.Boolean.NegationTransfer.Monotone
import CslibFrontier.Computability.Circuit.Boolean.PackedNegations

/-!
Finite slot accounting for arbitrary hosts. No advice or uniformity
hypothesis is needed for the lower bound. Missing slots may read any pair.
-/

open Cslib.CryptoNotes.MonotoneMatching
namespace Cslib.Circuits.Boolean.Host
open Signed Convexity

variable {V : Type} {l t s : ℕ}
variable (slot : Fin l → Option (V × V))

def decode (x : BitString l) : BipartiteGraph V :=
  {e | ∃ i, slot i = some e ∧ x i = true}

open Classical in
noncomputable def pm (x : BitString l) : Bool :=
  decide (HasPerfectMatching (decode slot x))

open Classical in
theorem round_trip {H : BipartiteGraph V}
    (covers : ∀ e ∈ H, ∃ i, slot i = some e) (d : V × V)
    {X : BipartiteGraph V} (sub : X ⊆ H) :
    decode slot (fun i => decide ((slot i).getD d ∈ X)) = X := by
  ext e
  constructor
  · rintro ⟨i, hi, hx⟩
    simpa [hi] using hx
  · intro he
    obtain ⟨i, hi⟩ := covers e (sub he)
    exact ⟨i, hi, by simp [hi, he]⟩

theorem slot_cost [Nonempty V] {H : BipartiteGraph V}
    (covers : ∀ e ∈ H, ∃ i, slot i = some e)
    (hard : HardToSeparate H t) (test : IsTest s (pm slot)) :
    t < l + s := by
  classical
  obtain ⟨C, corr, size⟩ := NegationTransfer.exists_monotone_of_isTest test
  let d : V × V := Classical.arbitrary _
  let label (i : Fin l) := (slot i).getD d
  have h : (MonotoneCircuit.ofCircuit C label).DecidesWithin H HasPerfectMatching := by
    intro X sub
    rw [MonotoneCircuit.accepts_ofCircuit, corr]
    simp only [single, pm, decide_eq_true_eq, label, round_trip slot covers d sub]
  have lb := hard _ h.separates
  rw [MonotoneCircuit.size_ofCircuit] at lb
  exact lb.trans_le (Nat.add_le_add_left size l)

/-- Apply the finite OR theorem with one copy and a zero NOT budget. -/
theorem randomized_slot_cost [Nonempty V] {H : BipartiteGraph V}
    (covers : ∀ e ∈ H, ∃ i, slot i = some e)
    (hard : HardToSeparate H t)
    {ι : Type*} [Fintype ι] (p : StdSimplex ℝ ι) (C : ι → Circuit signature l 1)
    (size : ∀ i, (C i).size ≤ s) (zero : ∀ i, (C i).program.cost notCost = 0)
    (good : ∀ x, (2 : ℝ) / 3 ≤ ∑ j, p.weights j *
      ((decide ((C j).eval interpretation x 0 = pm slot x)).toNat : ℝ)) :
    t < l + voteCost l s 0 := by
  classical
  have no : pm slot 0 = false := by
    apply Bool.eq_false_iff.mpr
    intro h
    obtain ⟨σ, hσ⟩ := hasPerfectMatching_iff.mp (of_decide_eq_true h)
    obtain ⟨_, _, bit⟩ := hσ (Classical.arbitrary V)
    exact Bool.false_ne_true bit
  have copies : Packs (pm slot) 1 (pm slot) := by
    refine ⟨fun i => .inl (0, i), fun x => ?_⟩
    exact ⟨fun hx => ⟨0, hx⟩, by rintro ⟨i, hi⟩; rwa [Subsingleton.elim i 0] at hi⟩
  apply slot_cost slot covers hard
  by_contra h
  have bad := not_bound_of_packed copies no h p C size (fun i => (zero i).le) good
  exact (by decide : ¬1 ≤ 6 * (2^0 - 1 : ℕ)) bad

#print axioms round_trip
#print axioms slot_cost
#print axioms randomized_slot_cost
end Cslib.Circuits.Boolean.Host
