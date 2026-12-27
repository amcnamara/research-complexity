import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic.Ring

/-! Subdivision of the grouped host and the distinct return wires of returns.md.
Graph realization, the rank definition and circuit interpretation are hand steps. -/

namespace Direct

/-- Use integer parameters. L n - 2 m is represented by b. -/
theorem guest_slack (q m b n : ℤ) :
    let T := 2*m*q^3 + b*q^2
    let R := q*(b+3*m) + n
    let W := 6*m*q^3 + 2*b*q^2 + n*(q^2+1)
    let N := T+n+W-2*R
    let M := 2*W-3*R
    let r := 4*N-2*M
    3*N-2*r-5*m*q^3 = m*(3*q^3-6*q)+b*(q^2-2*q)+n*(3*q^2-4) := by
  dsimp
  ring

theorem arbitrary_matching (N r links core i e D v : ℕ)
    (slack : 2*r + 5*links + e ≤ 3*N)
    (order : v = N+r+5*i+8*e)
    (cost : D ≤ 2*(r+links+3*i+5*e) + core)
    (budget : 1000*core ≤ v) :
    1000*D ≤ 1201*v := by omega

theorem ordered_matching (links straddles core D v : ℕ)
    (cost : D ≤ links + straddles + core + 40)
    (guest : 40*links ≤ v)
    (transition : 1000*straddles ≤ v)
    (cycles : 1000*core ≤ 3*v)
    (big : 40000 ≤ v) :
    1000*D ≤ 30*v := by omega

theorem selector (v D p : ℕ) (big : 40000 ≤ v) (cap : 16*v ≤ p) :
    (1000*D ≤ 1201*v → 64*(D+1) ≤ 5*p) ∧
    (1000*D ≤ 30*v → 2048*(D+1) ≤ 5*p) := by omega

open Finset

/-- Each h-subset has a return wire. Tests are indexed by a distinguished
one-pin and a full h-set of zero-pins. The other coordinates may vary.
Only word tests with the signs described in returns.md are required. -/
theorem return_count {E W : Type} [DecidableEq E] [DecidableEq W]
    (edges : Finset E) (h : ℕ) (wires : Finset W)
    (wire : Finset E → W) (value : W → E → Finset E → Bool)
    (paid : ∀ S ∈ edges.powersetCard h, wire S ∈ wires)
    (keep : ∀ S ∈ edges.powersetCard h, ∀ e ∈ edges, e ∉ S →
      value (wire S) e S = true)
    (empty : ∀ T ∈ edges.powersetCard h, ∀ e ∈ T, ∀ S ∈ edges.powersetCard h,
      e ∉ S → value (wire T) e S = false) :
    edges.card.choose h ≤ wires.card := by
  have step : ∀ S ∈ edges.powersetCard h, ∀ T ∈ edges.powersetCard h,
      wire S = wire T → T ⊆ S := by
    intro S hS T hT he e het
    by_contra hes
    have h1 := keep S hS e ((mem_powersetCard.mp hT).1 het) hes
    rw [he, empty T hT e het S hS hes] at h1
    contradiction
  have inj : Set.InjOn wire ↑(edges.powersetCard h) := by
    intro S hS T hT he
    exact Subset.antisymm (step T hT S hS he.symm) (step S hS T hT he)
  rw [← card_powersetCard, ← card_image_iff.mpr inj]
  apply card_le_card
  exact image_subset_iff.mpr paid

#print axioms guest_slack
#print axioms arbitrary_matching
#print axioms ordered_matching
#print axioms selector
#print axioms return_count

end Direct
