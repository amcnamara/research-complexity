import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace BandCost

/-- The top admits independent choices on every edge, subject to fixed bits.
    Each changed group belongs to a component, with all its incident edges
    assigned to the same component. Unchanged groups accept every top point.
    Component tests therefore give a single joint witness. -/
theorem join {E V I : Type} (allowed : E → Bool → Prop)
    (touch : V → E → Prop) (part : V → Option I) (owner : E → Option I)
    (pred : V → (E → Bool) → Prop)
    (locality : ∀ g x y, (∀ e, touch g e → x e = y e) → pred g x → pred g y)
    (assign : ∀ g i, part g = some i → ∀ e, touch g e → owner e = some i)
    (unchanged : ∀ g, part g = none → ∀ x, (∀ e, allowed e (x e)) → pred g x)
    (base : ∃ x : E → Bool, ∀ e, allowed e (x e))
    (each : ∀ i, ∃ x : E → Bool, (∀ e, allowed e (x e)) ∧ ∀ g, part g = some i → pred g x) :
    ∃ x : E → Bool, (∀ e, allowed e (x e)) ∧ ∀ g, pred g x := by
  obtain ⟨x, hx⟩ := base
  choose f hf hl using each
  let w : E → Bool := fun e => match owner e with
    | none => x e
    | some i => f i e
  have hw : ∀ e, allowed e (w e) := by
    intro e
    cases h : owner e with
    | none => simpa [w, h] using hx e
    | some i => simpa [w, h] using hf i e
  refine ⟨w, hw, ?_⟩
  intro g
  cases h : part g with
  | none => exact unchanged g h w hw
  | some i =>
    refine locality g (f i) w ?_ (hl i g h)
    intro e he
    simp [w, assign g i h e he]

/-- A short band controls every rank down to its bottom word. -/
theorem near {old next x : ℕ} (step : next ≤ old) (band : next / 7 ≤ x / 7) :
    old - x ≤ old - next + 6 := by omega

/-- With empty lists excluded, a strict hull change costs one or more units. -/
theorem changes {V : Type} (G : Finset V) (top sub : V → ℕ)
    (smaller : ∀ g ∈ G, sub g ≤ top g) :
    (G.filter (fun g => sub g < top g)).card + ∑ g ∈ G, sub g ≤ ∑ g ∈ G, top g := by
  have h : ∑ g ∈ G, ((if sub g < top g then 1 else 0) + sub g) ≤
      ∑ g ∈ G, top g := by
    apply Finset.sum_le_sum
    intro g hg
    have := smaller g hg
    split <;> omega
  simpa [Finset.sum_add_distrib, ← Finset.sum_filter] using h

/-- Credit zero to uncounted steps. Other credits can use the larger
    successful cutoff when both tests apply. -/
theorem charge (rank cutoff : ℕ → ℕ) (m ρ edits : ℕ)
    (mono : ∀ i, i < m → rank (i+1) ≤ rank i)
    (hard : ∀ i, i < m → cutoff i < rank i - rank (i+1) + 6)
    (budget : rank 0 - rank m ≤ ρ * edits) :
    ∑ i ∈ Finset.range m, (cutoff i - 5) ≤ ρ * edits := by
  have step (n : ℕ) (hn : n ≤ m) :
      (∑ i ∈ Finset.range n, (cutoff i - 5)) + rank n ≤ rank 0 := by
    induction n with
    | zero => simp
    | succ i ih =>
      rw [Finset.sum_range_succ]
      have := ih (by omega)
      have := mono i hn
      have := hard i hn
      omega
  have := step m le_rfl
  omega

/-- The high-rank member can be selected adversarially from an entire
    hard negative band. Allow restored rank u before further deletions. -/
theorem directRepair {old witness chosen next d span u : ℕ}
    (loss : witness + d < old) (band : chosen / 7 ≤ witness / 7 + span)
    (restore : next ≤ chosen + u) :
    d - 5 - 7*span - u ≤ old - next := by omega

#print axioms directRepair
#print axioms join
#print axioms near
#print axioms changes
#print axioms charge

end BandCost
